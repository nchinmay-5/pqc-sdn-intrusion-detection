"""
capture.py

Records one labelled traffic capture for the O4 dataset.

Each run produces two files:
    <label>_<source>_<NNN>.pcap   the packets
    <label>_<source>_<NNN>.json   what was captured, how, and whether it was clean

The label is baked into the filename and the sidecar at capture time, so
there is no post-hoc guessing about which flows belong to which class.
Run one class per capture. Never mix classes in a single run.

Requires root, because tcpdump needs to put the interface in promiscuous
mode. Run it with sudo.

Example:
    sudo python3 capture.py \
        --label benign_plaintext \
        --source pico \
        --host 10.175.66.63 \
        --duration 120 \
        --iface enp0s3
"""

import argparse
import json
import re
import shutil
import socket
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


# The four classes O4 needs. Restricting the choices here stops typos
# from silently creating a fifth class that nothing ever trains on.
VALID_LABELS = [
    "benign_plaintext",
    "benign_pqc",
    "attack_dos",
    "attack_ddos",
    "attack_portscan",
]

CAPTURE_ROOT = Path(__file__).parent / "captures"


def check_root():
    """tcpdump needs root for promiscuous mode. Fail early and clearly."""
    import os
    if os.geteuid() != 0:
        print("This needs root, because tcpdump has to open the interface.")
        print("Re-run with: sudo python3 capture.py ...")
        sys.exit(1)


def check_tcpdump():
    """Confirm tcpdump exists and report its version for the sidecar."""
    if shutil.which("tcpdump") is None:
        print("tcpdump not found. Install it with: sudo apt install tcpdump")
        sys.exit(1)

    result = subprocess.run(
        ["tcpdump", "--version"],
        capture_output=True,
        text=True,
    )
    # tcpdump prints its version banner to stderr on most builds.
    banner = (result.stderr or result.stdout).strip().splitlines()
    return banner[0] if banner else "unknown"


def check_interface(iface):
    """Confirm the interface exists before we waste a capture window on it."""
    path = Path("/sys/class/net") / iface
    if not path.exists():
        print(f"No such interface: {iface}")
        print("Available:", ", ".join(sorted(
            p.name for p in Path("/sys/class/net").iterdir()
        )))
        sys.exit(1)


def build_filter(host, extra_filter, keep_ssh):
    """
    Assemble the BPF filter passed to tcpdump.

    SSH is excluded by default and this matters more than it looks. You
    will almost certainly be SSHed into the Pi from the VM while capturing
    Pi traffic. That SSH session crosses the same interface, so without
    this exclusion your own terminal session lands inside the benign class
    and quietly corrupts it.
    """
    parts = []

    if host:
        parts.append(f"host {host}")

    if extra_filter:
        parts.append(f"({extra_filter})")

    if not keep_ssh:
        parts.append("not port 22")

    return " and ".join(parts)


def next_index(class_dir, label, source):
    """Find the next unused sequence number so runs never overwrite."""
    class_dir.mkdir(parents=True, exist_ok=True)

    pattern = re.compile(rf"^{re.escape(label)}_{re.escape(source)}_(\d+)\.pcap$")
    used = []
    for path in class_dir.glob("*.pcap"):
        match = pattern.match(path.name)
        if match:
            used.append(int(match.group(1)))

    return max(used) + 1 if used else 1


def parse_tcpdump_summary(stderr_text):
    """
    Pull the packet counts out of tcpdump's closing summary.

    tcpdump ends with lines like:
        1234 packets captured
        1240 packets received by filter
        6 packets dropped by kernel

    The dropped count is the one that matters. Dropped packets mean the
    kernel buffer overflowed, which silently distorts every timing and
    counting feature computed from the file.
    """
    counts = {
        "packets_captured": None,
        "packets_received_by_filter": None,
        "packets_dropped_by_kernel": None,
    }

    patterns = {
        "packets_captured": r"(\d+)\s+packets captured",
        "packets_received_by_filter": r"(\d+)\s+packets received by filter",
        "packets_dropped_by_kernel": r"(\d+)\s+packets dropped by kernel",
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, stderr_text)
        if match:
            counts[key] = int(match.group(1))

    return counts


