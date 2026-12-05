"""Existing benign UDP echo workload with continuous numbering and receiver heartbeat."""
import json,select,socket,sys,time

def emit(event,**kw):print(json.dumps(dict(event=event,monotonic_ns=time.monotonic_ns(),**kw)),flush=True)
role,address=sys.argv[1:3]
sock=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
if role=='receiver':
 sock.bind((address,8080));last=0
 while True:
  if select.select([sock],[],[],.1)[0]:
   data,peer=sock.recvfrom(256);emit('arrival',ip=peer[0],number=int(data));sock.sendto(data,peer)
  if time.monotonic()-last>=.25:emit('heartbeat');last=time.monotonic()
else:
 sock.bind((address,41000));sock.settimeout(.09)
 for number in range(100000):
  start=time.monotonic();sock.sendto(str(number).encode(),('10.77.0.20',8080));emit('attempt',ip=address,number=number)
  try:
   data=sock.recv(256);emit('echo',ip=address,number=int(data))
  except socket.timeout:emit('timeout',ip=address,number=number)
  time.sleep(max(0,.2-(time.monotonic()-start)))
