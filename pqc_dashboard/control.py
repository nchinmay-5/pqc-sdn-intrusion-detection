"""Reset this dashboard's current session using its local control API."""
import json,re,sys,time,urllib.request
if sys.argv[1:]!=['reset']:sys.exit('Usage: python3 control.py reset')
base='http://127.0.0.1:8765';page=urllib.request.urlopen(base).read().decode();token=re.search("const token='([^']+)'",page)[1]
s=json.load(urllib.request.urlopen(base+'/api/state'))
if not s.get('session_id') or s['status']=='idle':print('Already reset; dashboard ready.');sys.exit()
q=urllib.request.Request(base+'/api/reset',data=b'',headers={'X-Demo-Token':token},method='POST');urllib.request.urlopen(q).close()
for _ in range(120):
 s=json.load(urllib.request.urlopen(base+'/api/state'))
 if s['status']=='idle':print('Reset complete. Evidence: '+s['path']);break
 time.sleep(.25)
else:sys.exit('Reset still pending; inspect the dashboard event log.')
