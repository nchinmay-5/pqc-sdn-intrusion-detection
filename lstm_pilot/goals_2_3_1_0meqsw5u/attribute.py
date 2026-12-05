"""Read-only reconstruction of saved first alert; no traffic or rules emitted."""
import ast
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import socket
import struct
import sys

import numpy as np
import torch
from torch import nn

ROOT = Path(__file__).resolve().parents[2]
RUN = Path(__file__).resolve().parent
SCAN = ROOT / 'lstm_pilot/independent_scan_Ot0dw9mr'
FROZEN = ROOT / 'lstm_pilot/frozen_compare_oKbgepH5'


def packets(path):
    rows = []
    with path.open('rb') as f:
        h = f.read(24)
        order, scale = {bytes.fromhex('d4c3b2a1'): ('<', 1000),
                        bytes.fromhex('a1b2c3d4'): ('>', 1000),
                        bytes.fromhex('4d3cb2a1'): ('<', 1),
                        bytes.fromhex('a1b23c4d'): ('>', 1)}[h[:4]]
        assert struct.unpack(order+'I', h[20:24])[0] == 1
        while a := f.read(16):
            sec, sub, n, _ = struct.unpack(order+'IIII', a)
            b = f.read(n)
            assert len(b) == n
            r = dict(pcap_record_1based=len(rows)+1, capture_ns=sec*10**9+sub*scale,
                     eth_type=None, eligible=False)
            if len(b) >= 14:
                r['eth_type'] = int.from_bytes(b[12:14], 'big')
            if len(b) >= 54 and r['eth_type'] == 0x0800:
                ip = b[14:]
                ihl = (ip[0] & 15)*4
                r.update(src_ip=socket.inet_ntoa(ip[12:16]), dst_ip=socket.inet_ntoa(ip[16:20]),
                         ip_proto=ip[9], ip_length=int.from_bytes(ip[2:4], 'big'))
                if ihl >= 20 and ip[9] == 6 and len(ip) >= ihl+20:
                    sport, dport = struct.unpack('!HH', ip[ihl:ihl+4])
                    r.update(src_port=sport, dst_port=dport, flags=ip[ihl+13])
                    r['eligible'] = not (int.from_bytes(ip[6:8], 'big') & 0x3fff) and 22 not in (sport, dport)
            rows.append(r)
    return rows


def key(r):
    return tuple(r.get(k) for k in ('eth_type', 'src_ip', 'dst_ip', 'ip_proto', 'src_port', 'dst_port'))


def write_csv(path, rows):
    columns = list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w') as f:
        w = csv.DictWriter(f, fieldnames=columns)
        w.writeheader()
        w.writerows(rows)


