"""
SDN End-to-End KEM Handshake Latency Benchmark
===============================================
Runs the full KEM handshake between two Mininet hosts over real sockets
for each algorithm and records end-to-end latency.

This measures REAL network latency — keygen + socket round-trip + encap + decap.
Compare these numbers against pqc_benchmark.py to see the network overhead.

Run on your VM (NOT inside Mininet prompt):
    sudo python3 sdn_latency_benchmark.py

Output:
    - Printed table in terminal
    - sdn_kem_latency_results.csv

Requirements:
    - Mininet installed (needs sudo)
    - liboqs-python installed in PYTHON_ENV
    - host_agent.py in the same folder as this script
"""

import os
import sys
import re
import time
import csv
import statistics

# Mininet is installed system-wide, not inside the venv
sys.path.insert(0, "/usr/lib/python3/dist-packages")

from mininet.net import Mininet
from mininet.topo import SingleSwitchTopo
from mininet.log import setLogLevel
from mininet.clean import cleanup
from mininet.node import OVSBridge

# ─── Configuration ────────────────────────────────────────────────────────────

PYTHON_ENV   = "/home/vboxuser/Desktop/p-env/bin/python3"
AGENT_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "host_agent.py")
ITERATIONS   = 20      # per algorithm — more = more accurate but slower
OUTPUT_CSV   = "sdn_kem_latency_results.csv"

# NIST-standardized and alternate candidate KEMs only
KEM_ALGORITHMS = [
    # NIST standard (FIPS 203) — primary focus
    "Kyber512",
    "Kyber768",
    "Kyber1024",
    "ML-KEM-512",
    "ML-KEM-768",
    "ML-KEM-1024",
    # NIST alternate candidates
    "BIKE-L1",
    "BIKE-L3",
    "BIKE-L5",
    # Conservative lattice-based
    "FrodoKEM-640-AES",
    "FrodoKEM-976-AES",
    "FrodoKEM-1344-AES",
]

# ──────────────────────────────────────────────────────────────────────────────


def run_handshake_once(h1, h2, alg):
    """
    Runs one full handshake:
      - h2 acts as server (receiver/encapsulator)
      - h1 acts as client (sender/keygen + decapsulator)

    Returns client-side end-to-end latency in ms, or None if it failed.
    """
    server_ip = h2.IP()

    # Start server on h2 in background
    h2.cmd(
        f"{PYTHON_ENV} {AGENT_SCRIPT} server {server_ip} {alg} "
        f"> /tmp/h2_log.txt 2>&1 &"
    )

    # Give the server socket time to open
    time.sleep(0.3)

    # Run client on h1 — this is blocking, waits for handshake to finish
    client_output = h1.cmd(
        f"{PYTHON_ENV} {AGENT_SCRIPT} client {server_ip} {alg} 2>&1"
    )

    # Let server process clean up
    time.sleep(0.1)

    # Parse latency from client output
    # host_agent.py prints: [KEM CLIENT] Handshake done in 12.345 ms
    match = re.search(r"Handshake done in ([\d.]+) ms", client_output)
    if match:
        return float(match.group(1))

    # If parsing failed, show output for debugging
    print(f"\n    [DEBUG] Could not parse latency. Client output:")
    for line in client_output.strip().splitlines():
        print(f"      {line}")
    return None


def benchmark_algorithm(h1, h2, alg, n=ITERATIONS):
    """
    Runs n handshakes for one algorithm and returns stats.
    """
    print(f"\n  [{alg}]  running {n} iterations...")
    latencies = []

    for i in range(n):
        latency = run_handshake_once(h1, h2, alg)
        if latency is not None:
            latencies.append(latency)
            print(f"    [{i+1:02d}/{n}]  {latency:.3f} ms")
        else:
            print(f"    [{i+1:02d}/{n}]  FAILED — skipping")

    if not latencies:
        print(f"  ERROR: All {n} iterations failed for {alg}")
        return None

    return {
        "algorithm"  : alg,
        "iterations" : len(latencies),
        "mean_ms"    : statistics.mean(latencies),
        "stdev_ms"   : statistics.stdev(latencies) if len(latencies) > 1 else 0.0,
        "min_ms"     : min(latencies),
        "max_ms"     : max(latencies),
    }


def print_summary(results):
    print(f"\n{'='*72}")
    print(f"  SDN END-TO-END KEM HANDSHAKE LATENCY  (over Mininet sockets)")
    print(f"  {ITERATIONS} iterations per algorithm — times in milliseconds")
    print(f"{'='*72}")
    print(f"  {'Algorithm':<22} {'Mean':>8} {'Std':>8} {'Min':>8} {'Max':>8}")
    print(f"  {'-'*22} {'-'*8} {'-'*8} {'-'*8} {'-'*8}")
    for r in results:
        print(
            f"  {r['algorithm']:<22} "
            f"{r['mean_ms']:>8.3f} "
            f"{r['stdev_ms']:>8.3f} "
            f"{r['min_ms']:>8.3f} "
            f"{r['max_ms']:>8.3f}"
        )
    print(f"{'='*72}")

    fastest = min(results, key=lambda r: r["mean_ms"])
    slowest = max(results, key=lambda r: r["mean_ms"])
    print(f"\n  Fastest: {fastest['algorithm']}  ({fastest['mean_ms']:.3f} ms avg)")
    print(f"  Slowest: {slowest['algorithm']}  ({slowest['mean_ms']:.3f} ms avg)\n")


def save_csv(results, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "algorithm", "iterations",
            "mean_ms", "stdev_ms", "min_ms", "max_ms"
        ])
        for r in results:
            writer.writerow([
                r["algorithm"], r["iterations"],
                round(r["mean_ms"],   4),
                round(r["stdev_ms"],  4),
                round(r["min_ms"],    4),
                round(r["max_ms"],    4),
            ])
    print(f"  Results saved to: {filename}")


def main():
    # Pre-flight checks
    if not os.path.exists(AGENT_SCRIPT):
        print(f"ERROR: host_agent.py not found at: {AGENT_SCRIPT}")
        print("Make sure host_agent.py is in the same folder as this script.")
        sys.exit(1)

    if not os.path.exists(PYTHON_ENV):
        print(f"ERROR: Python env not found at: {PYTHON_ENV}")
        print("Update PYTHON_ENV at the top of this script to match your venv path.")
        sys.exit(1)

    setLogLevel("warning")
    cleanup()

    print("\nStarting Mininet (3 hosts, 1 switch)...")
    net = Mininet(topo=SingleSwitchTopo(3), controller=None, switch=OVSBridge)
    net.start()

    h1 = net.get("h1")
    h2 = net.get("h2")

    print(f"  h1: {h1.IP()}   h2: {h2.IP()}")

    # Verify connectivity
    print("\nChecking h1 → h2 connectivity...")
    ping_result = h1.cmd(f"ping -c 1 -W 2 {h2.IP()}")
    if "1 received" not in ping_result:
        print("ERROR: h1 cannot reach h2. Stopping.")
        net.stop()
        sys.exit(1)
    print("  OK\n")

    # Run benchmarks
    all_results = []
    for alg in KEM_ALGORITHMS:
        r = benchmark_algorithm(h1, h2, alg)
        if r:
            all_results.append(r)

    net.stop()

    if all_results:
        print_summary(all_results)
        save_csv(all_results, OUTPUT_CSV)
    else:
        print("No results collected. Check the debug output above.")


if __name__ == "__main__":
    if os.geteuid() != 0:
        print("ERROR: Must run with sudo (Mininet requires root).")
        print("Run:   sudo python3 sdn_latency_benchmark.py")
        sys.exit(1)
    main()
