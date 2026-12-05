# Raspberry Pi recovery — prepared 5 December 2026

The dashboard, live inference worker, frozen trained models and recordings survived on this Ubuntu VM. No retraining is needed. This recovery restores the dashboard's LSTM deployment. The older Java/scikit-learn flow IDS is also preserved in the VM source backup, but is a separate deployment and is not required by the current dashboard.

## When the new SD card arrives

1. Flash a **64-bit Raspberry Pi OS matching the previous Debian 13 / Python 3.13 installation**. The included PyTorch wheel requires Linux aarch64 and CPython 3.13. The installer rejects a different architecture or Python version. Use Raspberry Pi Imager, set a username (use `chinmay` to match the previous setup), hostname, network settings and enable SSH. Set your own password or SSH public key. Use a card with enough room for the OS, installed runtime and installation archive; allow at least 4 GB free after the OS is installed. The old card was almost full.
2. Boot the Pi, connect it to the same reachable network as the Ubuntu VM, and find its address in your router or via its configured hostname. Do not assume the old `10.54.124.253` address is still valid. Confirm that `ssh chinmay@NEW_PI_IP` works from the VM. If SSH reports a changed host key after reinstallation, verify that the address belongs to your newly flashed Pi before removing that specific old known-host entry with `ssh-keygen -R NEW_PI_IP`; reconnect and verify the new key. Do not disable SSH host-key checking.
3. From a terminal on the **existing Ubuntu VM**, run (replace the example destination):

   ```bash
   cd /home/vboxuser/Desktop/Quant_enc
   bash pi_recovery/restore_pi.sh chinmay@NEW_PI_IP
   ```

   This checks the archive checksum, copies it over SSH, installs the ARM inference environment under the Pi user's `~/ids/lstm_pilot`, checks package dependencies, and runs a real scan replay through the frozen worker. Enter SSH/sudo credentials when requested. Internet access is needed for apt, NumPy and PyTorch's supporting packages. The large PyTorch ARM wheel is already bundled locally. A successful install ends with a JSON `PASS` report and an installation-complete message. Do not proceed after an installation error.
4. Start the dashboard from the VM:

   ```bash
   bash pi_recovery/start_dashboard.sh chinmay@NEW_PI_IP
   ```

   This checks the surviving VM dependencies, opens an authenticated SSH master as your VM user, and launches the dashboard with sudo for Mininet/Open vSwitch. Both live inference and recorded replay use the supplied Pi address. Keep this terminal open. The Pi worker is started on demand by the dashboard; it does not need its own systemd service. Start this script again after a VM reboot. Do not start a second dashboard if port 8765 is already occupied.
5. Open **http://127.0.0.1:8765** in the VM browser. To view it on another computer, run there:

   ```bash
   ssh -N -L 8765:127.0.0.1:8765 vboxuser@YOUR_VM_IP
   ```

   Then open http://127.0.0.1:8765 on that computer. The VM address is separate from the Pi address.
6. Click **Start session**. Verify encrypted readings are acknowledged and the live Pi panel advances from waiting for 32 packets to scoring. Select each attack recording and click **Score selected attack on Pi**. Verify predictions appear. Apply the temporary test rule only when the dashboard enables it; confirm suppression, expiry and recovery. Click **Reset** before closing. Ctrl+C in the VM launch terminal stops the dashboard and cleans up its session.

## What runs where

- **Ubuntu VM:** dashboard, Mininet/OVS topology, Ryu controller, encrypted ML-KEM/AES-GCM telemetry, packet capture and SSH transport. Preserve `/home/vboxuser/Desktop/p-env` and the existing project. The dashboard stays loopback-only.
- **Pi:** frozen LSTM inference with separate persistent workers for live telemetry and recorded attacks. The model processes sequences of 32 packets for the selected endpoint pair.
- Live dashboard detection concerns the demo's captured encrypted telemetry. The attack dropdown scores saved packet recordings over SSH; it does not inject attacks into the switch. Blocking is manually triggered. This is not an automatic whole-LAN monitoring installation. See the existing dashboard README for the detailed scope.

## Recovered files

| Component | Surviving source relative to project |
| --- | --- |
| Dashboard backend/UI | `pqc_dashboard/server.py`, `index.html` |
| Live capture-to-Pi scoring | `pqc_dashboard/live_scoring.py` |
| Exact historical Pi worker | `lstm_pilot/stream_worker.py` (installed as `goal3_stream_worker_o25cb6rx.py`) |
| Frozen LSTM checkpoint | `o5/artifacts_temporal/LSTM/model.pt` |
| Original model/packet definitions | `o5/train_temporal.py` |
| Saved ARM runtime wheel | `lstm_pilot/wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl` |
| Encrypted telemetry | `lstm_pilot/telemetry.py`, `host_agent.py` |
| Controller and earlier flow IDS | `sdn_lab/controller.py`, `pi_agent.py`, `monitor.py`, `bundle/` |
| Earlier binary model | `o5/artifacts/binary/` |
| Existing dashboard backup | `pqc_dashboard_backup_20261130_070045.tar.gz` |

The LSTM checkpoint SHA256 is `82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54`. The worker SHA256 is `0b8934933e570c70d4d763298db54a882a89fb5cb80dc0443086b200ed470a32`, identical to the recorded physical Pi worker checksum.

## Recovery files and validation

- `pi_restore.tar.gz`: Pi installer, exact worker, original definitions, frozen model, scan smoke-test input, ARM PyTorch wheel, internal SHA256 manifest.
- `pi_restore.tar.gz.sha256`: transport checksum checked before copying.
- `vm_source_backup.tar.gz`: current dashboard and supporting project source, models, Java extractor and demo recordings. This is a source backup, not a full OS or virtual-environment image; it excludes credentials and historical run output. Keep the existing Ubuntu VM.
- `restore_pi.sh`: transfer and installation command.
- `start_dashboard.sh`: VM startup with configurable Pi target.
- `check_vm.py`: read-only VM dependency check.
- `smoke_worker.py`: actual checkpoint and scan inference check, also run after Pi installation.
- `build_bundle.py`: rebuild archives after intentional source changes.

Validation on the VM: five existing dashboard scoring tests passed, including actual frozen inference through local transport: scan 99 decisions (92 PORTSCAN, 7 DOS), DoS 100 DOS, benign 83 BENIGN. Separate worker protocol smoke test passed with 99 decisions. Bash syntax checks and Python compilation passed. VM Mininet, Ryu, crypto imports, ML-KEM support and required command availability passed. The existing liboqs Python/native version mismatch emits a warning; imports and ML-KEM availability succeeded, but a new end-to-end encryption session has not been run during recovery.

**Still to verify with the new card:** ARM installation, physical Pi inference, authenticated VM-to-Pi streaming, and the complete dashboard/Mininet session. Local tests do not establish replacement-hardware success. Neither the new Pi nor its network address was available during preparation.

Copy this entire `pi_recovery` folder to a second disk or computer so the only recovery copy is not inside this VM.
