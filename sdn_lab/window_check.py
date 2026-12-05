"""Compare five-second capture-time windows with whole-capture frozen predictions."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from prepare_flows import FEATURES

def windows(path, out):
    with path.open('rb') as f:
        header = f.read(24)
        order = {b'\xd4\xc3\xb2\xa1':'<',b'\xa1\xb2\xc3\xd4':'>'}[header[:4]]
        anchor = None
        previous = None
        target = None
        packets = 0
        try:
            while record := f.read(16):
                sec,us,size,_ = struct.unpack(order+'IIII',record)
                stamp = sec*1000000+us
                if anchor is None: anchor=stamp
                slot=(stamp-anchor)//5000000
                if previous != slot:
                    if target: target.close()
                    target=(out/('%08d.pcap'%slot)).open('xb')
                    target.write(header)
                    previous=slot
                packet=f.read(size)
                assert len(packet)==size
                target.write(record+packet)
                packets+=1
        finally:
            if target: target.close()
    return packets

def main():
    report={}
    run=Path(tempfile.mkdtemp(prefix='windows_',dir=ROOT/'sdn_lab/validation'))
    bundle=ROOT/'sdn_lab/bundle'
    model=joblib.load(ROOT/'o5/artifacts/binary/best_model.joblib')
    for label,stem in [('plaintext','benign_plaintext_pico_008'),('portscan','attack_portscan_pi_009'),('pqc','benign_pqc_pi_001')]:
        folder=run/label
        folder.mkdir()
        count=windows(next((ROOT/'captures').glob('*/'+stem+'.pcap')),folder)
        rows=alerts=0
        inputs=sorted(folder.glob('*.pcap'))
        for path in inputs:
            csv=path.with_suffix('.csv')
            with path.with_suffix('.log').open('w') as log:
                subprocess.run(['java','-Djava.library.path=/nonexistent','-cp',str(bundle/'build')+':'+str(bundle/'lib/*'),'CompatiblePcap',str(path),str(csv)],stdout=log,stderr=subprocess.STDOUT,check=True)
            frame=pd.read_csv(csv)
            if len(frame):
                data=frame[list(FEATURES)].rename(columns=FEATURES).replace([np.inf,-np.inf],np.nan).clip(lower=0)
                alerts+=int(model.predict(data).sum())
            rows+=len(frame)
        report[label]=dict(packets=count,nonempty_windows=len(inputs),rows=rows,alerts=alerts)
        (run/'report.json').write_text(json.dumps(report,indent=2))
        print(label,report[label],flush=True)

if __name__=='__main__': main()
