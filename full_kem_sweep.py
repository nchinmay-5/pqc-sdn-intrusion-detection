#!/usr/bin/env python3
"""
full_kem_sweep.py — end-to-end KEM handshake latency across every KEM
enabled in this liboqs build, measured over a real Mininet topology.

Run with the venv interpreter under sudo, because Mininet needs root:

    sudo mn -c
    sudo /home/vboxuser/Desktop/p-env/bin/python3 full_kem_sweep.py

Useful options:
    --iterations 100        measured handshakes per algorithm
    --algorithms Kyber512 BIKE-L1     restrict to a subset
    --skip-large            skip algorithms with public keys over 100 KB
    --timeout 120           per-handshake timeout in seconds

O2 baselines:
    Two pseudo-algorithms, NONE and X25519, run through this exact harness
    so the classical baselines are measured identically to the KEMs. Pass
    them like any other algorithm name, ideally alongside a few KEMs so the
    randomized order mixes them together:

        --algorithms NONE X25519 Kyber512 ML-KEM-512

Design choices that matter for the results:

  Randomized algorithm order.
      A VM's CPU frequency and cache state drift over a long run. If
      algorithms always run in the same order, that drift is confounded
      with the algorithm itself. Shuffling turns a systematic bias into
      random noise, which the statistics can absorb.

  Incremental CSV writes.
      Results are appended after each algorithm completes. A crash at
      algorithm 30 costs one algorithm, not the whole run.

  Percentiles rather than standard deviation alone.
      Latency distributions are right-skewed: a scheduling hiccup adds a
      large outlier but nothing ever finishes faster than the floor. Mean
      and stdev assume symmetry and understate the tail. Median, p95 and
      p99 are what latency work reports.
"""

import argparse
import csv
import os
import random
import re
import statistics
import sys
import time

# Mininet lives in the system dist-packages directory, not in the venv.
sys.path.insert(0, "/usr/lib/python3/dist-packages")

import oqs

from mininet.net import Mininet
from mininet.node import OVSBridge
from mininet.link import TCLink
from mininet.log import setLogLevel


# The host agent must be launched with this same interpreter. Mininet host
# namespaces do not inherit the virtualenv, so a bare "python3" would pick
# up the system Python and fail to import oqs.
PYTHON = sys.executable

AGENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "host_agent.py")

SERVER_IP = "10.0.0.2"
CLIENT_IP = "10.0.0.1"
KEM_PORT = 9000

# The client prints a line like: [KEM CLIENT] Handshake done in 4.797 ms
LATENCY_PATTERN = re.compile(r"Handshake done in ([\d.]+) ms")

# Link bandwidth in Mbps. Set explicitly rather than left uncapped so the
# results are reproducible: transmission time is bytes / bandwidth, so a
# different cap would change every measurement.

LINK_BANDWIDTH_MBPS = 100
# Public keys above this size are unusually slow to transfer and dominate
# total runtime. Used only by --skip-large.
LARGE_KEY_BYTES = 100 * 1024

SUMMARY_CSV = "sdn_kem_latency_summary.csv"
RAW_CSV = "sdn_kem_latency_raw.csv"

# Two pseudo-algorithms drive the O2 classical baselines through the exact
# same harness as the KEMs. They are not liboqs mechanisms, so algorithm
# discovery and size lookup special-case them below.
#   NONE    -> bare TCP round trip, no cryptography (the harness floor)
#   X25519  -> classical ephemeral ECDH key agreement
BASELINE_ALGORITHMS = ("NONE", "X25519")


# ─────────────────────────────────────────────
# ALGORITHM DISCOVERY
# ─────────────────────────────────────────────

def get_algorithm_sizes(algorithm):
    """
    Look up the public key, ciphertext and shared secret sizes for one KEM.

    These come straight from liboqs rather than from measurement, so they
    are exact. Having them in the CSV lets you plot latency against message
    size, which is the clearest way to show why the big schemes are slow.

    The O2 baselines are not KEMs, so liboqs has no sizes for them; they get
    a fixed stub instead (X25519 keys are 32 bytes; bare TCP has no key).
    """
    if algorithm in BASELINE_ALGORITHMS:
        pubkey_bytes = 32 if algorithm == "X25519" else 0
        secret_bytes = 32 if algorithm == "X25519" else 0
        return {
            "public_key_bytes": pubkey_bytes,
            "ciphertext_bytes": pubkey_bytes,
            "shared_secret_bytes": secret_bytes,
            "claimed_nist_level": "",
        }

    with oqs.KeyEncapsulation(algorithm) as kem:
        details = kem.details
        return {
            "public_key_bytes": details["length_public_key"],
            "ciphertext_bytes": details["length_ciphertext"],
            "shared_secret_bytes": details["length_shared_secret"],
            "claimed_nist_level": details.get("claimed_nist_level", ""),
        }


