"""Reproducible capture-held-out CNN/GRU/LSTM scenario classification.

Run from the project root with: python -m o5.train_temporal
Outputs default to o5/artifacts_temporal. Existing output directories are refused.
"""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import struct
import sys
import time

import numpy as np
import torch
from torch import nn
from sklearn.metrics import classification_report, confusion_matrix, f1_score

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ['log_ip_length', 'log_gap_microseconds', 'direction', 'syn', 'ack', 'rst', 'fin', 'psh']
CLASSES = ['BENIGN', 'DOS', 'PORTSCAN']
TEST = {'attack_dos_pi_002.pcap', 'attack_portscan_pi_009.pcap', 'benign_plaintext_pico_008.pcap'}


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2), encoding='utf-8')


def read_packets(path):
    """Read Ethernet IPv4 TCP records, excluding SSH and fragmented IP packets."""
    records = []
    formats = {b'\xd4\xc3\xb2\xa1': ('<', 1e6), b'\xa1\xb2\xc3\xd4': ('>', 1e6),
               b'\x4d\x3c\xb2\xa1': ('<', 1e9), b'\xa1\xb2\x3c\x4d': ('>', 1e9)}
    with path.open('rb') as handle:
        header = handle.read(24)
        if not header:
            return records
        order, scale = formats[header[:4]]
        if struct.unpack(order + 'I', header[20:24])[0] != 1:
            raise ValueError('Unsupported link type: ' + str(path))
        while raw := handle.read(16):
            sec, fraction, length, _ = struct.unpack(order + 'IIII', raw)
            packet = handle.read(length)
            if len(packet) != length:
                raise ValueError('Truncated capture: ' + str(path))
            if len(packet) < 54 or packet[12:14] != b'\x08\x00':
                continue
            ip = packet[14:]
            ihl = (ip[0] & 15) * 4
            if ihl < 20 or ip[9] != 6 or len(ip) < ihl + 20:
                continue
            if struct.unpack('!H', ip[6:8])[0] & 0x3fff:
                continue
            sport, dport = struct.unpack('!HH', ip[ihl:ihl+4])
            if 22 in (sport, dport):
                continue
            pair = tuple(sorted((bytes(ip[12:16]), bytes(ip[16:20]))))
            direction = float(bytes(ip[12:16]) == pair[0])
            flags = ip[ihl+13]
            records.append((sec + fraction / scale, pair, struct.unpack('!H', ip[2:4])[0],
                            direction, *[float(bool(flags & flag)) for flag in (2,16,4,1,8)]))
    return records


def prepare(out):
    arrays, labels, splits, names, starts = [], [], [], [], []
    audit = []
    for path in sorted((ROOT / 'captures').rglob('*.pcap')):
        records = read_packets(path)
        item = {'capture': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                'tcp_packets': len(records)}
        if not records:
            item['windows'] = 0
            audit.append(item)
            continue
        # Restrict to the dominant endpoint pair to remove unrelated background.
        pair = collections.Counter(r[1] for r in records).most_common(1)[0][0]
        selected = [r for r in records if r[1] == pair]
        times = np.array([r[0] for r in selected])
        assert np.all(np.diff(times) >= 0)
        n = len(selected) // 32
        item.update(selected_packets=len(selected), windows=n, discarded_tail=len(selected)%32)
        audit.append(item)
        if n == 0:
            continue
        frame = np.array([[np.log1p(r[2]), 0., *r[3:]] for r in selected[:n*32]], dtype=np.float32)
        frame[1:, 1] = np.log1p(np.diff(times[:n*32]) * 1e6)
        frame = frame.reshape(n, 32, len(FEATURES))
        frame[:, 0, 1] = 0  # Each window has its own time origin.
        label = {'attack_dos': 1, 'attack_portscan': 2}.get(path.parent.name, 0)
        split = 'pqc' if path.parent.name == 'benign_pqc' else ('test' if path.name in TEST else 'train')
        arrays.append(frame)
        labels.extend([label]*n)
        splits.extend([split]*n)
        names.extend([path.name]*n)
        starts.extend(range(0, n*32, 32))
        item['split'] = split
    x, y, split = np.concatenate(arrays), np.array(labels), np.array(splits)
    names = np.array(names)
    # Identical full windows across partitions are removed from training only.
    digests = np.array([hashlib.sha256(a.tobytes()).hexdigest() for a in x])
    held = set(digests[split != 'train'])
    keep = np.array([s != 'train' or h not in held for s,h in zip(split,digests)])
    dropped = int((~keep).sum())
    x,y,split,names = x[keep],y[keep],split[keep],names[keep]
    starts = np.array(starts)[keep]
    for part in ('train', 'test'):
        assert set(y[split == part]) == {0,1,2}
    assert not set(names[split=='train']) & set(names[split!='train'])
    mean = x[split=='train'].mean(axis=(0,1))
    std = x[split=='train'].std(axis=(0,1))
    std[std < 1e-6] = 1
    x = (x - mean) / std
    assert np.isfinite(x).all()
    np.savez_compressed(out/'sequences.npz', x=x, y=y, split=split, capture=names, packet_start=starts, mean=mean, std=std)
    save_json(out/'capture_audit.json', audit)
    counts = {part: dict(zip(CLASSES, np.bincount(y[split==part], minlength=3).tolist())) for part in ('train','test','pqc')}
    save_json(out/'data_summary.json', {'counts': counts, 'duplicate_training_windows_removed': dropped, 'features': FEATURES})
    print('Data:', counts, flush=True)
    return x, y, split, names, mean, std


