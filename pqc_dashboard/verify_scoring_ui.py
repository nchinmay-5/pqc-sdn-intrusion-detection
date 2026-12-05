"""Exercise the real page with fixture status; does not run Mininet or a Pi."""
import base64
import copy
import json
from pathlib import Path
import subprocess
import threading
import time
import urllib.request
from unittest.mock import patch
import server

OUT=server.APP/'verification'
state=json.loads((OUT/'browser_first_final.json').read_text())
state.update(status='running',can_replay=True,can_rule=True,error=None,events=[])
state['live_pi']=dict(state='scoring',classes={'BENIGN':3},prediction='BENIGN',decisions=3,
    packets=100,eligible=100,partial=4,last_decision_ns=state['start_ns'])
class Fixture:
    def snapshot(self):return copy.deepcopy(state)
actions=[]
http=server.ThreadingHTTPServer(('127.0.0.1',0),server.Handler)
base='http://127.0.0.1:'+str(http.server_port)
threading.Thread(target=http.serve_forever,daemon=True).start()
log=(OUT/'scoring_ui_gecko.log').open('w')
gecko=subprocess.Popen(['geckodriver','--host','127.0.0.1','--port','4445'],stdout=log,stderr=subprocess.STDOUT)
sid=None

def request(path,value=None,method=None):
    data=None if value is None else json.dumps(value).encode()
    req=urllib.request.Request('http://127.0.0.1:4445'+path,data=data,headers={'Content-Type':'application/json'},method=method or ('GET' if value is None else 'POST'))
    result=json.load(urllib.request.urlopen(req,timeout=45))['value']
    if isinstance(result,dict) and result.get('error'):raise RuntimeError(str(result))
    return result

def js(code):return request('/session/'+sid+'/execute/sync',dict(script=code,args=[]))

try:
    for _ in range(50):
        try:request('/status');break
        except OSError:time.sleep(.1)
    sid=request('/session',{'capabilities':{'alwaysMatch':{'browserName':'firefox','moz:firefoxOptions':{'args':['-headless']}}}})['sessionId']
    with patch.object(server,'session',Fixture()),patch.object(server,'action',side_effect=actions.append):
        request('/session/'+sid+'/window/rect',{'width':1440,'height':1120})
        request('/session/'+sid+'/url',{'url':base});time.sleep(1)
        assert 'BENIGN' in js('return document.getElementById("liveDecision").textContent')
        assert '3 decisions' in js('return document.getElementById("liveCounts").textContent')
        js('document.getElementById("attack").value="dos";document.getElementById("replay").click()');time.sleep(.6)
        assert actions==['replay-dos'],actions
        js('document.getElementById("attack").value="portscan";document.getElementById("replay").click()');time.sleep(.6)
        assert actions==['replay-dos','replay-portscan'],actions
        (OUT/'scoring_ui.png').write_bytes(base64.b64decode(request('/session/'+sid+'/screenshot')))
        state['live_pi'].update(state='unavailable',error='Pi disconnected')
        time.sleep(.6)
        assert 'unavailable' in js('return document.getElementById("liveState").textContent')
        assert 'Pi disconnected' in js('return document.getElementById("liveState").textContent')
        state['can_replay']=False;time.sleep(.6)
        assert js('return document.getElementById("attack").disabled && document.getElementById("replay").disabled')
        result=dict(status='passed',scope='Real Firefox page with fixture API; no hardware or network trial',actions=actions,live_decision_rendered=True,disconnect_rendered=True,selector_disabled_during_replay=True)
        (OUT/'scoring_ui_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
finally:
    if sid:request('/session/'+sid,method='DELETE')
    gecko.terminate();gecko.wait(timeout=10);log.close();http.shutdown();http.server_close()
