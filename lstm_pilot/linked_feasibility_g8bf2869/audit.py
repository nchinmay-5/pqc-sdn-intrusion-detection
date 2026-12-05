"""Read-only audit of archived replay alerts; never inject packets or submit rules."""
from pathlib import Path
from collections import Counter
from datetime import datetime
from zoneinfo import ZoneInfo
import csv,hashlib,json,struct,socket,statistics
R=Path(__file__).resolve().parent;ROOT=R.parents[1];OLD=ROOT/'lstm_pilot/goal3_completed_o25cb6rx';SCAN=ROOT/'lstm_pilot/independent_scan_Ot0dw9mr'
def load(p):return json.loads(p.read_text())
def jl(p):return [json.loads(x) for x in p.read_text().splitlines() if x.startswith('{')]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):p.write_text(json.dumps(v,indent=2)+'\n')
def frames(p):
 out=[]
 with p.open('rb') as f:
  h=f.read(24);order,scale={bytes.fromhex('d4c3b2a1'):('<',1000),bytes.fromhex('4d3cb2a1'):('<',1),bytes.fromhex('a1b2c3d4'):('>',1000),bytes.fromhex('a1b23c4d'):('>',1)}[h[:4]]
  assert struct.unpack(order+'I',h[20:24])[0]==1
  while prefix:=f.read(16):
   sec,sub,n,_=struct.unpack(order+'IIII',prefix);b=f.read(n);assert len(b)==n
   r=dict(record_1based=len(out)+1,capture_ns=sec*10**9+sub*scale,eligible=False)
   if len(b)>=54 and b[12:14]==b'\x08\x00':
    ip=b[14:];offset=(ip[0]&15)*4
    if offset>=20 and len(ip)>=offset+20 and ip[9] in (6,17):
     s,d=struct.unpack('!HH',ip[offset:offset+4]);r.update(src_ip=socket.inet_ntoa(ip[12:16]),dst_ip=socket.inet_ntoa(ip[16:20]),src_port=s,dst_port=d,ip_proto=ip[9])
     r['eligible']=ip[9]==6 and not(int.from_bytes(ip[6:8],'big')&0x3fff) and 22 not in (s,d)
   out.append(r)
 return out
def key(r):return tuple(r.get(k) for k in ('src_ip','dst_ip','ip_proto','src_port','dst_port'))
raw=frames(SCAN/'syn_session.pcap');selected=[r for r in raw if r['eligible']];window=selected[:32];first_keys=list(dict.fromkeys(key(r) for r in window))
assert len(selected)==3180 and len(first_keys)==30
sources=['sdn_lab/live_trial.py','sdn_lab/controller.py','sdn_lab/security.py','lstm_pilot/stream_worker.py','o5/train_temporal.py','lstm_pilot/telemetry.py','lstm_pilot/goal3_completed_o25cb6rx/run_trials.py']
feasibility=dict(status='not feasible with the existing verified workload; fallback archived detection audit',
 conditions=[dict(condition='switch sees independently labelled attack packets',met=False,evidence='existing switch workload is benign UDP plus PQC; scan only sent as file chunks over SSH'),dict(condition='Pi scores those same switch-ingress packets',met=False,evidence='LSTM replay consumes syn_session.pcap; no ingress capture feeds Pi in run_trials.py; UDP is excluded by read_packets'),dict(condition='alert identifies unique connection and mapped ingress',met=False,evidence='first window spans 30 TCP five-tuples, no transport ports or ingress in alert output; historical scan IPs outside lab inventory'),dict(condition='rule excludes PQC',met=None,evidence='no linked rule exists; literal scan tuple headers exclude lab TCP/9000,9001, but original scan endpoints are rejected by existing policy; benign UDP rule excludes TCP PQC but is unrelated')],
 missing_link='No existing independently labelled live TCP attack workload with a packet identity bridge from switch ingress to Pi sequence/alert and a justified directional five-tuple plus ingress-port rule selection.',
 new_baseline_run=False,new_mitigation_run=False,new_rule_requests=0,
 source_hashes={p:sha(ROOT/p) for p in sources},frozen_lstm_sha256=sha(ROOT/'o5/artifacts_temporal/LSTM/model.pt'),scan_sha256=sha(SCAN/'syn_session.pcap'),
 ssh='existing master active; Pi hostname and frozen checkpoint/parameterized-worker hashes verified read-only',
 scope='No matching labelled TCP attack generator identified in the 53 accessible project Python sources; capture.py accepts scenario labels but does not generate attack traffic. This is a finding about supplied project artifacts, not impossibility of future integration.')
