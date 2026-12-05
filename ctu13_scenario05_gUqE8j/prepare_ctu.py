#!/usr/bin/env python3
"""Project CICFlowMeter columns and conservatively transfer official Argus labels."""

import argparse
import csv
import json
import math
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))
from prepare_flows import FEATURES

ARGUS_PROTOCOLS = {"tcp": 6, "udp": 17}


def flow_key(protocol, src, sport, dst, dport, packet_count):
    endpoints = tuple(sorted(((src, int(sport)), (dst, int(dport)))))
    return protocol, endpoints, packet_count


def read_argus(path):
    index = defaultdict(list)
    with path.open(newline="") as source:
        for row_number, row in enumerate(csv.DictReader(source), start=1):
            protocol = ARGUS_PROTOCOLS.get(row["Proto"])
            if protocol is None or not row["Sport"] or not row["Dport"]:
                continue
            key = flow_key(
                protocol, row["SrcAddr"], row["Sport"], row["DstAddr"],
                row["Dport"], int(row["TotPkts"]),
            )
            start = datetime.fromisoformat(row["StartTime"].replace("/", "-"))
            index[key].append((row_number, start, float(row["Dur"]), row["Label"]))
    return index


def match_argus(row, index):
    key = flow_key(
        int(row["Protocol"]), row["Src IP"], row["Src Port"], row["Dst IP"],
        row["Dst Port"], int(row["Total Fwd Packet"]) + int(row["Total Bwd packets"]),
    )
    start = datetime.strptime(row["Timestamp"], "%d/%m/%Y %I:%M:%S %p")
    duration = int(row["Flow Duration"]) / 1_000_000
    # CICFlowMeter truncates start times to whole seconds. The same
    # subsecond offset applies to the end time derived from its duration.
    return [
        (row_number, label)
        for row_number, argus_start, argus_duration, label in index.get(key, ())
        if 0 <= (delta := (argus_start - start).total_seconds()) < 1
        and 0 <= delta + argus_duration - duration < 1
    ]


def prepare(cic_path, output, argus_path):
    output.mkdir()
    index = read_argus(argus_path) if argus_path else {}
    fields = list(FEATURES.values())
    with (PROJECT / "feature_schema.json").open() as schema:
        if fields != list(json.load(schema)["features"]):
            raise ValueError("CICFlowMeter feature order differs from the project schema")

    nonfinite = Counter()
    statuses = Counter()
    unique_matches = []
    argus_usage = Counter()
    zero_payload = 0
    flow_count = 0
    with cic_path.open(newline="") as source, (output / "features.csv").open(
        "x", newline=""
    ) as dest:
        reader = csv.DictReader(source)
        missing = FEATURES.keys() - set(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Missing CICFlowMeter columns {sorted(missing)}")
        writer = csv.writer(dest)
        writer.writerow(fields)
        for flow_count, row in enumerate(reader, start=1):
            values = [row[name] for name in FEATURES]
            writer.writerow(values)
            for name, value in zip(fields, values):
                if not math.isfinite(float(value)):
                    nonfinite[name] += 1
            if float(row["Total Length of Fwd Packet"]) == 0 and float(
                row["Total Length of Bwd Packet"]
            ) == 0:
                zero_payload += 1
            if argus_path:
                candidates = match_argus(row, index)
                argus_usage.update(number for number, _ in candidates)
                if len(candidates) == 1:
                    unique_matches.append((flow_count, *candidates[0]))
                else:
                    statuses["ambiguous" if candidates else "unmatched"] += 1

    if argus_path:
        with (output / "labels.csv").open("x", newline="") as dest:
            writer = csv.writer(dest)
            writer.writerow(("feature_row", "argus_row", "argus_label", "label"))
            for flow_row, argus_row, raw_label in unique_matches:
                if argus_usage[argus_row] != 1:
                    statuses["ambiguous"] += 1
                    continue
                label = raw_label.removeprefix("flow=")
                if label.startswith("From-Botnet"):
                    binary = "attack"
                elif label.startswith("From-Normal"):
                    binary = "benign"
                else:
                    statuses["excluded_label"] += 1
                    continue
                writer.writerow((flow_row, argus_row, raw_label, binary))
                statuses[binary] += 1

    report = {
        "flows": flow_count,
        "features": len(fields),
        "nonfinite_by_feature": dict(nonfinite),
        "flows_with_zero_forward_and_backward_payload": zero_payload,
        "argus_match_counts": dict(statuses) if argus_path else None,
    }
    with (output / "summary.json").open("x") as dest:
        json.dump(report, dest, indent=2)
        dest.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cic_csv", type=Path)
    parser.add_argument("output_directory", type=Path)
    parser.add_argument("--argus", type=Path, help="Official labels for the same capture")
    args = parser.parse_args()
    prepare(args.cic_csv, args.output_directory, args.argus)


if __name__ == "__main__":
    main()
