> SD-card recovery: see [the prepared Pi restore kit](../pi_recovery/README.md). It restores the saved LSTM model and worker and supports a new Pi IP address.

> Updated 2026-11-30: live encrypted telemetry is now captured and sent to a separate Pi LSTM worker automatically. The attack dropdown selects a recorded port scan or a 3,200-packet DoS excerpt. Neither injects attacks into the switch, and the rule remains manual. This version passed actual Firefox + physical Pi + Mininet verification on 30 November 2026 (187/187 readings delivered; both attack choices and live scoring verified). See [SCORING_UPDATE.md](SCORING_UPDATE.md) for details and rollback. Historical verification below refers to the previous dashboard.

# PQC / IDS live demonstration

A buildless HTML/JavaScript screen backed by Python 3's standard HTTP server. No packages were installed. The service binds only to `127.0.0.1:8765` on the Ubuntu VM. Physical Pi: separate frozen LSTM workers for live telemetry and selected attack replay over the existing SSH master. VM Mininet namespaces: ML-KEM-512/AES-GCM numbered telemetry, two benign UDP streams and an isolated OVS switch. The recorded scan is never injected into the switch. The rule is always operator-triggered and independent of the LSTM alert.

## Launch on the Ubuntu VM

The service was left running and reset after verification. Open/forward it directly; do not start a duplicate server. To launch after stopping or rebooting:

```bash
ssh -S /tmp/lstm-pi-resume -O check chinmay@10.54.124.253
sudo /usr/bin/python3 /home/vboxuser/Desktop/Quant_enc/pqc_dashboard/server.py
```

If the Pi master is absent, restore it as VM user `vboxuser` first:

```bash
ssh -M -N -f -S /tmp/lstm-pi-resume -o ControlPersist=3600 chinmay@10.54.124.253
```

Enter credentials interactively. No password is stored in the app. Use the existing `p-env`, Pi `lstm_pilot/venv`, frozen checkpoint and Goal 3 parameterized worker; no retraining or installation is required. Root execution is needed for Mininet/OVS and is requested once at launch. The web interface offers only the four fixed session actions, not arbitrary commands. The service refuses to attach when controller ports 16653 or 18080 are already serving another process.

## Forward from the PC and open the browser

Run in a PC terminal and keep it open:

```bash
ssh -N -L 8765:127.0.0.1:8765 vboxuser@10.54.124.209
```

Then open **http://127.0.0.1:8765** on the PC. The VM also has host-only address `192.168.56.10`; substitute that SSH destination if it is the address used by your PC-to-VM connection. Both VM addresses were observed during this run. If PC port 8765 is occupied, forward `8766:127.0.0.1:8765` and browse `http://127.0.0.1:8766`.

## Presenter workflow

1. Click **Start session**. Wait for acknowledged encrypted readings, target UDP arrivals and “Receiver reporting.” The rule button stays disabled until both UDP streams and PQC have delivered.
2. Select **Port scan recording** or **DoS flood recording (excerpt)**, then click **Score selected attack on Pi**. Live telemetry continues. The Pi loads the frozen model, then scores the selected saved recording via paced file chunks over SSH. The screen shows the first actual attack prediction, latest decision and per-class counts; missing alerts, worker timeout or disconnect have explicit states.
3. Click **Apply temporary test rule** independently of the prediction. The controller installs an exact eight-second IPv4 UDP drop for `10.77.0.12:41000 → 10.77.0.20:8080` on ingress 2. TCP PQC on 9000/9001 and the UDP control client `.11` are excluded.
4. Watch attempts rise while matching target arrivals stop. “Suppression observed” requires at least three continuing target attempts, a fresh attempt within 0.5 s, no matching arrival for 0.6 s, a confirmed rule and a receiver heartbeat newer than one second. Receiver heartbeat is a periodic event emitted inside the victim namespace, independent of packet arrivals. When expiry is reported, wait for “Recovery observed.”
5. Click **Reset**. The demo removes only its run-cookie rules, terminates only its recorded processes and removes only its own Mininet network. It preserves the session event log and final table, then enables a new session. Sessions also reset automatically after 180 seconds.

The PQC runner extends the original telemetry script to repeat 40-reading connections until reset, retaining original framed transport, ML-KEM/AES-GCM helpers, numbering and nominal 4/s pacing. Reconnects and new KEM handshakes occur between each block of 40 readings. UDP retains the existing echo protocol/source port/rate (5/s) with continuous attempt numbering, structured logs and an independent receiver heartbeat.

## Timing and retained evidence

All elapsed intervals use the VM monotonic clock. “Replay start → VM alert receipt” starts when the score action opens the worker and includes Pi startup, sequence collection, inference and SSH. The session log separately retains the paced-recording origin, so startup is distinguishable. “Rule request → switch confirmation” starts at the independent operator request and ends at the OpenFlow barrier confirmation. They are never added together or described as attack-to-block latency.

Each `runs/<session-id>/` retains one authoritative `events.jsonl`, raw per-process logs, controller events, `flows_after_cleanup.txt`, `final.json`, `final_table.csv` and `final_table.md`. Model/source recordings remain in their original locations and are hashed/referenced in events. The rule-removal event carries switch match counts. The before/during/after table partitions sender attempts/readings at confirmation and expiry-notification timestamps, then joins receiver arrivals and PQC ACKs by number. Current missing readings are outstanding received numbers older than two seconds; pending ACKs are shown separately. On Reset the retained final table shows the complete joined observations available then.

## Reset or stop from a VM terminal

```bash
python3 /home/vboxuser/Desktop/Quant_enc/pqc_dashboard/control.py reset
```

If already reset, this is a harmless no-op. To stop a foreground dashboard process, press **Ctrl+C** in its launch terminal; it also resets its own session before exiting. Close the PC SSH-forwarding terminal when finished. Avoid global `mn -c`, process-name kills or deleting OVS rules: those can affect other labs and are not used here.

## Verified presenter result

See `VERIFICATION.md` and `verification/browser_workflow_pass.json`: all four actual rendered buttons were exercised in headless Firefox through installed geckodriver; first full session included Pi inference, rule confirmation, heartbeat-supported suppression, expiry, recovery and Reset; the second fresh session delivered both streams, had no rule or old prediction, and reset successfully. Screenshots retain the delivery, suppression, recovery, restart and reset views. The initial API verification exposed and fixed a port-probe restart bug; those earlier sessions/logs are retained separately.

The PC-side SSH tunnel could not be exercised from this VM. The dashboard was tested through its actual loopback HTTP endpoint and Firefox. Timing observations are single-session measurements, not a benchmark distribution. No linked LSTM detection-to-blocking result is claimed.
