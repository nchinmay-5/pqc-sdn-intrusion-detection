# Frozen LSTM pilot

The PC baseline is the PC-hosted Ubuntu-SDN VM (x86_64, Python 3.12.3). The comparison device is physical Raspberry Pi 3B+ pi-pqc-new (aarch64, Python 3.13.5). Both use PyTorch 2.13.0+cpu and NumPy 2.4.3. Replay batches contain at most 128 sequences with four PyTorch threads. Live scoring handles each complete sequence immediately.

| Replay | VM preprocess / infer / peak RSS | Pi preprocess / infer / peak RSS | Prediction agreement | Maximum probability difference |
|---|---:|---:|---:|---:|
| benign_pqc_pi_001.pcap | 0.0131 / 0.0260 s / 236.4 MiB | 0.1555 / 0.5394 s / 239.1 MiB | 83/83 | 5.24e-10 |
| attack_portscan_pi_009.pcap | 0.0228 / 0.0248 s / 239.9 MiB | 0.6897 / 0.1181 s / 243.5 MiB | 185/185 | 6.4e-10 |

VM/Pi import times were 1.034/12.502 s. Model load times were 0.004/0.167 s. Peak process RSS was 239.9/243.5 MiB. These are single-run observations.

| Fresh benign traffic | Delivered / sent | Sequences | False alerts | Unscored packets | Decision latency, median / p95 |
|---|---:|---:|---:|---:|---:|
| plaintext | 80/80 | 8 | 0 | 0 | 795.4 / 1181.1 ms |
| pqc | 80/80 | 8 | 0 | 20 | 729.2 / 1191.9 ms |

Partial packet counts are trailing eligible packets that never completed a 32-packet sequence. They receive no decision. Live inference runs on the Pi during ongoing traffic and retains sequence state across chunks and reconnects. All experiment traffic uses one predetermined endpoint pair, making it the dominant pair required by the original capture-wide preprocessing. Each trial starts a new sequence buffer.

Each plaintext/PQC session sends 40 identical numbered payloads at four readings per second. The client reconnects once, and PQC performs a new ML-KEM-512 handshake. The existing framed transport, KEM and AES-GCM helpers are reused. Plaintext and PQC share endpoint IPs, telemetry port, payloads, rate and reconnect schedule. PQC adds its existing KEM connection on port 9000.

Decision latency is measured from the 32nd packet capture timestamp to receipt of the Pi decision, both on the VM. It excludes packet accumulation and includes capture buffering, polling, SSH, and inference. Unscored packets include any captured packets excluded by preprocessing and any incomplete trailing sequence. Pi inference and packet accumulation are recorded separately. Peak RSS is cumulative process high-water memory, not model-only memory.

PQC handshakes succeeded 2/2 times on the client and 2 times on the receiver. Decisions returned before the final acknowledgment: 7 (plaintext), 8 (PQC). Offline parity details are in live_results.json.

The Pi uses the full verified CPU wheel in its pilot virtual environment. This pilot tests one benign flow at four readings per second, with the VM doing the capture and carrying decisions over SSH. It does not establish live attack recall, sustained throughput, or a production false-alert rate. A full 32-packet window is required for a decision.

Checkpoint SHA256: 82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54
Source SHA256: 8fb7e36945febe8c3baa422e607fa3dd9bea7f538b5725cef23980d8670391e3

## Reproduction

From /home/vboxuser/Desktop/Quant_enc, use the separate environments and authenticated SSH control connection described in the scripts.

    ssh -S /tmp/lstm-pi-resume chinmay@10.54.124.253 "cd /home/chinmay/ids/lstm_pilot && venv/bin/python replay.py . pi_replay_new captures/benign_pqc_pi_001.pcap captures/attack_portscan_pi_009.pcap"
    scp -o ControlPath=/tmp/lstm-pi-resume -r chinmay@10.54.124.253:/home/chinmay/ids/lstm_pilot/pi_replay_new lstm_pilot/
    lstm_pilot/venv/bin/python lstm_pilot/compare.py lstm_pilot/vm_replay lstm_pilot/pi_replay_new lstm_pilot/parity_new.json
    sudo /usr/bin/python3 lstm_pilot/live.py plaintext pqc
    sudo chown -R "$(id -u):$(id -g)" <plaintext-run-directory> <pqc-run-directory>
    lstm_pilot/venv/bin/python lstm_pilot/report.py --pi-replay lstm_pilot/pi_replay_new --parity lstm_pilot/parity_new.json

Each live run creates a fresh directory containing traffic.pcap, sender.log, receiver.log where applicable, capture.log, ready.json, decisions.jsonl, pi_stderr.log and summary.json. Replay directories retain per-sequence normalized inputs and probabilities. parity.json records disagreements and numeric differences. capture_transfer.json records SSH capture transfer separately from compute. Failed/incomplete runs retain their logs.
