"""Matched PQC plus independently controlled benign enforcement; reuse project workers."""
import json,os,secrets,signal,subprocess as sp,sys,time,urllib.request
from pathlib import Path
ROOT=Path('/home/vboxuser/Desktop/Quant_enc'); RUN=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from sdn_lab.security import signed
from mininet.net import Mininet
from mininet.node import RemoteController
PYTHON=ROOT.parent/'p-env/bin/python'

def trial(mode):
 r=RUN/mode;r.mkdir()
 bridge='g3'+secrets.token_hex(3); procs=[];logs=[]
 net=Mininet(controller=None,build=False,autoSetMacs=True,autoStaticArp=True)
 def spawn(cmd,name,host=None,**kw):
  f=(r/name).open('w');logs.append(f)
  p=(host.popen if host else sp.Popen)(cmd,stdout=f,stderr=sp.STDOUT,**kw);procs.append(p);return p
 def ofdump(name):
  (r/name).write_text(sp.check_output(['ovs-ofctl','-O','OpenFlow13','dump-flows',bridge],text=True))
 key=secrets.token_bytes(32); secret=r/'secret';secret.write_text(key.hex());secret.chmod(0o600)
 cfg=dict(run_id=secrets.token_hex(16),clients={'10.77.0.11':1,'10.77.0.12':2},victim='10.77.0.20',dpid=1,secret_file=str(secret),controller_events=str(r/'events.jsonl'))
 (r/'config.json').write_text(json.dumps(cfg));env=dict(os.environ,PYTHONPATH=str(ROOT),IDS_LAB_CONFIG=str(r/'config.json'))
 def post(op,**fields):
  payload=dict(operation=op,run_id=cfg['run_id'],request_id=secrets.token_hex(16),**fields)
  start=time.monotonic_ns();req=urllib.request.Request('http://127.0.0.1:18080/v1/'+op,data=json.dumps(signed(payload,key)).encode(),headers={'Content-Type':'application/json'})
  value=json.load(urllib.request.urlopen(req,timeout=3))
  with (r/'api_calls.jsonl').open('a') as f:f.write(json.dumps(dict(operation=op,request=payload,request_vm_ns=start,response_vm_ns=time.monotonic_ns(),response=value))+'\n')
  return value
 try:
  spawn([str(ROOT.parent/'p-env/bin/ryu-manager'),'--ofp-listen-host','127.0.0.1','--ofp-tcp-listen-port','16653','--wsapi-host','127.0.0.1','--wsapi-port','18080',str(ROOT/'sdn_lab/controller.py')],'controller.log',env=env)
  net.addController('g3ctl',controller=RemoteController,ip='127.0.0.1',port=16653)
  sw=net.addSwitch(bridge,protocols='OpenFlow13',dpid='0000000000000001');hosts=[]
  for i,ip in enumerate(['10.77.0.11','10.77.0.12','10.77.0.20'],1):
   h=net.addHost(bridge+str(i),ip=ip+'/24');net.addLink(h,sw,port2=i);hosts.append(h)
  net.build();net.start()
  for _ in range(100):
   try:
    if post('status')['connected_dpids']==[1]:break
   except OSError:pass
   time.sleep(.1)
  else:raise RuntimeError('controller unavailable')
  (r/'topology.json').write_text(json.dumps(dict(bridge=bridge,clients=cfg['clients'],victim=cfg['victim'],rule_ingress=2),indent=2))
  sp.run(['ovs-ofctl','-O','OpenFlow13','show',bridge],stdout=(r/'switch_ports.txt').open('w'),check=True)
  cap=spawn(['tcpdump','-U','-n','-s','0','-i',str(hosts[2].defaultIntf()),'-w',str(r/'victim.pcap'),'udp port 8080 or tcp port 9000 or tcp port 9001'],'capture.log',hosts[2])
  ingress=spawn(['tcpdump','-U','-n','-s','0','-i',bridge+'-eth2','-w',str(r/'target_ingress.pcap'),'udp port 8080'],'ingress_capture.log')
  recv=spawn(['/usr/bin/python3',str(ROOT/'sdn_lab/live_trial.py'),'receiver','10.77.0.20'],'udp_receiver.log',hosts[2])
  pqcr=spawn([str(PYTHON),str(ROOT/'lstm_pilot/telemetry.py'),'server','pqc','10.77.0.20'],'pqc_receiver.log',hosts[2]);time.sleep(.7)
  # Independent paced file replay uses original recording and saved worker; no switch injection.
  replay=r/'pi_replay';replay.mkdir()
  original=ROOT/'lstm_pilot/independent_scan_Ot0dw9mr'
  (replay/'syn_session.pcap').symlink_to(original/'syn_session.pcap')
  code=(original/'replay_session.py').read_text().replace('root = run.parents[1]',"root = Path('/home/vboxuser/Desktop/Quant_enc')")
  (replay/'replay_session.py').write_text(code)
  os.chown(replay,1000,1000);os.chown(replay/'replay_session.py',1000,1000)
  worker=spawn(['sudo','-u','vboxuser','/usr/bin/python3',str(replay/'replay_session.py'),'/home/chinmay/ids/lstm_pilot/goal3_stream_worker_o25cb6rx.py'],'replay_launcher.log')
  start=time.monotonic_ns()
  (r/'workload.json').write_text(json.dumps(dict(start_vm_ns=start,pqc_readings=list(range(80)),pqc_rate_hz=4,reconnect_after=39,udp_attempts=150,udp_rate_hz=5,ttl_seconds=8,rule_offset_seconds=7,mode=mode,pi_input='preserved file over SSH; no injection'),indent=2))
  pqcs=spawn([str(PYTHON),str(ROOT/'lstm_pilot/telemetry.py'),'client','pqc','10.77.0.20'],'pqc_sender.log',hosts[0])
  senders=[spawn(['/usr/bin/python3',str(ROOT/'sdn_lab/live_trial.py'),'sender',ip],f'udp_{ip}.log',h) for ip,h in zip(['10.77.0.11','10.77.0.12'],hosts)]
  time.sleep(max(0,7-(time.monotonic_ns()-start)/1e9));ofdump('flows_before.txt')
  if mode=='mitigate':
   post('mitigate',src_ip='10.77.0.12',dst_ip='10.77.0.20',src_port=41000,dst_port=8080,ip_proto=17,ttl=8)
   for _ in range(100):
    status=post('status')
    if any(v['state']=='barrier_confirmed' for v in status['rules'].values()):break
    time.sleep(.02)
   else:raise RuntimeError('barrier not confirmed')
  ofdump('flows_active.txt')
  time.sleep(9);ofdump('flows_after_expiry.txt')
  for p in [pqcs,pqcr,*senders,worker]:
   if p.wait(timeout=60)!=0:raise RuntimeError('workload failed '+str(p.args))
  for p in [cap,ingress]:p.send_signal(signal.SIGINT);p.wait(timeout=5)
  status=post('status');(r/'status.json').write_text(json.dumps(status,indent=2));post('cleanup');time.sleep(.2)
  ofdump('flows_after_cleanup.txt')
  assert 'priority=200' not in (r/'flows_after_expiry.txt').read_text()
  assert 'priority=200' not in (r/'flows_after_cleanup.txt').read_text()
  (r/'completion.json').write_text(json.dumps(dict(status='complete',finish_vm_ns=time.monotonic_ns(),expired_rule_absent=True,cleanup_rule_absent=True)))
  print(mode+' complete',flush=True)
 finally:
  for p in reversed(procs):
   if p.poll() is None:
    p.terminate()
    try:p.wait(timeout=4)
    except sp.TimeoutExpired:p.kill();p.wait()
  net.stop();secret.unlink(missing_ok=True)
  for f in logs:f.close()

if __name__=='__main__':
 for mode in sys.argv[1:] or ['detect','mitigate']:trial(mode)
