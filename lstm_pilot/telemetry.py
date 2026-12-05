"""Numbered plaintext or ML-KEM/AES-GCM telemetry using existing protocol helpers."""
import json
from pathlib import Path
import socket
import sys
import time
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import host_agent as app

role,mode,address=sys.argv[1:4]

def event(kind,**values):
    print(json.dumps(dict(event=kind,monotonic_ns=time.monotonic_ns(),**values)),flush=True)

if mode=='health':
    for number in range(30):
        start=time.monotonic()
        with socket.socket() as connection:
            connection.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            connection.bind(('',42000))
            connection.settimeout(.3)
            result=connection.connect_ex((address,8081))
        event('health_attempt',number=number,result=result)
        time.sleep(max(0,1-(time.monotonic()-start)))
    sys.exit()

for session in range(2):
    key=None
    if mode=='pqc':
        event('handshake_attempt',session=session)
        key,_=(app.run_kem_server if role=='server' else app.run_kem_client)(address,'ML-KEM-512')
        event('handshake_success',session=session)
    if role=='server':
        with socket.socket() as listener:
            listener.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
            listener.bind((address,9001))
            listener.listen(1)
            connection,peer=listener.accept()
            with connection:
                app.disable_nagle(connection)
                event('connected',session=session,peer=peer)
                for number in range(session*40,(session+1)*40):
                    data=app.recv_framed(connection)
                    text=app.aes_decrypt(key,data) if key else data.decode()
                    expected=json.dumps(dict(reading=number,value=20+number%7),sort_keys=True)
                    assert text==expected
                    event('received',session=session,number=number)
                    app.send_framed(connection,b'OK')
    else:
        # The server binds its telemetry listener after the KEM exchange.
        for attempt in range(100):
            connection=socket.socket()
            try:
                connection.connect((address,9001))
                break
            except ConnectionRefusedError:
                connection.close()
                time.sleep(.05)
        else:raise RuntimeError('Telemetry listener unavailable')
        with connection:
            app.disable_nagle(connection)
            event('connected',session=session,local=connection.getsockname())
            for number in range(session*40,(session+1)*40):
                start=time.monotonic()
                text=json.dumps(dict(reading=number,value=20+number%7),sort_keys=True)
                app.send_framed(connection,app.aes_encrypt(key,text) if key else text.encode())
                event('sent',session=session,number=number)
                assert app.recv_framed(connection)==b'OK'
                event('acknowledged',session=session,number=number)
                time.sleep(max(0,.25-(time.monotonic()-start)))
        time.sleep(1)
