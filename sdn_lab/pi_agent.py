"""Persistent PCAP-to-frozen-prediction worker. Communicates through SSH JSON lines.

No network capture, model fitting, threshold tuning, or mitigation side effects.
The caller owns its bounded input queue. One request is processed at a time.
"""
import secrets
from security import signed, validate_flow
import argparse
import base64
import hashlib
import importlib.metadata
import json
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import time
import warnings

import joblib
import numpy as np
import pandas as pd
from sklearn.exceptions import InconsistentVersionWarning


def emit(value):
    print(json.dumps(value, allow_nan=False), flush=True)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', type=Path, required=True)
    parser.add_argument('--expected-sha256', required=True)
    parser.add_argument('--schema', type=Path, required=True)
    parser.add_argument('--mapping', type=Path, required=True)
    parser.add_argument('--bundle', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    if digest(args.model) != args.expected_sha256:
        raise ValueError('Frozen model checksum mismatch')
    schema = json.loads(args.schema.read_text())
    mapping = json.loads(args.mapping.read_text())
    features = schema['features']
    if list(mapping.values()) != features:
        raise ValueError('Extractor mapping differs from frozen schema')
    with warnings.catch_warnings():
        warnings.simplefilter('error', InconsistentVersionWarning)
        model = joblib.load(args.model)
    if list(model.feature_names_in_) != features or list(model.classes_) != [0, 1]:
        raise ValueError('Frozen model feature/class mismatch')
    if schema['classes'] != ['BENIGN', 'ATTACK']:
        raise ValueError('Unexpected class mapping')
    emit({'kind': 'ready', 'model_sha256': digest(args.model),
          'versions': {name: importlib.metadata.version(name) for name in
                       ['scikit-learn', 'numpy', 'pandas', 'scipy', 'joblib']}})
    for number, line in enumerate(sys.stdin, 1):
        # Limits prevent accidental unbounded in-memory transfers over trusted SSH.
        if len(line) > 24 * 1024 * 1024:
            raise ValueError('Window exceeds 24 MiB encoded limit')
        request = json.loads(line)
        if request.get('kind') == 'stop':
            break
        if shutil.disk_usage(args.output).free < 128 * 1024 * 1024 + len(line):
            raise RuntimeError('Insufficient Pi storage; refusing another retained capture window')
        started, cpu = time.monotonic(), time.process_time()
        batch = args.output / ('batch_%06d' % number)
        batch.mkdir()
        pcap = batch / 'input.pcap'
        pcap.write_bytes(base64.b64decode(request['pcap'], validate=True))
        if digest(pcap) != request['sha256']:
            raise ValueError('Window checksum mismatch')
        extracted = batch / 'flows.csv'
        with (batch / 'extractor.log').open('w') as log:
            subprocess.run(['java', '-Xmx192m', '-Djava.library.path=/nonexistent',
                            '-cp', str(args.bundle / 'build') + ':' + str(args.bundle / 'lib/*'),
                            'CompatiblePcap', str(pcap), str(extracted)],
                           stdout=log, stderr=subprocess.STDOUT, check=True, timeout=120)
        extraction = time.monotonic() - started
        frame = pd.read_csv(extracted)
        numeric = frame[list(mapping)].rename(columns=mapping).apply(pd.to_numeric, errors='raise')
        cleaned = numeric[features].replace([np.inf, -np.inf], np.nan).clip(lower=0)
        cleaned.to_csv(batch / 'features.csv', index=False)
        prediction_started = time.monotonic()
        probabilities = []
        # Modest batches keep prediction working memory bounded; estimator is unchanged.
        for offset in range(0, len(cleaned), 128):
            probabilities.extend(model.predict_proba(cleaned.iloc[offset:offset + 128]).tolist())
        inference = time.monotonic() - prediction_started
        result = {'kind': 'result', 'id': request['id'], 'pcap_sha256': digest(pcap),
                  'flows_csv': extracted.read_text(), 'probabilities': probabilities,
                  'predictions': [int(np.argmax(row)) for row in probabilities],
                  'extraction_seconds': extraction, 'inference_seconds': inference,
                  'worker_seconds': time.monotonic() - started,
                  'python_cpu_seconds': time.process_time() - cpu,
                  'python_peak_rss_kib': resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  'children_peak_rss_kib': resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss,
                  'missing_or_infinite_cells': int(cleaned.isna().sum().sum()),
                  'negative_cells_clipped': int((numeric < 0).sum().sum())}
        if 'policy' in request:
            policy = request['policy']
            requests = []
            seen = set()
            for (_, row), prediction in zip(frame.iterrows(), result['predictions']):
                if prediction != 1:
                    continue
                src, dst = row['Src IP'], row['Dst IP']
                sport, dport = int(row['Src Port']), int(row['Dst Port'])
                if src == policy['victim']:
                    src, dst, sport, dport = dst, src, dport, sport
                key = (src, dst, sport, dport, int(row['Protocol']))
                if key in seen or src not in policy['clients'] or dst != policy['victim']:
                    continue
                payload = dict(run_id=policy['run_id'], request_id=secrets.token_hex(16),
                               operation='mitigate', src_ip=src, dst_ip=dst, src_port=sport,
                               dst_port=dport, ip_proto=key[-1], ttl=8)
                validate_flow(payload, policy)
                requests.append(signed(payload, bytes.fromhex(policy['key'])))
                seen.add(key)
            result['requests'] = requests
        # CPU excludes Java; peak RSS values are high-water marks, not total system use.
        (batch / 'result.json').write_text(json.dumps(result, allow_nan=False))
        emit(result)
    if digest(args.model) != args.expected_sha256:
        raise ValueError('Frozen model changed during processing')


if __name__ == '__main__':
    main()
