# Quant_enc

Research code for post-quantum encrypted telemetry, network intrusion detection, and software-defined networking experiments with an Ubuntu VM, Raspberry Pi, and Pico devices.

## Project map

| Path | Purpose |
| --- | --- |
| `host_agent.py`, `netframe.py` | Telemetry transport and cryptographic helpers |
| `pqc_benchmark.py`, `full_kem_sweep.py`, `sdn_latency_benchmark.py` | Cryptography and latency experiments |
| `capture.py`, `prepare_flows.py`, `resolve_schema.py`, `feature_schema.json` | Packet capture and flow feature preparation |
| `realtime_ids.py`, [REALTIME_IDS.md](REALTIME_IDS.md) | Continuous capture and flow-based inference |
| `o5/` | Frozen-model evaluation and temporal model training |
| `lstm_pilot/` | LSTM replay, streaming inference, deployment, and comparison scripts |
| `sdn_lab/` | SDN controller, Pi inference agent, and isolated lab experiments |
| `pqc_dashboard/` | Browser dashboard and Python backend |
| `pi_recovery/` | Pi recovery, installation, and bundle-building scripts |
| `O4/` | Device traffic and server scripts |
| `ctu13_scenario05_gUqE8j/` | CTU-13 preparation script and dataset notes |

## Setup and operation

This is a collection of research workflows with component-specific dependencies. Start with the relevant instructions:

- [Dashboard](pqc_dashboard/README.md)
- [Pi recovery and dependency checks](pi_recovery/README.md)
- [SDN lab](sdn_lab/README.md) and [Pi dependencies](sdn_lab/requirements-pi.txt)
- [LSTM experiments](lstm_pilot/REPORT.md)
- [Frozen evaluation dependencies](o5/requirements-lock.txt)
- [Flow-based live IDS](REALTIME_IDS.md)

Existing scripts and historical reports contain machine-specific paths, SSH targets, network interfaces, and environment locations. Adapt these for your own lab. Dashboard Pi connection settings are in `pqc_dashboard/pi_config.py`. Some workflows need packet-capture privileges, Java/CICFlowMeter, PyTorch, liboqs, Mininet, or Open vSwitch; installing a Python dependency file alone does not provide the complete lab.

The dashboard scores recorded attacks and live telemetry. Its temporary SDN blocking action is triggered manually. Historical measurements describe the original environment and do not establish results on a new machine.

## Data and artifacts

Git tracks source code, documentation, dependency lists, and selected schema/metadata files. Raw packet captures, datasets, generated CSV/JSON results, logs, model binaries, downloaded wheels, virtual environments, and backup archives are excluded. Existing local files are retained.

A fresh clone therefore needs the required datasets, trained models, extractor JARs, and recordings restored before workflows can run. In particular, the dashboard references the frozen LSTM checkpoint under `o5/artifacts_temporal/LSTM/`, a scan recording under `lstm_pilot/independent_scan_Ot0dw9mr/`, and a DoS recording under `pqc_dashboard/recordings/`. See the component documentation for checksums and original locations. Pi recovery archives must be rebuilt or restored separately.

The `.gitignore` uses a source-first allowlist. Explicitly review and allow any additional file type you intend to publish, including sample data or model artifacts. Some historical reports link to excluded local evidence.
