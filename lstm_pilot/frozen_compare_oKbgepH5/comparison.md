| Recording | Model | Scored windows | Unscored packets | False alerts | Scan detected | First attack / correct type (trace) |
|---|---|---:|---:|---:|---|---|
| PQC + health | LSTM | 10 | 16 | 0 | — | — / — |
| PQC + health | GRU | 10 | 16 | 0 | — | — / — |
| PQC + health | CNN | 10 | 16 | 0 | — | — / — |
| PQC + health | Random Forest | 5 | 10 | 25 | — | — / — |
| Independent SYN scan | LSTM | 99 | 15 | — | PORTSCAN | PORTSCAN 0.016 s / 0.016 s |
| Independent SYN scan | GRU | 99 | 15 | — | PORTSCAN | DOS 0.016 s / 5.082 s |
| Independent SYN scan | CNN | 99 | 15 | — | PORTSCAN | PORTSCAN 0.016 s / 0.016 s |
| Independent SYN scan | Random Forest | 2 | 3133 | — | ATTACK | ATTACK 5.000 s / — |

Blocking disabled: local capture files only; no network injection or RF policy requests.

RF scores flow rows inside complete five-second capture-time windows anchored at the first packet; packets absent from emitted flows and the incomplete final window are unscored. RF false alerts count flow rows.

The temporal models score complete 32-packet windows of the dominant IP pair. Their unscored totals include excluded packets and the trailing incomplete window.

Trace time is from the first labelled outbound SYN to the last required packet or RF window close; separate VM processing times and the physical Pi replay measurement are in results.json.