def build_algorithm_list(requested, skip_large):
    """Decide which algorithms to test and in what order."""
    enabled = list(oqs.get_enabled_kem_mechanisms())

    if requested:
        # A requested name is valid if it is either an enabled KEM or one of
        # the O2 baseline pseudo-algorithms.
        missing = [
            name for name in requested
            if name not in enabled and name not in BASELINE_ALGORITHMS
        ]
        if missing:
            print("[ERROR] Not enabled in this liboqs build: %s" % ", ".join(missing))
            sys.exit(1)
        selected = list(requested)
    else:
        selected = enabled

    if skip_large:
        kept = []
        for name in selected:
            if get_algorithm_sizes(name)["public_key_bytes"] <= LARGE_KEY_BYTES:
                kept.append(name)
            else:
                print("[SKIP] %s has a very large public key" % name)
        selected = kept

    # Shuffle so run-order drift does not line up with algorithm identity.
    random.shuffle(selected)
    return selected


# ─────────────────────────────────────────────
# NETWORK SETUP
# ─────────────────────────────────────────────

def build_network():
    """
    Build a two-host, one-switch topology.

    OVSBridge runs the switch in standalone mode, so no external controller
    is required. This keeps the measurement focused on the cryptography
    rather than on controller behaviour. Swap in a RemoteController here if
    you later want Ryu in the path.
    """
    net = Mininet(switch=OVSBridge, link=TCLink, controller=None, autoSetMacs=True)

    h1 = net.addHost("h1", ip=CLIENT_IP + "/24")
    h2 = net.addHost("h2", ip=SERVER_IP + "/24")
    s1 = net.addSwitch("s1")

    net.addLink(h1, s1, bw=LINK_BANDWIDTH_MBPS)
    net.addLink(h2, s1, bw=LINK_BANDWIDTH_MBPS)

    net.start()

    # Force ARP resolution now so the first measured handshake does not pay
    # for it. Without this the first iteration is a visible outlier.
    h1.cmd("ping -c 2 -W 1 %s > /dev/null 2>&1" % SERVER_IP)

    return net, h1, h2


def wait_for_listener(host, timeout_seconds):
    """
    Block until the server is actually listening on KEM_PORT.

    A fixed sleep is the usual approach and it is unreliable: too short and
    the client gets connection refused, too long and it wastes minutes
    across thousands of iterations. Polling gets both right.
    """
    deadline = time.time() + timeout_seconds

    while time.time() < deadline:
        listening = host.cmd("ss -ltn 2>/dev/null | grep -c ':%d '" % KEM_PORT)
        if listening.strip().split("\n")[-1].strip() not in ("0", ""):
            return True
        time.sleep(0.05)

    return False


# ─────────────────────────────────────────────
# MEASUREMENT
# ─────────────────────────────────────────────

def run_single_handshake(h1, h2, algorithm, timeout_seconds):
    """
    Run one server/client pair and return the client-reported latency in
    milliseconds, or None if the handshake failed.

    The client-side figure is the one worth reporting: it covers keypair
    generation, both network hops, and decapsulation, which is the full
    cost from an initiator's point of view. The baselines (NONE, X25519)
    report the same figure over the same window shape, so nothing here
    needs to change for them.
    """
    # Start the server in the background inside h2's namespace.
    h2.cmd(
        "%s %s server %s %s > /tmp/kem_server.log 2>&1 &"
        % (PYTHON, AGENT, SERVER_IP, algorithm)
    )

    if not wait_for_listener(h2, timeout_seconds):
        h2.cmd("pkill -f host_agent.py")
        return None

    output = h1.cmd(
        "timeout %d %s %s client %s %s 2>&1"
        % (timeout_seconds, PYTHON, AGENT, SERVER_IP, algorithm)
    )

    # Clean up in case either side is still alive after a failure.
    h2.cmd("pkill -f host_agent.py")

    match = LATENCY_PATTERN.search(output)
    if match:
        return float(match.group(1))

    return None


def benchmark_algorithm(h1, h2, algorithm, iterations, warmup, timeout_seconds):
    """Run the warm-up and measured iterations for one algorithm."""
    latencies = []
    failures = 0

    for index in range(iterations + warmup):
        latency_ms = run_single_handshake(h1, h2, algorithm, timeout_seconds)

        if latency_ms is None:
            failures += 1
            continue

        # Warm-up iterations absorb process startup and library
        # initialisation, which are real costs but not the algorithm's.
        if index >= warmup:
            latencies.append(latency_ms)

    return latencies, failures


def percentile(ordered_values, percent):
    """
    Nearest-rank percentile of an already-sorted list.

    Chosen over interpolation because it always returns a value that was
    actually observed, which is easier to defend in a paper.
    """
    if not ordered_values:
        return None

    rank = max(1, int(round(percent / 100.0 * len(ordered_values))))
    return ordered_values[min(rank, len(ordered_values)) - 1]


