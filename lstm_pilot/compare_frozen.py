"""Compare frozen temporal models and the deployed RF on local capture files only."""
import ast
import base64
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import socket
import struct
import subprocess
import sys
import time

import numpy as np
import torch
from torch import nn

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'o5/train_temporal.py'
PILOT = ROOT / 'lstm_pilot'
ARTIFACTS = ROOT / 'o5/artifacts_temporal'
CLASSES = ('BENIGN', 'DOS', 'PORTSCAN')
MODELS = {kind: ARTIFACTS / kind / 'model.pt' for kind in ('LSTM', 'GRU', 'CNN')}
MODELS['Random Forest'] = ROOT / 'o5/artifacts/binary/best_model.joblib'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n')


def frames(path):
    with path.open('rb') as stream:
        header = stream.read(24)
        order, scale = {
            bytes.fromhex('d4c3b2a1'): ('<', 1000), bytes.fromhex('a1b2c3d4'): ('>', 1000),
            bytes.fromhex('4d3cb2a1'): ('<', 1), bytes.fromhex('a1b23c4d'): ('>', 1),
        }[header[:4]]
        packets = []
        while prefix := stream.read(16):
            sec, fraction, length, _ = struct.unpack(order + 'IIII', prefix)
            packet = stream.read(length)
            assert len(packet) == length
            packets.append((sec * 10**9 + fraction * scale, prefix + packet))
    assert packets and all(a[0] <= b[0] for a, b in zip(packets, packets[1:]))
    return header, packets


def scope_for_source():
    definitions = [node for node in ast.parse(SOURCE.read_text()).body
                   if getattr(node, 'name', '') in ('TemporalModel', 'read_packets')]
    scope = dict(struct=struct, nn=nn)
    exec(compile(ast.Module(body=definitions, type_ignores=[]), str(SOURCE), 'exec'), scope)
    return scope


