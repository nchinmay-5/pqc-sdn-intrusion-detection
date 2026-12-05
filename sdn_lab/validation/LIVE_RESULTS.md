# Live Pi IDS results

Two isolated Mininet clients each sent five numbered UDP echo requests per second for 30 seconds. Both streams were benign. The receiver recorded sequence numbers. Each trial started a fresh switch and controller. The Pi kept the frozen model loaded across five-second windows within each monitored trial.

| Mode | Runs | Received / sent | Scored flow windows | Alerts | Median window close to VM response |
|---|---:|---:|---:|---:|---:|
| disabled | 3 | 900 / 900 | 0 | 0 | — |
| detect | 3 | 900 / 900 | 42 | 0 | 1.91 s |
| mitigate | 3 | 900 / 900 | 42 | 0 | 1.91 s |

The independent signed rule probe used an eight-second expiry.
The receiver recorded 0 matching datagrams and 39 control datagrams between barrier confirmation and the rule removal notification. It received 78 matching datagrams after removal. The switch reported 41 rule matches. Receiver and switch counts are independent observations.

## Five-second window experiment

Windows were aligned to the first captured packet, using packet timestamps. Whole-capture and windowed flow counts differ because the extractor closes flows at each file boundary.

| Capture | Whole flows / alerts | Five-second flows / alerts |
|---|---:|---:|
| plaintext | 270 / 0 | 278 / 4 |
| portscan | 2974 / 2974 | 2974 / 2974 |
| pqc | 243 / 0 | 254 / 4 |

Using capture labels for emitted flow windows, TP=2974, FN=0, FP=8, TN=524. Accuracy 99.77%, macro-F1 0.9955, attack recall 100.00%, benign false-positive rate 1.50%. These are three recorded captures, and capture labels can include background traffic. Training overlap is unknown.

Live attack recall, time from an actual attack to effective blocking, denial-of-service response, malicious PQC and performance at high traffic rates remain unmeasured. Live Python CPU time and peak memory cover the worker process. Java and system-wide CPU use require separate measurements. The JSON includes per-trial delivery, RTT, payload throughput, capture counters, queue depth and Pi processing times.

## Pi processing and capture

detect: 21 nonempty windows, peak 1 pending including the window being processed. Median Pi extraction 1.53 s, median inference 0.24 s. Peak Python RSS 154.9 MiB. Kernel drop readings per run: [0, 0, 0].
mitigate: 21 nonempty windows, peak 1 pending including the window being processed. Median Pi extraction 1.52 s, median inference 0.24 s. Peak Python RSS 155.0 MiB. Kernel drop readings per run: [0, 0, 0].
Across 259 one-second Pi samples, median CPU time in user and kernel mode was 5% and peak was 55%. Samples span multiple trials and intervening idle time. Raw CPU and memory observations are in pi_vmstat.txt.

## Archived DoS capture

The frozen model flagged 170600 of 170875 previously extracted TCP/UDP flows from attack_dos_pi_002.pcap_Flow.csv. Treating every flow as attack based on the capture label gives 275 misses. This is a passive whole-capture feature test on the VM.

## Single-service health check

The client checked one closed TCP service 30 times. The victim captured 7 SYN packets. The Pi submitted 6 signed decisions for this service. Any ATTACK classification on this benign health check is a false positive.
The first submission arrived 6.58 seconds after the first attempt. During the next seven seconds after switch confirmation the client attempted 7 connections and the victim recorded 0 SYN packets.
