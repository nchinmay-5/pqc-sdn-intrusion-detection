"""Read-only checks of the preserved Ubuntu dashboard dependencies."""
from pathlib import Path
import shutil, subprocess, sys
root=Path(__file__).resolve().parents[1]
checks=[('/usr/bin/python3',['-c','import mininet']),
        (str(root.parent/'p-env/bin/python'),['-c', 'import ryu, host_agent; from Crypto.Cipher import AES; assert "ML-KEM-512" in host_agent.oqs.get_enabled_kem_mechanisms()'])]
failed=[]
for exe,args in checks:
    try: subprocess.run([exe,*args],cwd=root,check=True,timeout=30)
    except (OSError,subprocess.SubprocessError) as e: failed.append(str(e))
for name in ['ssh','scp','tcpdump','ovs-vsctl','ovs-ofctl']:
    if not shutil.which(name): failed.append('Missing executable: '+name)
for path in [root.parent/'p-env/bin/ryu-manager',root/'lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap', root/'pqc_dashboard/recordings/dos_excerpt.pcap']:
    if not path.is_file(): failed.append('Missing file: '+str(path))
if failed: raise SystemExit('\n'.join(failed))
print('PASS: VM imports, ML-KEM support, tools and recordings. Pi connectivity and privileged switch operations still require startup verification.')