def compare_temporal(capture, output, scope, packet_count, health, onset_ns):
    started = time.monotonic()
    records = scope['read_packets'](capture)
    pair = Counter(record[1] for record in records).most_common(1)[0][0]
    selected = [record for record in records if record[1] == pair]
    count = len(selected) // 32
    times = np.array([row[0] for row in selected[:count*32]])
    raw = np.array([[np.log1p(row[2]), 0., *row[3:]] for row in selected[:count*32]],
                   dtype=np.float32).reshape(count, 32, 8)
    assert np.all(np.diff(times) >= 0)
    if count:
        raw.reshape(-1, 8)[1:, 1] = np.log1p(np.diff(times)*1e6)
        raw[:, 0, 1] = 0
    prep = time.monotonic() - started
    attribution = defaultdict(Counter)
    if health:
        for line in health.read_text().splitlines():
            packet = json.loads(line)
            if packet.get('eligible'):
                attribution[packet['pair_packet_index']//32][packet['kind']] += 1
        assert sum(sum(window.values()) for window in attribution.values()) == len(selected)
    output_rows, tensors = [], {}
    for kind in ('LSTM', 'GRU', 'CNN'):
        checkpoint = torch.load(MODELS[kind], map_location='cpu', weights_only=True)
        assert checkpoint['kind'] == kind and tuple(checkpoint['classes']) == CLASSES
        assert checkpoint['sequence_length'] == 32
        inputs = (raw - np.array(checkpoint['mean'], dtype=np.float32)) / np.array(checkpoint['std'], dtype=np.float32)
        tensors[kind] = inputs
        model = scope['TemporalModel'](kind)
        model.load_state_dict(checkpoint['state_dict'])
        model.eval()
        started = time.monotonic()
        with torch.inference_mode():
            scores = np.concatenate([model(torch.from_numpy(inputs[index:index+128])).softmax(1).numpy()
                                     for index in range(0, count, 128)]) if count else np.empty((0, 3))
        inference = time.monotonic() - started
        predicted = [CLASSES[index] for index in scores.argmax(axis=1)]
        closes = times[31::32]
        np.savez_compressed(output / (kind + '.npz'), inputs=inputs, probabilities=scores,
                            predictions=predicted, closes_unix=closes)
        detail = [dict(sequence=index, label=label, close_unix=closes[index], packets=dict(attribution[index]))
                  for index, label in enumerate(predicted)]
        save(output / (kind + '.json'), detail)
        def first(wanted):
            return next((row['close_unix']-onset_ns/1e9 for row in detail if row['label'] in wanted), None) if onset_ns else None
        mix = sum(0 < window['health'] < 32 for index, window in attribution.items() if index < count)
        alone = sum(window['health'] == 32 for index, window in attribution.items() if index < count)
        output_rows.append(dict(model=kind, windows=count, unscored=packet_count-count*32,
            tail=len(selected)%32, classes=dict(Counter(predicted)),
            false_alerts=sum(label != 'BENIGN' for label in predicted) if health else None,
            first_attack=first(('DOS', 'PORTSCAN')), first_correct=first(('PORTSCAN',)),
            first_dos=first(('DOS',)), preprocessing_seconds=prep, inference_seconds=inference,
            mixed_health_windows=mix if health else None, health_only_windows=alone if health else None,
            input_sha256=hashlib.sha256(inputs.tobytes()).hexdigest()))
    match = all(np.array_equal(tensors['LSTM'], array) for array in tensors.values())
    return output_rows, match


def compare_rf(header, packets, output, health, onset_ns):
    bundle = ROOT / 'sdn_lab/bundle'
    binary = ROOT / 'o5/artifacts/binary'
    command = [str(ROOT/'o5/eval-env/bin/python'), str(ROOT/'sdn_lab/pi_agent.py'),
               '--model', str(MODELS['Random Forest']), '--expected-sha256', digest(MODELS['Random Forest']),
               '--schema', str(binary/'model_schema.json'), '--mapping', str(bundle/'mapping.json'),
               '--bundle', str(bundle), '--output', str(output/'rf_batches')]
    start = packets[0][0]
    span = 5_000_000_000
    buckets = defaultdict(list)
    for stamp, record in packets:
        buckets[(stamp-start)//span].append(record)
    counts = Counter()
    scored_windows = represented = false_alert_windows = mixed_windows = health_flows = health_alerts = 0
    extraction = inference = 0.
    first_attack = None
    with (output/'rf_stderr.log').open('w') as stderr, (output/'rf_windows.jsonl').open('w') as log:
        with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr) as worker:
            ready = json.loads(worker.stdout.readline())
            assert ready['kind'] == 'ready'
            for slot, records in buckets.items():
                close = start+(slot+1)*span
                if close > packets[-1][0]:
                    continue
                pcap = header + b''.join(records)
                request = dict(id=slot, sha256=hashlib.sha256(pcap).hexdigest(), pcap=base64.b64encode(pcap).decode())
                worker.stdin.write((json.dumps(request)+'\n').encode())
                worker.stdin.flush()
                prediction = json.loads(worker.stdout.readline())
                assert prediction['kind'] == 'result' and prediction['id'] == slot
                flows = list(csv.DictReader(io.StringIO(prediction['flows_csv'])))
                labels = prediction['predictions']
                assert len(flows) == len(labels)
                ports = [{int(flow['Src Port']), int(flow['Dst Port'])} for flow in flows]
                covered = sum(int(flow['Total Fwd Packet'])+int(flow['Total Bwd packets']) for flow in flows)
                assert covered <= len(records)
                represented += covered
                scored_windows += bool(flows)
                counts.update('ATTACK' if label else 'BENIGN' for label in labels)
                false_alert_windows += bool(health and any(labels))
                if health:
                    health_flows += sum(8081 in flow for flow in ports)
                    health_alerts += sum(8081 in flow and label for flow, label in zip(ports, labels))
                    mixed_windows += any(8081 in flow for flow in ports) and any(8081 not in flow for flow in ports)
                if onset_ns and any(labels) and first_attack is None:
                    first_attack = (close-onset_ns)/1e9
                extraction += prediction['extraction_seconds']
                inference += prediction['inference_seconds']
                log.write(json.dumps(dict(slot=slot, close_ns=close, packets=len(records), packets_in_flows=covered,
                                        predictions=labels, flow_ports=[sorted(flow) for flow in ports]))+'\n')
                log.flush()
            worker.stdin.write(b'{"kind":"stop"}\n')
            worker.stdin.close()
            assert worker.wait(timeout=20) == 0
    return dict(model='Random Forest', windows=scored_windows, unscored=len(packets)-represented,
        tail=sum(len(records) for slot, records in buckets.items() if start+(slot+1)*span > packets[-1][0]),
        classes=dict(counts), false_alerts=counts['ATTACK'] if health else None,
        false_alert_windows=false_alert_windows if health else None, first_attack=first_attack,
        first_correct=None, preprocessing_seconds=extraction, inference_seconds=inference,
        mixed_health_windows=mixed_windows if health else None, health_flows=health_flows if health else None,
        health_alerts=health_alerts if health else None)


def main():
    run = Path(sys.argv[1]).resolve()
    run.mkdir(exist_ok=True)
    health_run = PILOT/'live_pqc_health_8s_bl1lg'
    scan_run = PILOT/'independent_scan_Ot0dw9mr'
    prior_health = json.loads((health_run/'results.json').read_text())
    benign = health_run/'traffic.pcap'
    assert digest(benign) == prior_health['capture_sha256']
    scenarios = [('PQC + health', benign, health_run/'packets.jsonl', None)]
    scan_path = scan_run/'provenance.json'
    prior_scan_path = scan_run/'results.json'
    prior_scan = json.loads(prior_scan_path.read_text()) if prior_scan_path.exists() else None
    if scan_path.exists() and prior_scan and prior_scan.get('onset_capture_ns') is not None:
        capture = scan_run/'syn_session.pcap'
        provenance = json.loads(scan_path.read_text())
        assert digest(capture) == provenance['replay_sha256']
        save(run/'scan_provenance.json', provenance)
        scenarios.append(('Independent SYN scan', capture, None, prior_scan['onset_capture_ns']))
    torch.set_num_threads(4)
    scope = scope_for_source()
    report = dict(host=socket.gethostname(), blocking_enabled=False, models={kind: digest(path) for kind, path in MODELS.items()},
        source_sha256=digest(SOURCE), scan_available=len(scenarios)>1, prior_pi_scan=prior_scan, captures={})
    for label, path, health, onset in scenarios:
        folder = run/('benign' if health else 'scan')
        folder.mkdir(exist_ok=True)
        cached = folder/'comparison.json'
        if cached.exists():
            report['captures'][label] = json.loads(cached.read_text())
            continue
        header, packets = frames(path)
        temporal, identical = compare_temporal(path, folder, scope, len(packets), health, onset)
        rf = compare_rf(header, packets, folder, health, onset)
        report['captures'][label] = dict(path=str(path), sha256=digest(path), packet_count=len(packets),
            identical_temporal_tensors=identical, rows=[*temporal, rf])
        save(cached, report['captures'][label])
    save(run/'results.json', report)
    table = ['| Recording | Model | Scored windows | Unscored packets | False alerts | Scan detected | First attack / correct type (trace) |',
             '|---|---|---:|---:|---:|---|---|']
    for label, capture in report['captures'].items():
        for row in capture['rows']:
            alert, correct = row['first_attack'], row['first_correct']
            detected = ('PORTSCAN' if correct is not None else 'ATTACK' if alert is not None and row['model']=='Random Forest'
                        else 'DOS only' if alert is not None else 'Miss' if row['windows'] else 'Unscored')
            benign = row['false_alerts'] is not None
            timing = lambda value: '—' if value is None else f'{value:.3f} s'
            attack_label = ('ATTACK' if row['model']=='Random Forest' else
                            'DOS' if row.get('first_dos')==alert else 'PORTSCAN')
            attack_timing = '—' if alert is None else f'{attack_label} {timing(alert)}'
            table.append(f"| {label} | {row['model']} | {row['windows']} | {row['unscored']} | "
                         f"{row['false_alerts'] if benign else '—'} | {'—' if benign else detected} | {attack_timing} / {timing(correct)} |")
    if not report['scan_available']:
        table.append('| Independent SYN scan | All four | — | — | — | Unavailable | Unavailable |')
    notes = [
        'Blocking disabled: local capture files only; no network injection or RF policy requests.',
        'RF scores flow rows inside complete five-second capture-time windows anchored at the first packet; '
        'packets absent from emitted flows and the incomplete final window are unscored. RF false alerts count flow rows.',
        'The temporal models score complete 32-packet windows of the dominant IP pair. '
        'Their unscored totals include excluded packets and the trailing incomplete window.',
        'Trace time is from the first labelled outbound SYN to the last required packet or RF window close; '
        'separate VM processing times and the physical Pi replay measurement are in results.json.',
    ]
    (run/'comparison.md').write_text('\n'.join(table)+'\n\n'+'\n\n'.join(notes)+'\n')
    print('\n'.join(table))


if __name__ == '__main__':
    main()
