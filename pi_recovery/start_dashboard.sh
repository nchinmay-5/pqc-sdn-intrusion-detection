#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/.."
TARGET=${1:?Usage: bash pi_recovery/start_dashboard.sh USER@PI_IP}
[[ "$TARGET" =~ ^[a-z_][a-z0-9_-]*@[a-zA-Z0-9.-]+$ ]] || { echo 'Use USER@hostname or USER@IPv4'; exit 1; }
PI_USER=${TARGET%@*}
CONTROL="/tmp/lstm-pi-${UID}-${PI_USER}-${TARGET#*@}"
python3 pi_recovery/check_vm.py
if ! ssh -S "$CONTROL" -O check "$TARGET" 2>/dev/null; then
  ssh -M -N -f -S "$CONTROL" -o ControlPersist=3600 -o ServerAliveInterval=15 -o ServerAliveCountMax=3 "$TARGET"
fi
REMOTE=$(ssh -S "$CONTROL" -o BatchMode=yes "$TARGET" 'printf "%s/ids/lstm_pilot" "$HOME"')
[[ "$REMOTE" =~ ^/[a-zA-Z0-9_./-]+$ ]] || { echo 'Unsupported remote home path'; exit 1; }
ssh -S "$CONTROL" -o BatchMode=yes "$TARGET" "test -x '$REMOTE/venv/bin/python' && test -f '$REMOTE/goal3_stream_worker_o25cb6rx.py'"
sudo env PQC_PI_TARGET="$TARGET" PQC_PI_REMOTE="$REMOTE" PQC_PI_CONTROL="$CONTROL" PQC_VM_USER="$(id -un)" /usr/bin/python3 "$PWD/pqc_dashboard/server.py"
