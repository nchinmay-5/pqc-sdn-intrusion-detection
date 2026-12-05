"""Isolated benign TCP pilot with physical Pi detection and raw capture retention."""
import base64
import json
import os
from pathlib import Path
import selectors
import signal
import struct
import subprocess
import sys
import tempfile
import time
from mininet.net import Mininet

ROOT=Path(__file__).resolve().parents[1]
PYTHON=ROOT.parent/'p-env/bin/python'
REMOTE='/home/chinmay/ids/lstm_pilot'
CONTROL='/tmp/lstm-pi-resume'


def receive(process):
    with selectors.DefaultSelector() as selector:
        selector.register(process.stdout,selectors.EVENT_READ)
        if not selector.select(120):raise TimeoutError('Pi worker')
    data=process.stdout.readline()
    if not data:raise RuntimeError('Pi worker exited')
    return json.loads(data)


def trial(mode):
    run=Path(tempfile.mkdtemp(prefix='live_'+mode+'_',dir=ROOT/'lstm_pilot'))
    net=Mininet(controller=None,autoSetMacs=True,autoStaticArp=True)
    processes=[]
    logs=[]
    def launch(command,name,host=None):
        log=(run/name).open('w')
        logs.append(log)
        p=(host.popen if host else subprocess.Popen)(command,stdout=log,stderr=subprocess.STDOUT)
        processes.append(p)
        return p
    switch=net.addSwitch('lt'+os.urandom(3).hex(),failMode='standalone')
    client=net.addHost('ltclient',ip='10.77.0.11/24')
    server=net.addHost('ltserver',ip='10.77.0.20/24')
    net.addLink(client,switch)
    net.addLink(server,switch)
    try:
        net.start()
        controllers=subprocess.check_output(['ovs-vsctl','get-controller',switch.name],text=True).strip()
        fail_mode=subprocess.check_output(['ovs-vsctl','get-fail-mode',switch.name],text=True).strip()
        if controllers or fail_mode!='standalone':
            raise RuntimeError('Detection-only switch isolation check failed')
        (run/'detection_only.json').write_text(json.dumps(dict(blocking_enabled=False,
            controller=controllers,fail_mode=fail_mode,switch=switch.name),indent=2))
        # Fresh standalone switch, with no IDS controller or mitigation API.
        workerlog=(run/'pi_stderr.log').open('w')
        logs.append(workerlog)
        worker=subprocess.Popen(['ssh','-S',CONTROL,'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','chinmay@10.54.124.253',
                    REMOTE+'/venv/bin/python',REMOTE+'/stream_worker.py',REMOTE],
                    stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=workerlog)
        processes.append(worker)
        ready=receive(worker)
        (run/'ready.json').write_text(json.dumps(ready,indent=2))
        pcap=run/'traffic.pcap'
        capture=launch(['tcpdump','-U','-n','-s','0','-i',str(server.defaultIntf()),
                       '-w',str(pcap),'tcp and not port 22'],'capture.log',server)
        for _ in range(100):
            if pcap.exists() and pcap.stat().st_size>=24:break
            time.sleep(.05)
        else:raise RuntimeError('Capture header unavailable')
        telemetry_mode='pqc' if mode=='pqc_health' else mode
        if mode!='health':
            receiver=launch([str(PYTHON),str(ROOT/'lstm_pilot/telemetry.py'),'server',telemetry_mode,'10.77.0.20'],'receiver.log',server)
            time.sleep(.5)
        sent_at=time.monotonic_ns()
        sender=launch([str(PYTHON),str(ROOT/'lstm_pilot/telemetry.py'),'client',telemetry_mode,'10.77.0.20'],'sender.log',client)
        health=launch([str(PYTHON),str(ROOT/'lstm_pilot/telemetry.py'),'client','health','10.77.0.20'],
                      'health.log',client) if mode=='pqc_health' else None
        packets=0
        index=0
        ended=None
        with pcap.open('rb') as stream,(run/'decisions.jsonl').open('w') as output:
            header=stream.read(24)
            order={b'\xd4\xc3\xb2\xa1':'<',b'\xa1\xb2\xc3\xd4':'>'}[header[:4]]
            buffer=b''
            while True:
                if sender.poll() is not None and (health is None or health.poll() is not None) and ended is None:
                    if sender.returncode:raise RuntimeError('Telemetry sender failed')
                    if health and health.returncode:raise RuntimeError('Health-check client failed')
                    ended=time.monotonic()
                if ended is not None and time.monotonic()-ended>2 and capture.poll() is None:
                    capture.send_signal(signal.SIGINT)
                    capture.wait(timeout=5)
                buffer+=stream.read()
                offset=0
                while len(buffer)-offset>=16:
                    size=struct.unpack_from(order+'I',buffer,offset+8)[0]
                    if len(buffer)-offset<16+size:break
                    offset+=16+size
                    packets+=1
                if offset:
                    index+=1
                    sent=time.monotonic_ns()
                    worker.stdin.write((json.dumps(dict(kind='chunk',id=index,pcap=base64.b64encode(header+buffer[:offset]).decode()))+'\n').encode())
                    worker.stdin.flush()
                    result=receive(worker)
                    result.update(vm_send_ns=sent,vm_receive_ns=time.monotonic_ns(),vm_receive_unix_ns=time.time_ns(),
                                  traffic_start_vm_ns=sent_at,capture_packets_seen=packets)
                    output.write(json.dumps(result)+'\n')
                    output.flush()
                    buffer=buffer[offset:]
                if capture.poll() is not None:
                    assert not buffer
                    break
                time.sleep(.25)
        worker.stdin.write(b'{"kind":"end"}\n')
        worker.stdin.flush()
        summary=receive(worker)
        summary.update(mode=mode,packets=packets,blocking_enabled=False,run=str(run))
        worker.stdin.close()
        assert worker.wait(timeout=10)==0
        if mode!='health':assert receiver.wait(timeout=10)==0
        (run/'summary.json').write_text(json.dumps(summary,indent=2))
        print(run,flush=True)
    finally:
        for process in reversed(processes):
            if process.poll() is None:
                process.terminate()
                try:process.wait(timeout=5)
                except subprocess.TimeoutExpired:process.kill();process.wait()
        net.stop()
        for log in logs:log.close()

if __name__=='__main__':
    modes=sys.argv[1:] or ['plaintext','pqc','health']
    if any(mode not in ('plaintext','pqc','health','pqc_health') for mode in modes):
        sys.exit('Usage: live.py [plaintext|pqc|health|pqc_health ...]')
    for mode in modes:trial(mode)