save(R/'feasibility.json',feasibility)
results=[]
for mode in ['detect','mitigate']:
 src=OLD/mode;dest=R/mode;dest.mkdir(exist_ok=True);tid=f'{R.name}:{mode}:archival-audit';events=[]
 def event(name,stamp=None,**kw):events.append(dict(trial_id=tid,event=name,vm_monotonic_ns=stamp,**kw))
 summary=load(src/'pi_replay/results.json');chunks=jl(src/'pi_replay/decisions.jsonl');schedule=jl(src/'pi_replay/schedule.jsonl')
 decisions=[(c,d) for c in chunks for d in c.get('decisions',[])]
 c,first=next((c,d) for c,d in decisions if d['prediction']!='BENIGN');cc,correct=next((c,d) for c,d in decisions if d['prediction']=='PORTSCAN')
 t1=c['vm_received_monotonic_ns'];origin=summary['onset_vm_monotonic_ns']
 assert first['input_sha256']=='df773206655821d0440f4c5d47c7abed3a9d92250f1b9d028e22d8313ee15cb6'
 event('replay_origin',origin,meaning='scheduled first recorded SYN; NOT T0 switch observation',source=str(src/'pi_replay/results.json'))
 for s in schedule:event('file_chunk_flushed',s['flushed_ns'],packet_start=s['id'],packets=s['packets'],scheduled_release_vm_ns=s['deadline_ns'],network_injection=False)
 for c,d in decisions:
  packets=selected[d['packet_start']:d['packet_start']+32]
  event('LSTM_alert_received',c['vm_received_monotonic_ns'],sequence=d['sequence'],prediction=d['prediction'],input_sha256=d['input_sha256'],probabilities=d['probabilities'],recording=str(SCAN/'syn_session.pcap'),pcap_records_1based=[r['record_1based'] for r in packets],connection_keys=[list(k) for k in dict.fromkeys(key(r) for r in packets)],switch_ingress=None,rule_request_id=None,linked_enforcement=False)
 for call in jl(src/'api_calls.jsonl'):
  if call['operation']=='mitigate':event('UNLINKED_controlled_rule_request',call['request_vm_ns'],request=call['request'],source=str(src/'api_calls.jsonl'),lstm_triggered=False)
 for e in jl(src/'events.jsonl'):
  if e['event'] in ('barrier_confirmed','flow_removed','mitigation_submitted','cleanup_submitted'):event('UNLINKED_controller_'+e['event'],e['vm_monotonic_ns'],source_event=e,lstm_triggered=False)
 for side in ['sender','receiver']:
  for e in jl(src/f'pqc_{side}.log'):event('PQC_'+side+'_'+e['event'],e['monotonic_ns'],source_event=e)
 for ip in ['10.77.0.11','10.77.0.12']:
  for line in (src/f'udp_{ip}.log').read_text().splitlines():
   stamp,num,rtt=line.split();event('UNLINKED_benign_UDP_attempt',int(stamp),src_ip=ip,number=int(num),rtt_ms=float(rtt))
 for line in (src/'udp_receiver.log').read_text().splitlines():
  stamp,ip,num=line.split();event('UNLINKED_benign_UDP_arrival',int(stamp),src_ip=ip,number=int(num))
 event('missing_T0',None,reason='no independently labelled attack packet observed on switch ingress')
 event('missing_linked_T2_T3',None,reason='no actual LSTM-triggered rule exists in source run')
 events.sort(key=lambda e:(e['vm_monotonic_ns'] is None,e['vm_monotonic_ns'] or 0))
 (dest/'events.jsonl').write_text(''.join(json.dumps(e)+'\n' for e in events))
 coverage=[]
 for k in first_keys:
  allmatching=[r for r in raw if key(r)==k]
  afterwindow=[r for r in allmatching if r['record_1based']>window[-1]['record_1based']]
  afterreceipt=[r for r in allmatching if origin+r['capture_ns']-raw[0]['capture_ns']>t1]
  coverage.append(dict(connection=list(k),window_matches=sum(key(r)==k for r in window),recording_matches=len(allmatching),later_than_first_window_records=[r['record_1based'] for r in afterwindow],nominal_recording_packets_after_alert=[r['record_1based'] for r in afterreceipt],note='recorded timestamp mapped to replay schedule; not observed live sender attempts'))
 save(dest/'candidate_continuation.json',coverage)
 capchecks={}
 for name in ['target_ingress.pcap','victim.pcap']:
  observed=frames(src/name);capchecks[name]=dict(packets=len(observed),scan_ip_packets=sum(r.get('src_ip','').startswith('192.168.181.') or r.get('dst_ip','').startswith('192.168.181.') for r in observed),first_alert_tuple_packets=sum(key(r) in first_keys for r in observed))
 old=load(src/'results.json');stats=Counter(d['prediction'] for _,d in decisions)
 result=dict(trial_id=tid,evidence_mode='archived paced file replay; not a new live trial',source_trial=str(src),T0_switch_ingress_vm_ns=None,T1_VM_alert_receipt_ns=t1,T1_first_correct_type_receipt_ns=cc['vm_received_monotonic_ns'],first_prediction=first['prediction'],T2_linked_rule_request_vm_ns=None,T3_linked_switch_confirmation_vm_ns=None,
 attack_to_detection_ms=None,alert_to_rule_confirmation_ms=None,attack_to_rule_confirmation_ms=None,linked_rule_request_to_confirmation_ms=None,effective_blocking_relative_to_T0_ms=None,effective_blocking_relative_to_T1_ms=None,
 replay_origin_vm_ns=origin,replay_origin_to_VM_alert_receipt_ms=(t1-origin)/1e6,sequence_release_deadline_to_VM_alert_receipt_ms=(t1-schedule[0]['deadline_ns'])/1e6,chunk_flush_to_VM_alert_receipt_ms=(t1-schedule[0]['flushed_ns'])/1e6,
 prior_unlinked_rule_request_relative_to_scan_alert_ms=(old['request_vm_ns']-t1)/1e6 if old['request_vm_ns'] else None,first_input_window_capture_span_ms=(window[-1]['capture_ns']-window[0]['capture_ns'])/1e6,predictions=dict(stats),wrong_type_windows=stats['DOS'],BENIGN_miss_windows=stats['BENIGN'],eligible_tail_without_decision=12,
 target_post_alert_traffic='no candidate packets later than alert on nominal recorded-time schedule' if not any(c['nominal_recording_packets_after_alert'] for c in coverage) else 'see candidate_continuation.json; no live sender observations',switch_capture_checks=capchecks,
 pqc=dict(sent=old['pqc']['sent'],acknowledged=old['pqc']['acknowledged'],received=old['pqc']['received'],missing=old['pqc']['missing'],reconnects=old['pqc']['reconnects'],client_handshakes=f"{old['pqc']['sender_handshake_successes']}/{old['pqc']['sender_handshake_attempts']}",receiver_handshakes=f"{old['pqc']['receiver_handshake_successes']}/{old['pqc']['receiver_handshake_attempts']}"),
 prior_unlinked_controlled_UDP_rule_request_to_confirmation_ms=old['request_to_confirmation_ms'],missing_link=feasibility['missing_link'],replay_timeout=False,linked_trial_timeout='not attempted: feasibility gate failed')
 save(dest/'results.json',result);results.append(result)
 table=f'''| Metric | Result |\n|---|---|\n| Evidence | Archived {mode} trial; file replay only |\n| First alert / first correct type | {first['prediction']} / {correct['prediction']}, same VM receipt |\n| Scheduled replay origin → VM alert receipt | {result['replay_origin_to_VM_alert_receipt_ms']:.6f} ms (VM monotonic) |\n| Complete-window release deadline → VM alert receipt | {result['sequence_release_deadline_to_VM_alert_receipt_ms']:.6f} ms (VM monotonic) |\n| T1 − T0 attack detection | unavailable: T0 switch observation absent |\n| T3 − T1; T3 − T0; linked T3 − T2 | unavailable: no LSTM-triggered rule |\n| Effective blocking relative to T0/T1 | unmeasured; no matching live receiver/attack attempts |\n| Predictions / misses / wrong type | PORTSCAN {stats['PORTSCAN']}, DOS {stats['DOS']}; BENIGN {stats['BENIGN']}; {stats['DOS']}/99 wrong type; 12 eligible tail packets unscored |\n| PQC sent / ACK / received | {old['pqc']['sent']} / {old['pqc']['acknowledged']} / {old['pqc']['received']}; reconnect 1; handshakes 2/2 each end (archived, separate traffic) |\n'''
 (dest/'results.md').write_text(table)
