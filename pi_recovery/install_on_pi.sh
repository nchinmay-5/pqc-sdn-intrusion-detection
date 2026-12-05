#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
[[ $(uname -m) == aarch64 ]] || { echo 'Requires a 64-bit ARM OS (aarch64).'; exit 1; }
python3 -c 'import sys; assert sys.version_info[:2] == (3,13), "Use Python 3.13: the saved ARM wheel is cp313"'
sha256sum --check SHA256SUMS
sudo apt-get update
sudo apt-get install -y python3-venv python3-pip libgomp1
DEST="$HOME/ids/lstm_pilot"
mkdir -p "$DEST/o5/artifacts_temporal/LSTM"
cp payload/stream_worker.py "$DEST/goal3_stream_worker_o25cb6rx.py"
cp payload/train_temporal.py "$DEST/o5/train_temporal.py"
cp payload/model.pt "$DEST/o5/artifacts_temporal/LSTM/model.pt"
python3 -m venv "$DEST/venv"
"$DEST/venv/bin/python" -m pip install --no-cache-dir 'numpy==2.4.3' wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl
"$DEST/venv/bin/python" -m pip check
"$DEST/venv/bin/python" smoke_worker.py "$DEST/venv/bin/python" "$DEST/goal3_stream_worker_o25cb6rx.py" "$DEST" payload/syn_session.pcap
printf '\nPi inference installed and replay checked. Start the dashboard from the Ubuntu VM.\n'