def main():
    raw = packets(SCAN/'syn_session.pcap')
    selected = [r for r in raw if r['eligible']]
    assert len(raw) == 3183 and len(selected) == 3180
    saved = [json.loads(s) for s in (SCAN/'decisions.jsonl').read_text().splitlines()]
    first = next((chunk, d) for chunk in saved for d in chunk.get('decisions', []) if d['prediction'] == 'PORTSCAN')
    chunk, decision = first
    window = selected[decision['packet_start']:decision['packet_start']+32]
    assert len(window) == 32 and decision['sequence'] == 0
    definitions = [n for n in ast.parse((ROOT/'o5/train_temporal.py').read_text()).body
                   if getattr(n, 'name', '') in ('read_packets', 'TemporalModel')]
    scope = dict(struct=struct, nn=nn)
    exec(compile(ast.Module(body=definitions, type_ignores=[]), 'original_temporal', 'exec'), scope)
    records = scope['read_packets'](SCAN/'syn_session.pcap')
    assert len(records) == len(selected)
    ck = torch.load(ROOT/'o5/artifacts_temporal/LSTM/model.pt', map_location='cpu', weights_only=True)
    times = np.array([r[0] for r in records[:32]])
    x = np.array([[np.log1p(r[2]), 0., *r[3:]] for r in records[:32]], dtype=np.float32)
    x[1:, 1] = np.log1p(np.diff(times)*1e6)
    x = (x-np.array(ck['mean'], dtype=np.float32))/np.array(ck['std'], dtype=np.float32)
    digest = hashlib.sha256(x.tobytes()).hexdigest()
    assert digest == decision['input_sha256']
    frozen = np.load(FROZEN/'scan/LSTM.npz')
    assert np.array_equal(x, frozen['inputs'][0])
    assert frozen['predictions'][0] == 'PORTSCAN'
    for i, r in enumerate(window):
        r.update(pair_packet_index_0based=i, model_direction=records[i][3],
                 direction='scanner_to_target', ingress_port='unavailable: offline recording',
                 flag_names='|'.join(n for bit,n in [(2,'SYN'),(16,'ACK'),(4,'RST'),(1,'FIN'),(8,'PSH')] if r['flags'] & bit))
    write_csv(RUN/'alert_window_packets.csv', window)
    health = packets(ROOT/'lstm_pilot/live_pqc_health_8s_bl1lg/traffic.pcap')
    pqc = packets(ROOT/'lstm_pilot/live_pqc_5uryyepa/traffic.pcap')
    candidates = []
    for k in dict.fromkeys(key(r) for r in window):
        candidates.append(dict(zip(('eth_type','src_ip','dst_ip','ip_proto','src_port','dst_port'), k),
            window_header_matches=sum(key(r)==k for r in window), window_denominator=32,
            session_header_matches=sum(key(r)==k for r in raw), session_denominator=len(raw),
            eligible_session_header_matches=sum(key(r)==k for r in selected), eligible_denominator=len(selected),
            live_pqc_literal_matches=sum(key(r)==k for r in pqc), live_pqc_denominator=len(pqc),
            health_pqc_literal_matches=sum(key(r)==k for r in health), health_pqc_denominator=len(health),
            mapped_lab_pqc_header_matches=sum(key(r)==(0x800,'10.77.0.11','10.77.0.20',6,k[4],k[5]) for r in pqc),
            ingress_port='unknown for recording; lab policy maps .11 to 1, .12 to 2',
            actual_policy_accepts_original_addresses=False))
    write_csv(RUN/'candidate_rule_coverage.csv', candidates)
    first_packet, last_packet = window[0], window[-1]
    eligible_flows = Counter(key(r) for r in window)
    results = dict(first_correct_decision=decision, vm_alert_received_ns=chunk['vm_received_monotonic_ns'],
        first_window_pcap_records=[r['pcap_record_1based'] for r in window],
        window_packets=32, window_distinct_directional_five_tuples=len(eligible_flows),
        window_destination_ports=sorted({r['dst_port'] for r in window}),
        window_flags=dict(Counter(r['flag_names'] for r in window)),
        session_packets=len(raw), eligible_session_packets=len(selected),
        session_excluded_records=[r['pcap_record_1based'] for r in raw if not r['eligible']],
        first_candidate=candidates[0], last_candidate=next(r for r in candidates if r['dst_port']==last_packet['dst_port']),
        candidate_window_match_range=[min(r['window_header_matches'] for r in candidates), max(r['window_header_matches'] for r in candidates)],
        candidate_session_match_range=[min(r['session_header_matches'] for r in candidates), max(r['session_header_matches'] for r in candidates)],
        window_input_sha256=digest, frozen_input_exact=True,
        window_span_ms=(last_packet['capture_ns']-first_packet['capture_ns'])/1e6,
        packet_onset_to_saved_vm_alert_ms=(chunk['vm_received_monotonic_ns']-json.loads((SCAN/'results.json').read_text())['onset_vm_monotonic_ns'])/1e6,
        traffic_injection=False, live_pqc_packets=len(pqc), health_pqc_packets=len(health),
        live_pqc_connections=[dict(src_ip=k[1],dst_ip=k[2],src_port=k[4],dst_port=k[5],packets=n)
                              for k,n in Counter(key(r) for r in pqc).items()],
        verdict='Ambiguous tuple attribution; ingress mapping unavailable; file-only replay. Linked LSTM enforcement disallowed.',
        exact_installed_rule_matches='unavailable: no alert-to-rule implementation, no installed rule, no switch ingress observation')
    (RUN/'attribution.json').write_text(json.dumps(results, indent=2)+'\n')
    table = ['| Evidence | Alert window | Full relevant replay | Interpretation |', '|---|---:|---:|---|',
      f'| Eligible packet scope | 32/32 | {len(selected)}/{len(raw)} | SSH packets excluded before sequence construction |',
      f'| Distinct directional five-tuples | {len(eligible_flows)} in 32 packets | See candidate_rule_coverage.csv | All scanner → target; 32-packet alert crosses ports |',
      f"| Candidate from first packet, TCP 54746 → {first_packet['dst_port']} | {candidates[0]['window_header_matches']}/32 | {candidates[0]['session_header_matches']}/{len(raw)} | Header matches conditional on ingress; no rule was installed |",
      f"| Any one observed candidate | {results['candidate_window_match_range'][0]}–{results['candidate_window_match_range'][1]}/32 | {results['candidate_session_match_range'][0]}–{results['candidate_session_match_range'][1]}/{len(raw)} | No uniquely selected tuple |",
      f'| Literal candidate rules versus live PQC | unavailable for simultaneous trial | 0/{len(pqc)} PQC; 0/{len(health)} PQC+health | Archived scan IPs differ; original addresses rejected by lab policy |',
      '| Switch ingress and alert→rule mapping | unavailable | unavailable | Cannot claim exact switch coverage or linked latency |']
    (RUN/'attribution_table.md').write_text('\n'.join(table)+'\n')
    print(json.dumps({k:results[k] for k in ('window_packets','window_distinct_directional_five_tuples','window_flags','candidate_window_match_range','candidate_session_match_range','window_span_ms','frozen_input_exact','live_pqc_packets','verdict')}, indent=2))


if __name__ == '__main__':
    main()
