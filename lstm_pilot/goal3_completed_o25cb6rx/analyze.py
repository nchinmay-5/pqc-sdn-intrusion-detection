import json,hashlib,csv,struct,socket
from pathlib import Path
R=Path(__file__).resolve().parent

def lines(p):return [json.loads(x) for x in p.read_text().splitlines() if x.startswith('{')]
def count_headers(path):
 counts={}
 with path.open('rb') as f:
  header=f.read(24);order='<' if header[:4] in (bytes.fromhex('d4c3b2a1'),bytes.fromhex('4d3cb2a1')) else '>'
  while prefix:=f.read(16):
   n=struct.unpack(order+'IIII',prefix)[2];b=f.read(n)
   if len(b)<42 or b[12:14]!=bytes.fromhex('0800'):continue
   ip=b[14:];offset=(ip[0]&15)*4
   if ip[9] not in (6,17):continue
   sport,dport=struct.unpack('!HH',ip[offset:offset+4]);key=f'{socket.inet_ntoa(ip[12:16])}:{sport}>{socket.inet_ntoa(ip[16:20])}:{dport}/proto{ip[9]}'
   counts[key]=counts.get(key,0)+1
 return counts

def analyze(mode):
 r=R/mode;assert json.loads((r/'completion.json').read_text())['status']=='complete'
 events=lines(r/'events.jsonl');api=lines(r/'api_calls.jsonl')
 requests=[x for x in api if x['operation']=='mitigate']
 rule=next(iter(json.loads((r/'status.json').read_text())['rules'].values()),None)
 request=requests[0]['request_vm_ns'] if requests else None
 confirmation=rule['confirmed_vm_ns'] if rule else None
 removal=next((x for x in events if x['event']=='flow_removed' and rule and x['cookie']==rule['cookie']),None)
 end=removal['vm_monotonic_ns'] if removal else None
 recv={ip:[] for ip in ['10.77.0.11','10.77.0.12']}
 recvtimes={}
 for line in (r/'udp_receiver.log').read_text().splitlines():
  stamp,ip,seq=line.split();recv[ip].append(int(seq));recvtimes[ip,int(seq)]=int(stamp)
 udp={}
 for ip in recv:
  attempts=[]
  for line in (r/f'udp_{ip}.log').read_text().splitlines():
   stamp,seq,rtt=line.split();attempts.append(dict(vm_ns=int(stamp),number=int(seq),rtt_ms=float(rtt),received=int(seq) in recv[ip]))
  missing=[a['number'] for a in attempts if not a['received']]
  periods={}
  if confirmation:
   for label,predicate in [('before',lambda t:t<confirmation),('during',lambda t:confirmation<=t<end),('after',lambda t:t>=end)]:
    selected=[a for a in attempts if predicate(a['vm_ns'])]
    periods[label]=dict(attempted=[a['number'] for a in selected],received=[a['number'] for a in selected if a['received']],missing=[a['number'] for a in selected if not a['received']])
  udp[ip]=dict(attempted=len(attempts),received=len(recv[ip]),missing=missing,periods=periods)
  with (r/f'attempts_{ip}.csv').open('w') as f:
   w=csv.DictWriter(f,fieldnames=list(attempts[0]));w.writeheader();w.writerows(attempts)
  if ip.endswith('.12') and missing:
   lo,hi=missing[0],missing[-1]
   udp[ip]['sampled_onset_bracket_vm_ns']=[recvtimes[ip,lo-1],attempts[lo+1]['vm_ns']]
   udp[ip]['sampled_recovery_bracket_vm_ns']=[attempts[hi]['vm_ns'],recvtimes[ip,hi+1]]
   udp[ip]['first_missing_attempt_ns']=attempts[lo]['vm_ns']
   udp[ip]['first_restored_receive_ns']=recvtimes[ip,hi+1]
 s=lines(r/'pqc_sender.log');v=lines(r/'pqc_receiver.log')
 ns=lambda es,event:[x['number'] for x in es if x['event']==event]
 sent=ns(s,'sent');acked=ns(s,'acknowledged');received=ns(v,'received')
 assert sent==acked==received==list(range(80))
 pqc=dict(sent=len(sent),acknowledged=len(acked),received=len(received),missing=sorted(set(sent)-set(received)),
  sender_handshake_attempts=sum(x['event']=='handshake_attempt' for x in s),sender_handshake_successes=sum(x['event']=='handshake_success' for x in s),receiver_handshake_attempts=sum(x['event']=='handshake_attempt' for x in v),receiver_handshake_successes=sum(x['event']=='handshake_success' for x in v),connections=sum(x['event']=='connected' for x in s),reconnects=sum(x['event']=='connected' for x in s)-1,
  sent_vm_ns=[x['monotonic_ns'] for x in s if x['event']=='sent'],connection_vm_ns=[x['monotonic_ns'] for x in s if x['event']=='connected'])
 replay=json.loads((r/'pi_replay/results.json').read_text())
 data=dict(ingress_header_counts=count_headers(r/'target_ingress.pcap'),victim_header_counts=count_headers(r/'victim.pcap'),mode=mode,clock='VM monotonic nanoseconds; VM network namespaces share clock; Pi durations separate',udp=udp,pqc=pqc,request_vm_ns=request,barrier_confirmed_vm_ns=confirmation,flow_removed=removal,request_to_confirmation_ms=(confirmation-request)/1e6 if request else None,controller_submit_to_confirmation_ms=(confirmation-rule['submitted_vm_ns'])/1e6 if rule else None,rule=rule,pi_replay=replay,
  expired_rule_absent='priority=200' not in (r/'flows_after_expiry.txt').read_text(),cleanup_rule_absent='priority=200' not in (r/'flows_after_cleanup.txt').read_text(),lstm_detection_to_blocking_latency='unmeasured: file replay and controlled rule concern different traffic',false_pqc_blocks=0)
 (r/'results.json').write_text(json.dumps(data,indent=2)+'\n')
 return data
if __name__=='__main__':
 out={m:analyze(m) for m in ['detect','mitigate']}
 assert json.loads((R/'detect/workload.json').read_text())['pqc_readings']==json.loads((R/'mitigate/workload.json').read_text())['pqc_readings']
 assert out['detect']['udp']['10.77.0.12']['received']==150
 assert out['mitigate']['udp']['10.77.0.11']['received']==150
 (R/'results.json').write_text(json.dumps(out,indent=2)+'\n')
 for mode,d in out.items():print(mode,'PQC',d['pqc']['received'],'/80; UDP target',d['udp']['10.77.0.12']['received'],'/150; request-to-barrier ms',d['request_to_confirmation_ms'],'; Pi scan onset-to-alert ms',d['pi_replay']['first_portscan_seconds']*1000)
