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
