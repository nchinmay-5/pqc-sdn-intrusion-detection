"""Run the original frozen LSTM on preserved captures with separate timings."""
import ast
import collections
import hashlib
import json
from pathlib import Path
import platform
import resource
import struct
import sys
import time

started = time.monotonic()
import numpy as np
import torch
from torch import nn
imports_seconds = time.monotonic() - started


def main():
    root, output = map(Path, sys.argv[1:3])
    output.mkdir(parents=True, exist_ok=False)
    source = root / 'o5/train_temporal.py'
    tree = ast.parse(source.read_text())
    definitions = [node for node in tree.body
                   if isinstance(node, (ast.FunctionDef, ast.ClassDef))
                   and node.name in ('read_packets', 'TemporalModel')]
    namespace = dict(struct=struct, nn=nn)
    exec(compile(ast.Module(body=definitions, type_ignores=[]), str(source), 'exec'), namespace)
    torch.set_num_threads(4)
    started = time.monotonic()
    path = root / 'o5/artifacts_temporal/LSTM/model.pt'
    checkpoint = torch.load(path, map_location='cpu', weights_only=True)
    model = namespace['TemporalModel']('LSTM')
    model.load_state_dict(checkpoint['state_dict'])
    model.eval()
    report = dict(host=platform.node(), architecture=platform.machine(),
                  python=platform.python_version(), torch=torch.__version__, numpy=np.__version__,
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  checkpoint_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  imports_seconds=imports_seconds, model_startup_seconds=time.monotonic()-started,
                  batch_size=128, captures={})
    for name in sys.argv[3:]:
        capture = Path(name)
        started = time.monotonic()
        records = namespace['read_packets'](capture)
        pair = collections.Counter(row[1] for row in records).most_common(1)[0][0]
        selected = [row for row in records if row[1] == pair]
        count = len(selected) // 32
        times = np.array([row[0] for row in selected])
        assert np.all(np.diff(times) >= 0)
        inputs = np.array([[np.log1p(row[2]), 0., *row[3:]]
                           for row in selected[:count*32]], dtype=np.float32)
        inputs[1:, 1] = np.log1p(np.diff(times[:count*32])*1e6)
        inputs = inputs.reshape(count, 32, 8)
        inputs[:, 0, 1] = 0
        inputs = (inputs-np.array(checkpoint['mean'],dtype=np.float32))/np.array(checkpoint['std'],dtype=np.float32)
        preprocessing = time.monotonic()-started
        started = time.monotonic()
        with torch.inference_mode():
            probabilities = np.concatenate([model(torch.from_numpy(inputs[i:i+128])).softmax(1).numpy()
                                            for i in range(0,count,128)])
        inference = time.monotonic()-started
        np.savez_compressed(output/(capture.name+'.npz'), inputs=inputs,
                            probabilities=probabilities, predictions=probabilities.argmax(1))
        report['captures'][capture.name] = dict(
            sha256=hashlib.sha256(capture.read_bytes()).hexdigest(),
            eligible_packets=len(records), selected_packets=len(selected), sequences=count,
            partial_no_decision=len(selected)%32, preprocessing_seconds=preprocessing,
            inference_seconds=inference,
            peak_process_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
            classes={label:int((probabilities.argmax(1)==i).sum())
                     for i,label in enumerate(checkpoint['classes'])})
    (output/'report.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