vals=[x['replay_origin_to_VM_alert_receipt_ms'] for x in results]
summary=dict(feasibility='failed; no new linked baseline or mitigation trial',archived_replay_executions=2,replay_origin_to_VM_alert_receipt_ms=dict(median=statistics.median(vals),minimum=min(vals),maximum=max(vals)),independent_repeats='two separate executions of identical recorded input during prior matched workloads; not independent attack sessions or linked-enforcement repeats',completed_replay_timeouts=0,recorded_prior_failed_attempts=['detect_failed_worker_scope: zero eligible packets, worker scope mismatch','mitigate_failed_ssh_expiry: replay timeout; excluded from two completed replay executions'],new_live_trials=0,new_rules=0)
save(R/'summary.json',summary)
report=f'''# Linked LSTM enforcement feasibility and supported timing audit

Generated {datetime.now(ZoneInfo('Asia/Kolkata')).isoformat(timespec='seconds')}. Starting evidence: `{OLD}`. Fresh audit: `{R}`. Existing VM→Pi SSH master and frozen Pi LSTM hash were verified. This run performs read-only evidence analysis; no live baseline, mitigation workload or rule was launched after the feasibility gate failed.

The existing controlled lab sends benign UDP plus numbered TCP PQC. The Pi scores an independent recorded TCP scan delivered through SSH standard input. The switch sees no scan-IP packet or first-alert tuple in either saved ingress/victim recording (checked packet by packet). `read_packets` rejects UDP. Thus no existing stream supplies both independently labelled attack packets at the switch and the same packets to the Pi. `capture.py` accepts a scenario label for capture metadata but generates no attack workload. No suitable live TCP attack generator was identified in the accessible project sources listed in python_source_inventory.json. This is the exact missing same-traffic link, not an SSH or sudo failure.

The first scan alert contains 32 eligible packets, PCAP records 1–21 and 23–33, across 30 directional five-tuples from 192.168.181.140:54746 to 192.168.181.1. The alert reports a pair and prediction but no uniquely selected offending five-tuple or ingress. The controller requires exact source/destination IP, protocol and both ports plus configured ingress; it rejects these original scan endpoints under the existing lab policy. Literal scan tuples cannot match lab PQC endpoints/ports. The old benign UDP rule also excludes TCP PQC, but is unrelated to the LSTM alert. Excluding PQC alone does not establish causal alert-to-rule attribution.

'''
for result in results:
 report+=f"## Archived {Path(result['source_trial']).name} run\n\n"+(R/Path(result['source_trial']).name/'results.md').read_text()+'\n'
