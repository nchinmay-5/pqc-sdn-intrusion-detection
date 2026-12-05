# Physical Pi IDS deployment status

The live Mininet comparison, receiver-side blocking and expiry test, and
five-second feature-window comparison are documented in
[the live results](validation/LIVE_RESULTS.md). The corresponding
[measurements](validation/live_results.json) include Pi timing, queue depth,
capture counters, RTT and receiver delivery. The historical deployment checks
below describe the earlier replay milestone.

To repeat the experiment with an authenticated Pi SSH control connection, run
the following from the project directory. Each mode creates an isolated switch,
saves a new directory of raw logs, and tears down its own network.

```bash
sudo /usr/bin/python3 sdn_lab/live_trial.py probe disabled detect mitigate health
sudo /usr/bin/python3 sdn_lab/write_trial_report.py
```

The report includes every completed trial in the validation directory. Each
new run adds observations to subsequent reports.

SSH to `chinmay@10.54.124.253` succeeded. Hostname is `pi-pqc-new`, architecture
`aarch64`, Debian 13, Python 3.13.5, approximately 905 MiB RAM.

The previously reported `/home/chinmay/ids/models` and `ids/venv` did not exist
when checked. No checkpoint or reference verification script was found under
the inspected home/media/mount locations. This does not establish why they
were missing. The VM's preserved checkpoint was copied into a new deployment:

* Pi model: `/home/chinmay/ids/sdn_lab/best_model.joblib`
* Pi worker: `/home/chinmay/ids/sdn_lab/pi_agent.py`
* Pi environment: `/home/chinmay/ids/venv`
* Pi extractor: `/home/chinmay/ids/sdn_lab/bundle`
* Pi retained inputs, features, logs and results: `/home/chinmay/ids/sdn_lab/runs`

Java 21 headless was installed. The environment's eleven inference packages
match the VM versions in `requirements-pi.txt`; `pip check` passed.
The VM datasets and checkpoint were not modified. Both model copies have SHA256:

`b9ce050cef5abdab024fe049a35f9bc485506ddccfe36d61192b0f731f9312bb`

## Verified on the physical Pi

The native-free Java decoder uses the original CICFlowMeter JAR's flow lifecycle
and feature calculations. The bundle contains original Java JARs, with no native
shared libraries. Extraction succeeded with `java.library.path=/nonexistent`.

| Preserved capture | Supported flows | Attack predictions | All 20 features exact | Predictions match VM |
|---|---:|---:|---|---|
| Plaintext Pico 008 | 270 | 0 | Yes | Yes |
| Port scan Pi 009 | 2,974 | 2,974 | Yes | Yes |
| Benign PQC Pi 001 | 243 | 0 | Yes | Yes |

Maximum absolute probability difference was `1.1102230246251565e-16`.
Feature comparison includes duplicate vectors and requires exact numeric
equality; probability comparison tolerates floating-point rounding only.
The same model instance handled all three requests on the Pi.
Raw evidence: `validation/pi_replay_xt0q91ip/report.json` and per-capture results.

The scope is **full Ethernet IPv4 TCP/UDP packets**. Original plaintext and scan
CSVs each contain one extra protocol-0 row, excluded from this comparison.
The old reader can interpret unhandled Ethernet frames as IP through its VPN
fallback. The candidate skips non-IP frames. Thus 270/271 and 2974/2975 are
explicit scope differences, not full-file row-count parity. The original native
reproduction results remain separate and unchanged. Fragments, truncated
packets, IPv6 and other link types require separate validation; unsupported
fragments/truncation fail the worker rather than silently produce features.

Observed extraction / batched inference durations on Pi were approximately
3.99 / 0.95 seconds (plaintext), 4.78 / 6.10 seconds (scan), and 2.58 / 0.49 seconds
(PQC). These are one offline run, not latency percentiles or live-load capacity.
SSH roundtrip also includes PCAP transfer, response CSV transfer and serialization.
No claim of sustained five-second processing follows from these measurements.

## Prepared and checked

`monitor.py` captures continuous VM packet data into five-second windows and
sends them over authenticated SSH to a persistent Pi extraction/inference worker.
It reuses `realtime_ids.live_windows`; its pending queue is limited to eight
windows and fails with retained captures on overflow. SSH traffic is excluded
from capture. Model preprocessing remains: ordered numeric features, infinities
to missing values, negative values clipped to zero, then saved fitted pipeline.
Decisions use the original probability argmax, with BENIGN winning ties.
Inference batches contain at most 128 rows; no estimator or threshold changed.

The monitor's actual SSH/worker path passed a PQC replay:
`validation/pi_monitor_1q9zb697/summary.json` (243 flows, zero alerts).
This check did not exercise a live network interface. To repeat it from the VM:

```bash
cd /home/vboxuser/Desktop/Quant_enc
o5/eval-env/bin/python sdn_lab/monitor.py --pcap captures/benign_pqc/benign_pqc_pi_001.pcap
```

The tools currently use an authenticated SSH control connection at
`/tmp/ids-pi-control2`. After it expires, establish it interactively before running:

```bash
ssh -M -N -f -o ControlPersist=600 -o ControlPath=/tmp/ids-pi-control2 -o UserKnownHostsFile=/tmp/ids-pi-known-hosts chinmay@10.54.124.253
```

No login password was saved in code or configuration.

`controller.py` adds HMAC-authenticated requests, an exact client-to-victim
five-tuple drop rule, ingress-port restriction, maximum 30-second expiry,
idempotent mitigation request IDs, barriers, error logs and run-cookie cleanup.
`check_controller_api.py` passed real Ryu HTTP checks for signed status, malformed
requests, invalid signatures, management-address and SSH exclusions, and refusal
when the switch is disconnected. Evidence:
`validation/controller_api_9hchahyw/report.json`.
These checks do **not** verify OpenFlow enforcement. During the replay milestone the monitor ran in detection-only mode. The live
launcher now enables signed Pi requests for the mitigation and health trials.

## Work pending at the earlier replay milestone

1. Obtain VM administrator execution for the isolated Mininet/OVS lab and live
   capture (`sudo -n true` currently reports a password is required).
2. Implement and verify an isolated lab topology, ingress mirror, controlled
   benign/scan/bounded-DoS workloads, independent victim capture and truth logs.
3. Exercise live VM capture -> Pi extraction/inference with queue, capture-loss,
   transport, CPU/RAM and storage measurements. Validate five-second splitting
   against whole-flow extraction; singleton coverage and segmentation can change.
4. Connect signed Pi decisions to the controller. Verify drop counters AND
   victim delivery, benign continuity, expiry, replay handling and cleanup.
5. Run IDS-disabled, detection-only and mitigation modes, then independent
   repeats. Evaluate detection quality from detection-only runs to avoid
   mitigation censoring. Include failures and missed attacks. Use VM monotonic
   observations for cross-device latency, retaining any observation uncertainty.

At completion of these checks the Pi had about **280 MiB free disk space**.
The worker refuses additional windows before consuming its 128 MiB reserve.
It retains raw evidence; extended experiments need additional storage or an
explicit retention/export plan. Existing records have not been deleted.

The live results linked above supersede this historical checklist. Malicious PQC remains untested.
