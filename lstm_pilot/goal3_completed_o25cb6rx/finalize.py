from pathlib import Path
import json,hashlib,re,csv
from datetime import datetime
from zoneinfo import ZoneInfo
R=Path(__file__).resolve().parent;ROOT=R.parents[1];OLD=ROOT/'lstm_pilot/goals_2_3_1_0meqsw5u'
d=json.loads((R/'results.json').read_text());m=d['mitigate'];b=d['detect'];u=m['udp']['10.77.0.12']
def link(p,label=None):return f'[{label or Path(p).name}]({p})'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
now=datetime.now(ZoneInfo('Asia/Kolkata')).isoformat(timespec='seconds')
section=f'''## Goal 3 — Completed controlled enforcement and matched PQC trials

**E18, completed follow-up {now}.** The initial access failure in {link(OLD/'goal3_preflight.json')} was resolved with user-authorized SSH and sudo authentication. Fresh evidence is in {link(R)}. Existing controller, numbered UDP workload, telemetry/KEM/AES-GCM helpers and frozen LSTM were reused. No original artifacts were changed. The Pi's older worker hardcoded lab IPs; the existing parameterized VM worker was deployed as a fresh Pi file `/home/chinmay/ids/lstm_pilot/goal3_stream_worker_o25cb6rx.py`. Its source hash is `{digest(ROOT/'lstm_pilot/stream_worker.py')}`; no training/threshold changes.

Both completed trials use an isolated VM Mininet/OVS switch with client .11 on ingress 1, client .12 on ingress 2 and victim .20 on port 3. The VM runs PQC client/server; physical Pi runs independent LSTM file replay over SSH. The controller runs in both trials. In detection-only mode no rule is requested. In mitigation mode a signed manual controlled-rule request drops only IPv4 UDP 10.77.0.12:41000 → 10.77.0.20:8080 on ingress 2, priority 200, hard timeout eight seconds. This rule is independent of the LSTM alert. Request is scheduled seven seconds after workload launch. Two benign UDP clients each continue attempts 0–149 at nominal 5/s across activation and expiry. Matched PQC payloads are readings 0–79 at nominal 4/s, with a reconnect/new ML-KEM-512 handshake between 39 and 40; actual timestamps are retained, so nominal rate is not claimed as zero-jitter pacing.

| Completed trial | PQC sent / ACK / received / missing | KEM successes / attempts, client; receiver | Reconnects | UDP target / control delivery | Pi replay first SYN origin → correct alert, VM monotonic ms |
|---|---|---|---:|---|---:|
| Detection only | 80 / 80 / 80 / 0 | 2/2; 2/2 | 1 | 150/150; 150/150 | {b['pi_replay']['first_portscan_seconds']*1000:.6f} |
| Controlled mitigation | 80 / 80 / 80 / 0 | 2/2; 2/2 | 1 | 111/150; 150/150 | {m['pi_replay']['first_portscan_seconds']*1000:.6f} |

The two independent Pi replays reuse the same canonical `syn_session.pcap` through symlinks, not extra recordings. Each has 3,180 eligible packets, 99 decisions, 12 trailing eligible packets, and 92 PORTSCAN / 7 DOS. The VM replay onset is a scheduled origin for recorded packet timestamps, not a live switch packet. Each replay's `schedule.jsonl`, `decisions.jsonl`, `results.json` and `ready.json` retain exact monotonic release/receipt endpoints. The first replay's longer onset-to-alert is an observed single-run difference, not an enforcement penalty or a stable performance percentile.

**Enforcement timing (all VM monotonic ns).** Signed request begins at {m['request_vm_ns']}; controller submission is {m['rule']['submitted_vm_ns']}; switch barrier confirmation is {m['barrier_confirmed_vm_ns']}. Thus **rule request → switch confirmation = {m['request_to_confirmation_ms']:.6f} ms**, including signing/HTTP/controller scheduling and OpenFlow; controller submission → confirmation = {m['controller_submit_to_confirmation_ms']:.6f} ms. Rule removal at {m['flow_removed']['vm_monotonic_ns']} reports reason 1 (hard-timeout expiry), 41 matching switch packets / 1,804 bytes. A barrier confirms preceding switch operations; receiver suppression independently validates forwarding effect.

**Receiver observations.** Target attempts 0–33 reached the receiver (34/34 before confirmation); 34–72 were absent (0/39 between confirmation and removal); 73–149 arrived (77/77 after removal). All 150 control attempts arrived. Per-attempt send timestamps, RTT/timeout outcome and receiver-supported delivery are in both `attempts_*.csv` files and original logs. The 41 switch matches differ from 39 missing application numbers; they are different observation points/counters and are not treated as interchangeable.

The sampled onset transition is between last successful target receive at {u['sampled_onset_bracket_vm_ns'][0]} and the next sender attempt after its first failed attempt at {u['sampled_onset_bracket_vm_ns'][1]} (width {(u['sampled_onset_bracket_vm_ns'][1]-u['sampled_onset_bracket_vm_ns'][0])/1e6:.3f} ms). First missing attempt 34 began at {u['first_missing_attempt_ns']}. The sampled recovery transition spans the last missing attempt 72's send at {u['sampled_recovery_bracket_vm_ns'][0]} to restored attempt 73's receive at {u['sampled_recovery_bracket_vm_ns'][1]} (width {(u['sampled_recovery_bracket_vm_ns'][1]-u['sampled_recovery_bracket_vm_ns'][0])/1e6:.3f} ms). These are packet-sampling brackets supported by complete receiver logs and an uninterrupted control stream, not exact physical switch transition timestamps or a bound that excludes all possible unrelated packet loss. The nominal 200 ms probe spacing and sender timeout/scheduling limit temporal resolution.

**PQC continuity and false blocks.** The mitigation reconnect occurred at VM monotonic {m['pqc']['connection_vm_ns'][1]}, between confirmation and expiry. Both ends recorded both handshakes and two telemetry connections; every reading 0–79 is sent, ACKed and receiver-verified in both trials. Missing readings and observed unintended PQC/control blocks are zero. Deliberate suppression of the selected benign stream is a controlled test, not a model-detected attack or a classifier false positive. No claim about malicious PQC or high-rate resilience follows.

**Switch traversal, captures and cleanup.** `switch_ports.txt` and `topology.json` document ingress 2. The target tuple is observed 147 times in each trial's switch-ingress PCAP; victim PCAP contains 147 target packets in detection-only and 108 in mitigation. The final three target attempts (147–149) are absent from each PCAP, although receiver logs confirm delivery. Payload-level comparison in `capture_number_audit.json` locates this capture-tail gap; capture shutdown did not drain every filter-observed packet. No captured-packet completeness claim is made: authoritative numbered delivery uses the complete sender/receiver logs. Capture diagnostics are retained. `flows_active.txt` contains the scoped priority-200 drop, `flows_after_expiry.txt` and `flows_after_cleanup.txt` have no priority-200 rule, and signed cleanup is logged. The receiver's 77 post-expiry successes verify restored delivery. Per-run completion records and teardown show cleanup of the newly created network. Capture timing does not turn the file-replay LSTM alert into a linked live alert.

**Failed attempts retained.** `detect_failed_worker_scope` completed traffic but scored no scan packets because the initial Pi worker ignored pair arguments. `mitigate_failed_ssh_expiry` completed traffic and rule expiry but its independent replay timed out when the ten-minute SSH control session expired. Both remain indexed and are excluded from the matched completed-pair results. The mitigation repeat used a longer-lived SSH master. They are not silently counted as independent successful repetitions.

**Status and remaining scope.** Goal 3 is complete for the permitted **controlled-enforcement branch**, with one completed matched pair. **LSTM detection-to-blocking latency remains unmeasured**, because Pi replay alerts and controlled rules concern different traffic. Establishing linked LSTM enforcement would additionally require a justified connection/direction/ingress attribution and observation of that same traffic crossing the switch; Goal 2 did not establish that mapping. No further work is required for the controlled branch. Interactive demo, dashboard and paper edits remain deferred.

'''
report=(OLD/'CONSOLIDATED_REPORT.md').read_text()
report=re.sub(r'Generated .*?\n',f'Updated {now} (Asia/Kolkata). Initial consolidation: {link(OLD/"CONSOLIDATED_REPORT.md")}. New evidence: {link(R)}.\n',report,count=1)
report=report.replace('Goal 3 is incomplete: the existing SSH session is unavailable, sudo requires a password, and the OVS database rejects this user\'s access. No new live trial ran.','Goal 3 is now complete for controlled enforcement after restoring authorized SSH/sudo access; the completed matched pair and retained failed attempts are detailed below.')
report=report.replace('Historical observations below are not presented as new trials.','Historical observations remain labelled; E18 contains the new trials.')
a=report.index('## Goal 3 — New trial status and exact remaining work');z=report.index('## Verification and inaccessible evidence',a)
report=report[:a]+section+report[z:]
report=report.replace('No existing frozen models, captures, logs or reports were overwritten.','No existing frozen models, captures, logs or reports were overwritten. The initial consolidation remains unchanged; this report supersedes its Goal 3 access-blocked status.')
report=report.replace('Pi-side `/home/chinmay/ids/lstm_pilot` and `/home/chinmay/ids/sdn_lab/runs` remain remote-unverified.','Pi LSTM access was restored and its inference runtime exercised in E18; historical Pi RF run contents were not reaudited.')
oldrow='| This run: matched Goal 3 trials | unavailable; prerequisite checks only | Rule request → confirmation unavailable; receiver suppression/activation interval unavailable; no rules submitted | New PQC sent/ACK/missing, reconnects and false blocks unavailable |'
newrow=f'| New matched Goal 3 controlled trials | Pi file replay onset → alert: {b["pi_replay"]["first_portscan_seconds"]*1000:.3f}/{m["pi_replay"]["first_portscan_seconds"]*1000:.3f} ms, VM monotonic | Rule request → barrier {m["request_to_confirmation_ms"]:.6f} ms; target before/during/after 34/34, 0/39, 77/77 | Each trial 80 sent/80 ACK/80 received; 0 missing; handshakes 2/2 each end; reconnect 1; no unintended blocks |'
report=report.replace(oldrow,newrow).replace(str(OLD/'EVIDENCE_INDEX.md'),str(R/'EVIDENCE_INDEX.md'))
(R/'CONSOLIDATED_REPORT.md').write_text(report)
previous=(OLD/'EVIDENCE_INDEX.md').read_text()
intro=f'''# Updated evidence index — completed Goal 3

Updated {now}. Latest report: {link(R/'CONSOLIDATED_REPORT.md')}. Fresh run: {link(R)}. Initial consolidated inventory and historical evidence remain below unchanged as an **initial-run snapshot**, including its then-current access restrictions. The new completed results supersede its Goal 3 access-blocked status. Pi access is now restored; historical RF root-owned directories have not been reaudited. See the latest report for current conclusions.

New canonical recordings: `detect/victim.pcap`, `detect/target_ingress.pcap`, `mitigate/victim.pcap`, `mitigate/target_ingress.pcap` are two live trials at two observation points, not four independent workloads. Failed-attempt captures are retained but excluded. Each `pi_replay/syn_session.pcap` is a symlink to the same preserved 3,183-packet scan recording already indexed below, never an independent recording. Pi decisions/timings are new replays. The parameterized worker source is the existing VM `lstm_pilot/stream_worker.py`, SHA256 `{digest(ROOT/'lstm_pilot/stream_worker.py')}`; Pi copy has a new filename and the original worker was preserved. Model digest is verified in each worker ready record. No passwords or signing secrets are stored in evidence; temporary signing files were removed.

## New run inventory

| Artifact | Bytes | SHA256 | Status |
|---|---:|---|---|
'''
rows=[]
for p in sorted(R.rglob('*')):
 if not p.is_file() or p.name in ['EVIDENCE_INDEX.md','new_evidence.sha256','verification.json','new_inventory.csv']:continue
 rows.append(dict(path=str(p),bytes=p.stat().st_size,sha256=digest(p),status='reused recording symlink' if p.is_symlink() else 'new retained artifact; failed attempts excluded where named'))
