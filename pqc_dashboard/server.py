"""Loopback-only, dependency-free demo; root required only for the isolated Mininet lab."""
import ast,base64,csv,hashlib,json,os,secrets,select,signal,socket,struct,subprocess as sp,sys,threading,time,urllib.request
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from concurrent.futures import ThreadPoolExecutor
ROOT=Path(__file__).resolve().parents[1];APP=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from sdn_lab.security import signed
CHECKPOINT='82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54'
SCAN=ROOT/'lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap'
DOS_META=json.loads((APP/'recordings/dos_excerpt.json').read_text())
RECORDINGS={'portscan':(SCAN,['192.168.181.140','192.168.181.1']), 'dos':(APP/'recordings/dos_excerpt.pcap',DOS_META['pair'])}
from pi_config import REMOTE, CONTROL, TARGET, VM_USER

def now():return time.monotonic_ns()
class Session:
 def __init__(self):
  self.id=time.strftime('%Y%m%d_%H%M%S')+'_'+secrets.token_hex(3);self.path=APP/'runs'/self.id;self.path.mkdir(parents=True)
  self.lock=threading.RLock();self.closed=threading.Event();self.start=now();self.status='starting';self.error=None;self.events=[];self.procs=[];self.net=None;self.rule={'state':'not applied'};self.pi={'state':'idle','classes':{},'first_alert_ms':None,'prediction':None};self.replay_running=False
  self.live_pi=dict(state='not started',classes={},prediction=None,decisions=0,packets=0,eligible=0,partial=0,last_decision_ns=None);self.live_thread=None
  self.pqc={k:{} for k in ['sent','acknowledged','received']};self.handshakes={'sender':0,'receiver':0};self.handshake_attempts={'sender':0,'receiver':0};self.connections={'sender':0,'receiver':0};self.udp={ip:{'attempt':{},'arrival':{}} for ip in ['10.77.0.11','10.77.0.12']};self.hb=0;self.lasttarget=0;self.suppression=False;self.suppression_ever=False;self.recovery=False;self.bridge='qd'+secrets.token_hex(3);self.key=secrets.token_bytes(32)
  self.log=(self.path/'events.jsonl').open('a',buffering=1);self.emit('session_created')
 def emit(self,event,**fields):
  with self.lock:
   value=dict(session_id=self.id,event=event,vm_monotonic_ns=now(),**fields);self.log.write(json.dumps(value)+'\n');self.events.append(value)
   if len(self.events)>300:self.events=self.events[-300:]
 def ingest(self,name,e):
  with self.lock:
   stamp=e.get('monotonic_ns',now());kind=e['event']
   if name.startswith('pqc_'):
    side=name.split('_')[1]
    if kind in self.pqc:self.pqc[kind][e['number']]=stamp
    if kind=='handshake_success':self.handshakes[side]+=1
    if kind=='handshake_attempt':self.handshake_attempts[side]+=1
    if kind=='connected':self.connections[side]+=1
   elif name=='udp_receiver':
    if kind=='heartbeat':self.hb=stamp
    if kind=='arrival':
     self.udp[e['ip']]['arrival'][e['number']]=stamp
     if e['ip']=='10.77.0.12':
      self.lasttarget=stamp
      if self.rule.get('expired_ns') and stamp>=self.rule['expired_ns'] and not self.recovery:self.recovery=True;self.emit('receiver_recovery',number=e['number'])
   elif kind=='attempt':self.udp[e['ip']]['attempt'][e['number']]=stamp
   self.emit(name+'_'+kind,source_event=e)
 def launch(self,cmd,name,host=None,env=None):
  p=(host.popen if host else sp.Popen)(cmd,stdout=sp.PIPE,stderr=sp.STDOUT,text=True,bufsize=1,env=env);self.procs.append((name,p))
  def pump():
   with (self.path/(name+'.log')).open('w',buffering=1) as f:
    for line in p.stdout:
     f.write(line)
     if line.startswith('{'):
      try:self.ingest(name,json.loads(line))
      except (ValueError,KeyError):pass
   code=p.wait()
   if not self.closed.is_set() and code!=0:self.emit('process_error',process=name,exit_code=code);self.error=f'{name} exited ({code})'
  threading.Thread(target=pump,daemon=True).start();return p
 def post(self,op,**kw):
  payload=dict(operation=op,run_id=self.config['run_id'],request_id=secrets.token_hex(16),**kw)
  req=urllib.request.Request('http://127.0.0.1:18080/v1/'+op,data=json.dumps(signed(payload,self.key)).encode(),headers={'Content-Type':'application/json'})
  return json.load(urllib.request.urlopen(req,timeout=2))
 def setup(self):
  try:
   from mininet.net import Mininet
   from mininet.node import RemoteController
   # Refuse occupied controller endpoints rather than attach to unrelated infrastructure.
   for port in [18080,16653]:
    s=socket.socket();s.settimeout(.2);occupied=s.connect_ex(('127.0.0.1',port))==0;s.close()
    if occupied:raise RuntimeError(f'Controller port {port} already in use')
   secret=self.path/'secret';secret.write_text(self.key.hex());secret.chmod(0o600)
   self.config=dict(run_id=secrets.token_hex(16),clients={'10.77.0.11':1,'10.77.0.12':2},victim='10.77.0.20',dpid=1,secret_file=str(secret),controller_events=str(self.path/'controller_events.jsonl'))
   cfg=self.path/'config.json';cfg.write_text(json.dumps(self.config));env=dict(os.environ,PYTHONPATH=str(ROOT),IDS_LAB_CONFIG=str(cfg))
   self.launch([str(ROOT.parent/'p-env/bin/ryu-manager'),'--ofp-listen-host','127.0.0.1','--ofp-tcp-listen-port','16653','--wsapi-host','127.0.0.1','--wsapi-port','18080',str(ROOT/'sdn_lab/controller.py')],'controller',env=env)
   self.net=Mininet(controller=None,build=False,autoSetMacs=True,autoStaticArp=True)
   self.net.addController('qdctl',controller=RemoteController,ip='127.0.0.1',port=16653)
   sw=self.net.addSwitch(self.bridge,protocols='OpenFlow13',dpid='0000000000000001');hosts=[]
   for i,ip in enumerate(['10.77.0.11','10.77.0.12','10.77.0.20'],1):
    h=self.net.addHost(self.bridge+str(i),ip=ip+'/24');self.net.addLink(h,sw,port2=i);hosts.append(h)
   self.net.build();self.net.start()
   for _ in range(80):
    try:
     if self.post('status')['connected_dpids']==[1]:break
    except OSError:pass
    time.sleep(.1)
   else:raise RuntimeError('controller/switch unavailable')
   self.emit('switch_ready',bridge=self.bridge,rule_ingress=2)
   self.launch(['/usr/bin/python3',str(APP/'traffic.py'),'receiver','10.77.0.20'],'udp_receiver',hosts[2])
   # Capture only the live encrypted service, not UDP tests or recorded attacks.
   from live_scoring import score_live
   capture_log=(self.path/'live_capture.log').open('w')
   capture_file=(self.path/'live_telemetry.pcap').open('wb')
   capture=hosts[2].popen(['tcpdump','--immediate-mode','-U','-n','-s','0','-i',str(hosts[2].defaultIntf()),'-w','-','tcp and host 10.77.0.11 and host 10.77.0.20 and (port 9000 or port 9001)'],stdout=capture_file,stderr=capture_log)
   capture_log.close();capture_file.close();self.procs.append(('live_capture',capture));self.live_pi['state']='connecting'
   self.live_thread=threading.Thread(target=score_live,args=(self,capture,CHECKPOINT,CONTROL,REMOTE),daemon=True);self.live_thread.start()
   self.launch([str(ROOT.parent/'p-env/bin/python'),str(APP/'telemetry_runner.py'),'server','pqc','10.77.0.20'],'pqc_receiver',hosts[2])
   # Observe readiness without consuming the receiver's single KEM connection.
   for _ in range(150):
    if hosts[2].cmd('ss -H -ltn "sport = :9000"').strip():break
    if self.closed.wait(.1):raise RuntimeError('Session ended before KEM listener ready')
   else:raise RuntimeError('PQC receiver did not listen on port 9000 within 15 seconds')
   self.launch([str(ROOT.parent/'p-env/bin/python'),str(APP/'telemetry_runner.py'),'client','pqc','10.77.0.20'],'pqc_sender',hosts[0])
   for ip,h in zip(['10.77.0.11','10.77.0.12'],hosts):self.launch(['/usr/bin/python3',str(APP/'traffic.py'),'sender',ip],'udp_'+ip,h)
   self.status='running';self.emit('traffic_started',pqc_rate_hz=4,udp_rate_hz=5,reconnect_every_readings=40)
   threading.Thread(target=self.monitor,daemon=True).start()
  except Exception as e:self.error=str(e);self.emit('setup_error',error=str(e));self.reset()
 def monitor(self):
  offset=0
  while not self.closed.wait(.15):
   try:
    path=self.path/'controller_events.jsonl'
    if path.exists():
     with path.open() as f:
      f.seek(offset)
      for line in f:
       e=json.loads(line);self.emit('controller_'+e['event'],controller_event=e)
       if e['event']=='flow_removed' and e.get('cookie')==self.rule.get('cookie'):
        self.rule.update(state='expired' if e['reason']==1 else 'removed',expired_ns=e['vm_monotonic_ns'],packets=e['packets']);self.emit('rule_expiry',rule=dict(self.rule))
      offset=f.tell()
    self.update_suppression()
    if (now()-self.start)/1e9>180:self.emit('session_time_limit');threading.Thread(target=self.reset,daemon=True).start();return
   except Exception as e:self.emit('monitor_error',error=str(e));return
 def update_suppression(self):
  with self.lock:
   t=now();confirm=self.rule.get('confirmed_ns');attempts=self.udp['10.77.0.12']['attempt'];since=max(self.lasttarget,confirm or t)
   active=self.rule['state']=='confirmed' and confirm and t-confirm>700_000_000
   continued=[n for n,stamp in attempts.items() if stamp>since]
   yes=bool(active and len(continued)>=3 and max(attempts.values(),default=0)>t-500_000_000 and t-self.hb<1_000_000_000 and t-self.lasttarget>600_000_000)
   if yes and not self.suppression:self.suppression_ever=True;self.emit('suppression_observed',attempt_numbers=continued,receiver_heartbeat_ns=self.hb,last_matching_arrival_ns=self.lasttarget)
   self.suppression=yes
 def ready(self):return self.status=='running' and len(self.pqc['acknowledged'])>=2 and all(len(d['arrival'])>=3 for d in self.udp.values()) and now()-self.hb<1_000_000_000
 def apply(self):
  if not self.ready() or self.rule['state']!='not applied':raise ValueError('Wait for both streams to deliver; one rule per session')
  self.rule={'state':'requesting','request_ns':now()};self.emit('operator_rule_request',scope='10.77.0.12:41000 -> 10.77.0.20:8080 UDP ingress 2',request_vm_ns=self.rule['request_ns'],lstm_triggered=False)
  try:
   r=self.post('mitigate',src_ip='10.77.0.12',dst_ip='10.77.0.20',src_port=41000,dst_port=8080,ip_proto=17,ttl=8);self.rule['cookie']=r['cookie']
   for _ in range(100):
    result=self.post('status')['rules'][r['request_id']]
    if result['state']=='failed':raise RuntimeError('switch rejected rule')
    if result['state']=='barrier_confirmed':
     self.rule.update(state='confirmed',confirmed_ns=result['confirmed_vm_ns'],request_to_confirmation_ms=(result['confirmed_vm_ns']-self.rule['request_ns'])/1e6);self.emit('rule_confirmed',rule=dict(self.rule));return
    time.sleep(.02)
   raise TimeoutError('switch confirmation timeout')
  except Exception as e:self.rule['state']='error';self.emit('rule_error',error=str(e));raise
 def replay(self,attack='portscan'):
  recording,pair=RECORDINGS[attack]
  self.replay_running=True;start=now();self.pi={'state':'connecting','classes':{},'first_alert_ms':None,'prediction':None,'start_ns':start,'attack':attack};self.emit('replay_start',attack=attack,network_injection=False,recording=str(recording),recording_sha256=hashlib.sha256(recording.read_bytes()).hexdigest())
  proc=None
  try:
   # Use the unchanged frozen worker already installed for Goal 3. All packet bytes travel only on SSH stdin.
   proc=sp.Popen(['sudo','-u',VM_USER,'ssh','-S',CONTROL,'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=5',TARGET,REMOTE+'/venv/bin/python',REMOTE+'/goal3_stream_worker_o25cb6rx.py',REMOTE,*pair],stdin=sp.PIPE,stdout=sp.PIPE,stderr=(self.path/'pi_stderr.log').open('w'),bufsize=0);self.procs.append(('Pi_replay',proc))
   def receive():
    if not select.select([proc.stdout],[],[],35)[0]:raise TimeoutError('Pi worker response timeout')
    line=proc.stdout.readline()
    if not line:raise ConnectionError('Pi worker disconnected')
    return json.loads(line)
   ready=receive();assert ready['checkpoint_sha256']==CHECKPOINT;self.pi.update(state='scoring',host=ready['host']);self.emit('pi_ready',worker=ready)
   node=next(n for n in ast.parse((ROOT/'o5/train_temporal.py').read_text()).body if getattr(n,'name','')=='read_packets');scope={'struct':struct};exec(compile(ast.Module(body=[node],type_ignores=[]),'original_reader','exec'),scope)
   import io
   class Input(io.BytesIO):
    def open(self,mode):return self
   packets=[]
   with recording.open('rb') as f:
    header=f.read(24);order,scale={bytes.fromhex('4d3cb2a1'):('<',1),bytes.fromhex('d4c3b2a1'):('<',1000)}[header[:4]]
    while prefix:=f.read(16):
     sec,sub,n,_=struct.unpack(order+'IIII',prefix);b=f.read(n)
     if scope['read_packets'](Input(header+prefix+b)):packets.append((sec*10**9+sub*scale,prefix+b))
   origin=now()+50_000_000;self.pi['origin_ns']=origin;self.emit('paced_replay_origin',origin_vm_ns=origin)
   def send():
    for index in range(0,len(packets),32):
     batch=packets[index:index+32];deadline=origin+batch[-1][0]-packets[0][0]
     if self.closed.wait(max(0,(deadline-now())/1e9)):return
     proc.stdin.write((json.dumps(dict(kind='chunk',id=index,pcap=base64.b64encode(header+b''.join(r[1] for r in batch)).decode()))+'\n').encode());proc.stdin.flush()
    proc.stdin.write(b'{"kind":"end"}\n');proc.stdin.flush()
   with ThreadPoolExecutor(max_workers=1) as pool:
    sending=pool.submit(send)
    while not self.closed.is_set():
     chunk=receive();received=now()
     if chunk['event']=='end':self.pi.update(state='complete' if self.pi['first_alert_ms'] is not None else 'miss',summary=chunk);self.emit('replay_complete',summary=chunk);break
     for d in chunk.get('decisions',[]):
      label=d['prediction'];self.pi['classes'][label]=self.pi['classes'].get(label,0)+1;self.pi['prediction']=label
      if label!='BENIGN' and self.pi['first_alert_ms'] is None:self.pi.update(first_alert_ms=(received-start)/1e6,origin_to_alert_ms=(received-origin)/1e6,first_prediction=label)
      self.emit('pi_prediction',received_vm_ns=received,replay_start_to_receipt_ms=(received-start)/1e6,decision=d)
    sending.result()
   proc.stdin.close();proc.wait(timeout=5)
  except Exception as e:
   self.pi.update(state='cancelled' if self.closed.is_set() else 'timeout' if isinstance(e,TimeoutError) else 'disconnect',error=str(e));self.emit('pi_error',error=str(e))
  finally:
   if proc and proc.poll() is None:proc.terminate()
   self.replay_running=False
 def table(self):
  confirm=self.rule.get('confirmed_ns');end=self.rule.get('expired_ns');rows=[]
  for phase in ['before','during','after']:
   def inside(t):return (not confirm or t<confirm) if phase=='before' else (bool(confirm) and t>=confirm and (not end or t<end)) if phase=='during' else (bool(end) and t>=end)
   target=[n for n,t in self.udp['10.77.0.12']['attempt'].items() if inside(t)];pqc=[n for n,t in self.pqc['sent'].items() if inside(t)]
   rows.append(dict(phase=phase,target_attempted=len(target),target_arrived=sum(n in self.udp['10.77.0.12']['arrival'] for n in target),pqc_sent=len(pqc),pqc_acknowledged=sum(n in self.pqc['acknowledged'] for n in pqc),pqc_received=sum(n in self.pqc['received'] for n in pqc),pqc_missing=sum(n not in self.pqc['received'] and now()-self.pqc['sent'][n]>2_000_000_000 for n in pqc)))
  return rows
 def snapshot(self):
  with self.lock:
   t=now();acked=set(self.pqc['acknowledged'])&set(self.pqc['received']);latest=max(acked,default=None)
   return dict(session_id=self.id,start_ns=self.start,status=self.status,error=self.error,path=str(self.path),elapsed_s=(t-self.start)/1e9,ready=self.ready(),can_rule=self.ready() and self.rule['state']=='not applied',can_replay=self.status=='running' and not self.replay_running,pqc=dict(latest=latest,value=None if latest is None else 20+latest%7,sent=len(self.pqc['sent']),acknowledged=len(self.pqc['acknowledged']),received=len(self.pqc['received']),missing=sum(n not in self.pqc['received'] and t-stamp>2_000_000_000 for n,stamp in self.pqc['sent'].items()),pending=len(set(self.pqc['sent'])-set(self.pqc['acknowledged'])),handshakes=self.handshakes,handshake_attempts=self.handshake_attempts,reconnects=max(0,self.connections['sender']-1)),pi=dict(self.pi,classes=dict(self.pi['classes'])),live_pi=dict(self.live_pi,classes=dict(self.live_pi['classes'])),rule=dict(self.rule),udp={ip:{k:len(v) for k,v in d.items()} for ip,d in self.udp.items()},receiver_alive=bool(self.hb and t-self.hb<1_000_000_000 and not self.closed.is_set()),suppression_observed=self.suppression and not self.closed.is_set(),suppression_ever=self.suppression_ever,recovery=self.recovery,table=self.table(),events=self.events[-70:])
 def reset(self):
  if self.closed.is_set():return
  self.closed.set();self.status='resetting';self.emit('reset_requested');cleanup=False
  try:
   if self.net:
    self.post('cleanup');time.sleep(.15)
    dump=sp.check_output(['ovs-ofctl','-O','OpenFlow13','dump-flows',self.bridge],text=True);(self.path/'flows_after_cleanup.txt').write_text(dump);cleanup='priority=200' not in dump
  except Exception as e:self.emit('cleanup_error',error=str(e))
  for name,p in reversed(self.procs):
   if p.poll() is None:
    p.terminate()
    try:p.wait(timeout=3)
    except sp.TimeoutExpired:p.kill();p.wait()
  if self.live_thread:self.live_thread.join(timeout=5)
  if self.net:self.net.stop()
  (self.path/'secret').unlink(missing_ok=True);self.status='idle';self.suppression=False;self.emit('reset_complete',rules_absent=cleanup,bridge_removed=not Path('/sys/class/net',self.bridge).exists())
  data=self.snapshot();(self.path/'final.json').write_text(json.dumps(data,indent=2)+'\n');rows=self.table()
  with (self.path/'final_table.csv').open('w') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
  text='| Phase | Target arrived / attempted | PQC received / sent | PQC ACK | PQC missing |\n|---|---:|---:|---:|---:|\n'
  for row in rows:text+=f"| {row['phase']} | {row['target_arrived']}/{row['target_attempted']} | {row['pqc_received']}/{row['pqc_sent']} | {row['pqc_acknowledged']} | {row['pqc_missing']} |\n"
  (self.path/'final_table.md').write_text(text)

