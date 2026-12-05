"""Build a minimal portable Pi restore archive and a VM source backup."""
from pathlib import Path
import hashlib, io, tarfile
root=Path(__file__).resolve().parents[1]
out=root/'pi_recovery'
files={
 'install_on_pi.sh':out/'install_on_pi.sh',
 'smoke_worker.py':out/'smoke_worker.py',
 'payload/stream_worker.py':root/'lstm_pilot/stream_worker.py',
 'payload/train_temporal.py':root/'o5/train_temporal.py',
 'payload/model.pt':root/'o5/artifacts_temporal/LSTM/model.pt',
 'payload/syn_session.pcap':root/'lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap',
 'wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl':root/'lstm_pilot/wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl',
}
expected={
 'payload/model.pt':'82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54',
 'payload/stream_worker.py':'0b8934933e570c70d4d763298db54a882a89fb5cb80dc0443086b200ed470a32',
 'wheels/torch-2.13.0+cpu-cp313-cp313-manylinux_2_28_aarch64.whl':'0b8f7d0423027ae8b90c7977c627f3379f325363a08224dffad9b4b2d684a83d'}
manifest=''
for name,path in files.items():
    digest=hashlib.file_digest(path.open('rb'),'sha256').hexdigest()
    if name in expected and digest!=expected[name]: raise SystemExit('Checksum mismatch: '+name)
    manifest+=f'{digest}  {name}\n'
with tarfile.open(out/'pi_restore.tar.gz','w:gz',compresslevel=1) as tar:
    for name,path in files.items():tar.add(path,arcname=name)
    data=manifest.encode();info=tarfile.TarInfo('SHA256SUMS');info.size=len(data);tar.addfile(info,io.BytesIO(data))
archive=out/'pi_restore.tar.gz'
(out/'pi_restore.tar.gz.sha256').write_text(hashlib.file_digest(archive.open('rb'),'sha256').hexdigest()+'  pi_restore.tar.gz\n')
# Preserve the current VM source, both inference families, models, extractor and demo inputs.
# Runtime environments, credentials, old run output and datasets are deliberately not bundled.
paths=[root/'host_agent.py',root/'netframe.py',root/'realtime_ids.py',root/'REALTIME_IDS.md',root/'feature_schema.json']
for directory in ['pqc_dashboard','sdn_lab','lstm_pilot','o5']:
    paths.extend((root/directory).glob('*.py'))
    paths.extend((root/directory).glob('*.md'))
    paths.extend((root/directory).glob('requirements*.txt'))
paths.extend((root/'pqc_dashboard').glob('*.html'))
for directory in ['pqc_dashboard/recordings','o5/artifacts','o5/artifacts_temporal','sdn_lab/bundle']:
    paths.extend(p for p in (root/directory).rglob('*') if p.is_file())
paths.append(files['payload/syn_session.pcap'])
with tarfile.open(out/'vm_source_backup.tar.gz','w:gz') as tar:
    for path in sorted(set(paths)):tar.add(path,arcname=str(path.relative_to(root)))
print('Built',archive,'and vm_source_backup.tar.gz')
