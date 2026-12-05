"""Exercise the real frozen worker protocol and a preserved scan, without network traffic."""
import base64, hashlib, json, subprocess, sys
from pathlib import Path
python, worker, root, pcap = sys.argv[1:]
request = json.dumps(dict(kind="chunk", id=0, pcap=base64.b64encode(Path(pcap).read_bytes()).decode())) + '\n' + '{"kind":"end"}\n'
p = subprocess.run([python, worker, root, '192.168.181.140', '192.168.181.1'], input=request, text=True, capture_output=True, timeout=180)
if p.returncode:
    raise SystemExit(p.stderr)
rows = [json.loads(line) for line in p.stdout.splitlines()]
assert [r['event'] for r in rows] == ['ready', 'chunk', 'end'], rows
assert rows[0]['checkpoint_sha256'] == '82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54'
assert rows[1]['decisions'], 'No inference decisions'
assert any(d['prediction'] != 'BENIGN' for d in rows[1]['decisions']), 'Preserved scan produced no alert'
print(json.dumps(dict(status='PASS', host=rows[0]['host'], checkpoint=rows[0]['checkpoint_sha256'], sequences=rows[2]['sequences'], classes=sorted(set(d['prediction'] for d in rows[1]['decisions']))), indent=2))