session=None;actionlock=threading.Lock();token=secrets.token_hex(24)
def action(name):
 global session
 if not actionlock.acquire(blocking=False):raise ValueError('Another control action is still running')
 handed=False
 try:
  if name=='start':
   if session and session.status!='idle':raise ValueError('Reset the active session first')
   session=Session();fn=session.setup
  else:
   if not session:raise ValueError('Start a session first')
   if name in ('replay','replay-portscan','replay-dos'):
    if not session.snapshot()['can_replay']:raise ValueError('Replay already running or session not ready')
    session.replay_running=True;threading.Thread(target=session.replay,args=('dos' if name=='replay-dos' else 'portscan',),daemon=True).start();return
   if name=='rule':
    if not session.snapshot()['can_rule']:raise ValueError('Wait for confirmed delivery; one rule per session')
    fn=session.apply
   elif name=='reset':fn=session.reset
   else:raise ValueError('Unknown control')
  handed=True;threading.Thread(target=lambda:runlocked(fn),daemon=True).start()
 finally:
  if not handed:actionlock.release()
def runlocked(fn):
 try:fn()
 except Exception as e:
  if session:session.emit('control_error',error=str(e))
 finally:actionlock.release()
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def response(self,code,data,kind='application/json'):
  b=data if isinstance(data,bytes) else json.dumps(data).encode();self.send_response(code);self.send_header('Content-Type',kind);self.send_header('Cache-Control','no-store');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
 def do_GET(self):
  if self.path=='/':self.response(200,(APP/'index.html').read_text().replace('__TOKEN__',token).encode(),'text/html; charset=utf-8')
  elif self.path=='/api/state':self.response(200,session.snapshot() if session else dict(status='idle',session_id=None))
  else:self.response(404,dict(error='Not found'))
 def do_POST(self):
  if self.headers.get('X-Demo-Token')!=token:self.response(403,dict(error='Reload this local dashboard'));return
  try:action(self.path.removeprefix('/api/'));self.response(202,dict(ok=True))
  except Exception as e:self.response(409,dict(error=str(e)))
if __name__=='__main__':
 if os.geteuid()!=0:sys.exit('Launch with sudo /usr/bin/python3 pqc_dashboard/server.py')
 http=ThreadingHTTPServer(('127.0.0.1',8765),Handler)
 def stop(*a):
  if session:session.reset()
  os._exit(0)
 signal.signal(signal.SIGTERM,stop);signal.signal(signal.SIGINT,stop)
 print('Dashboard: http://127.0.0.1:8765',flush=True);http.serve_forever()