class TemporalModel(nn.Module):
    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        if kind == 'CNN':
            self.encoder = nn.Sequential(nn.Conv1d(8,32,5,padding=2), nn.ReLU(),
                                         nn.Conv1d(32,32,3,padding=1), nn.ReLU(), nn.AdaptiveAvgPool1d(1))
        else:
            self.encoder = {'GRU': nn.GRU, 'LSTM': nn.LSTM}[kind](8,32,batch_first=True)
        self.head = nn.Linear(32,3)

    def forward(self, x):
        if self.kind == 'CNN':
            encoded = self.encoder(x.transpose(1,2)).squeeze(-1)
        else:
            encoded = self.encoder(x)[0][:,-1]
        return self.head(encoded)


def probabilities(model, x, device):
    model.eval()
    with torch.no_grad():
        return np.concatenate([model(torch.from_numpy(b).to(device)).softmax(1).cpu().numpy()
                               for b in np.array_split(x, max(1, (len(x)+511)//512))])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=ROOT/'o5/artifacts_temporal')
    args = parser.parse_args()
    out = args.output
    out.mkdir(parents=True, exist_ok=False)
    torch.set_num_threads(4)
    torch.manual_seed(42)
    np.random.seed(42)
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    x,y,split,names,mean,std = prepare(out)
    protocol = {'epochs':30, 'seed':42, 'batch_size':128, 'samples_per_epoch':6000,
                'sampling':'inverse-class-frequency replacement sampling on training only',
                'optimizer':'Adam', 'learning_rate':0.001, 'device':str(device),
                'python':sys.version, 'torch':str(torch.__version__), 'numpy':np.__version__,
                'selection':'fixed final epoch; no validation or test-based tuning',
                'target':'capture scenario, weak labels inherited from directory',
                'test_captures': sorted(TEST), 'sequence_length':32,
                'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    save_json(out/'protocol.json', protocol)
    train_x, train_y = torch.from_numpy(x[split=='train']), torch.from_numpy(y[split=='train']).long()
    weights = 1 / np.bincount(train_y.numpy())[train_y.numpy()]
    results = []
    for kind in ('CNN','GRU','LSTM'):
        torch.manual_seed(42)
        model = TemporalModel(kind).to(device)
        optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
        sampler = torch.utils.data.WeightedRandomSampler(torch.tensor(weights),6000,replacement=True)
        loader = torch.utils.data.DataLoader(torch.utils.data.TensorDataset(train_x,train_y),batch_size=128,sampler=sampler)
        history = []
        began = time.time()
        for epoch in range(1,31):
            model.train()
            total = 0.
            for bx,by in loader:
                optimizer.zero_grad()
                loss = nn.functional.cross_entropy(model(bx.to(device)), by.to(device))
                if not torch.isfinite(loss):
                    raise ValueError('Nonfinite training loss')
                loss.backward()
                nn.utils.clip_grad_norm_(model.parameters(),5)
                optimizer.step()
                total += loss.item()*len(bx)
            history.append({'epoch':epoch, 'sampled_training_loss':total/6000})
            if epoch % 5 == 0:
                print(kind, epoch, history[-1], flush=True)
        folder = out/kind
        folder.mkdir()
        checkpoint = {'kind':kind, 'state_dict':model.cpu().state_dict(), 'mean':mean.tolist(),
                      'std':std.tolist(), 'features':FEATURES, 'classes':CLASSES, 'sequence_length':32}
        torch.save(checkpoint, folder/'model.pt')
        restored = TemporalModel(kind)
        restored.load_state_dict(torch.load(folder/'model.pt',weights_only=True)['state_dict'])
        expected = probabilities(model,x[split=='test'],'cpu')
        actual = probabilities(restored,x[split=='test'],'cpu')
        np.testing.assert_allclose(expected, actual, atol=1e-6)
        pred = actual.argmax(1)
        target = y[split=='test']
        pqc = probabilities(restored,x[split=='pqc'],'cpu')
        report = classification_report(target,pred,labels=[0,1,2],target_names=CLASSES,output_dict=True,zero_division=0)
        result = {'model':kind,'macro_f1':float(f1_score(target,pred,average='macro')),
                  'portscan_recall':report['PORTSCAN']['recall'],
                  'benign_fpr':float((pred[target==0]!=0).mean()),
                  'pqc_fpr':float((pqc.argmax(1)!=0).mean()), 'seconds':time.time()-began}
        results.append(result)
        np.savez_compressed(folder/'predictions.npz',test_probabilities=actual,test_y=target,
                            test_capture=names[split=='test'],pqc_probabilities=pqc)
        save_json(folder/'training_history.json',history)
        save_json(folder/'classification_report.json',report)
        save_json(folder/'confusion_matrix.json',confusion_matrix(target,pred,labels=[0,1,2]).tolist())
        print(result,flush=True)
    save_json(out/'results.json',results)
    save_json(out/'completion.json', {'status':'complete','checkpoint_predictions_verified':True})
    print('Completed',out,flush=True)


if __name__ == '__main__':
    main()
