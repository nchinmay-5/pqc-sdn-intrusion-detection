#!/usr/bin/env python3
"""Capture full packets continuously and score CICFlowMeter windows with the frozen IDS."""

import argparse
from collections import deque
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import selectors
import signal
import struct
import subprocess
import tempfile
import time
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.exceptions import InconsistentVersionWarning

from capture import build_filter, parse_tcpdump_summary
from prepare_flows import FEATURES

ROOT = Path(__file__).resolve().parent


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def utc_now():
    return datetime.now(timezone.utc).isoformat()


class Detector:
    def __init__(self, args, run):
        self.args = args
        self.run = run
        self.checkpoint = ROOT / "o5/artifacts/binary/best_model.joblib"
        self.checkpoint_hash = sha256(self.checkpoint)
        schema_path = self.checkpoint.with_name("model_schema.json")
        self.schema = json.loads(schema_path.read_text())
        self.features = self.schema["features"]
        if self.features != list(FEATURES.values()):
            raise ValueError("Model and CICFlowMeter feature orders differ")
        with warnings.catch_warnings():
            warnings.simplefilter("error", InconsistentVersionWarning)
            self.model = joblib.load(self.checkpoint)
        if list(self.model.feature_names_in_) != self.features:
            raise ValueError("Checkpoint feature names differ from its schema")
        if list(self.model.classes_) != [0, 1] or self.schema["classes"] != ["BENIGN", "ATTACK"]:
            raise ValueError("Unexpected binary class mapping")
        self.summary = {
            "started_at": utc_now(), "mode": "live" if args.iface else "replay",
            "checkpoint_sha256": self.checkpoint_hash,
            "schema_sha256": sha256(schema_path),
            "window_seconds": args.window_seconds if args.iface else None,
            "windows_scored": 0, "flows_scored": 0, "attack_predictions": 0,
            "decision_rule": "Saved probability argmax, BENIGN wins exact ties",
        }

    def score(self, pcap, index):
        batch = self.run / f"batch_{index:06d}"
        batch.mkdir()
        before = sha256(pcap)
        command = [
            "java", "-Xmx1g",
            f"-Djava.library.path={self.args.cfm}/jnetpcap/linux/jnetpcap-1.4.r1425",
            "-cp", str(self.args.cfm / "cicfm_run/CICFlowMeter-4.0/lib/*"),
            "cic.cs.unb.ca.ifm.Cmd", str(pcap), str(batch),
        ]
        started = time.perf_counter()
        with (batch / "extractor.log").open("w") as log:
            subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                           check=True, timeout=120, cwd=batch)
        extraction_seconds = time.perf_counter() - started
        frame = pd.read_csv(batch / (pcap.name + "_Flow.csv"))
        missing = set(FEATURES) - set(frame.columns)
        if missing:
            raise ValueError(f"Extractor output lacks {sorted(missing)}")
        numeric = frame[list(FEATURES)].rename(columns=FEATURES).apply(pd.to_numeric, errors="raise")
        numeric = numeric[self.features]
        cleaned = numeric.replace([np.inf, -np.inf], np.nan).clip(lower=0)
        cleaned.to_csv(batch / "features.csv", index=False)
        started = time.perf_counter()
        probabilities = self.model.predict_proba(cleaned) if len(frame) else np.empty((0, 2))
        predictions = np.argmax(probabilities, axis=1)
        inference_seconds = time.perf_counter() - started
        observed_at = utc_now()
        with (self.run / "predictions.jsonl").open("a") as all_events, (
            self.run / "alerts.jsonl"
        ).open("a") as alerts:
            for position, (_, row) in enumerate(frame.iterrows()):
                event = {
                    "observed_at": observed_at, "batch": index, "feature_row": position + 1,
                    "capture": str(pcap), "src_ip": row["Src IP"], "src_port": int(row["Src Port"]),
                    "dst_ip": row["Dst IP"], "dst_port": int(row["Dst Port"]),
                    "protocol": int(row["Protocol"]), "flow_timestamp": row["Timestamp"],
                    "prediction": self.schema["classes"][int(predictions[position])],
                    "attack_probability": float(probabilities[position, 1]),
                }
                encoded = json.dumps(event, allow_nan=False) + "\n"
                all_events.write(encoded)
                if predictions[position] == 1:
                    alerts.write(encoded)
        if sha256(pcap) != before:
            raise RuntimeError(f"Capture changed during extraction: {pcap}")
        count = int(predictions.sum())
        self.summary["windows_scored"] += 1
        self.summary["flows_scored"] += len(frame)
        self.summary["attack_predictions"] += count
        result = {
            "batch": index, "capture": str(pcap), "capture_sha256": before,
            "flows": len(frame), "attack_predictions": count,
            "extraction_seconds": extraction_seconds, "inference_seconds": inference_seconds,
            "missing_or_infinite_cells": int(cleaned.isna().sum().sum()),
            "negative_cells_clipped": int((numeric < 0).sum().sum()),
        }
        (batch / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
        print(f"Batch {index}: {len(frame)} flows, {count} attack predictions, "
              f"{extraction_seconds + inference_seconds:.3f}s processing", flush=True)


def live_windows(args, run, stats, on_tick=None):
    command = ["tcpdump", "-i", args.iface, "-s", "0", "-n", "-U", "-B", "8192", "-w", "-"]
    bpf = build_filter(args.host, args.bpf, args.include_ssh)
    if bpf:
        command.append(bpf)
    stats.update({"interface": args.iface, "bpf": bpf, "records_written": 0})
    log_path = run / "capture.log"
    capture_directory = run / "captures"
    capture_directory.mkdir()
    current = None
    path = None
    header = None
    buffer = bytearray()
    index = 0
    started = time.monotonic()
    deadline = started + args.window_seconds
    stop_requested = False
    stop_sent_at = None

    def request_stop(signum, frame):
        nonlocal stop_requested
        stop_requested = True

    with log_path.open("w") as log:
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=log)
        previous_handler = signal.signal(signal.SIGINT, request_stop)
        try:
            with selectors.DefaultSelector() as selector:
                selector.register(process.stdout, selectors.EVENT_READ)
                while True:
                    if on_tick is not None:
                        on_tick()
                    now = time.monotonic()
                    if args.duration and now - started >= args.duration:
                        stop_requested = True
                    if stop_requested and stop_sent_at is None and process.poll() is None:
                        process.send_signal(signal.SIGINT)
                        stop_sent_at = now
                    if stop_sent_at is not None and now - stop_sent_at > 5 and process.poll() is None:
                        process.kill()
                    if now >= deadline:
                        if current is not None:
                            current.close()
                            current = None
                            yield path
                            path = None
                        deadline = now + args.window_seconds
                    if not selector.select(timeout=0.1):
                        continue
                    chunk = os.read(process.stdout.fileno(), 65536)
                    if not chunk:
                        if stop_requested:
                            break
                        log.flush()
                        raise RuntimeError(f"Capture stopped: {log_path.read_text().strip()}")
                    buffer.extend(chunk)
                    if header is None:
                        if len(buffer) < 24:
                            continue
                        header = bytes(buffer[:24])
                        del buffer[:24]
                        formats = {b"\xd4\xc3\xb2\xa1": "<", b"\xa1\xb2\xc3\xd4": ">"}
                        endian = formats.get(header[:4])
                        if endian is None or struct.unpack(endian + "I", header[20:24])[0] != 1:
                            raise ValueError("Live capture requires classic Ethernet PCAP")
                    while len(buffer) >= 16:
                        captured = struct.unpack_from(endian + "I", buffer, 8)[0]
                        if captured > 16 * 1024 * 1024:
                            raise ValueError("Invalid PCAP packet length")
                        size = 16 + captured
                        if len(buffer) < size:
                            break
                        if current is None:
                            index += 1
                            path = capture_directory / f"window_{index:06d}.pcap"
                            current = path.open("xb")
                            current.write(header)
                        current.write(buffer[:size])
                        del buffer[:size]
                        stats["records_written"] += 1
        finally:
            signal.signal(signal.SIGINT, previous_handler)
            if process.poll() is None:
                process.send_signal(signal.SIGINT)
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
            process.stdout.close()
            if current is not None:
                current.close()
            log.flush()
            stats.update(parse_tcpdump_summary(log_path.read_text()))
            stats["capture_exit_code"] = process.returncode
            stats["unwritten_pipe_bytes"] = len(buffer)
    if buffer or process.returncode:
        raise RuntimeError(f"Capture ended with incomplete data. See {log_path}")
    if path is not None:
        yield path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--pcap", type=Path, nargs="+", help="Replay existing captures through the detector")
    source.add_argument("--iface", help="Ethernet interface for continuous live capture")
    parser.add_argument("--cfm", type=Path, default=ROOT.parent / "CICFlowMeter")
    parser.add_argument("--window-seconds", type=float, default=5)
    parser.add_argument("--duration", type=float, default=60, help="Live capture seconds, 0 runs until Ctrl+C")
    parser.add_argument("--host", help="Optional capture host filter")
    parser.add_argument("--bpf", default="ip and (tcp or udp)")
    parser.add_argument("--include-ssh", action="store_true")
    args = parser.parse_args()
    args.cfm = args.cfm.resolve()
    if args.window_seconds <= 0 or args.duration < 0:
        parser.error("Window must be positive and duration nonnegative")
    if args.pcap and any(not path.is_file() for path in args.pcap):
        parser.error("Every replay capture must exist")
    output_root = ROOT / "realtime_runs"
    output_root.mkdir(exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run_", dir=output_root))
    print(f"Results: {run}", flush=True)
    detector = Detector(args, run)
    capture_stats = {}
    status = "complete"
    error = None
    try:
        if args.pcap:
            for index, pcap in enumerate(args.pcap, start=1):
                detector.score(pcap.resolve(), index)
        else:
            pending = deque()

            def collect_completed():
                while pending and pending[0].done():
                    pending.popleft().result()

            with ThreadPoolExecutor(max_workers=1) as worker:
                windows = live_windows(args, run, capture_stats, on_tick=collect_completed)
                try:
                    for index, pcap in enumerate(windows, start=1):
                        if len(pending) >= 8:
                            raise RuntimeError("Inference backlog reached eight windows; captured files are saved")
                        pending.append(worker.submit(detector.score, pcap, index))
                finally:
                    windows.close()
                for future in pending:
                    future.result()
    except (Exception, KeyboardInterrupt) as exc:
        status = "failed"
        error = str(exc) or type(exc).__name__
    finally:
        detector.summary.update({"status": status, "error": error, "finished_at": utc_now(),
                                 "capture_stats": capture_stats,
                                 "checkpoint_verified_unchanged": sha256(detector.checkpoint) == detector.checkpoint_hash})
        (run / "summary.json").write_text(json.dumps(detector.summary, indent=2) + "\n")
    if error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
