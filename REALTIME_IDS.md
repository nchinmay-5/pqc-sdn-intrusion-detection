# Live IDS

`realtime_ids.py` connects continuous full-packet Ethernet capture, the verified CICFlowMeter 4.0 CLI, and the frozen binary model. One fitted pipeline is loaded for the run. Each nonempty five-second capture window is extracted and scored while capture continues into the next window.

Run a one-minute live session in the Ubuntu VM terminal. Ubuntu will request your sudo password.

```bash
sudo /home/vboxuser/Desktop/Quant_enc/o5/eval-env/bin/python -B /home/vboxuser/Desktop/Quant_enc/realtime_ids.py --iface enp0s3 --duration 60
```

The program prints the new results directory and a flow/alert count for each window. `--duration 0` runs until Ctrl+C. `--host ADDRESS` restricts capture to the chosen host. The default filter includes IPv4 TCP and UDP and excludes SSH, following the existing capture workflow. `--include-ssh` includes SSH. The interface must see the monitored traffic, such as traffic to or from this VM or traffic delivered through a switch mirror.

The run directory contains the following outputs.

- `alerts.jsonl` contains attack predictions, endpoint information, and model probabilities.
- `predictions.jsonl` contains every scored flow.
- `captures/` retains complete packet records for each live window.
- `batch_*/` contains the CICFlowMeter output, the 20 model features, logs, and extraction/inference timings.
- `summary.json` records run status, counts, capture statistics, and checkpoint verification. `capture.log` records tcpdump diagnostics and kernel drop counts.

The model uses the supplied feature order, fitted imputation and preprocessing, and probability argmax decision. Exact probability ties resolve to BENIGN. Endpoint addresses appear in event records and are excluded from model inputs. Captures and outputs are created in a fresh run directory. The program verifies the checkpoint checksum after the run.

Continuous capture and inference use separate execution paths. If inference accumulates eight pending windows, the run stops with an explicit error and retains the captured files. Worker failures are checked during capture, including idle periods. Normal duration expiry and Ctrl+C stop the capture process, drain its packet stream, and process the final complete window.

## Timing and feature limitations

The default window is five seconds. Alerts become available after a window closes and extraction/inference completes. Replay processing measured approximately 2.2–3.4 seconds per capture on this VM. Live throughput and latency still need measurement with the intended devices and traffic rate.

Windows create new flow boundaries. A connection spanning windows is represented by separate flow segments, and the extractor filters unfinished singleton flows at the end of each window. The model's accuracy on these segments needs validation with live labeled traffic. The completed replay verifies the original complete-capture calculations.

## Verification completed

Replay run `realtime_runs/run_jauym7u5` processed all three captures through the actual extractor and frozen model.

| Capture | Flows | Attack predictions |
| --- | ---: | ---: |
| Benign plaintext Pico | 271 | 1 |
| Port scan | 2,975 | 2,975 |
| Benign PQC | 243 | 0 |

Every exported value matched the verified extraction across all 20 features. The checkpoint hash was unchanged. Controlled packet-stream tests also verified window rotation, packet order, idle capture, signal-handler restoration, shutdown draining, and packet-count agreement. A windowed end-to-end stream run is saved at `realtime_runs/run_pqe9d9wt`.

The direct live test in `realtime_runs/run_333tudqw` failed because the current VM user lacks packet-capture privileges. Actual interface capture therefore remains to be verified using the sudo command above.

Replay existing captures without capture privileges with the following command.

```bash
/home/vboxuser/Desktop/Quant_enc/o5/eval-env/bin/python -B /home/vboxuser/Desktop/Quant_enc/realtime_ids.py --pcap /home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_008.pcap /home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_009.pcap /home/vboxuser/Desktop/Quant_enc/captures/benign_pqc/benign_pqc_pi_001.pcap
```

The current integration produces IDS alerts. Controller consumption of these alerts and automatic host-agent/PQC actions are a subsequent integration step.
