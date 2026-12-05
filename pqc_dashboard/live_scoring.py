"""Live telemetry capture -> existing frozen Pi worker, with retained evidence."""
import base64
import json
import os
from pathlib import Path
import select
import signal
import struct
import subprocess
import time
from pi_config import TARGET, VM_USER

FORMATS = {bytes.fromhex('d4c3b2a1'): '<', bytes.fromhex('a1b2c3d4'): '>',
           bytes.fromhex('4d3cb2a1'): '<', bytes.fromhex('a1b23c4d'): '>'}

class PiWorker:
    def __init__(self, session, pair, name, checkpoint, control, remote):
        self.session = session
        self.buffer = b''
        self.log = (session.path / (name + '_stderr.log')).open('w')
        self.process = subprocess.Popen([
            'sudo', '-u', VM_USER, 'ssh', '-S', control, '-o', 'BatchMode=yes',
            '-o', 'StrictHostKeyChecking=yes', '-o', 'ConnectTimeout=5',
            TARGET, remote + '/venv/bin/python',
            remote + '/goal3_stream_worker_o25cb6rx.py', remote, *pair],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=self.log, bufsize=0)
        session.procs.append((name, self.process))
        try:
            ready = self.receive()
            if ready.get('checkpoint_sha256') != checkpoint:
                raise RuntimeError('Pi model checksum mismatch')
            self.ready = ready
        except Exception:
            self.close()
            raise

    def receive(self, timeout=35):
        deadline = time.monotonic() + timeout
        while b'\n' not in self.buffer:
            if self.session.closed.is_set():
                raise InterruptedError('Session ended')
            if time.monotonic() >= deadline:
                raise TimeoutError('Pi response timeout')
            if select.select([self.process.stdout], [], [], .2)[0]:
                data = os.read(self.process.stdout.fileno(), 65536)
                if not data:
                    raise ConnectionError('Pi disconnected; check SSH connection')
                self.buffer += data
        line, self.buffer = self.buffer.split(b'\n', 1)
        return json.loads(line)

    def send(self, header, records, index):
        payload = dict(kind='chunk', id=index,
                       pcap=base64.b64encode(header + records).decode())
        self.process.stdin.write((json.dumps(payload) + '\n').encode())
        self.process.stdin.flush()
        return self.receive()

    def close(self):
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=3)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait()
        self.process.stdin.close()
        self.process.stdout.close()
        self.log.close()


def complete_records(buffer, order):
    """Return whole PCAP records and retain any partially written tail."""
    offset = count = 0
    while len(buffer) - offset >= 16:
        size = struct.unpack_from(order + 'I', buffer, offset + 8)[0]
        if size > 262144:
            raise ValueError('Invalid capture record size')
        if len(buffer) - offset < 16 + size:
            break
        offset += 16 + size
        count += 1
    return buffer[:offset], buffer[offset:], count


def score_live(session, capture, checkpoint, control, remote):
    worker = None
    state = session.live_pi
    try:
        worker = PiWorker(session, ['10.77.0.11', '10.77.0.20'], 'Pi_live', checkpoint, control, remote)
        with session.lock:
            state.update(state='waiting for 32 packets', host=worker.ready.get('host'))
        session.emit('live_pi_ready', worker=worker.ready)
        path = session.path / 'live_telemetry.pcap'
        deadline = time.monotonic() + 15
        while not path.exists() or path.stat().st_size < 24:
            if session.closed.wait(.1):
                return
            if capture.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError('Live capture did not produce a header')
        with path.open('rb') as stream:
            header = stream.read(24)
            order = FORMATS[header[:4]]
            if struct.unpack(order + 'I', header[20:24])[0] != 1:
                raise ValueError('Live capture requires Ethernet packets')
            pending = b''
            index = 0
            while not session.closed.is_set():
                if path.stat().st_size - stream.tell() > 2 * 1024 * 1024:
                    raise RuntimeError('Live scoring backlog exceeded 2 MiB; capture retained')
                pending += stream.read(262144)
                records, pending, count = complete_records(pending, order)
                if records:
                    result = worker.send(header, records, index)
                    received = time.monotonic_ns()
                    with session.lock:
                        state.update(packets=state['packets'] + count,
                                     eligible=result['eligible'], partial=result['partial'])
                        for decision in result.get('decisions', []):
                            label = decision['prediction']
                            state['classes'][label] = state['classes'].get(label, 0) + 1
                            state.update(prediction=label, last_decision_ns=received,
                                         decisions=state['decisions'] + 1)
                            session.emit('live_pi_prediction', decision=decision,
                                         received_vm_ns=received)
                        state['state'] = 'scoring' if state['decisions'] else 'waiting for 32 packets'
                    session.emit('live_pi_chunk', eligible=result['eligible'],
                                 partial=result['partial'], capture_packets=count)
                    index += 1
                if capture.poll() is not None:
                    raise RuntimeError('Live capture stopped unexpectedly')
                session.closed.wait(.25)
    except Exception as exc:
        with session.lock:
            state.update(state='stopped' if session.closed.is_set() else 'unavailable', error=str(exc))
        session.emit('live_pi_error', error=str(exc))
    finally:
        if worker:
            worker.close()
        if capture.poll() is None:
            capture.send_signal(signal.SIGINT)
        with session.lock:
            if session.closed.is_set():
                state['state'] = 'stopped'
