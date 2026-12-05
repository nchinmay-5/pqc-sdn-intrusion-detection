"""Compare actual VM/Pi tensors and probabilities with original saved predictions."""
import json
from pathlib import Path
import sys
import numpy as np

root=Path(__file__).resolve().parents[1]
vm,pi,output=map(Path,sys.argv[1:4])
report={}
references=np.load(root/'o5/artifacts_temporal/LSTM/predictions.npz')
for filename in ['benign_pqc_pi_001.pcap','attack_portscan_pi_009.pcap']:
    a=np.load(vm/(filename+'.npz'))
    b=np.load(pi/(filename+'.npz'))
    expected=references['pqc_probabilities'] if filename.startswith('benign') else references['test_probabilities'][references['test_capture']==filename]
    report[filename]=dict(sequences=len(a['inputs']),
        inputs_equal=np.array_equal(a['inputs'],b['inputs']),
        maximum_input_difference=float(np.max(np.abs(a['inputs']-b['inputs']))),
        label_disagreements=int(np.sum(a['predictions']!=b['predictions'])),
        maximum_probability_difference=float(np.max(np.abs(a['probabilities']-b['probabilities']))),
        vm_original_maximum_probability_difference=float(np.max(np.abs(a['probabilities']-expected))),
        vm_original_label_disagreements=int(np.sum(a['predictions']!=expected.argmax(1))))
output.write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
assert all(r['inputs_equal'] and r['label_disagreements']==0 and r['maximum_probability_difference']<=1e-5 and r['vm_original_label_disagreements']==0 for r in report.values())
