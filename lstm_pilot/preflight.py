"""Read-only model/capture inventory for the requested LSTM pilot."""
import hashlib
import importlib.metadata as metadata
import json
import platform
from pathlib import Path
import subprocess
import tempfile
import zipfile

ROOT=Path(__file__).resolve().parents[1]
run=Path(tempfile.mkdtemp(prefix='preflight_',dir=ROOT/'lstm_pilot'))
report={'status':'blocked_missing_original_temporal_artifacts','vm':{'hostname':platform.node(),'architecture':platform.machine(),'python':platform.python_version()},'captures':{},'archives':{}}
for name in ['numpy','pandas','scikit-learn','torch','tensorflow','keras','scapy']:
    try: value=metadata.version(name)
    except metadata.PackageNotFoundError: value=None
    report['vm'].setdefault('packages',{})[name]=value
for relative in ['captures/benign_pqc/benign_pqc_pi_001.pcap','captures/attack_portscan/attack_portscan_pi_009.pcap','host_agent.py','o5/artifacts/binary/best_model.joblib']:
    path=ROOT/relative
    report['captures'][relative]={'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
for path in [ROOT.parent/'qunat_.zip',ROOT/'captures.zip']:
    with zipfile.ZipFile(path) as archive:
        matches=[n for n in archive.namelist() if any(x in n.lower() for x in ['lstm','artifacts_temporal','sequence','.keras','.onnx','.ipynb']) or n.lower().endswith(('.pt','.pth','.h5'))]
        report['archives'][str(path)]=matches
search=['find','/home/vboxuser','/media','/mnt','-type','f','(','-iname','*.pt','-o','-iname','*.pth','-o','-iname','*.keras','-o','-iname','*.h5','-o','-iname','*lstm*','-o','-iname','*temporal*','-o','-iname','*.onnx',')']
result=subprocess.run(search,capture_output=True,text=True)
(run/'vm_search.txt').write_text(result.stdout)
(run/'vm_search_errors.txt').write_text(result.stderr)
report['vm_search_exit_code']=result.returncode
remote=r"""hostname; uname -m; python3 -V; df -h /; cat /proc/device-tree/model; printf '\n'; find /home/chinmay /media /mnt -type f \( -iname '*.pt' -o -iname '*.pth' -o -iname '*.keras' -o -iname '*.h5' -o -iname '*temporal*' -o -iname '*lstm*' -o -iname '*.onnx' \) 2>/dev/null; /home/chinmay/ids/venv/bin/python -m pip freeze"""
pi=subprocess.run(['ssh','-o','BatchMode=yes','-S','/tmp/lstm-pi-control','chinmay@10.54.124.253',remote],capture_output=True,text=True,timeout=60)
(run/'pi_inventory.txt').write_text(pi.stdout+pi.stderr)
report['pi_inventory_exit_code']=pi.returncode
report['missing']=['Saved LSTM checkpoint','Original model definition and load/evaluation code','Fitted normalization values','Class mapping and original decision rule','Original 32-eligible-TCP-packet sequence builder including filtering, grouping, direction, timing, feature order, overlap, boundaries and partial-sequence handling']
report['requested_temporal_directory_exists']=(ROOT/'o5/artifacts_temporal').exists()
(run/'inventory.json').write_text(json.dumps(report,indent=2)+'\n')
print(run)
