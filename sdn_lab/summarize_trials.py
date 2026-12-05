"""Summarize independent receiver observations, client RTTs, rule counters and monitor data."""
import csv
import io
import json
from pathlib import Path
import statistics

DIR=Path(__file__).resolve().parent/'validation'


def read(path):
    return json.loads(path.read_text())


def summarize(run):
    received={}
    for line in (run/'receiver.log').read_text().splitlines():
        parts=line.split()
        if len(parts)==3 and parts[0].isdigit():
            received.setdefault(parts[1],[]).append((int(parts[2]),int(parts[0])))
    result={}
    for ip in ['10.77.0.11','10.77.0.12']:
        sent=[line.split() for line in (run/(ip+'.log')).read_text().splitlines()]
        successes=[float(row[2]) for row in sent if float(row[2])>=0]
        arrivals=received.get(ip,[])
        result[ip]=dict(sent=len(sent),received=len(arrivals),echoes=len(successes),
                        loss_fraction=1-len(arrivals)/len(sent),median_rtt_ms=statistics.median(successes) if successes else None,
                        received_payload_bytes=sum(len(str(seq)) for seq,_ in arrivals),
                        payload_bytes_per_second=sum(len(str(seq)) for seq,_ in arrivals)/30)
    events=[json.loads(line) for line in (run/'events.jsonl').read_text().splitlines()]
    result['removed_rule_counters']=[e for e in events if e['event']=='flow_removed']
    if (run/'probe.json').exists():
        cookie=read(run/'probe.json')['cookie']
        start=next(e['vm_monotonic_ns'] for e in events if e['event']=='barrier_confirmed')
        end=next(e['vm_monotonic_ns'] for e in events if e['event']=='flow_removed' and e['cookie']==cookie)
        for ip,arrivals in received.items():
            result[ip]['during_rule']=sum(start<t<end for _,t in arrivals)
            result[ip]['after_expiry']=sum(t>end for _,t in arrivals)
    if (run/'monitor.log').exists():
        monitor=Path(next(l[9:] for l in (run/'monitor.log').read_text().splitlines() if l.startswith('Results: ')))
        result['monitor']=read(monitor/'summary.json')
        result['batches']=[]
        for path in sorted(monitor.glob('batch_*.json')):
            batch=read(path)
            result['batches'].append(dict(flows=len(batch['predictions']),alerts=sum(batch['predictions']),
                **{k:v for k,v in batch.items() if k.endswith(('_seconds','_kib'))}))
    return result


if __name__=='__main__':
    import sys
    report={}
    for pattern in ['probe_*','disabled_*','detect_*','mitigate_*']:
        for run in sorted(DIR.glob(pattern)):
            if (run/'status.json').exists():
                report[run.name]=summarize(run)
    Path(sys.argv[1]).write_text(json.dumps(report,indent=2))
