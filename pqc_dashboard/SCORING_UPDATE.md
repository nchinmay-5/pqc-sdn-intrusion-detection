# Live scoring update — 30 November 2026

Start the dashboard using the existing README launch instructions. No packages,
model weights, thresholds or remote Pi files were changed.

Start session now automatically captures the receiver's Ethernet TCP traffic between
10.77.0.11 and 10.77.0.20 on ports 9000/9001. A separate persistent Pi worker scores
that live traffic. The readings panel shows the latest real model decision, its age,
class counts, eligible packet count and progress toward the next 32-packet decision.
Receiver delivery/ACK counters remain separate from model predictions. A reading can
produce multiple packets. Incomplete groups remain pending across capture chunks
and reconnects; reset ends that buffer. This watches the encrypted service's packet
behaviour; it does not inspect temperature values for anomalies. UDP streams are not
inputs to this TCP-trained model.

The dropdown selects the original port scan or a bounded DoS recording excerpt.
Both are scored afresh on the Pi using their own endpoint pair. Neither injects
attack traffic into the lab network. DoS is deliberately labelled accurately: the
source does not establish distributed DDoS. The excerpt is the first 3,200 eligible
TCP packets of the source capture's dominant pair, selected without predictions.
Its source identity, hashes and selection are in recordings/dos_excerpt.json.
It is part of an existing held-out recording, not new independent attack evidence.

Live and recorded traffic use separate model processes and sequence buffers. A
Pi timeout/disconnect or capture failure shows live analysis as unavailable; delivery
can continue. Last decisions remain visibly dated. A live inference backlog over
2 MiB of unread capture stops analysis with an explicit error and retains evidence.
Starting another session retries the Pi connection. The eight-second rule still
blocks only the manual benign UDP test stream, independently of all model results.

New session evidence: live_telemetry.pcap, live_capture.log, Pi_live_stderr.log,
live_pi_ready/live_pi_chunk/live_pi_prediction events and live_pi in final.json.
Capture logs retain kernel-drop diagnostics; this implementation does not claim
loss-free capture. Reset retains raw evidence and stops owned local SSH/capture
processes. As before, sessions are limited to 180 seconds.

## Validation completed locally

- Python and JavaScript syntax checks.
- Existing receiver-heartbeat/suppression safeguards.
- Partial PCAP writes in both byte orders, invalid record sizes, separate result
  streams and explicit Pi failure state (verify_scoring.py).
- Actual frozen model on the VM through the worker protocol: port scan 92 PORTSCAN /
  7 DOS; DoS excerpt 100 DOS; original benign encrypted capture 83 BENIGN.
  These are replays, not new live or physical-Pi measurements.
- Actual headless Firefox with fixture API: both dropdown choices send the right
  action, live decision/count display, unavailable state and controls disabled during
  replay (verify_scoring_ui.py). No fixture data is used by the application itself.

Results: verification/local_scoring_results.json and verification/scoring_ui_results.json.
Historical physical-Pi/browser results in VERIFICATION.md apply to the previous version.

## Hardware test completed — 30 November 2026

After the Pi was connected, user-authorized authentication restored SSH and launched
the dashboard. Actual Firefox/physical-Pi/Mininet checks passed; see
verification/live_upgrade_04afuzi8/report.json and VERIFICATION.md. The following
workflow was exercised:

1. Start: encrypted readings and both UDP streams deliver; live model decisions arrive.
2. Replay each attack choice; live decisions keep updating independently.
3. Apply rule: target suppression, encrypted/control continuity and expiry recovery.
4. Reset and start again: no inherited prediction, packet buffer, rule or process.
5. Inspect live_capture.log for loss and Pi logs for failure under two-worker load.

Physical-Pi functionality was observed in this controlled session; sustained capacity
and production reliability remain unmeasured. The service is running, reset/idle.

## Roll back

The complete previous dashboard, including its evidence, is preserved at:

`/home/vboxuser/Desktop/Quant_enc/pqc_dashboard_backup_20261130_070045.tar.gz`

Stop the dashboard with Ctrl+C first, then restore just its changed original files:

```bash
tar -xzf /home/vboxuser/Desktop/Quant_enc/pqc_dashboard_backup_20261130_070045.tar.gz \
  -C /home/vboxuser/Desktop/Quant_enc \
  pqc_dashboard/server.py pqc_dashboard/index.html \
  pqc_dashboard/README.md pqc_dashboard/VERIFICATION.md
```

If those files became root-owned during launch, run the restoration command with
sudo. New runs and their evidence remain preserved. The new helper/tests/recording
may stay in place; the restored server does not use them. Launch again as before.
