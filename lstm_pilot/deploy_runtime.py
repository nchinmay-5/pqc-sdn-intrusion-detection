"""Stream verified ARM runtime files to the dedicated Pi environment."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile
import time
import zipfile

root=Path(__file__).resolve().parent
wheel=root/'wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl'
assert hashlib.sha256(wheel.read_bytes()).hexdigest()=='0b8f7d0423027ae8b90c7977c627f3379f325363a08224dffad9b4b2d684a83d'
destination='/home/chinmay/ids/lstm_pilot/venv/lib/python3.13/site-packages'
manifest={}
start=time.monotonic()
process=subprocess.Popen(['ssh','-C','-S','/tmp/lstm-pi-resume','chinmay@10.54.124.253',
                          'tar','-xzf','-','-C',destination],stdin=subprocess.PIPE)
with zipfile.ZipFile(wheel) as archive,tarfile.open(fileobj=process.stdin,mode='w|gz',compresslevel=1) as tar:
    for info in archive.infolist():
        if info.is_dir() or info.filename.startswith(('torch/test/','torch/include/')):continue
        data=archive.read(info)
        manifest[info.filename]=hashlib.sha256(data).hexdigest()
        entry=tarfile.TarInfo(info.filename)
        entry.size=len(data)
        entry.mode=0o644
        tar.addfile(entry,io.BytesIO(data))
process.stdin.close()
assert process.wait()==0
(root/'runtime_manifest.json').write_text(json.dumps(dict(
    wheel_sha256=hashlib.sha256(wheel.read_bytes()).hexdigest(),files=manifest,
    omitted=['torch/test/','torch/include/'],transfer_seconds=time.monotonic()-start),indent=2))
print('Transferred ARM runtime',time.monotonic()-start,flush=True)