def run_capture(pcap_path, iface, bpf_filter, duration):
    """
    Run tcpdump for a fixed duration and return its summary counts.

    Flags used:
      -i <iface>   which interface to listen on
      -w <file>    write raw packets to file rather than printing them
      -s 0         capture the whole packet, not a truncated snapshot
      -n           do not resolve names, which avoids generating DNS
                   traffic on the very interface being captured
      -B 8192      larger kernel buffer, in KB, to reduce drops
      -G / -W      rotate once after <duration> seconds, then stop
    """
    command = [
        "tcpdump",
        "-i", iface,
        "-w", str(pcap_path),
        "-s", "0",
        "-n",
        "-B", "8192",
        "-G", str(duration),
        "-W", "1",
    ]

    if bpf_filter:
        command.append(bpf_filter)

    print(f"Interface : {iface}")
    print(f"Filter    : {bpf_filter or '(none)'}")
    print(f"Duration  : {duration}s")
    print(f"Writing   : {pcap_path}")
    print()
    print("Capturing. Start your traffic generator now.")

    started = time.time()
    result = subprocess.run(command, capture_output=True, text=True)
    elapsed = time.time() - started

    return result, elapsed


def main():
    parser = argparse.ArgumentParser(
        description="Record one labelled capture for the O4 dataset."
    )
    parser.add_argument("--label", required=True, choices=VALID_LABELS,
                        help="Traffic class for this capture.")
    parser.add_argument("--source", required=True,
                        help="Which device generated it, e.g. pico, pi, vm.")
    parser.add_argument("--iface", default="enp0s3",
                        help="Interface to capture on. Use br0 once OVS is set up.")
    parser.add_argument("--duration", type=int, default=120,
                        help="Capture length in seconds.")
    parser.add_argument("--host",
                        help="Restrict to traffic to/from this IP.")
    parser.add_argument("--filter", dest="extra_filter",
                        help="Extra BPF expression, ANDed with the rest.")
    parser.add_argument("--keep-ssh", action="store_true",
                        help="Do not exclude port 22. Rarely what you want.")
    parser.add_argument("--note",
                        help="Free-text note stored in the sidecar.")

    args = parser.parse_args()

    check_root()
    tcpdump_version = check_tcpdump()
    check_interface(args.iface)

    class_dir = CAPTURE_ROOT / args.label
    index = next_index(class_dir, args.label, args.source)
    stem = f"{args.label}_{args.source}_{index:03d}"

    pcap_path = class_dir / f"{stem}.pcap"
    json_path = class_dir / f"{stem}.json"

    bpf_filter = build_filter(args.host, args.extra_filter, args.keep_ssh)

    started_at = datetime.now(timezone.utc)
    result, elapsed = run_capture(
        pcap_path, args.iface, bpf_filter, args.duration
    )
    finished_at = datetime.now(timezone.utc)

    stderr_text = result.stderr or ""
    counts = parse_tcpdump_summary(stderr_text)

    size_bytes = pcap_path.stat().st_size if pcap_path.exists() else 0

    metadata = {
        "label": args.label,
        "source": args.source,
        "interface": args.iface,
        "bpf_filter": bpf_filter,
        "requested_duration_s": args.duration,
        "actual_duration_s": round(elapsed, 2),
        "started_at_utc": started_at.isoformat(),
        "finished_at_utc": finished_at.isoformat(),
        "capture_host": socket.gethostname(),
        "tcpdump_version": tcpdump_version,
        "pcap_file": pcap_path.name,
        "pcap_size_bytes": size_bytes,
        "note": args.note,
        **counts,
    }

    json_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    print()
    print("-" * 50)
    print(f"Saved     : {pcap_path.name}  ({size_bytes:,} bytes)")
    print(f"Metadata  : {json_path.name}")

    captured = counts["packets_captured"]
    dropped = counts["packets_dropped_by_kernel"]

    if captured is not None:
        print(f"Captured  : {captured:,} packets")

    if captured == 0:
        print()
        print("WARNING: zero packets. Nothing generated traffic, or the")
        print("filter excluded everything. Check --host and --iface.")
    elif dropped:
        print()
        print(f"WARNING: {dropped:,} packets dropped by the kernel.")
        print("Timing and count features from this file will be distorted.")
        print("Discard it and re-run with a shorter duration or lighter load.")
    elif dropped == 0:
        print("Dropped   : 0  (clean)")


if __name__ == "__main__":
    main()