for row in rows:intro+=f'| {link(row["path"],str(Path(row["path"]).relative_to(R)))} | {row["bytes"]} | `{row["sha256"]}` | {row["status"]} |\n'
with (R/'new_inventory.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(R/'EVIDENCE_INDEX.md').write_text(intro+'\n## Initial consolidated evidence inventory (historical snapshot)\n\n'+previous)
missing=[x for body in [report,intro,previous] for x in re.findall(r'\]\((/[^)]+)\)',body) if not Path(x).exists()];assert not missing,missing
assert m['expired_rule_absent'] and m['cleanup_rule_absent']
assert m['pqc']['missing']==b['pqc']['missing']==[]
assert m['barrier_confirmed_vm_ns']<m['pqc']['connection_vm_ns'][1]<m['flow_removed']['vm_monotonic_ns']
assert 'priority=200' in (R/'mitigate/flows_active.txt').read_text()
v=dict(goals={'2':'complete; attribution ambiguous for a single rule','3':'complete controlled branch; linked LSTM detection-to-blocking unmeasured','1':'updated consolidation complete'},request_to_barrier_ms=m['request_to_confirmation_ms'],matched_trials=2,failed_attempts_retained=2,pqc_delivered_per_trial=80,pqc_missing_per_trial=0,blocked_target_numbers=u['missing'],root_ownership_restored=True,local_links_missing=missing,cleanup_verified=True,capture_completeness_limitation='final target attempts 147–149 missing from PCAPs; full receiver logs retained',new_artifacts=len(rows))
(R/'verification.json').write_text(json.dumps(v,indent=2)+'\n')
manifest=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name!='new_evidence.sha256':manifest.append(f'{digest(p)}  {p.relative_to(R)}')
(R/'new_evidence.sha256').write_text('\n'.join(manifest)+'\n')
print(json.dumps(v,indent=2))
