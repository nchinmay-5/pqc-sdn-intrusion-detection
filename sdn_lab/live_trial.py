"""Isolated Mininet trial with two fixed low-rate UDP echo streams and a scoped rule probe."""
import argparse
import json
import os
from pathlib import Path
import secrets
import signal
import socket
import subprocess as sp
import sys
import tempfile
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sdn_lab.security import signed

VICTIM = '10.77.0.20'
CLIENTS = {'10.77.0.11': 1, '10.77.0.12': 2}


def traffic(role, address):
    if role == 'health_client':
        # One fixed closed service, one connection attempt per second.
        for seq in range(30):
            with socket.socket() as probe:
                probe.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
                probe.bind((address,42000))
                probe.settimeout(.3)
                stamp=time.monotonic_ns()
                outcome=probe.connect_ex((VICTIM,8081))
                print(stamp,seq,outcome,flush=True)
            time.sleep(max(0,1-(time.monotonic_ns()-stamp)/1e9))
        return
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    if role == 'receiver':
        sock.bind((VICTIM, 8080))
        while True:
            data, peer = sock.recvfrom(256)
            print(time.monotonic_ns(), peer[0], data.decode(), flush=True)
            sock.sendto(data, peer)
    sock.bind((address, 41000))
    sock.settimeout(.09)
    for seq in range(150):
        start = time.monotonic_ns()
        sock.sendto(str(seq).encode(), (VICTIM, 8080))
        try:
            echoed = sock.recv(256)
            rtt = (time.monotonic_ns()-start)/1e6 if echoed == str(seq).encode() else -1
        except socket.timeout:
            rtt = -1
        print(start, seq, rtt, flush=True)
        time.sleep(max(0, .2-(time.monotonic_ns()-start)/1e9))