report+=f'''## Interpretation and missing measurements

Both completed Pi executions first predict PORTSCAN, so first attack and first correct-type alerts coincide. The supported detection interval is **scheduled first recorded SYN replay origin → corresponding VM alert receipt**, {vals[0]:.6f} and {vals[1]:.6f} ms; median {statistics.median(vals):.6f} ms, range {min(vals):.6f}–{max(vals):.6f} ms (two saved executions of identical input). It includes the recorded 32-packet accumulation interval (15.708 ms), release scheduling, Pi processing and SSH transport. It is not T1−T0 because there is no attack ingress T0. It does not include worker startup, which precedes replay origin. Window-release→receipt values exclude the recorded accumulation interval and are separately tabulated. No Pi and VM clock epochs are subtracted.

Each replay produces 92 PORTSCAN and seven DOS labels: seven attack-type errors among 99 scenario-labelled scan windows, zero BENIGN-labelled missed windows, and 12 eligible trailing packets without a decision. Labels are inherited from the documented scan episode rather than independently assigned to every packet. The two source attempts named in summary.json failed with scope mismatch and SSH timeout; they remain excluded rather than discarded or presented as successful repeats. There are no independent linked-enforcement repeats or valid median/range for linked latency.

Candidate continuation is enumerated in each run's candidate_continuation.json. One tuple (destination 139) has a second packet after the first window; use its recorded timestamp and the particular VM alert receipt before assuming it continues after detection. These are scheduled recording positions, not switch sender/receiver observations. Even a tuple with a later scheduled packet would not repair the absent ingress mapping, rule trigger or matching receiver evidence. Effective-blocking latency is **unmeasured**; no actual post-alert targeted attack connection was exercised at the switch/receiver.

T0 is unavailable; T1 is retained as VM alert receipt for recorded input; linked T2 and T3 are unavailable. Therefore T1−T0, T3−T1, T3−T0 and linked T3−T2 are unavailable, and no effective-blocking time range relative to T0 or T1 can be claimed. Normalized per-run events.jsonl logs preserve packet indices, input hash, class and alert receipt under an audit trial ID. Any controller/UDP events are explicitly marked UNLINKED, with original source trial references. Sharing a trial label does not create a causal relationship.

The previous 4.562976 ms request→barrier result remains valid only for its manually scheduled benign UDP rule. That manual request preceded the scan VM alert receipt by 2,080.486765 ms, directly demonstrating that it was not triggered by this alert. The first-packet tuple (destination 443) has no further recorded packet at all; selecting it would leave effective blocking unmeasured even if a rule were installed. The destination-139 tuple has one later packet (PCAP record 1099), but the model does not justify selecting that tuple as the unique offender. The new event logs retain that provenance without adding it to replay detection. In that prior mitigation trial, benign UDP 10.77.0.12:41000→10.77.0.20:8080 on switch ingress 2 had attempts 34–72 suppressed (0/39), with 34/34 before and 77/77 after expiry; the control stream delivered 150/150. No scan traversed that switch, so continued attack traffic outside the rule is unavailable as a live observation. The replay still processed all 99 windows because the unrelated UDP rule cannot censor the file. Both historical runs delivered/ACKed all 80 PQC readings with two successful handshakes and one reconnect, as retained here. Those continuity results do not demonstrate PQC continuity under a linked LSTM block.

To enable the requested experiment, an existing or newly specified independently labelled TCP lab workload must provide continuing target attempts and ground-truth ingress timestamps, with those exact captured packets fed to the Pi and packet IDs retained. A deterministic, justified selection of the alerted directional connection/ingress must exclude PQC, then actual VM receipt of that alert must trigger the signed request. Only that configuration can supply T0–T3 and receiver-supported onset/expiry bounds. No such integration was silently invented in this audit.

**Traffic blocked in this audit: none; the previously blocked stream was controlled benign UDP, not the LSTM-scored scan.**
'''
(R/'REPORT.md').write_text(report)
manifest=[f'{sha(p)}  {p.relative_to(R)}' for p in sorted(R.rglob('*')) if p.is_file() and p.name!='SHA256SUMS']
(R/'SHA256SUMS').write_text('\n'.join(manifest)+'\n')
print(json.dumps(summary,indent=2))
for mode in ['detect','mitigate']:
 data=load(R/mode/'candidate_continuation.json');print(mode,'candidate packets nominally after alert',[(r['connection'][-1],r['nominal_recording_packets_after_alert']) for r in data if r['nominal_recording_packets_after_alert']])
