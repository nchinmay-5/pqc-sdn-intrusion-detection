"""Local checks; mocked Pi transport does not establish physical-Pi validation."""
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import threading
import unittest
from unittest.mock import patch

import live_scoring as live
from server import CHECKPOINT, CONTROL, REMOTE, RECORDINGS, ROOT

class Session:
    def __init__(self, path):
        self.path=Path(path); self.closed=threading.Event(); self.lock=threading.RLock()
        self.procs=[];self.events=[]
        self.live_pi=dict(state='connecting',classes={},prediction=None,decisions=0,
                          packets=0,eligible=0,partial=0,last_decision_ns=None)
        self.pi=dict(prediction='PORTSCAN',classes={'PORTSCAN':99})
    def emit(self,event,**fields): self.events.append(dict(event=event,**fields))

class Checks(unittest.TestCase):
    def test_partial_capture_writes(self):
        for order in ['<','>']:
            record=struct.pack(order+'IIII',1,2,10,10)+b'x'*10
            for split in range(len(record)+1):
                whole,tail,count=live.complete_records(record[:split],order)
                self.assertEqual(count,int(split==len(record)))
                if not whole:
                    whole,tail,count=live.complete_records(tail+record[split:],order)
                self.assertEqual(whole,record);self.assertEqual(tail,b'')

    def test_invalid_record_size(self):
        with self.assertRaises(ValueError):
            live.complete_records(struct.pack('<IIII',0,0,999999,999999),'<')

    def test_live_results_are_separate(self):
        with tempfile.TemporaryDirectory() as directory:
            s=Session(directory)
            header=bytes.fromhex('d4c3b2a1')+struct.pack('<HHIIII',2,4,0,0,65535,1)
            record=struct.pack('<IIII',1,0,54,54)+b'x'*54
            (s.path/'live_telemetry.pcap').write_bytes(header+record*32)
            class Worker:
                def __init__(self,*args):self.ready={'host':'test-double'}
                def send(self,header,records,index):
                    s.closed.set()
                    return dict(eligible=32,partial=0,decisions=[{'prediction':'BENIGN'}])
                def close(self):pass
            class Capture:
                def poll(self):return None
                def send_signal(self,sig):pass
            with patch.object(live,'PiWorker',Worker):
                live.score_live(s,Capture(),CHECKPOINT,CONTROL,REMOTE)
            self.assertEqual(s.live_pi['classes'],{'BENIGN':1})
            self.assertEqual(s.live_pi['packets'],32)
            self.assertEqual(s.pi['classes'],{'PORTSCAN':99})
            self.assertTrue(any(e['event']=='live_pi_prediction' for e in s.events))

    def test_pi_failure_explicit(self):
        with tempfile.TemporaryDirectory() as directory:
            s=Session(directory)
            class Capture:
                stopped=False
                def poll(self):return None
                def send_signal(self,sig):self.stopped=True
            capture=Capture()
            with patch.object(live,'PiWorker',side_effect=ConnectionError('Pi disconnected')):
                live.score_live(s,capture,CHECKPOINT,CONTROL,REMOTE)
            self.assertEqual(s.live_pi['state'],'unavailable')
            self.assertIsNone(s.live_pi['prediction'])
            self.assertTrue(capture.stopped)

    def test_real_frozen_model_locally(self):
        """Real model and preprocessing, replacing only SSH with a local process."""
        original=subprocess.Popen
        observations={}
        for attack, (path,pair) in list(RECORDINGS.items())+[
            ('benign',(ROOT/'captures/benign_pqc/benign_pqc_pi_001.pcap',['10.159.48.209','10.159.48.253']))]:
            # Use the recording's dominant pair for the benign original capture.
            if attack=='benign':
                import ast,collections,ipaddress
                node=next(n for n in ast.parse((ROOT/'o5/train_temporal.py').read_text()).body if getattr(n,'name','')=='read_packets')
                scope={'struct':struct};exec(compile(ast.Module(body=[node],type_ignores=[]),'reader','exec'),scope)
                selected=collections.Counter(r[1] for r in scope['read_packets'](path)).most_common(1)[0][0]
                pair=[str(ipaddress.ip_address(p)) for p in selected]
            def local_process(cmd,**kw):
                return original([str(ROOT/'lstm_pilot/venv/bin/python'),str(ROOT/'lstm_pilot/stream_worker.py'),str(ROOT),*pair],**kw)
            with tempfile.TemporaryDirectory() as directory:
                s=Session(directory)
                with patch.object(live.subprocess,'Popen',side_effect=local_process):
                    worker=live.PiWorker(s,pair,'local',CHECKPOINT,CONTROL,REMOTE)
                try:
                    data=path.read_bytes();result=worker.send(data[:24],data[24:],0)
                    counts={}
                    for d in result['decisions']:counts[d['prediction']]=counts.get(d['prediction'],0)+1
                    observations[attack]=dict(classes=counts,eligible=result['eligible'],partial=result['partial'])
                    self.assertTrue(result['decisions'])
                    if attack=='benign':self.assertEqual(set(counts),{'BENIGN'})
                    if attack=='portscan':self.assertEqual(counts,{'PORTSCAN':92,'DOS':7})
                finally:worker.close()
        (ROOT/'pqc_dashboard/verification/local_scoring_results.json').write_text(json.dumps(dict(scope='Real frozen model on VM; not physical Pi or live network test',results=observations),indent=2)+'\n')
        print(json.dumps(observations))

if __name__=='__main__':unittest.main(verbosity=2)
