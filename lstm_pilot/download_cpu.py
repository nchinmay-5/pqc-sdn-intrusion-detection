"""Download official CPU wheels in verified byte ranges, preserving resumable parts."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import socket
import urllib.request

original = socket.getaddrinfo
socket.getaddrinfo = lambda host,port,*args,**kwargs: original(host,port,socket.AF_INET,socket.SOCK_STREAM)
folder=Path(__file__).resolve().parent/'wheels'
folder.mkdir(exist_ok=True)
items=[
('torch-2.13.0+cpu-cp312-cp312-manylinux_2_28_x86_64.whl','4ca4a9394b0c771238a4f73590fdbbc4debad85ed0fa63d026ae1b085da7d6e2'),
('torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl','0b8f7d0423027ae8b90c7977c627f3379f325363a08224dffad9b4b2d684a83d')]
for name,expected in items:
    url='https://download-r2.pytorch.org/whl/cpu/'+name.replace('+','%2B')
    size=int(urllib.request.urlopen(urllib.request.Request(url,method='HEAD'),timeout=60).headers['Content-Length'])
    chunk=2*1024*1024
    def get(start):
        end=min(size,start+chunk)-1
        part=folder/(name+'.part'+str(start))
        if part.exists() and part.stat().st_size==end-start+1:return part
        for attempt in range(5):
            try:
                request=urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}'})
                with urllib.request.urlopen(request,timeout=90) as response:
                    if response.status!=206:raise RuntimeError('Range request unsupported')
                    data=response.read()
                assert len(data)==end-start+1
                part.write_bytes(data)
                return part
            except Exception:
                if attempt==4:raise
    with ThreadPoolExecutor(max_workers=16) as pool:
        parts=list(pool.map(get,range(0,size,chunk)))
    path=folder/name
    with path.open('wb') as output:
        for part in parts:output.write(part.read_bytes())
    assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
    for part in parts:part.unlink()
    print(path,flush=True)
