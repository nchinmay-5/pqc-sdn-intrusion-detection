"""A quiet or disconnected receiver must never be shown as successful suppression."""
import threading,time
from server import Session
s=Session.__new__(Session);s.lock=threading.RLock();s.suppression=False;s.suppression_ever=False;s.emit=lambda *a,**k:None
n=time.monotonic_ns();s.rule={'state':'confirmed','confirmed_ns':n-2_000_000_000};s.lasttarget=n-1_000_000_000;s.hb=n;s.udp={'10.77.0.12':{'attempt':{1:n-500_000_000,2:n-300_000_000,3:n-100_000_000}}}
s.update_suppression();assert s.suppression
s.hb=n-2_000_000_000;s.update_suppression();assert not s.suppression
s.hb=n;s.udp['10.77.0.12']['attempt']={};s.update_suppression();assert not s.suppression
s.udp['10.77.0.12']['attempt']={1:n-500_000_000,2:n-300_000_000,3:n-100_000_000};s.lasttarget=n;s.update_suppression();assert not s.suppression
s.lasttarget=n-1_000_000_000;s.rule['state']='expired';s.update_suppression();assert not s.suppression
print('PASS: stale heartbeat, stopped sender, continuing arrivals and expired rule cannot show suppression.')
