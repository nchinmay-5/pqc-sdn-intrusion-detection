# Physical-Pi verification — 30 November 2026

The updated dashboard passed its actual Firefox workflow with the physical Raspberry
Pi and isolated Mininet/OVS network. Evidence:
`verification/live_upgrade_04afuzi8/report.json`, screenshots in the same directory,
and raw logs/final tables in the two run directories referenced by that report.

- Live encrypted traffic: **20 BENIGN decisions**, 646 eligible packets processed,
  six packets in the incomplete next sequence at Reset.
- Port-scan replay on Pi: **92 PORTSCAN / 7 DOS** decisions.
- DoS excerpt replay on Pi: **100 DOS** decisions.
- Live decision counts continued increasing during each recorded attack replay.
- Encrypted readings: **187 sent / 187 received / 187 acknowledged**, zero missing;
  five successful handshakes at each endpoint and four reconnects.
- During the rule: **0/40 target attempts delivered**, **28/28 encrypted readings
  delivered and acknowledged**. Target delivery was 202/202 before and 13/13 after.
- Rule request to switch confirmation: **13.224 ms**; expiry reported 42 switch
  matches. Switch packet matches and missing application messages are different
  counters. The rule remains independent of model predictions.
- Receiver heartbeat-supported suppression, expiry and recovery passed.
- Both sessions cleaned their own rules and bridge. The fresh second session
  delivered traffic and returned live decisions, with no inherited replay or rule.
- Capture diagnostics reported zero kernel drops in both sessions (649 and 101
  packets captured). First-session capture has three more packets than were sent to
  the worker before Reset; shutdown does not claim complete model coverage.
- Pi worker stderr logs were empty. These are observed controlled-session results,
  not production accuracy, capacity or latency percentiles.

The first attempted automation run is retained in
`verification/live_upgrade__xwhdvnp/failure.json`. It verified live scoring and the
port scan but timed out after attempting to click the second replay while the
button was still disabled. The browser test now waits for controls to re-enable;
the complete repeated workflow above passed. No application fix was needed.

Service is left running on VM loopback port 8765, reset/idle for a new session.
The PC-origin forwarding connection was not tested here. The complete old demo
backup remains unchanged.

---

> Update 2026-11-30: the browser/hardware results below describe the previous dashboard, preserved in the backup. The new attack selector and live Pi scoring have passed local checks only. See SCORING_UPDATE.md for current validation and pending hardware checks.

# Dashboard verification

Verified 2026-11-27T22:04:40+05:30.

- Implementation: Python standard HTTP server + buildless HTML/JavaScript, loopback 127.0.0.1:8765. No dependencies installed.
- Full presenter session: `/home/vboxuser/Desktop/Quant_enc/pqc_dashboard/runs/20261127_162652_5e1f1a`. Authoritative log: `events.jsonl`; final result: `final.json`, `final_table.csv` and `final_table.md`.
- A real Firefox browser clicked Start, Score, Apply rule and Reset, then Start and Reset for a second session. `verification/browser_workflow_pass.json` records the completed interactions; screenshots retain rendered delivery, suppression, recovery, restart and reset views. JavaScript and Python syntax checks pass.
- Pi first prediction: PORTSCAN; 92 PORTSCAN / 7 DOS decisions over 99 windows (12 eligible trailing packets without a decision). Replay start → VM alert receipt: **8299.740 ms**, including Pi startup. Separate paced-recording origin → VM alert receipt: 69.037 ms. These are current-session VM monotonic intervals.
- Operator rule request → switch confirmation: **8.925660 ms** on the VM monotonic clock. Rule expired naturally and reported 40 matches. Neither interval is a linked attack-to-block measurement.
- PQC sent / acknowledged / received: 87 / 87 / 87; missing 0; client and receiver handshakes 3/3 each; reconnects 2. The reconnects occur during a live continuously numbered service using original ML-KEM/AES-GCM helpers.
- Both UDP streams delivered before enabling Apply. Matching attempts continued during the rule, receiver heartbeats continued, target arrivals stopped, then recovered after expiry. The control UDP stream delivered 120/120.
- Suppression-negative checks pass: stale receiver heartbeat, no continuing attempts, continuing receiver arrivals or an expired rule cannot show “suppression observed.”
- Reset verified run-cookie rule absence, owned process teardown and owned bridge removal. Second session `/home/vboxuser/Desktop/Quant_enc/pqc_dashboard/runs/20261127_162719_a6222d` delivered PQC and both UDP streams with no inherited rule or Pi prediction; its Reset also removed its own bridge/rules.
- Initial API-only workflow exposed a false occupied-port probe caused by TCP cleanup state. Fixed to check a live listener; the full Firefox workflow and second clean restart pass with the final backend. Earlier attempt logs remain preserved and are not substituted for the successful browser session.
- Final service state: running, reset/idle, ready for Start session. PC-origin SSH forwarding cannot be exercised from this VM; exact forwarding instructions are in README.md. No current failure remains in the verified VM/browser workflow.

## Measured delivery table

| Phase | Target arrived / attempted | PQC received / sent | PQC ACK | PQC missing |
|---|---:|---:|---:|---:|
| before | 53/53 | 40/40 | 40 | 0 |
| during | 0/40 | 29/29 | 29 | 0 |
| after | 27/27 | 18/18 | 18 | 0 |


Phases are assigned by sender timestamp relative to switch confirmation and expiry notification; receiver/ACK observations are joined by sequence number. The final counts are complete with no outstanding PQC messages. The table concerns the deliberately blocked benign UDP tuple and the separate encrypted telemetry.

## Short presenter script

“Start the session and watch encrypted, numbered readings arrive. Both UDP streams are also delivering. Now I score the saved scan on the physical Pi; the scan stays inside the file/SSH path. The Pi returns its actual class and measured replay-to-alert time. Separately, I apply an eight-second rule to this benign UDP test connection. Attempts continue and the receiver heartbeat stays live, but matching arrivals stop. Encrypted readings keep arriving. After expiry, the UDP receiver recovers. Reset saves the evidence and prepares a fresh session.”
