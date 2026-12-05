"""Join VM-local signed submissions, client observations and independent victim PCAP."""
import json
import struct
from pathlib import Path


def analyze(run):
    load=lambda path: json.loads(path.read_text())
    clocks=[load(run/k) for k in ['clock.json','clock_end.json']]
    offsets=[x['wall']-(x['before']+x['after'])//2 for x in clocks]
    uncertainty=abs(offsets[0]-offsets[1])+max(x['after']-x['before'] for x in clocks)+1000
    arrivals=[]
    with (run/'victim.pcap').open('rb') as file:
        header=file.read(24)
        order={b'\xd4\xc3\xb2\xa1':'<',b'\xa1\xb2\xc3\xd4':'>'}[header[:4]]
        while rec:=file.read(16):
            sec,usec,size,_=struct.unpack(order+'IIII',rec)
            data=file.read(size)
            if data[12:14]!=bytes.fromhex('0800') or data[23]!=6: continue
            tcp=14+4*(data[14]&15)
            if data[tcp+13]&0x12==2 and data[tcp+2:tcp+4]==(8081).to_bytes(2,'big'):
                arrivals.append(sec*10**9+usec*1000-offsets[0])
    events=[json.loads(l) for l in (run/'events.jsonl').read_text().splitlines()]
    probes=[list(map(int,l.split())) for l in (run/'health.log').read_text().splitlines()]
    starts=[e for e in events if e['event']=='mitigation_submitted' and e['match'].get('tcp_dst')==8081]
    result=dict(attempts=len(probes),victim_syns=len(arrivals),signed_submissions=len(starts),
                clock_offset_difference_and_resolution_ns=uncertainty)
    if starts:
        first=starts[0]
        barriers=[e for e in events if e['event']=='barrier_confirmed' and e['request_id']==first['request_id']]
        result['first_attempt_to_submission_seconds']=(first['submitted_vm_ns']-probes[0][0])/1e9
        if barriers:
            start=barriers[0]['vm_monotonic_ns']
            end=start+7*10**9
            result['victim_syns_next_seven_seconds']=sum(start+uncertainty<t<end-uncertainty for t in arrivals)
            result['client_attempts_next_seven_seconds']=sum(start<t<end for t,_,_ in probes)
    result['rule_removals']=[e for e in events if e['event']=='flow_removed']
    return result
