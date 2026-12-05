"""VM capture windows streamed to a persistent physical-Pi IDS worker.

Detection only. SSH provides authenticated encrypted transport. SSH packets are
excluded from capture. Live mode needs capture privileges on the VM.
"""
import os
import urllib.request
import argparse
import base64
from collections import deque
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from realtime_ids import live_windows
from sdn_lab.check_pi_replay import receive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--iface')
    source.add_argument('--pcap', nargs='+', type=Path)
    parser.add_argument('--pi', default='chinmay@10.54.124.253')
    parser.add_argument('--control-path', default='/tmp/ids-pi-control2')
    parser.add_argument('--window-seconds', type=float, default=5)
    parser.add_argument('--duration', type=float, default=60)
    parser.add_argument('--bpf', default='ip and (tcp or udp)')
    parser.add_argument('--host')
    args = parser.parse_args()
    args.include_ssh = False
    if args.window_seconds <= 0 or args.duration < 0:
        parser.error('Window must be positive; duration must be nonnegative')
    run = Path(tempfile.mkdtemp(prefix='pi_monitor_', dir=ROOT / 'sdn_lab/validation'))
    deploy = '/home/chinmay/ids/sdn_lab'
    checkpoint = ROOT / 'o5/artifacts/binary/best_model.joblib'
    sha = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    remote = ['/home/chinmay/ids/venv/bin/python', deploy + '/pi_agent.py',
              '--model', deploy + '/best_model.joblib', '--expected-sha256', sha,
              '--schema', deploy + '/model_schema.json', '--bundle', deploy + '/bundle',
              '--mapping', deploy + '/bundle/mapping.json', '--output', deploy + '/runs/' + run.name]
    summary = {'mode': 'live' if args.iface else 'offline_replay', 'status': 'running',
               'model_sha256': sha, 'windows_completed': 0, 'max_pending_windows': 0,
               'capture': {}, 'error': None, 'mitigation_enabled': bool(os.environ.get('IDS_POLICY')),
               'window_seconds': args.window_seconds if args.iface else None,
               'limits': {'pending_windows': 8, 'encoded_window_mib': 24},
               'timing': 'VM monotonic queue/roundtrip and Pi-local duration; no clock synchronization assumed.'}
    print('Results:', run, flush=True)
    with (run / 'ssh.log').open('w') as log:
        process = subprocess.Popen(['ssh', '-o', 'BatchMode=yes', '-S', args.control_path,
                                    args.pi, shlex.join(remote)], stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=log)
        pending = deque()

        def score(path, index, queued):
            worker_started = time.monotonic()
            data = path.read_bytes()
            request = {'id': index, 'pcap': base64.b64encode(data).decode(),
                       'sha256': hashlib.sha256(data).hexdigest()}
            if os.environ.get('IDS_POLICY'):
                request['policy'] = json.loads(Path(os.environ['IDS_POLICY']).read_text())
            if len(request['pcap']) > 24 * 1024 * 1024 - 1024:
                raise ValueError('Capture window too large for Pi worker')
            sent = time.monotonic()
            process.stdin.write((json.dumps(request) + '\n').encode())
            process.stdin.flush()
            result = receive(process)
            received = time.monotonic()
            if result.get('id') != index or result.get('pcap_sha256') != request['sha256']:
                raise ValueError('Pi response does not match capture window')
            result.update({'vm_queue_seconds': worker_started - queued,
                           'vm_roundtrip_seconds': received - sent,
                           'vm_window_close_to_response_seconds': received - queued,
                           'vm_response_monotonic_ns': time.monotonic_ns(), 'capture': str(path)})
            for envelope in result.get('requests', []):
                message = urllib.request.Request('http://127.0.0.1:18080/v1/mitigate',
                    data=json.dumps(envelope).encode(), headers={'Content-Type': 'application/json'})
                with urllib.request.urlopen(message, timeout=3) as response:
                    result.setdefault('controller_responses', []).append(json.load(response))
            (run / ('batch_%06d.json' % index)).write_text(json.dumps(result, allow_nan=False))
            summary['windows_completed'] += 1
            print('Window %d: %d flows, %d alerts, %.3fs since window closed' %
                  (index, len(result['predictions']), sum(result['predictions']), received - queued), flush=True)

        def collect():
            while pending and pending[0].done():
                pending.popleft().result()

        try:
            summary['worker'] = receive(process)
            if summary['worker'].get('kind') != 'ready':
                raise RuntimeError('Pi worker did not become ready')
            if os.environ.get('IDS_READY'):
                Path(os.environ['IDS_READY']).touch()
            with ThreadPoolExecutor(max_workers=1) as worker:
                windows = iter(args.pcap) if args.pcap else live_windows(args, run, summary['capture'], on_tick=collect)
                try:
                    for index, path in enumerate(windows, 1):
                        collect()
                        if len(pending) >= 8:
                            raise RuntimeError('Eight-window backlog exceeded; capture files retained, no silent drops')
                        pending.append(worker.submit(score, path, index, time.monotonic()))
                        summary['max_pending_windows'] = max(summary['max_pending_windows'], len(pending))
                finally:
                    if not args.pcap:
                        windows.close()
                for future in pending:
                    future.result()
            process.stdin.write(b'{"kind":"stop"}\n')
            process.stdin.flush()
            process.stdin.close()
            if process.wait(timeout=20):
                raise RuntimeError('Pi worker failed at shutdown')
            summary['status'] = 'complete'
        except (Exception, KeyboardInterrupt) as error:
            summary.update(status='failed', error=str(error) or type(error).__name__)
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=10)
            summary['checkpoint_verified_unchanged'] = hashlib.sha256(checkpoint.read_bytes()).hexdigest() == sha
            (run / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    if summary['status'] != 'complete':
        parser.exit(1, summary['error'] + '\n')


if __name__ == '__main__':
    main()