def trial(mode):
    from mininet.net import Mininet
    from mininet.node import RemoteController
    run = Path(tempfile.mkdtemp(prefix=mode+'_', dir=ROOT/'sdn_lab/validation'))
    bridge = 'ids'+secrets.token_hex(3)
    mirror = bridge+'m'
    net = Mininet(controller=None, build=False, autoSetMacs=True, autoStaticArp=True)
    processes, logs = [], []
    def spawn(cmd, name, host=None, **kwargs):
        log = (run/name).open('w')
        logs.append(log)
        proc = (host.popen if host else sp.Popen)(cmd, stdout=log, stderr=sp.STDOUT, **kwargs)
        processes.append(proc)
        return proc
    def ovs(*args):
        return sp.check_output(['ovs-vsctl',*args], text=True).strip()
    secret = secrets.token_bytes(32)
    key = run/'secret'
    policy_file = run/'policy'
    key.write_text(secret.hex())
    config = dict(run_id=secrets.token_hex(16), clients=CLIENTS,victim=VICTIM,dpid=1,
                  secret_file=str(key),controller_events=str(run/'events.jsonl'))
    cfg = run/'config.json'
    cfg.write_text(json.dumps(config))
    policy_file.write_text(json.dumps(dict(config,key=secret.hex())))
    env = dict(os.environ,PYTHONPATH=str(ROOT),IDS_LAB_CONFIG=str(cfg))
    def post(op, **fields):
        payload = dict(operation=op,run_id=config['run_id'],request_id=secrets.token_hex(16),**fields)
        req = urllib.request.Request('http://127.0.0.1:18080/v1/'+op,data=json.dumps(signed(payload,secret)).encode(),headers={'Content-Type':'application/json'})
        return json.load(urllib.request.urlopen(req,timeout=2))
    try:
        ctl=spawn([str(ROOT.parent/'p-env/bin/ryu-manager'),'--ofp-listen-host','127.0.0.1','--ofp-tcp-listen-port','16653','--wsapi-host','127.0.0.1','--wsapi-port','18080',str(ROOT/'sdn_lab/controller.py')],'controller.log',env=env)
        net.addController('idsctl',controller=RemoteController,ip='127.0.0.1',port=16653)
        switch=net.addSwitch(bridge,protocols='OpenFlow13',dpid='0000000000000001')
        hosts=[]
        for i,ip in enumerate([*CLIENTS,VICTIM],1):
            h=net.addHost(bridge+str(i),ip=ip+'/24')
            net.addLink(h,switch,port2=i)
            hosts.append(h)
        net.build()
        net.start()
        for _ in range(80):
            try:
                if post('status')['connected_dpids']==[1]: break
            except OSError: pass
            time.sleep(.1)
        else: raise RuntimeError('Controller or switch unavailable')
        ovs('add-port',bridge,mirror,'--','set','interface',mirror,'type=internal')
        sp.run(['ip','link','set',mirror,'up'],check=True)
        ovs('--','--id=@out','get','port',mirror,'--','--id=@m','create','mirror','name='+mirror,'select-all=true','output-port=@out','--','set','bridge',bridge,'mirrors=@m')
        capture=spawn(['tcpdump','-U','-i',mirror,'-w',str(run/'mirror.pcap'),'(udp port 8080 or tcp port 8081)'],'capture.log')
        monitor=None
        if mode in ('detect','mitigate','health'):
            ready=run/'ready'
            menv=dict(env,IDS_READY=str(ready))
            if mode in ('mitigate','health'): menv['IDS_POLICY']=str(policy_file)
            monitor=spawn([str(ROOT/'o5/eval-env/bin/python'),str(ROOT/'sdn_lab/monitor.py'),'--iface',mirror,'--duration','34','--bpf','(udp port 8080 or tcp port 8081)'],'monitor.log',env=menv)
            for _ in range(300):
                if ready.exists(): break
                if monitor.poll() is not None: raise RuntimeError('Monitor failed: '+str(run))
                time.sleep(.2)
            else: raise TimeoutError('Pi startup')
        spawn([sys.executable,__file__,'receiver',VICTIM],'receiver.log',hosts[-1])
        time.sleep(.5)
        if mode=='health':
            before=time.monotonic_ns()
            wall=time.time_ns()
            after=time.monotonic_ns()
            (run/'clock.json').write_text(json.dumps(dict(wall=wall, before=before, after=after)))
            spawn(['tcpdump','-U','-i',str(hosts[-1].defaultIntf()),'-w',str(run/'victim.pcap'),'tcp port 8081'],'victim_capture.log',hosts[-1])
            spawn([sys.executable,__file__,'health_client','10.77.0.12'],'health.log',hosts[1])
        clients=[spawn([sys.executable,__file__,'sender',ip],ip+'.log',h) for ip,h in zip(CLIENTS,hosts)]
        if mode=='probe':
            time.sleep(7)
            r=post('mitigate',src_ip='10.77.0.12',dst_ip=VICTIM,src_port=41000,dst_port=8080,ip_proto=17,ttl=8)
            (run/'probe.json').write_text(json.dumps(r))
        for p in clients: assert p.wait(timeout=45)==0
        if monitor: assert monitor.wait(timeout=150)==0
        capture.send_signal(signal.SIGINT)
        capture.wait(timeout=8)
        if mode=='health':
            before=time.monotonic_ns()
            wall=time.time_ns()
            after=time.monotonic_ns()
            (run/'clock_end.json').write_text(json.dumps(dict(wall=wall, before=before, after=after)))
        (run/'status.json').write_text(json.dumps(post('status')))
        post('cleanup')
        print(run,flush=True)
    finally:
        for p in reversed(processes):
            if p.poll() is None:
                p.terminate()
                try: p.wait(timeout=4)
                except sp.TimeoutExpired: p.kill(); p.wait()
        net.stop()
        for f in logs: f.close()
        key.unlink(missing_ok=True)
        policy_file.unlink(missing_ok=True)


if __name__=='__main__':
    if sys.argv[1] in ('receiver','sender','health_client'): traffic(*sys.argv[1:])
    else:
        for mode in sys.argv[1:]:
            if mode not in ('probe','disabled','detect','mitigate','health'): raise ValueError(mode)
            trial(mode)
