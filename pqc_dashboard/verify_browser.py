"""Use installed Firefox/geckodriver; click the same four visible controls as a presenter."""
import base64,json,time,urllib.request
from pathlib import Path
OUT=Path(__file__).resolve().parent/'verification';meta=json.loads((OUT/'webdriver.json').read_text());sid=meta['value']['sessionId'];WD='http://127.0.0.1:4444/session/'+sid

def wd(path,value=None,method=None):
 data=None if value is None else json.dumps(value).encode();q=urllib.request.Request(WD+path,data=data,headers={'Content-Type':'application/json'},method=method or ('GET' if value is None else 'POST'));r=json.load(urllib.request.urlopen(q,timeout=30));v=r.get('value');
 if isinstance(v,dict) and v.get('error'):raise RuntimeError(str(v))
 return v

def state():return json.load(urllib.request.urlopen('http://127.0.0.1:8765/api/state'))
def click(id):
 element=wd('/element',{'using':'css selector','value':'#'+id});wd('/element/'+element['element-6066-11e4-a52e-4f735466cecf']+'/click',{});print('clicked',id,flush=True)
def wait(predicate,timeout,label):
 start=time.monotonic()
 while time.monotonic()-start<timeout:
  s=state()
  if s.get('error'):raise RuntimeError(s['error'])
  if predicate(s):time.sleep(.5);return state()
  time.sleep(.25)
 raise TimeoutError(label+': '+json.dumps(state()))
def shot(name):
 (OUT/name).write_bytes(base64.b64decode(wd('/screenshot')))
wd('/window/rect',{'width':1440,'height':1120});wd('/url',{'url':'http://127.0.0.1:8765'});time.sleep(1)
assert wd('/execute/sync',{'script':'return document.getElementById("rule").disabled','args':[]})
click('start');s=wait(lambda s:s.get('ready'),25,'initial delivery');first=s['path'];shot('browser_delivery.png');print('delivery ready',flush=True)
click('replay');s=wait(lambda s:s['pi']['first_alert_ms'] is not None,45,'Pi alert');assert s['pqc']['acknowledged']>2;print('fresh Pi alert',s['pi']['first_prediction'],s['pi']['first_alert_ms'],flush=True)
click('rule');s=wait(lambda s:s['suppression_observed'],8,'suppression');assert s['receiver_alive'];shot('browser_suppression.png');(OUT/'browser_suppression.json').write_text(json.dumps(s,indent=2));assert wd('/execute/sync',{'script':'return document.getElementById("suppression").textContent','args':[]})=='suppression observed';print('suppression verified',flush=True)
s=wait(lambda s:s['recovery'] and s['pi']['state']=='complete',25,'receiver recovery');time.sleep(2);shot('browser_recovery.png');s=state();assert s['pqc']['missing']==0 and s['pqc']['reconnects']>=1;print('expiry and PQC continuity verified',flush=True)
click('reset');s=wait(lambda s:s['status']=='idle',20,'reset');(OUT/'browser_first_final.json').write_text(json.dumps(s,indent=2));assert Path(s['path'],'final_table.md').exists();print('reset verified',flush=True)
click('start');s=wait(lambda s:s.get('ready'),25,'clean restart');assert s['path']!=first and s['rule']['state']=='not applied' and s['pi']['state']=='idle';(OUT/'browser_second_delivery.json').write_text(json.dumps(s,indent=2));shot('browser_restart.png');print('clean second session verified',flush=True)
click('reset');s=wait(lambda s:s['status']=='idle',20,'second reset');(OUT/'browser_second_final.json').write_text(json.dumps(s,indent=2));shot('browser_reset.png')
result=dict(status='passed',browser='Firefox via installed geckodriver',actual_button_clicks=['Start session','Score recorded scan on Pi','Apply temporary test rule','Reset','Start session','Reset'],first_session=first,second_session=s['path'],rule_initially_disabled=True,suppression_requires_receiver_heartbeat=True,expiry_and_recovery=True,second_clean_start=True,final_state='idle')
(OUT/'browser_workflow_pass.json').write_text(json.dumps(result,indent=2));print(json.dumps(result),flush=True)
wd('',method='DELETE')
