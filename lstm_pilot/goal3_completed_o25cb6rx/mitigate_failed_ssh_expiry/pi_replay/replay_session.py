import ast
import base64
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import io
import ipaddress
import json
from pathlib import Path
import struct
import subprocess
import sys
import time

run = Path(__file__).resolve().parent
root = Path('/home/vboxuser/Desktop/Quant_enc')
source = root / 'o5/train_temporal.py'
reader = next(node for node in ast.parse(source.read_text()).body
              if isinstance(node, ast.FunctionDef) and node.name == 'read_packets')
scope = {'struct': struct}
exec(compile(ast.Module(body=[reader], type_ignores=[]), str(source), 'exec'), scope)
attacker = ipaddress.IPv4Address('192.168.181.140')
target = ipaddress.IPv4Address('192.168.181.1')
pair = tuple(ip.packed for ip in sorted((attacker, target)))

class PacketRecord(io.BytesIO):
    def open(self, mode):
        return self

packets = []
onset = None
with (run / 'syn_session.pcap').open('rb') as capture, (run / 'packets.jsonl').open('w') as log:
    header = capture.read(24)
    order, scale = {bytes.fromhex(magic): fmt for magic, fmt in (
        ('d4c3b2a1', ('<', 1000)), ('a1b2c3d4', ('>', 1000)),
        ('4d3cb2a1', ('<', 1)), ('a1b23c4d', ('>', 1))) }[header[:4]]
    while prefix := capture.read(16):
        sec, fraction, size, _ = struct.unpack(order + 'IIII', prefix)
        frame = capture.read(size)
        assert len(frame) == size
        stamp = sec * 10**9 + scale * fraction
        raw = prefix + frame
        records = scope['read_packets'](PacketRecord(header + raw))
        if not records:
            log.write(json.dumps(dict(capture_ns=stamp, eligible=False)) + '\n')
            continue
        assert records[0][1] == pair
        offset = 14 + 4 * (frame[14] & 15)
        flags = frame[offset + 13]
        probe = frame[26:30] == attacker.packed and flags & 0x12 == 0x02
        if probe and onset is None:
            onset = stamp
        log.write(json.dumps(dict(capture_ns=stamp, eligible=True, packet_index=len(packets),
                                  outbound_scan_syn=probe, flags=flags)) + '\n')
        packets.append((stamp, raw))
assert packets and onset is not None
assert all(left[0] <= right[0] for left, right in zip(packets, packets[1:]))
checkpoint = '82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54'
pilot = '/home/chinmay/ids/lstm_pilot'
command = ['ssh', '-S', '/tmp/lstm-pi-resume', '-o', 'BatchMode=yes',
           '-o', 'StrictHostKeyChecking=yes', 'chinmay@10.54.124.253',
           pilot + '/venv/bin/python', sys.argv[1], pilot, str(attacker), str(target)]

with (run / 'pi_stderr.log').open('w') as stderr, (run / 'decisions.jsonl').open('w') as decisions:
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr) as worker:
        ready = json.loads(worker.stdout.readline())
        assert ready['event'] == 'ready' and ready['checkpoint_sha256'] == checkpoint
        (run / 'ready.json').write_text(json.dumps(ready, indent=2))
        origin = time.monotonic_ns() + 50_000_000
        first_stamp = packets[0][0]
        onset_vm = origin + onset - first_stamp

        def send():
            with (run / 'schedule.jsonl').open('w') as log:
                for start in range(0, len(packets), 32):
                    batch = packets[start:start + 32]
                    deadline = origin + batch[-1][0] - first_stamp
                    request = dict(kind='chunk', id=start, pcap=base64.b64encode(
                        header + b''.join(raw for _, raw in batch)).decode())
                    payload = (json.dumps(request) + '\n').encode()
                    time.sleep(max(0, (deadline - time.monotonic_ns()) / 1e9))
                    sent = time.monotonic_ns()
                    worker.stdin.write(payload)
                    worker.stdin.flush()
                    log.write(json.dumps(dict(id=start, packets=len(batch), deadline_ns=deadline,
                                              sent_ns=sent, flushed_ns=time.monotonic_ns())) + '\n')
                worker.stdin.write(b'{"kind":"end"}\n')
                worker.stdin.close()

        counts = Counter()
        first = {}
        summary = None
        with ThreadPoolExecutor(max_workers=1) as executor:
            sender = executor.submit(send)
            for raw in worker.stdout:
                received = time.monotonic_ns()
                result = json.loads(raw)
                if result['event'] == 'end':
                    summary = result
                    break
                result['vm_received_monotonic_ns'] = received
                for decision in result['decisions']:
                    label = decision['prediction']
                    counts[label] += 1
                    first.setdefault(label, (received - onset_vm) / 1e9)
                decisions.write(json.dumps(result) + '\n')
            sender.result()
        assert worker.wait(timeout=10) == 0 and summary is not None
assert summary['eligible'] == len(packets) and summary['sequences'] == sum(counts.values())
assert summary['sequences'] * 32 + summary['partial_no_decision'] == len(packets)
portscan = first.get('PORTSCAN')
dos = first.get('DOS')
result = dict(summary, blocking_enabled=False, network_injection=False,
              classes={key: counts[key] for key in ('BENIGN', 'DOS', 'PORTSCAN')},
              verdict='detected' if portscan is not None else 'miss' if counts else 'unscored',
              first_portscan_seconds=portscan, first_dos_seconds=dos,
              earlier_dos_seconds=dos if dos is not None and (portscan is None or dos < portscan) else None,
              onset_basis='first outbound TCP SYN without ACK on the documented scan pair',
              onset_capture_ns=onset, onset_vm_monotonic_ns=onset_vm,
              captured_span_seconds=(packets[-1][0] - first_stamp) / 1e9,
              timing='one VM monotonic clock; each complete window released at its last recorded timestamp')
(run / 'results.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
