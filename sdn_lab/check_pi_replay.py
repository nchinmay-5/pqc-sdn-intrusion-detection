"""Run preserved PCAP replays on the physical Pi, verify features and inference.

This is a deployment check, not a live capture/mitigation measurement.
"""
import argparse
import base64
from collections import Counter
import hashlib
import io
import json
from pathlib import Path
import selectors
import shlex
import subprocess
import tempfile
import time
import sys

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from prepare_flows import FEATURES


def receive(process, timeout=180):
    with selectors.DefaultSelector() as selector:
        selector.register(process.stdout, selectors.EVENT_READ)
        if not selector.select(timeout):
            raise TimeoutError('Pi worker response timed out')
    line = process.stdout.readline()
    if not line:
        raise RuntimeError('Pi worker exited; inspect ssh.log')
    return json.loads(line)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--host', default='chinmay@10.54.124.253')
    parser.add_argument('--control-path', default='/tmp/ids-pi-control2')
    args = parser.parse_args()
    run = Path(tempfile.mkdtemp(prefix='pi_replay_', dir=ROOT / 'sdn_lab/validation'))
    deploy = '/home/chinmay/ids/sdn_lab'
    checkpoint = ROOT / 'o5/artifacts/binary/best_model.joblib'
    sha = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    model = joblib.load(checkpoint)
    features = json.loads((checkpoint.parent / 'model_schema.json').read_text())['features']
    command = ['/home/chinmay/ids/venv/bin/python', deploy + '/pi_agent.py',
               '--model', deploy + '/best_model.joblib', '--expected-sha256', sha,
               '--schema', deploy + '/model_schema.json',
               '--mapping', deploy + '/bundle/mapping.json', '--bundle', deploy + '/bundle',
               '--output', deploy + '/runs/' + run.name]
    report = {'kind': 'physical_pi_offline_replay', 'checkpoint_sha256': sha,
              'limitations': ['No live capture, SDN mitigation, victim delivery or end-to-end timing tested.'],
              'captures': {}}
    started = time.monotonic()
    with (run / 'ssh.log').open('w') as log:
        process = subprocess.Popen(['ssh', '-o', 'BatchMode=yes', '-S', args.control_path,
                                    args.host, shlex.join(command)], stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE, stderr=log)
        try:
            report['ready'] = receive(process)
            report['ssh_and_worker_startup_seconds'] = time.monotonic() - started
            assert report['ready']['kind'] == 'ready'
            captures = [('plaintext', 'benign_plaintext', 'benign_plaintext_pico_008'),
                        ('portscan', 'attack_portscan', 'attack_portscan_pi_009'),
                        ('pqc', 'benign_pqc', 'benign_pqc_pi_001')]
            for name, category, stem in captures:
                data = (ROOT / 'captures' / category / (stem + '.pcap')).read_bytes()
                request = {'id': name, 'sha256': hashlib.sha256(data).hexdigest(),
                           'pcap': base64.b64encode(data).decode()}
                sent = time.monotonic()
                process.stdin.write((json.dumps(request) + '\n').encode())
                process.stdin.flush()
                result = receive(process)
                received = time.monotonic()
                (run / (name + '_result.json')).write_text(json.dumps(result))
                assert result['id'] == name and result['pcap_sha256'] == request['sha256']
                frame = pd.read_csv(io.StringIO(result['flows_csv']))
                frame.to_csv(run / (name + '.csv'), index=False)
                original = pd.read_csv(ROOT / 'extracted_final' / (stem + '.pcap_Flow.csv'))
                original = original[original.Protocol.isin([6, 17])]
                vectors = lambda df: Counter(tuple(row) for row in df[list(FEATURES)].to_numpy())
                exact = vectors(frame) == vectors(original)
                numeric = frame[list(FEATURES)].rename(columns=FEATURES)[features]
                cleaned = numeric.replace([np.inf, -np.inf], np.nan).clip(lower=0)
                probabilities = model.predict_proba(cleaned)
                error = float(np.max(np.abs(probabilities - np.asarray(result['probabilities']))))
                predictions_equal = np.array_equal(np.argmax(probabilities, axis=1), result['predictions'])
                report['captures'][name] = {
                    'rows': len(frame), 'all_20_features_exact': exact,
                    'predictions_equal_to_vm': predictions_equal,
                    'max_probability_absolute_error': error,
                    'attack_predictions': sum(result['predictions']),
                    'ssh_roundtrip_seconds': received - sent,
                    **{key: value for key, value in result.items() if key.endswith(('_seconds', '_kib'))}}
                (run / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
                print(name, json.dumps(report['captures'][name]), flush=True)
                assert exact and predictions_equal and error <= 1e-12
            process.stdin.write(b'{"kind":"stop"}\n')
            process.stdin.flush()
            process.stdin.close()
            assert process.wait(timeout=20) == 0
            assert hashlib.sha256(checkpoint.read_bytes()).hexdigest() == sha
        finally:
            if process.poll() is None:
                process.terminate()
                process.wait(timeout=10)
    print('Saved evidence:', run)


if __name__ == '__main__':
    main()
