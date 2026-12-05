#!/usr/bin/env python3

import argparse
import csv
from pathlib import Path


# CICFlowMeter 4.0 output name -> our common feature name
FEATURES = {
    "Flow Duration": "flow_duration",

    "Total Fwd Packet": "total_fwd_packets",
    "Total Bwd packets": "total_bwd_packets",

    "Total Length of Fwd Packet": "total_len_fwd",
    "Total Length of Bwd Packet": "total_len_bwd",

    "Fwd Packet Length Mean": "fwd_pkt_len_mean",
    "Fwd Packet Length Std": "fwd_pkt_len_std",

    "Bwd Packet Length Mean": "bwd_pkt_len_mean",
    "Bwd Packet Length Std": "bwd_pkt_len_std",

    "Flow Bytes/s": "flow_bytes_per_s",
    "Flow Packets/s": "flow_pkts_per_s",

    "Flow IAT Mean": "flow_iat_mean",
    "Flow IAT Std": "flow_iat_std",
    "Flow IAT Max": "flow_iat_max",
    "Flow IAT Min": "flow_iat_min",

    "Fwd IAT Mean": "fwd_iat_mean",

    "SYN Flag Count": "syn_flag_count",
    "ACK Flag Count": "ack_flag_count",
    "RST Flag Count": "rst_flag_count",

    "Down/Up Ratio": "down_up_ratio",
}


VALID_LABELS = {
    "benign_plaintext",
    "benign_pqc",
    "attack_dos",
    "attack_ddos",
    "attack_portscan",
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv")
    parser.add_argument("output_csv")
    parser.add_argument("--label", required=True, choices=sorted(VALID_LABELS))
    parser.add_argument("--source", required=True)
    parser.add_argument("--session", required=True)

    args = parser.parse_args()

    input_path = Path(args.input_csv)
    output_path = Path(args.output_csv)

    with input_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        missing = [name for name in FEATURES if name not in reader.fieldnames]

        if missing:
            print("Missing CICFlowMeter columns:")
            for name in missing:
                print("  ", name)
            raise SystemExit(1)

        rows = list(reader)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    output_fields = list(FEATURES.values()) + [
        "label",
        "source",
        "session_id",
        "capture_file",
    ]

    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=output_fields)
        writer.writeheader()

        for row in rows:
            output_row = {}

            for cic_name, common_name in FEATURES.items():
                output_row[common_name] = row[cic_name]

            output_row["label"] = args.label
            output_row["source"] = args.source
            output_row["session_id"] = args.session
            output_row["capture_file"] = input_path.name

            writer.writerow(output_row)

    print(f"Input flows : {len(rows)}")
    print(f"Output flows: {len(rows)}")
    print(f"Features    : {len(FEATURES)}")
    print(f"Saved       : {output_path}")


if __name__ == "__main__":
    main()
