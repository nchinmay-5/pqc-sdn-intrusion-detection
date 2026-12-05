"""Execute the original packet reader and reproduce preserved normalized inputs."""
import ast
import collections
import hashlib
import json
from pathlib import Path
import struct
import tempfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
source = ROOT/'o5/train_temporal.py'
tree = ast.parse(source.read_text())
reader = next(node for node in tree.body if isinstance(node,ast.FunctionDef) and node.name=='read_packets')
namespace = {'struct':struct}
exec(compile(ast.Module(body=[reader],type_ignores=[]),str(source),'exec'),namespace)
run = Path(tempfile.mkdtemp(prefix='inputs_',dir=ROOT/'lstm_pilot'))
reference = np.load(ROOT/'o5/artifacts_temporal/sequences.npz',allow_pickle=False)
report = {'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'captures':{}}
for category,name in [('benign_pqc','benign_pqc_pi_001.pcap'),('attack_portscan','attack_portscan_pi_009.pcap')]:
    path = ROOT/'captures'/category/name
    records = namespace['read_packets'](path)
    pair = collections.Counter(r[1] for r in records).most_common(1)[0][0]
    selected = [r for r in records if r[1]==pair]
    n = len(selected)//32
    times = np.array([r[0] for r in selected])
    assert np.all(np.diff(times)>=0)
    x = np.array([[np.log1p(r[2]),0.,*r[3:]] for r in selected[:n*32]],dtype=np.float32)
    x[1:,1] = np.log1p(np.diff(times[:n*32])*1e6)
    x = x.reshape(n,32,8)
    x[:,0,1] = 0
    x = (x-reference['mean'])/reference['std']
    expected = reference['x'][reference['capture']==name]
    np.save(run/(name+'.npy'),x)
    report['captures'][name] = dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        eligible_packets=len(records),selected_packets=len(selected),sequences=n,
        partial_packets_no_decision=len(selected)%32,
        pair=['.'.join(map(str,ip)) for ip in pair],
        inputs_exact=np.array_equal(x,expected),max_input_difference=float(np.max(np.abs(x-expected))))
    assert np.array_equal(x,expected)
(run/'report.json').write_text(json.dumps(report,indent=2))
print(run)
print(json.dumps(report,indent=2))
