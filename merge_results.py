#!/usr/bin/env python3
"""
merge_results.py — combine the fast-algorithm and McEliece benchmark runs
into single summary and raw datasets, checking consistency along the way.

Run from the folder containing the four input CSVs:

    python3 merge_results.py

The two runs used the same host_agent build, the same 100 Mbps links, the
same seed and the same iteration count, so their rows are directly
comparable. The checks below exist to confirm that rather than assume it:
a silent mismatch here would quietly invalidate every comparison made
later in the analysis.
"""

import csv
import os
import sys
from collections import Counter


SUMMARY_INPUTS = ["summary_fast_100mbps.csv", "summary_mceliece_100mbps.csv"]
RAW_INPUTS = ["raw_fast_100mbps.csv", "raw_mceliece_100mbps.csv"]

SUMMARY_OUTPUT = "summary_all_100mbps.csv"
RAW_OUTPUT = "raw_all_100mbps.csv"

EXPECTED_ITERATIONS = 100


def read_csv(path):
    """Read one CSV and return (fieldnames, list of row dictionaries)."""
    if not os.path.exists(path):
        print(f"[ERROR] Missing input file: {path}")
        sys.exit(1)

    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        return reader.fieldnames, list(reader)


def merge(input_paths, output_path):
    """
    Concatenate several CSVs that share a header into one file.

    Refuses to proceed if the headers differ, because that would mean the
    two runs recorded different columns and the merged file would have
    blanks that look like missing data rather than a structural mismatch.
    """
    combined_rows = []
    reference_fields = None

    for path in input_paths:
        fields, rows = read_csv(path)

        if reference_fields is None:
            reference_fields = fields
        elif fields != reference_fields:
            print(f"[ERROR] Column mismatch between {input_paths[0]} and {path}")
            print(f"        {input_paths[0]}: {reference_fields}")
            print(f"        {path}: {fields}")
            sys.exit(1)

        print(f"  read {len(rows):>5} rows from {path}")
        combined_rows.extend(rows)

    with open(output_path, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=reference_fields)
        writer.writeheader()
        writer.writerows(combined_rows)

    print(f"  wrote {len(combined_rows):>4} rows to {output_path}\n")
    return combined_rows


def check_no_duplicates(summary_rows):
    """
    Every algorithm should appear exactly once in the summary.

    A duplicate would mean an algorithm was measured in both runs, and the
    two measurements would silently disagree.
    """
    counts = Counter(row["algorithm"] for row in summary_rows)
    duplicates = [name for name, count in counts.items() if count > 1]

    if duplicates:
        print("[WARN] Algorithms appearing more than once: %s" % ", ".join(duplicates))
        return False

    print("  no duplicate algorithms")
    return True


def check_iteration_counts(summary_rows, raw_rows):
    """
    Confirm each algorithm has the expected number of raw measurements and
    that the summary agrees with the raw file.
    """
    raw_counts = Counter(row["algorithm"] for row in raw_rows)
    problems = []

    for row in summary_rows:
        name = row["algorithm"]
        claimed = int(row["successful_iterations"])
        actual = raw_counts.get(name, 0)

        if claimed != actual:
            problems.append(f"{name}: summary says {claimed}, raw has {actual}")
        elif actual != EXPECTED_ITERATIONS:
            problems.append(f"{name}: {actual} iterations, expected {EXPECTED_ITERATIONS}")

    if problems:
        print("[WARN] Iteration count issues:")
        for problem in problems:
            print(f"       {problem}")
        return False

    print(f"  all algorithms have {EXPECTED_ITERATIONS} measurements")
    return True


def check_no_failures(summary_rows):
    """Report any algorithm that had failed handshakes."""
    failed = [
        (row["algorithm"], row["failed_iterations"])
        for row in summary_rows
        if int(row["failed_iterations"]) > 0
    ]

    if failed:
        print("[WARN] Algorithms with failed handshakes:")
        for name, count in failed:
            print(f"       {name}: {count}")
        return False

    print("  zero failed handshakes across all algorithms")
    return True


def report_range(summary_rows):
    """Print the fastest and slowest algorithms by median latency."""
    usable = [row for row in summary_rows if row.get("median_ms")]
    if not usable:
        return

    ordered = sorted(usable, key=lambda row: float(row["median_ms"]))
    fastest = ordered[0]
    slowest = ordered[-1]
    spread = float(slowest["median_ms"]) / float(fastest["median_ms"])

    print(f"\n  algorithms merged: {len(summary_rows)}")
    print(f"  fastest: {fastest['algorithm']} at {fastest['median_ms']} ms")
    print(f"  slowest: {slowest['algorithm']} at {slowest['median_ms']} ms")
    print(f"  spread:  {spread:.0f}x")


def main():
    print("Merging summary files:")
    summary_rows = merge(SUMMARY_INPUTS, SUMMARY_OUTPUT)

    print("Merging raw files:")
    raw_rows = merge(RAW_INPUTS, RAW_OUTPUT)

    print("Consistency checks:")
    checks = [
        check_no_duplicates(summary_rows),
        check_iteration_counts(summary_rows, raw_rows),
        check_no_failures(summary_rows),
    ]

    report_range(summary_rows)

    if all(checks):
        print("\n[OK] Merged dataset passed all checks.")
    else:
        print("\n[NOTE] Merge completed, but review the warnings above.")


if __name__ == "__main__":
    main()
