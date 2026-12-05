# LSTM pilot preflight

The original temporal artifacts are missing from the accessible locations searched.
The directory o5/artifacts_temporal does not exist. The available saved model is
the Random Forest checkpoint in o5/artifacts/binary.

| Measurement | PC-hosted Ubuntu VM | Physical Pi |
|---|---|---|
| Host | Ubuntu-SDN, 10.54.124.209 | pi-pqc-new, 10.54.124.253 |
| Hardware | VirtualBox x86_64, 4 vCPUs, Ryzen 7 6800H reported | Raspberry Pi 3 Model B Plus Rev 1.4, aarch64 |
| Python | 3.12.3 in o5/eval-env | 3.13.5 in ids/venv |
| Saved LSTM | Not found | Not found |
| Replay sequences, disagreements, probability error | Unmeasured | Unmeasured |
| Startup, preprocessing, inference, transfer, peak model memory | Unmeasured | Unmeasured |
| Pi available storage | — | 588 MB reported by df |

| Fresh traffic | Sent / received | Reconnects / KEM handshakes | Eligible packets / completed / partial sequences | False alerts |
|---|---|---|---|---|
| Plaintext TCP | Not run | Not measured | Not measurable without original builder | Not measured |
| ML-KEM/AES-GCM | Not run | Not measured | Not measurable without original builder | Not measured |
| Harmless TCP health check | Not run | Not applicable | Not measurable without original builder | Not measured |

The requested ordering establishes replay parity before interpreting fresh
predictions. The missing checkpoint and preprocessing prevent that prerequisite.

## Checks completed

SSH succeeded to the physical Pi. Host identity and free storage were recorded.
The benign PQC and port-scan PCAPs exist and their SHA256 hashes are in
inventory.json. No capture transfer was required for this preflight.
The home directory, mounted media and project archive were searched.
Some VM directories were unreadable, as recorded in vm_search_errors.txt.
No temporal model filename was found in the project archive or capture archive.

host_agent.py provides framed TCP, AES-GCM, and parameterized KEM helpers.
Its interactive default is Kyber512. The existing p-env supports ML-KEM-512,
ML-KEM-768 and ML-KEM-1024, so the eventual pilot must select the requested
ML-KEM explicitly. liboqs reports 0.15.0 and its Python wrapper 0.14.1.
The application currently sends three fixed example messages and requires a
separate numbered-reading runner with matched rate and reconnect schedule.

## Required original artifacts

- The saved LSTM checkpoint.
- Its model definition and original inference/evaluation or training code.
- Fitted normalization statistics.
- Class mapping and prediction decision rule.
- The original packet-sequence builder defining eligibility, endpoint grouping,
  direction, timing, feature order, overlapping or disjoint windows, connection
  boundaries, and treatment of partial sequences.

The stated length of 32 eligible TCP packets alone cannot recover this contract.
Partial sequences cannot yet be counted or classified as no decision.

## Reproduce the preflight

From /home/vboxuser/Desktop/Quant_enc, with the existing authenticated SSH master
at /tmp/lstm-pi-control, run:

    o5/eval-env/bin/python lstm_pilot/preflight.py

If authentication has expired, establish it interactively:

    ssh -M -N -f -o ControlPersist=600 -o ControlPath=/tmp/lstm-pi-control chinmay@10.54.124.253

Each preflight creates a separate directory. No dependencies were installed,
no mitigation rules were created, and the existing deployment was preserved.

## Evidence

inventory.json records hashes, versions, archive inspection and missing artifacts.
vm_search.txt and vm_search_errors.txt record the VM search.
pi_inventory.txt records Pi identity, model search, storage and installed packages.

Pi/VM LSTM parity is unknown. No LSTM decisions during fresh PQC communication
were measured. Legitimate-traffic false alerts and unscored partial sequences
are unknown until the original artifacts become available.
