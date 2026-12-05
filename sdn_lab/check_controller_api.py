"""Controller HTTP integration check without attaching any switches."""
import json
import os
from pathlib import Path
import secrets
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sdn_lab.security import signed


def main():
    run = Path(tempfile.mkdtemp(prefix='controller_api_', dir=ROOT / 'sdn_lab/validation'))
    secret = secrets.token_bytes(32)
    secretpath = run / 'secret'
    secretpath.write_text(secret.hex())
    secretpath.chmod(0o600)
    runid = secrets.token_hex(16)
    config = {'run_id': runid, 'secret_file': str(secretpath), 'clients': {'10.77.0.11': 1},
              'victim': '10.77.0.20', 'dpid': 1, 'controller_events': str(run / 'events.jsonl')}
    (run / 'config.json').write_text(json.dumps(config))
    command = ['/home/vboxuser/Desktop/p-env/bin/ryu-manager', '--ofp-listen-host', '127.0.0.1',
               '--ofp-tcp-listen-port', '16653', '--wsapi-host', '127.0.0.1', '--wsapi-port', '18080',
               str(ROOT / 'sdn_lab/controller.py')]
    report = {'scope': 'HTTP and app startup only; no switch or enforcement tested'}
    with (run / 'controller.log').open('w') as log:
        process = subprocess.Popen(command, env=dict(os.environ, IDS_LAB_CONFIG=str(run / 'config.json'),
                                                     PYTHONPATH=str(ROOT)), stdout=log, stderr=subprocess.STDOUT)
        try:
            def post(envelope, operation='status'):
                request = urllib.request.Request('http://127.0.0.1:18080/v1/' + operation,
                                                  data=json.dumps(envelope).encode(),
                                                  headers={'Content-Type': 'application/json'})
                try:
                    with urllib.request.urlopen(request, timeout=1) as response:
                        return response.status, json.load(response)
                except urllib.error.HTTPError as error:
                    return error.code, json.load(error)

            for attempt in range(50):
                if process.poll() is not None:
                    raise RuntimeError((run / 'controller.log').read_text())
                try:
                    code, body = post({})
                    break
                except OSError:
                    time.sleep(.1)
            else:
                raise TimeoutError('Controller failed to start')
            report['malformed_returns_400'] = code == 400
            payload = {'run_id': runid, 'request_id': secrets.token_hex(16), 'operation': 'status'}
            envelope = signed(payload, secret)
            code, body = post(envelope)
            report['signed_status_returns_200'] = code == 200 and body['connected_dpids'] == []
            envelope['signature'] = '0' * 64
            report['invalid_signature_returns_401'] = post(envelope)[0] == 401
            payload.update(operation='mitigate', src_ip='10.54.124.253', dst_ip='10.77.0.20',
                           ip_proto=6, src_port=50000, dst_port=8080, ttl=5)
            report['management_address_rejected'] = post(signed(payload, secret), 'mitigate')[0] == 400
            payload.update(src_ip='10.77.0.11', dst_port=22)
            report['ssh_rejected'] = post(signed(payload, secret), 'mitigate')[0] == 400
            payload.update(dst_port=8080)
            code, body = post(signed(payload, secret), 'mitigate')
            report['disconnected_switch_rejected'] = code == 400 and 'disconnected' in body['error']
            (run / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
            assert all(value for value in report.values() if isinstance(value, bool)), report
            print(json.dumps(report, indent=2))
            print('Saved evidence:', run)
        finally:
            process.terminate()
            process.wait(timeout=10)
            secretpath.unlink()


if __name__ == '__main__':
    main()
