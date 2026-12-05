#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
TARGET=${1:?Usage: bash restore_pi.sh USER@PI_IP}
[[ "$TARGET" =~ ^[a-z_][a-z0-9_-]*@[a-zA-Z0-9.-]+$ ]] || { echo 'Use USER@hostname or USER@IPv4'; exit 1; }
sha256sum --check pi_restore.tar.gz.sha256
# Interactive SSH preserves host-key verification and never saves a password.
ssh "$TARGET" 'mkdir -p "$HOME/pi-recovery"'
scp pi_restore.tar.gz "$TARGET:pi-recovery/pi_restore.tar.gz"
ssh -t "$TARGET" 'cd "$HOME/pi-recovery" && tar -xzf pi_restore.tar.gz && bash install_on_pi.sh'
