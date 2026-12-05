"""Write the measured comparison, using saved VM and Pi records."""
import json
from pathlib import Path
from statistics import median

from summarize_trials import DIR, summarize


def main():
    groups={}
    for mode in ('disabled','detect','mitigate','probe'):
        groups[mode]={r.name:summarize(r) for r in sorted(DIR.glob(mode+'_*')) if (r/'status.json').is_file()}
    (DIR/'live_results.json').write_text(json.dumps(groups,indent=2))
    lines=['# Live Pi IDS results','','Two isolated Mininet clients each sent five numbered UDP echo requests per second for 30 seconds. Both streams were benign. The receiver recorded sequence numbers. Each trial started a fresh switch and controller. The Pi kept the frozen model loaded across five-second windows within each monitored trial.','',
        '| Mode | Runs | Received / sent | Scored flow windows | Alerts | Median window close to VM response |','|---|---:|---:|---:|---:|---:|']
    for mode in ['disabled','detect','mitigate']:
        runs=list(groups[mode].values())
        endpoints=[r[ip] for r in runs for ip in ['10.77.0.11','10.77.0.12']]
        batches=[b for r in runs for b in r.get('batches',[])]
        delay=('%0.2f s'%median(b['vm_window_close_to_response_seconds'] for b in batches)) if batches else '—'
        lines.append('| %s | %d | %d / %d | %d | %d | %s |'%(mode,len(runs),sum(x['received'] for x in endpoints),sum(x['sent'] for x in endpoints),sum(b['flows'] for b in batches),sum(b['alerts'] for b in batches),delay))
    lines.extend(['','The independent signed rule probe used an eight-second expiry.'])
    for run in groups['probe'].values():
        a,b=run['10.77.0.11'],run['10.77.0.12']
        lines.append(f"The receiver recorded {b['during_rule']} matching datagrams and {a['during_rule']} control datagrams between barrier confirmation and the rule removal notification. It received {b['after_expiry']} matching datagrams after removal. The switch reported {sum(e['packets'] for e in run['removed_rule_counters'])} rule matches. Receiver and switch counts are independent observations.")
    lines.extend(['','## Five-second window experiment','','Windows were aligned to the first captured packet, using packet timestamps. Whole-capture and windowed flow counts differ because the extractor closes flows at each file boundary.','','| Capture | Whole flows / alerts | Five-second flows / alerts |','|---|---:|---:|'])
    whole={'plaintext':(270,0),'portscan':(2974,2974),'pqc':(243,0)}
    w=json.loads((DIR/'windows_5_j3wu_6/report.json').read_text())
    for k,v in w.items():lines.append(f"| {k} | {whole[k][0]} / {whole[k][1]} | {v['rows']} / {v['alerts']} |")
    tp=w['portscan']['alerts'];fn=w['portscan']['rows']-tp
    fp=w['plaintext']['alerts']+w['pqc']['alerts'];tn=w['plaintext']['rows']+w['pqc']['rows']-fp
    lines.extend(['',f'Using capture labels for emitted flow windows, TP={tp}, FN={fn}, FP={fp}, TN={tn}. Accuracy {(tp+tn)/(tp+tn+fp+fn):.2%}, macro-F1 {(2*tp/(2*tp+fp+fn)+2*tn/(2*tn+fp+fn))/2:.4f}, attack recall {tp/(tp+fn):.2%}, benign false-positive rate {fp/(fp+tn):.2%}. These are three recorded captures, and capture labels can include background traffic. Training overlap is unknown.','',
    'Live attack recall, time from an actual attack to effective blocking, denial-of-service response, malicious PQC and performance at high traffic rates remain unmeasured. Live Python CPU time and peak memory cover the worker process. Java and system-wide CPU use require separate measurements. The JSON includes per-trial delivery, RTT, payload throughput, capture counters, queue depth and Pi processing times.'])
    lines.extend(['','## Pi processing and capture',''])
    for mode in ['detect','mitigate']:
        runs=list(groups[mode].values())
        batches=[b for r in runs for b in r['batches']]
        if not batches: continue
        capture=[r['monitor']['capture'] for r in runs]
        kernel=[c.get('packets_dropped_by_kernel',c.get('dropped_by_kernel')) for c in capture]
        lines.append(f"{mode}: {len(batches)} nonempty windows, peak {max(r['monitor']['max_pending_windows'] for r in runs)} pending including the window being processed. Median Pi extraction {median(b['extraction_seconds'] for b in batches):.2f} s, median inference {median(b['inference_seconds'] for b in batches):.2f} s. Peak Python RSS {max(b['python_peak_rss_kib'] for b in batches)/1024:.1f} MiB. Kernel drop readings per run: {kernel}.")
    sample=DIR/'pi_vmstat.txt'
    if sample.exists():
        rows=[line.split() for line in sample.read_text().splitlines()[3:] if len(line.split())==20]
        if rows:
            busy=[int(row[12])+int(row[13]) for row in rows]
            lines.append(f"Across {len(rows)} one-second Pi samples, median CPU time in user and kernel mode was {median(busy):.0f}% and peak was {max(busy)}%. Samples span multiple trials and intervening idle time. Raw CPU and memory observations are in pi_vmstat.txt.")
    dos_path=DIR/'dos_passive.json'
    if dos_path.exists():
        dos=json.loads(dos_path.read_text())
        lines.extend(['','## Archived DoS capture','',f"The frozen model flagged {dos['alerts']} of {dos['flows']} previously extracted TCP/UDP flows from {dos['capture']}. Treating every flow as attack based on the capture label gives {dos['flows']-dos['alerts']} misses. This is a passive whole-capture feature test on the VM."])
    from health_analysis import analyze
    for run in DIR.glob('health_*'):
        if not (run/'status.json').exists(): continue
        health=analyze(run)
        health['live_monitor']=summarize(run)
        (DIR/'health_results.json').write_text(json.dumps(health,indent=2))
        lines.extend(['','## Single-service health check','',
                      f"The client checked one closed TCP service {health['attempts']} times. The victim captured {health['victim_syns']} SYN packets. The Pi submitted {health['signed_submissions']} signed decisions for this service. Any ATTACK classification on this benign health check is a false positive."])
        if 'client_attempts_next_seven_seconds' in health:
            lines.append(f"The first submission arrived {health['first_attempt_to_submission_seconds']:.2f} seconds after the first attempt. During the next seven seconds after switch confirmation the client attempted {health['client_attempts_next_seven_seconds']} connections and the victim recorded {health['victim_syns_next_seven_seconds']} SYN packets.")
    (DIR/'LIVE_RESULTS.md').write_text('\n'.join(lines)+'\n')

if __name__=='__main__': main()
