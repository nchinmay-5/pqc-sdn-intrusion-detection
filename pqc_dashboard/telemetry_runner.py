"""Run original numbered ML-KEM/AES-GCM telemetry until session reset."""
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'lstm_pilot/telemetry.py'
# Only extend session count; retain payloads, rate, reconnect, transport and crypto helpers.
code=p.read_text().replace('for session in range(2):','for session in range(100000):')
exec(compile(code,str(p),'exec'),dict(__name__='__main__',__file__=str(p)))
