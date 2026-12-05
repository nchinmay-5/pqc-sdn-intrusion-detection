"""Presenter workflow through the same HTTP control API used by the page."""
import json,re,time,urllib.request
from pathlib import Path
BASE='http://127.0.0.1:8765';OUT=Path(__file__).resolve().parent/'verification';OUT.mkdir(exist_ok=True)
html=urllib.request.urlopen(BASE).read().decode();token=re.search("const token='([^']+)'",html)[1]
def state():return json.load(urllib.request.urlopen(BASE+'/api/state'))
def control(name):
 q=urllib.request.Request(BASE+'/api/'+name,data=b'',headers={'X-Demo-Token':token},method='POST');return json.load(urllib.request.urlopen(q))
def wait(predicate,limit,label):
 start=time.monotonic()
 while time.monotonic()-start<limit:
  s=state()
  if s.get('error'):raise RuntimeError(s['error'])
  if predicate(s):return s
  time.sleep(.25)
 raise TimeoutError(label+': '+json.dumps(state()))
control('start');s=wait(lambda s:s.get('ready'),25,'initial delivery');print('first session ready',s['session_id'],flush=True)
(OUT/'first_delivery.json').write_text(json.dumps(s,indent=2))
control('replay');s=wait(lambda s:s['pi']['first_alert_ms'] is not None,45,'Pi alert');print('Pi alert',s['pi']['first_prediction'],s['pi']['first_alert_ms'],flush=True)
control('rule');s=wait(lambda s:s['suppression_observed'],8,'suppression with receiver heartbeat');assert s['receiver_alive'];(OUT/'suppression.json').write_text(json.dumps(s,indent=2));print('suppression observed',s['rule']['request_to_confirmation_ms'],flush=True)
s=wait(lambda s:s['recovery'] and s['pi']['state']=='complete',20,'expiry/recovery and Pi completion');print('expiry recovery',flush=True)
time.sleep(2);s=state();assert s['pqc']['missing']==0;assert s['pqc']['reconnects']>=1;(OUT/'first_before_reset.json').write_text(json.dumps(s,indent=2))
control('reset');s=wait(lambda s:s['status']=='idle',20,'first reset');(OUT/'first_final.json').write_text(json.dumps(s,indent=2));assert s['suppression_ever'] and s['recovery'];assert Path(s['path'],'final_table.csv').exists();first=s['path'];print('first reset complete',flush=True)
control('start');s=wait(lambda s:s.get('ready'),25,'clean restart');assert s['path']!=first;assert s['rule']['state']=='not applied';assert s['pi']['state']=='idle';(OUT/'second_delivery.json').write_text(json.dumps(s,indent=2));print('second session delivery verified',s['session_id'],flush=True)
control('reset');s=wait(lambda s:s['status']=='idle',20,'second reset');(OUT/'second_final.json').write_text(json.dumps(s,indent=2));print('second reset complete',flush=True)
(OUT/'workflow_pass.json').write_text(json.dumps(dict(status='passed',first_session=first,second_session=s['path'],browser_clicks='not yet verified',normal_workflow=True,expiry=True,suppression_heartbeat=True,pqc_continuity=True,clean_restart=True),indent=2))
