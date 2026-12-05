| Evidence | Alert window | Full relevant replay | Interpretation |
|---|---:|---:|---|
| Eligible packet scope | 32/32 | 3180/3183 | SSH packets excluded before sequence construction |
| Distinct directional five-tuples | 30 in 32 packets | See candidate_rule_coverage.csv | All scanner → target; 32-packet alert crosses ports |
| Candidate from first packet, TCP 54746 → 443 | 1/32 | 1/3183 | Header matches conditional on ingress; no rule was installed |
| Any one observed candidate | 1–2/32 | 1–2/3183 | No uniquely selected tuple |
| Literal candidate rules versus live PQC | unavailable for simultaneous trial | 0/276 PQC; 0/336 PQC+health | Archived scan IPs differ; original addresses rejected by lab policy |
| Switch ingress and alert→rule mapping | unavailable | unavailable | Cannot claim exact switch coverage or linked latency |
