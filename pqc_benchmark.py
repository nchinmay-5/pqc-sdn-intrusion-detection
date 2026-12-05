"""
Post-Quantum KEM Latency Benchmark (Isolated / No Network)
===========================================================
Measures raw cryptographic operation time for NIST-relevant KEM algorithms.
No network involved — pure CPU math timing.

Measures (in milliseconds) over ITERATIONS runs:
  - KeyGen  : generate public/private keypair
  - Encap   : sender produces ciphertext + shared secret
  - Decap   : receiver recovers shared secret from ciphertext

Run on your VM:
    source ~/Desktop/p-env/bin/activate
    python3 pqc_benchmark.py

Output:
    - Printed table in terminal
    - pqc_kem_results.csv
"""

import time
import csv
import statistics
import sys

try:
    import oqs
except ImportError:
    print("ERROR: liboqs-python not found.")
    print("Activate your venv:  source ~/Desktop/p-env/bin/activate")
    sys.exit(1)

# ─── Configuration ────────────────────────────────────────────────────────────

ITERATIONS = 100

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
    # Conservative lattice-based (slower but well-studied)
    "FrodoKEM-640-AES",
    "FrodoKEM-976-AES",
    "FrodoKEM-1344-AES",
]

OUTPUT_CSV = "pqc_kem_results.csv"

# ──────────────────────────────────────────────────────────────────────────────


def time_ms(func, *args):
    """Run func(*args) and return (elapsed_ms, result)."""
    start  = time.perf_counter()
    result = func(*args)
    return (time.perf_counter() - start) * 1000, result


def benchmark_kem(alg_name, n=ITERATIONS):
    """
    Runs n iterations of keygen + encap + decap for a KEM algorithm.
    Returns a dict of mean and stdev for each operation.
    """
    keygen_times = []
    encap_times  = []
    decap_times  = []

    for _ in range(n):
        # KeyGen — receiver generates keypair
        kem_receiver = oqs.KeyEncapsulation(alg_name)
        t, public_key = time_ms(kem_receiver.generate_keypair)
        keygen_times.append(t)

        # Encap — sender produces shared secret + ciphertext
        kem_sender = oqs.KeyEncapsulation(alg_name)
        t, (ciphertext, shared_secret_sender) = time_ms(
            lambda pk=public_key: kem_sender.encap_secret(pk)
        )
        encap_times.append(t)

        # Decap — receiver recovers shared secret
        t, shared_secret_receiver = time_ms(kem_receiver.decap_secret, ciphertext)
        decap_times.append(t)

        # Sanity check — both sides must have the same secret
        assert shared_secret_sender == shared_secret_receiver, \
            f"Shared secret mismatch for {alg_name}!"

        kem_receiver.free()
        kem_sender.free()

    return {
        "algorithm"   : alg_name,
        "iterations"  : n,
        "keygen_mean" : statistics.mean(keygen_times),
        "keygen_std"  : statistics.stdev(keygen_times),
        "encap_mean"  : statistics.mean(encap_times),
        "encap_std"   : statistics.stdev(encap_times),
        "decap_mean"  : statistics.mean(decap_times),
        "decap_std"   : statistics.stdev(decap_times),
        "total_mean"  : statistics.mean(
            [k + e + d for k, e, d in zip(keygen_times, encap_times, decap_times)]
        ),
    }


def print_results(results):
    print(f"\n{'='*85}")
    print(f"  KEM BENCHMARK RESULTS — {ITERATIONS} iterations each (times in ms)")
    print(f"  Measuring: KeyGen | Encap | Decap | Total round-trip")
    print(f"{'='*85}")
    print(f"  {'Algorithm':<22} {'KeyGen':>9} {'Encap':>9} {'Decap':>9} {'Total':>9}")
    print(f"  {'-'*22} {'-'*9} {'-'*9} {'-'*9} {'-'*9}")
    for r in results:
        print(
            f"  {r['algorithm']:<22} "
            f"{r['keygen_mean']:>8.3f}  "
            f"{r['encap_mean']:>8.3f}  "
            f"{r['decap_mean']:>8.3f}  "
            f"{r['total_mean']:>8.3f}"
        )
    print(f"{'='*85}")

    fastest = min(results, key=lambda r: r["total_mean"])
    slowest = max(results, key=lambda r: r["total_mean"])
    print(f"\n  Fastest overall: {fastest['algorithm']}  ({fastest['total_mean']:.3f} ms)")
    print(f"  Slowest overall: {slowest['algorithm']}  ({slowest['total_mean']:.3f} ms)\n")


def save_csv(results, filename):
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "algorithm", "iterations",
            "keygen_mean_ms", "keygen_std_ms",
            "encap_mean_ms",  "encap_std_ms",
            "decap_mean_ms",  "decap_std_ms",
            "total_mean_ms",
        ])
        for r in results:
            writer.writerow([
                r["algorithm"], r["iterations"],
                round(r["keygen_mean"], 4), round(r["keygen_std"], 4),
                round(r["encap_mean"],  4), round(r["encap_std"],  4),
                round(r["decap_mean"],  4), round(r["decap_std"],  4),
                round(r["total_mean"],  4),
            ])
    print(f"  Results saved to: {filename}")


def main():
    # Filter out any algorithms not available in this build
    available = oqs.get_enabled_kem_mechanisms()
    to_run    = [alg for alg in KEM_ALGORITHMS if alg in available]
    skipped   = [alg for alg in KEM_ALGORITHMS if alg not in available]

    if skipped:
        print(f"\n  Skipping (not in this build): {', '.join(skipped)}")

    print(f"\n  Benchmarking {len(to_run)} KEM algorithms, {ITERATIONS} iterations each.")
    print(f"  This will take a few minutes...\n")

    results = []
    for alg in to_run:
        print(f"  Running {alg}...", end=" ", flush=True)
        try:
            r = benchmark_kem(alg)
            results.append(r)
            print(f"done  (avg total: {r['total_mean']:.3f} ms)")
        except Exception as e:
            print(f"FAILED: {e}")

    print_results(results)
    save_csv(results, OUTPUT_CSV)


if __name__ == "__main__":
    main()
