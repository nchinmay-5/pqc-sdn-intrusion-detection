"""
resolve_schema.py

Reads the header row of the InSDN CSV files and works out which of our
20 target features are present, what they are literally called in this
copy of the dataset, and which columns must never reach the model.

Writes two files next to the script:
    feature_schema.json  -- machine-readable, used by the flow extractor
    schema_report.txt    -- human-readable, read it yourself

Reads only the first line of each CSV, so it is fast even on large files.

Usage:
    python3 resolve_schema.py /path/to/insdn/*.csv
"""

import csv
import json
import sys
from pathlib import Path


# The 20 features we intend to train on.
#
# CICFlowMeter changed its column naming between versions: v3 used long
# names ("Total Fwd Packets"), v4 uses abbreviated ones ("Tot Fwd Pkts").
# We do not know which naming this copy of InSDN uses, so each feature
# lists every spelling we might encounter.
TARGET_FEATURES = {
    "flow_duration": ["Flow Duration"],
    "total_fwd_packets": ["Total Fwd Packets", "Tot Fwd Pkts"],
    "total_bwd_packets": ["Total Backward Packets", "Tot Bwd Pkts"],
    "total_len_fwd": ["Total Length of Fwd Packets", "TotLen Fwd Pkts"],
    "total_len_bwd": ["Total Length of Bwd Packets", "TotLen Bwd Pkts"],
    "fwd_pkt_len_mean": ["Fwd Packet Length Mean", "Fwd Pkt Len Mean"],
    "fwd_pkt_len_std": ["Fwd Packet Length Std", "Fwd Pkt Len Std"],
    "bwd_pkt_len_mean": ["Bwd Packet Length Mean", "Bwd Pkt Len Mean"],
    "bwd_pkt_len_std": ["Bwd Packet Length Std", "Bwd Pkt Len Std"],
    "flow_bytes_per_s": ["Flow Bytes/s", "Flow Byts/s"],
    "flow_pkts_per_s": ["Flow Packets/s", "Flow Pkts/s"],
    "flow_iat_mean": ["Flow IAT Mean"],
    "flow_iat_std": ["Flow IAT Std"],
    "flow_iat_max": ["Flow IAT Max"],
    "flow_iat_min": ["Flow IAT Min"],
    "fwd_iat_mean": ["Fwd IAT Mean"],
    "syn_flag_count": ["SYN Flag Count", "SYN Flag Cnt"],
    "ack_flag_count": ["ACK Flag Count", "ACK Flag Cnt"],
    "rst_flag_count": ["RST Flag Count", "RST Flag Cnt"],
    "down_up_ratio": ["Down/Up Ratio"],
}

# Columns that must be dropped even though InSDN contains them.
# Each entry says why, so the reasoning survives into the paper.
FORBIDDEN_COLUMNS = {
    "Flow ID": "identity - encodes the exact endpoint pair",
    "Src IP": "identity - model would learn which host, not what behaviour",
    "Source IP": "identity - model would learn which host, not what behaviour",
    "Dst IP": "identity",
    "Destination IP": "identity",
    "Src Port": "identity - ephemeral, meaningless across datasets",
    "Source Port": "identity - ephemeral, meaningless across datasets",
    "Dst Port": "leakage - InSDN attacks cluster on specific ports",
    "Destination Port": "leakage - InSDN attacks cluster on specific ports",
    "Timestamp": "leakage - InSDN labels are time-window derived",
    "Init_Win_bytes_forward": "device fingerprint - MicroPython vs Linux TCP stack",
    "Init Fwd Win Byts": "device fingerprint - MicroPython vs Linux TCP stack",
    "Init_Win_bytes_backward": "device fingerprint",
    "Init Bwd Win Byts": "device fingerprint",
}


def normalise(name):
    """
    Reduce a column name to a comparable form.

    Handles the whitespace and casing drift that shows up when a CSV has
    been opened and re-saved: leading spaces, doubled spaces, underscores
    used instead of spaces.
    """
    cleaned = name.strip().lower().replace("_", " ")
    return " ".join(cleaned.split())


