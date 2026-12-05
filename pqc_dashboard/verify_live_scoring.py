"""Actual Firefox -> dashboard -> Mininet + physical Pi verification."""
import base64,json,subprocess,tempfile,time,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=Path(tempfile.mkdtemp(prefix='live_upgrade_',dir=ROOT/'verification'))
BASE='http://127.0.0.1:8765';WD='http://127.0.0.1:4446';sid=None;started=False
geckolog=(OUT/'geckodriver.log').open('w')
gecko=subprocess.Popen(['geckodriver','--host','127.0.0.1','--port','4446'],stdout=geckolog,stderr=subprocess.STDOUT)
def request(url,value=None,method=None):
 data=None if value is None else json.dumps(value).encode()
 q=urllib.request.Request(url,data=data,headers={'Content-Type':'application/json'},method=method or ('GET' if value is None else 'POST'))
 return json.load(urllib.request.urlopen(q,timeout=45))
def wd(path,value=None,method=None):
 v=request(WD+('/session/'+sid if sid else '')+path,value,method).get('value')
 if isinstance(v,dict) and v.get('error'):raise RuntimeError(str(v))
 return v
def js(script):return wd('/execute/sync',{'script':script,'args':[]})
def state():return request(BASE+'/api/state')
def click(id):
 deadline=time.monotonic()+12
 while js('return document.getElementById('+json.dumps(id)+').disabled'):
  if time.monotonic()>deadline:raise TimeoutError('Button stayed disabled: '+id)
  time.sleep(.15)
 e=wd('/element',{'using':'css selector','value':'#'+id})
 wd('/element/'+e['element-6066-11e4-a52e-4f735466cecf']+'/click',{})
 print('clicked',id,flush=True)
def wait(predicate,limit,label):
 deadline=time.monotonic()+limit
 while time.monotonic()<deadline:
  s=state()
  if s.get('error'):raise RuntimeError(s['error'])
  if s.get('live_pi',{}).get('state')=='unavailable':raise RuntimeError('Live Pi unavailable: '+json.dumps(s['live_pi']))
  if predicate(s):print(label,flush=True);return s
  time.sleep(.25)
 raise TimeoutError(label+': '+json.dumps(state()))
def save(name,s=None):
 (OUT/(name+'.json')).write_text(json.dumps(s or state(),indent=2)+'\n')
 (OUT/(name+'.png')).write_bytes(base64.b64decode(wd('/screenshot')))
try:
 assert state()['status']=='idle','Dashboard already has an active session; refusing to interfere'
 for _ in range(50):
  try:request(WD+'/status');break
  except OSError:time.sleep(.1)
 sid=request(WD+'/session',{'capabilities':{'alwaysMatch':{'browserName':'firefox','moz:firefoxOptions':{'args':['-headless']}}}})['value']['sessionId']
 wd('/window/rect',{'width':1440,'height':1120});wd('/url',{'url':BASE});time.sleep(.6)
 click('start');started=True
 s=wait(lambda s:s.get('ready') and s['live_pi']['decisions']>=2,75,'Live delivery and physical-Pi decisions verified')
 first=s['path'];save('live_initial',s)
 assert 'BENIGN' in js('return document.getElementById("liveDecision").textContent')
 print('live predictions',s['live_pi']['classes'],flush=True)
 attacks={}
 for attack in ['portscan','dos']:
  before=state()['live_pi']['decisions']
  js('document.getElementById("attack").value='+json.dumps(attack))
  click('replay')
  s=wait(lambda s:s['pi'].get('attack')==attack and s['pi']['state']=='complete',75,attack+' replay completed on Pi')
  s=wait(lambda s:s['live_pi']['decisions']>before,15,'Live model continued during '+attack)
  attacks[attack]=s['pi'];save(attack,s)
  if attack=='portscan':assert s['pi']['classes']=={'PORTSCAN':92,'DOS':7},s['pi']
  else:assert s['pi']['classes']=={'DOS':100},s['pi']
 click('rule');s=wait(lambda s:s['suppression_observed'],12,'Suppression with receiver heartbeat verified');save('suppression',s)
 during_live=s['live_pi']['decisions']
 s=wait(lambda s:s['recovery'] and s['live_pi']['decisions']>during_live,20,'Expiry, recovery and continued live analysis verified')
 time.sleep(2);s=state();save('recovery',s)
 assert s['pqc']['missing']==0,s['pqc']
 assert set(s['live_pi']['classes'])=={'BENIGN'},s['live_pi']
 click('reset');s=wait(lambda s:s['status']=='idle',25,'First Reset completed');started=False;save('first_final',s)
 assert Path(s['path'],'final.json').exists()
 first_final=s
 click('start');started=True
 s=wait(lambda s:s.get('ready') and s['live_pi']['decisions']>=1,75,'Fresh session delivers and scores live readings')
 assert s['path']!=first and s['pi']['state']=='idle' and s['rule']['state']=='not applied'
 save('restart',s)
 click('reset');s=wait(lambda s:s['status']=='idle',25,'Second Reset completed');started=False;save('second_final',s)
 report=dict(status='passed',scope='Actual Firefox, isolated Mininet switch and physical Raspberry Pi',first_session=first,second_session=s['path'],attacks=attacks,live_pi=first_final['live_pi'],pqc=first_final['pqc'],rule=first_final['rule'],table=first_final['table'])
 (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(dict(status='passed',evidence=str(OUT),live=first_final['live_pi'],pqc=first_final['pqc'],table=first_final['table'])),flush=True)
except Exception as exc:
 (OUT/'failure.json').write_text(json.dumps(dict(error=str(exc),state=state()),indent=2)+'\n');print('FAILED; evidence: '+str(OUT),flush=True);raise
finally:
 if started:
  try:click('reset');time.sleep(3)
  except Exception:pass
 if sid:
  try:wd('',method='DELETE')
  except Exception:pass
 gecko.terminate();gecko.wait(timeout=10);geckolog.close()