def summarise(algorithm, latencies, failures, sizes):
    """Build one summary row for the CSV."""
    row = {
        "algorithm": algorithm,
        "successful_iterations": len(latencies),
        "failed_iterations": failures,
    }
    row.update(sizes)

    if latencies:
        ordered = sorted(latencies)
        row.update(
            {
                "mean_ms": round(statistics.mean(latencies), 4),
                "median_ms": round(statistics.median(latencies), 4),
                "min_ms": round(ordered[0], 4),
                "max_ms": round(ordered[-1], 4),
                "p95_ms": round(percentile(ordered, 95), 4),
                "p99_ms": round(percentile(ordered, 99), 4),
                "stdev_ms": round(statistics.stdev(latencies), 4)
                if len(latencies) > 1
                else 0.0,
            }
        )

    return row


# ─────────────────────────────────────────────
# CSV OUTPUT
# ─────────────────────────────────────────────

SUMMARY_FIELDS = [
    "algorithm",
    "claimed_nist_level",
    "public_key_bytes",
    "ciphertext_bytes",
    "shared_secret_bytes",
    "successful_iterations",
    "failed_iterations",
    "mean_ms",
    "median_ms",
    "stdev_ms",
    "min_ms",
    "max_ms",
    "p95_ms",
    "p99_ms",
]

RAW_FIELDS = ["algorithm", "iteration", "latency_ms"]


def start_csv_files():
    """Create both CSV files with headers, overwriting any previous run."""
    with open(SUMMARY_CSV, "w", newline="") as handle:
        csv.DictWriter(handle, fieldnames=SUMMARY_FIELDS).writeheader()

    with open(RAW_CSV, "w", newline="") as handle:
        csv.DictWriter(handle, fieldnames=RAW_FIELDS).writeheader()


def append_results(summary_row, algorithm, latencies):
    """
    Append one algorithm's results immediately.

    Writing after every algorithm rather than at the end means a crash
    partway through a multi-hour run does not destroy everything before it.
    """
    with open(SUMMARY_CSV, "a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=SUMMARY_FIELDS)
        writer.writerow({key: summary_row.get(key, "") for key in SUMMARY_FIELDS})

    with open(RAW_CSV, "a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=RAW_FIELDS)
        for index, value in enumerate(latencies):
            writer.writerow(
                {
                    "algorithm": algorithm,
                    "iteration": index,
                    "latency_ms": round(value, 4),
                }
            )


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Sweep every enabled liboqs KEM over a Mininet topology."
    )
    parser.add_argument("--iterations", type=int, default=100)
    parser.add_argument("--warmup", type=int, default=2)
    parser.add_argument("--timeout", type=int, default=120)
    parser.add_argument("--algorithms", nargs="+", default=None)
    parser.add_argument("--skip-large", action="store_true")
    parser.add_argument("--seed", type=int, default=None,
                        help="fix the shuffle order so a run is reproducible")
    return parser.parse_args()


def main():
    if os.geteuid() != 0:
        print("[ERROR] Mininet needs root. Re-run with sudo.")
        sys.exit(1)

    if not os.path.exists(AGENT):
        print("[ERROR] host_agent.py not found next to this script.")
        sys.exit(1)

    arguments = parse_arguments()

    if arguments.seed is not None:
        random.seed(arguments.seed)

    setLogLevel("warning")

    algorithms = build_algorithm_list(arguments.algorithms, arguments.skip_large)
    print("[INFO] Testing %d algorithms, %d iterations each"
          % (len(algorithms), arguments.iterations))
    print("[INFO] Order is randomized to avoid run-order bias")

    start_csv_files()

    net, h1, h2 = build_network()
    run_started = time.time()

    try:
        for position, algorithm in enumerate(algorithms, start=1):
            sizes = get_algorithm_sizes(algorithm)
            print("\n[%d/%d] %s  (public key %d bytes)"
                  % (position, len(algorithms), algorithm,
                     sizes["public_key_bytes"]))

            algorithm_started = time.time()
            latencies, failures = benchmark_algorithm(
                h1, h2, algorithm,
                arguments.iterations, arguments.warmup, arguments.timeout,
            )
            elapsed = time.time() - algorithm_started

            summary_row = summarise(algorithm, latencies, failures, sizes)
            append_results(summary_row, algorithm, latencies)

            if latencies:
                print("      median %.3f ms | p95 %.3f ms | %d failed | %.1f s"
                      % (summary_row["median_ms"], summary_row["p95_ms"],
                         failures, elapsed))
            else:
                print("      no successful handshakes (%d failures)" % failures)

    except KeyboardInterrupt:
        print("\n[INFO] Interrupted. Results so far are already saved.")

    finally:
        net.stop()

    print("\n[DONE] Total runtime %.1f minutes" % ((time.time() - run_started) / 60))
    print("[DONE] Summary: %s" % SUMMARY_CSV)
    print("[DONE] Raw per-iteration data: %s" % RAW_CSV)


if __name__ == "__main__":
    main()
