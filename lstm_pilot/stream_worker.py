"""Persistent detection-only LSTM, preserving IP-pair sequence state across chunks."""
import ast
import base64
import hashlib
from ipaddress import IPv4Address
import json
from pathlib import Path
import resource
import struct
import sys
import tempfile
import time
started=time.monotonic()
import numpy as np
import torch
from torch import nn

root=Path(sys.argv[1])
tree=ast.parse((root/'o5/train_temporal.py').read_text())
definitions=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in ('read_packets','TemporalModel')]
scope=dict(nn=nn,struct=struct)
exec(compile(ast.Module(body=definitions,type_ignores=[]),'original_temporal','exec'),scope)
torch.set_num_threads(4)
checkpoint=torch.load(root/'o5/artifacts_temporal/LSTM/model.pt',map_location='cpu',weights_only=True)
model=scope['TemporalModel']('LSTM')
model.load_state_dict(checkpoint['state_dict'])
model.eval()
mean=np.array(checkpoint['mean'],dtype=np.float32)
std=np.array(checkpoint['std'],dtype=np.float32)
pair_ips=sorted(sys.argv[2:] or ['10.77.0.11','10.77.0.20'],key=IPv4Address)
if len(pair_ips)!=2 or pair_ips[0]==pair_ips[1]:
    sys.exit('Pass exactly two distinct IPv4 endpoints')
pair=tuple(IPv4Address(ip).packed for ip in pair_ips)
pending=[]
eligible=0
sequences=0

def emit(value):
    print(json.dumps(value,allow_nan=False),flush=True)

emit(dict(event='ready',host=__import__('platform').node(),startup_seconds=time.monotonic()-started,
          checkpoint_sha256=hashlib.sha256((root/'o5/artifacts_temporal/LSTM/model.pt').read_bytes()).hexdigest()))
with tempfile.TemporaryDirectory(prefix='lstm_input_') as directory:
    path=Path(directory)/'chunk.pcap'
    for line in sys.stdin:
        request=json.loads(line)
        if request['kind']=='end':
            emit(dict(event='end',eligible=eligible,sequences=sequences,partial_no_decision=len(pending)))
            break
        start=time.monotonic()
        path.write_bytes(base64.b64decode(request['pcap']))
        records=scope['read_packets'](path)
        decisions=[]
        for row in records:
            if row[1]!=pair:continue
            eligible+=1
            pending.append(row)
            if len(pending)<32:continue
            times=np.array([r[0] for r in pending])
            assert np.all(np.diff(times)>=0)
            x=np.array([[np.log1p(r[2]),0.,*r[3:]] for r in pending],dtype=np.float32)
            x[1:,1]=np.log1p(np.diff(times)*1e6)
            x=(x-mean)/std
            infer=time.monotonic()
            with torch.inference_mode():
                probabilities=model(torch.from_numpy(x[None])).softmax(1).numpy()[0]
            duration=time.monotonic()-infer
            decisions.append(dict(sequence=sequences,packet_start=sequences*32,
                first_packet_unix=pending[0][0],last_packet_unix=pending[-1][0],
                packet_wait_seconds=pending[-1][0]-pending[0][0],
                inference_seconds=duration,probabilities=probabilities.tolist(),
                prediction=checkpoint['classes'][int(probabilities.argmax())],
                input_sha256=hashlib.sha256(x.tobytes()).hexdigest(),
                pair=pair_ips))
            sequences+=1
            pending=[]
        elapsed=time.monotonic()-start
        emit(dict(event='chunk',id=request['id'],eligible=eligible,sequences=sequences,
                  partial=len(pending),decisions=decisions,processing_seconds=elapsed,
                  preprocessing_seconds=elapsed-sum(d['inference_seconds'] for d in decisions),
                  peak_process_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss))