def read_header(csv_path):
    """Return the column names from the first row of a CSV."""
    with open(csv_path, "r", encoding="utf-8", errors="replace") as handle:
        reader = csv.reader(handle)
        return next(reader)


def match_targets(header):
    """
    For each target feature, find the literal column name in this header.

    Returns (resolved, missing) where resolved maps our internal name to
    the literal string as it appears in the file.
    """
    lookup = {normalise(col): col for col in header}

    resolved = {}
    missing = []

    for internal_name, aliases in TARGET_FEATURES.items():
        found = None
        for alias in aliases:
            if normalise(alias) in lookup:
                found = lookup[normalise(alias)]
                break
        if found is not None:
            resolved[internal_name] = found
        else:
            missing.append(internal_name)

    return resolved, missing


def find_forbidden(header):
    """Return the forbidden columns actually present, with reasons."""
    lookup = {normalise(col): col for col in header}

    present = {}
    for forbidden_name, reason in FORBIDDEN_COLUMNS.items():
        key = normalise(forbidden_name)
        if key in lookup:
            present[lookup[key]] = reason
    return present


def find_label_column(header):
    """Guess which column holds the class label."""
    for col in header:
        if normalise(col) in ("label", "attack", "class", "traffic type"):
            return col
    return None


def describe_file(csv_path):
    """Build a report section for one CSV file."""
    header = read_header(csv_path)
    resolved, missing = match_targets(header)
    forbidden = find_forbidden(header)
    label = find_label_column(header)

    return {
        "path": str(csv_path),
        "column_count": len(header),
        "all_columns": header,
        "resolved": resolved,
        "missing": missing,
        "forbidden_present": forbidden,
        "label_column": label,
    }


def write_report(results, out_path):
    """Write the human-readable report."""
    lines = []
    lines.append("InSDN schema resolution report")
    lines.append("=" * 60)
    lines.append("")

    for result in results:
        lines.append(f"File: {result['path']}")
        lines.append(f"  Columns found: {result['column_count']}")
        lines.append(f"  Label column: {result['label_column'] or 'NOT FOUND'}")
        lines.append("")

        lines.append(f"  Matched {len(result['resolved'])} of "
                     f"{len(TARGET_FEATURES)} target features:")
        for internal_name, literal in sorted(result["resolved"].items()):
            lines.append(f"    {internal_name:22s} -> {literal!r}")
        lines.append("")

        if result["missing"]:
            lines.append("  MISSING - these need attention:")
            for name in result["missing"]:
                aliases = ", ".join(TARGET_FEATURES[name])
                lines.append(f"    {name:22s} (tried: {aliases})")
            lines.append("")

        if result["forbidden_present"]:
            lines.append("  Columns present that must be dropped:")
            for literal, reason in sorted(result["forbidden_present"].items()):
                lines.append(f"    {literal:28s} {reason}")
            lines.append("")

        lines.append("  Full column list:")
        for i, col in enumerate(result["all_columns"]):
            lines.append(f"    [{i:2d}] {col!r}")
        lines.append("")
        lines.append("-" * 60)
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    csv_paths = [Path(arg) for arg in sys.argv[1:]]

    results = []
    for csv_path in csv_paths:
        if not csv_path.exists():
            print(f"Skipping, does not exist: {csv_path}")
            continue
        results.append(describe_file(csv_path))

    if not results:
        print("No readable CSV files given.")
        sys.exit(1)

    here = Path(__file__).parent

    schema = {
        "source_files": [r["path"] for r in results],
        "features": results[0]["resolved"],
        "missing": results[0]["missing"],
        "excluded": results[0]["forbidden_present"],
        "label_column": results[0]["label_column"],
    }
    (here / "feature_schema.json").write_text(
        json.dumps(schema, indent=2), encoding="utf-8"
    )

    write_report(results, here / "schema_report.txt")

    matched = len(results[0]["resolved"])
    print(f"Matched {matched} of {len(TARGET_FEATURES)} features.")
    print(f"Wrote {here / 'feature_schema.json'}")
    print(f"Wrote {here / 'schema_report.txt'}")
    print("Open schema_report.txt to see the full column list.")


if __name__ == "__main__":
    main()
