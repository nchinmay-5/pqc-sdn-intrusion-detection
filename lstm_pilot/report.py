"""Summarize the frozen LSTM replay and live benign pilot from raw evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import sys

import numpy as np

ROOT=Path(__file__).resolve().parent
CLASSES=['BENIGN','DOS','PORTSCAN']

def load(path):
    return json.loads(path.read_text())

def events(path):
    rows=[]
    if path.exists():
        for line in path.read_text().splitlines():
            if line.startswith('{'):rows.append(json.loads(line))
    return rows

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--pi-replay',type=Path,default=ROOT/'pi_replay')
parser.add_argument('--parity',type=Path,default=ROOT/'parity.json')
args=parser.parse_args()
vm=load(ROOT/'vm_replay/report.json')
pi=load(args.pi_replay/'report.json')
parity=load(args.parity)
lines=['# Frozen LSTM pilot','','The PC baseline is the PC-hosted Ubuntu-SDN VM (x86_64, Python '+vm['python']+'). The comparison device is physical Raspberry Pi 3B+ pi-pqc-new (aarch64, Python '+pi['python']+'). Both use PyTorch '+vm['torch']+' and NumPy '+vm['numpy']+'. Replay batches contain at most 128 sequences with four PyTorch threads. Live scoring handles each complete sequence immediately.','',
'| Replay | VM preprocess / infer / peak RSS | Pi preprocess / infer / peak RSS | Prediction agreement | Maximum probability difference |',
'|---|---:|---:|---:|---:|']
for name,p in parity.items():
    a,b=vm['captures'][name],pi['captures'][name]
    measurements=lambda row:f"{row['preprocessing_seconds']:.4f} / {row['inference_seconds']:.4f} s / {row['peak_process_rss_kib']/1024:.1f} MiB"
    lines.append(f"| {name} | {measurements(a)} | {measurements(b)} | {p['sequences']-p['label_disagreements']}/{p['sequences']} | {p['maximum_probability_difference']:.3g} |")
lines.extend(['',f"VM/Pi import times were {vm['imports_seconds']:.3f}/{pi['imports_seconds']:.3f} s. Model load times were {vm['model_startup_seconds']:.3f}/{pi['model_startup_seconds']:.3f} s. Peak process RSS was {max(v['peak_process_rss_kib'] for v in vm['captures'].values())/1024:.1f}/{max(v['peak_process_rss_kib'] for v in pi['captures'].values())/1024:.1f} MiB. These are single-run observations.",'',
'| Fresh benign traffic | Delivered / sent | Sequences | False alerts | Unscored packets | Decision latency, median / p95 |',
'|---|---:|---:|---:|---:|---:|'])
results={}
for mode in ['plaintext','pqc']:
    folders=sorted((p for p in ROOT.glob('live_'+mode+'_*') if (p/'summary.json').exists()),
                   key=lambda path:(path/'summary.json').stat().st_mtime_ns)
    folder=folders[-1]
    summary=load(folder/'summary.json')
    sender=events(folder/'sender.log')
    receiver=events(folder/'receiver.log')
    chunks=events(folder/'decisions.jsonl')
    decisions=[d for chunk in chunks for d in chunk['decisions']]
    count=lambda rows,name:sum(r['event']==name for r in rows)
    first=next((chunk for chunk in chunks if chunk['decisions']),None)
    first_delay=(first['vm_receive_ns']-first['traffic_start_vm_ns'])/1e9 if first else None
    false=sum(d['prediction']!='BENIGN' for d in decisions)
    expected=list(range(80))
    delivery_verified=all([r['number'] for r in rows if r['event']==kind]==expected
                          for rows,kind in [(sender,'sent'),(receiver,'received'),(sender,'acknowledged')])
    latencies=[chunk['vm_receive_unix_ns']/1e9-d['last_packet_unix']
               for chunk in chunks for d in chunk['decisions']]
    last_ack=max(r['monotonic_ns'] for r in sender if r['event']=='acknowledged')
    during_traffic=sum(len(chunk['decisions']) for chunk in chunks if chunk['vm_receive_ns']<last_ack)
    offline=folder/'offline'
    if not offline.exists():
        subprocess.run([sys.executable,str(ROOT/'replay.py'),str(ROOT.parent),str(offline),
                        str(folder/'traffic.pcap')],check=True,stdout=subprocess.DEVNULL)
    with np.load(offline/'traffic.pcap.npz') as replay:
        offline_comparison=dict(
            sequences=len(replay['inputs']),
            inputs_equal=[hashlib.sha256(tensor.tobytes()).hexdigest() for tensor in replay['inputs']]
                         ==[d['input_sha256'] for d in decisions],
            labels_equal=[CLASSES[index] for index in replay['predictions']]==[d['prediction'] for d in decisions],
            maximum_probability_difference=float(np.max(np.abs(replay['probabilities']-
                [d['probabilities'] for d in decisions]))) if len(decisions)==len(replay['inputs']) else None)
    result=dict(summary,run=str(folder),messages_sent=count(sender,'sent'),messages_received=count(receiver,'received'),
        delivery_verified=delivery_verified,decisions_before_last_ack=during_traffic,
        unscored_packets=summary['packets']-32*len(decisions),offline_comparison=offline_comparison,
        median_decision_seconds=statistics.median(latencies),p95_decision_seconds=float(np.percentile(latencies,95)),
        reconnects=max(0,count(sender,'connected')-1),handshake_attempts=count(sender,'handshake_attempt'),
        handshake_successes=count(sender,'handshake_success'),receiver_handshake_successes=count(receiver,'handshake_success'),
        false_alerts=false,time_to_first_decision_seconds=first_delay,
        classes={c:sum(d['prediction']==c for d in decisions) for c in ['BENIGN','DOS','PORTSCAN']},
        median_inference_seconds=statistics.median(d['inference_seconds'] for d in decisions) if decisions else None,
        median_packet_wait_seconds=statistics.median(d['packet_wait_seconds'] for d in decisions) if decisions else None)
    results[mode]=result
    lines.append(f"| {mode} | {result['messages_received']}/{result['messages_sent']} | {summary['sequences']} | {false} | {result['unscored_packets']} | {result['median_decision_seconds']*1000:.1f} / {result['p95_decision_seconds']*1000:.1f} ms |")
lines.extend(['','Partial packet counts are trailing eligible packets that never completed a 32-packet sequence. They receive no decision. Live inference runs on the Pi during ongoing traffic and retains sequence state across chunks and reconnects. All experiment traffic uses one predetermined endpoint pair, making it the dominant pair required by the original capture-wide preprocessing. Each trial starts a new sequence buffer.',
'','Each plaintext/PQC session sends 40 identical numbered payloads at four readings per second. The client reconnects once, and PQC performs a new ML-KEM-512 handshake. The existing framed transport, KEM and AES-GCM helpers are reused. Plaintext and PQC share endpoint IPs, telemetry port, payloads, rate and reconnect schedule. PQC adds its existing KEM connection on port 9000.',
'','Decision latency is measured from the 32nd packet capture timestamp to receipt of the Pi decision, both on the VM. It excludes packet accumulation and includes capture buffering, polling, SSH, and inference. Unscored packets include any captured packets excluded by preprocessing and any incomplete trailing sequence. Pi inference and packet accumulation are recorded separately. Peak RSS is cumulative process high-water memory, not model-only memory.',
'',f"PQC handshakes succeeded {results['pqc']['handshake_successes']}/{results['pqc']['handshake_attempts']} times on the client and {results['pqc']['receiver_handshake_successes']} times on the receiver. Decisions returned before the final acknowledgment: {results['plaintext']['decisions_before_last_ack']} (plaintext), {results['pqc']['decisions_before_last_ack']} (PQC). Offline parity details are in live_results.json.",
'','The Pi uses the full verified CPU wheel in its pilot virtual environment. This pilot tests one benign flow at four readings per second, with the VM doing the capture and carrying decisions over SSH. It does not establish live attack recall, sustained throughput, or a production false-alert rate. A full 32-packet window is required for a decision.',
'','Checkpoint SHA256: '+vm['checkpoint_sha256'],
'Source SHA256: '+vm['source_sha256'],
'','## Reproduction','','From /home/vboxuser/Desktop/Quant_enc, use the separate environments and authenticated SSH control connection described in the scripts.','',
'    ssh -S /tmp/lstm-pi-resume chinmay@10.54.124.253 "cd /home/chinmay/ids/lstm_pilot && venv/bin/python replay.py . pi_replay_new captures/benign_pqc_pi_001.pcap captures/attack_portscan_pi_009.pcap"',
'    scp -o ControlPath=/tmp/lstm-pi-resume -r chinmay@10.54.124.253:/home/chinmay/ids/lstm_pilot/pi_replay_new lstm_pilot/',
'    lstm_pilot/venv/bin/python lstm_pilot/compare.py lstm_pilot/vm_replay lstm_pilot/pi_replay_new lstm_pilot/parity_new.json',
'    sudo /usr/bin/python3 lstm_pilot/live.py plaintext pqc',
'    sudo chown -R "$(id -u):$(id -g)" <plaintext-run-directory> <pqc-run-directory>',
'    lstm_pilot/venv/bin/python lstm_pilot/report.py --pi-replay lstm_pilot/pi_replay_new --parity lstm_pilot/parity_new.json',
'','Each live run creates a fresh directory containing traffic.pcap, sender.log, receiver.log where applicable, capture.log, ready.json, decisions.jsonl, pi_stderr.log and summary.json. Replay directories retain per-sequence normalized inputs and probabilities. parity.json records disagreements and numeric differences. capture_transfer.json records SSH capture transfer separately from compute. Failed/incomplete runs retain their logs.'])
(ROOT/'live_results.json').write_text(json.dumps(results,indent=2))
(ROOT/'REPORT.md').write_text('\n'.join(lines)+'\n')
print(ROOT/'REPORT.md')
