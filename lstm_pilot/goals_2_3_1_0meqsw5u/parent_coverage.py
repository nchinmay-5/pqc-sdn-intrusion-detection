"""Count alert candidate headers in the preserved parent and publisher recordings."""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import socket
import struct

RUN = Path(__file__).resolve().parent
ROOT = RUN.parents[1]
SOURCE = ROOT/'lstm_pilot/independent_scan_Ot0dw9mr'


def headers(b):
    if len(b) < 54 or b[12:14] != b'\x08\x00':
        return None
    ip = b[14:]
    ihl = (ip[0]&15)*4
    if ihl < 20 or ip[9] != 6 or len(ip) < ihl+20:
        return None
    s,d = struct.unpack('!HH',ip[ihl:ihl+4])
    return (0x800,socket.inet_ntoa(ip[12:16]),socket.inet_ntoa(ip[16:20]),6,s,d)


def frames(path):
    with path.open('rb') as f:
        h = f.read(24)
        if h[:4] != b'\x0a\x0d\x0d\x0a':
            order = '<' if h[:4] in (b'\xd4\xc3\xb2\xa1',b'\x4d\x3c\xb2\xa1') else '>'
            assert struct.unpack(order+'I',h[20:24])[0] == 1
            while prefix := f.read(16):
                n = struct.unpack(order+'IIII',prefix)[2]
                b = f.read(n)
                assert len(b) == n
                yield b
            return
        f.seek(0)
        order = None
        links = []
        while prefix := f.read(12):
            assert len(prefix) == 12
            if prefix[:4] == b'\x0a\x0d\x0d\x0a':
                order = {b'\x4d\x3c\x2b\x1a':'<',b'\x1a\x2b\x3c\x4d':'>'}[prefix[8:12]]
                links = []
            kind,size = struct.unpack(order+'II',prefix[:8])
            block = prefix+f.read(size-12)
            assert len(block) == size and size >= 12 and size%4 == 0
            assert struct.unpack(order+'I',block[-4:])[0] == size
            if kind == 1:
                links.append(struct.unpack_from(order+'H',block,8)[0])
            elif kind in (2,6):
                interface = struct.unpack_from(order+('H' if kind==2 else 'I'),block,8)[0]
                assert links[interface] == 1
                n = struct.unpack_from(order+'I',block,20)[0]
                yield block[28:28+n]
            elif kind == 3:
                assert links[0] == 1
                n = min(struct.unpack_from(order+'I',block,8)[0],size-16)
                yield block[12:12+n]


def main():
    candidates = list(csv.DictReader((RUN/'candidate_rule_coverage.csv').open()))
    keys = [(int(r['eth_type']),r['src_ip'],r['dst_ip'],int(r['ip_proto']),int(r['src_port']),int(r['dst_port'])) for r in candidates]
    results = {}
    for name in ('syn_session.pcap','syn_pair.pcap','nmap.verified.pcapng'):
        path = SOURCE/name
        counts = Counter(headers(b) for b in frames(path))
        results[name] = dict(path=str(path),sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                             packets=sum(counts.values()),candidate_header_matches=[counts[k] for k in keys],
                             first_candidate_header_matches=counts[keys[0]])
    for i,r in enumerate(candidates):
        for name,result in results.items():
            r[name+'_header_matches'] = result['candidate_header_matches'][i]
            r[name+'_denominator'] = result['packets']
    with (RUN/'candidate_rule_parent_coverage.csv').open('w') as f:
        writer = csv.DictWriter(f,fieldnames=list(candidates[0]))
        writer.writeheader();writer.writerows(candidates)
    results['legacy_hash_ledger_issue'] = dict(path=str(SOURCE/'checked_hashes.sha256'),
        issue='74e6... is listed for syn_session.pcap but is the actual syn_pair.pcap hash. Current syn_session matches provenance replay_sha256=52a554... . Original ledger preserved unchanged.')
    (RUN/'parent_coverage.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps({n:{k:v for k,v in r.items() if k in ('packets','first_candidate_header_matches','sha256')} for n,r in results.items()},indent=2))


if __name__ == '__main__':
    main()
