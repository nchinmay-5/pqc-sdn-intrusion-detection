# Linked LSTM enforcement feasibility and supported timing audit

Generated 2026-11-27T21:27:10+05:30. Starting evidence: `/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx`. Fresh audit: `/home/vboxuser/Desktop/Quant_enc/lstm_pilot/linked_feasibility_g8bf2869`. Existing VM→Pi SSH master and frozen Pi LSTM hash were verified. This run performs read-only evidence analysis; no live baseline, mitigation workload or rule was launched after the feasibility gate failed.

The existing controlled lab sends benign UDP plus numbered TCP PQC. The Pi scores an independent recorded TCP scan delivered through SSH standard input. The switch sees no scan-IP packet or first-alert tuple in either saved ingress/victim recording (checked packet by packet). `read_packets` rejects UDP. Thus no existing stream supplies both independently labelled attack packets at the switch and the same packets to the Pi. `capture.py` accepts a scenario label for capture metadata but generates no attack workload. No suitable live TCP attack generator was identified in the accessible project sources listed in python_source_inventory.json. This is the exact missing same-traffic link, not an SSH or sudo failure.

The first scan alert contains 32 eligible packets, PCAP records 1–21 and 23–33, across 30 directional five-tuples from 192.168.181.140:54746 to 192.168.181.1. The alert reports a pair and prediction but no uniquely selected offending five-tuple or ingress. The controller requires exact source/destination IP, protocol and both ports plus configured ingress; it rejects these original scan endpoints under the existing lab policy. Literal scan tuples cannot match lab PQC endpoints/ports. The old benign UDP rule also excludes TCP PQC, but is unrelated to the LSTM alert. Excluding PQC alone does not establish causal alert-to-rule attribution.

## Archived detect run

| Metric | Result |
|---|---|
| Evidence | Archived detect trial; file replay only |
| First alert / first correct type | PORTSCAN / PORTSCAN, same VM receipt |
| Scheduled replay origin → VM alert receipt | 493.180353 ms (VM monotonic) |
| Complete-window release deadline → VM alert receipt | 477.472353 ms (VM monotonic) |
| T1 − T0 attack detection | unavailable: T0 switch observation absent |
| T3 − T1; T3 − T0; linked T3 − T2 | unavailable: no LSTM-triggered rule |
| Effective blocking relative to T0/T1 | unmeasured; no matching live receiver/attack attempts |
| Predictions / misses / wrong type | PORTSCAN 92, DOS 7; BENIGN 0; 7/99 wrong type; 12 eligible tail packets unscored |
| PQC sent / ACK / received | 80 / 80 / 80; reconnect 1; handshakes 2/2 each end (archived, separate traffic) |

## Archived mitigate run

| Metric | Result |
|---|---|
| Evidence | Archived mitigate trial; file replay only |
| First alert / first correct type | PORTSCAN / PORTSCAN, same VM receipt |
| Scheduled replay origin → VM alert receipt | 66.746611 ms (VM monotonic) |
| Complete-window release deadline → VM alert receipt | 51.038611 ms (VM monotonic) |
| T1 − T0 attack detection | unavailable: T0 switch observation absent |
| T3 − T1; T3 − T0; linked T3 − T2 | unavailable: no LSTM-triggered rule |
| Effective blocking relative to T0/T1 | unmeasured; no matching live receiver/attack attempts |
| Predictions / misses / wrong type | PORTSCAN 92, DOS 7; BENIGN 0; 7/99 wrong type; 12 eligible tail packets unscored |
| PQC sent / ACK / received | 80 / 80 / 80; reconnect 1; handshakes 2/2 each end (archived, separate traffic) |

## Interpretation and missing measurements

Both completed Pi executions first predict PORTSCAN, so first attack and first correct-type alerts coincide. The supported detection interval is **scheduled first recorded SYN replay origin → corresponding VM alert receipt**, 493.180353 and 66.746611 ms; median 279.963482 ms, range 66.746611–493.180353 ms (two saved executions of identical input). It includes the recorded 32-packet accumulation interval (15.708 ms), release scheduling, Pi processing and SSH transport. It is not T1−T0 because there is no attack ingress T0. It does not include worker startup, which precedes replay origin. Window-release→receipt values exclude the recorded accumulation interval and are separately tabulated. No Pi and VM clock epochs are subtracted.

Each replay produces 92 PORTSCAN and seven DOS labels: seven attack-type errors among 99 scenario-labelled scan windows, zero BENIGN-labelled missed windows, and 12 eligible trailing packets without a decision. Labels are inherited from the documented scan episode rather than independently assigned to every packet. The two source attempts named in summary.json failed with scope mismatch and SSH timeout; they remain excluded rather than discarded or presented as successful repeats. There are no independent linked-enforcement repeats or valid median/range for linked latency.

Candidate continuation is enumerated in each run's candidate_continuation.json. One tuple (destination 139) has a second packet after the first window; use its recorded timestamp and the particular VM alert receipt before assuming it continues after detection. These are scheduled recording positions, not switch sender/receiver observations. Even a tuple with a later scheduled packet would not repair the absent ingress mapping, rule trigger or matching receiver evidence. Effective-blocking latency is **unmeasured**; no actual post-alert targeted attack connection was exercised at the switch/receiver.

T0 is unavailable; T1 is retained as VM alert receipt for recorded input; linked T2 and T3 are unavailable. Therefore T1−T0, T3−T1, T3−T0 and linked T3−T2 are unavailable, and no effective-blocking time range relative to T0 or T1 can be claimed. Normalized per-run events.jsonl logs preserve packet indices, input hash, class and alert receipt under an audit trial ID. Any controller/UDP events are explicitly marked UNLINKED, with original source trial references. Sharing a trial label does not create a causal relationship.

The previous 4.562976 ms request→barrier result remains valid only for its manually scheduled benign UDP rule. That manual request preceded the scan VM alert receipt by 2,080.486765 ms, directly demonstrating that it was not triggered by this alert. The first-packet tuple (destination 443) has no further recorded packet at all; selecting it would leave effective blocking unmeasured even if a rule were installed. The destination-139 tuple has one later packet (PCAP record 1099), but the model does not justify selecting that tuple as the unique offender. The new event logs retain that provenance without adding it to replay detection. In that prior mitigation trial, benign UDP 10.77.0.12:41000→10.77.0.20:8080 on switch ingress 2 had attempts 34–72 suppressed (0/39), with 34/34 before and 77/77 after expiry; the control stream delivered 150/150. No scan traversed that switch, so continued attack traffic outside the rule is unavailable as a live observation. The replay still processed all 99 windows because the unrelated UDP rule cannot censor the file. Both historical runs delivered/ACKed all 80 PQC readings with two successful handshakes and one reconnect, as retained here. Those continuity results do not demonstrate PQC continuity under a linked LSTM block.

To enable the requested experiment, an existing or newly specified independently labelled TCP lab workload must provide continuing target attempts and ground-truth ingress timestamps, with those exact captured packets fed to the Pi and packet IDs retained. A deterministic, justified selection of the alerted directional connection/ingress must exclude PQC, then actual VM receipt of that alert must trigger the signed request. Only that configuration can supply T0–T3 and receiver-supported onset/expiry bounds. No such integration was silently invented in this audit.

**Traffic blocked in this audit: none; the previously blocked stream was controlled benign UDP, not the LSTM-scored scan.**
