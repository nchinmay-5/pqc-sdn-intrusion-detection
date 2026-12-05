"""Compare every supported TCP/UDP feature vector, including duplicate rows."""
import csv
import json
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from prepare_flows import FEATURES


def vectors(path):
    with path.open() as stream:
        rows = list(csv.DictReader(stream))
    supported = [row for row in rows if int(row['Protocol']) in (6, 17)]
    return rows, Counter(tuple(float(row[key]) for key in FEATURES) for row in supported)


def main():
    directory = Path(sys.argv[1])
    report = {}
    names = {'plaintext': 'benign_plaintext_pico_008',
             'portscan': 'attack_portscan_pi_009', 'pqc': 'benign_pqc_pi_001'}
    for name, original in names.items():
        old, expected = vectors(ROOT / 'extracted_final' / (original + '.pcap_Flow.csv'))
        new, actual = vectors(directory / (name + '.csv'))
        report[name] = {'original_rows': len(old), 'candidate_rows': len(new),
                        'supported_original_rows': sum(expected.values()),
                        'all_20_features_exact': actual == expected,
                        'missing_vectors': sum((expected - actual).values()),
                        'extra_vectors': sum((actual - expected).values())}
    report['scope'] = 'Full Ethernet IPv4 TCP/UDP only; original non-IP parsing artifacts excluded.'
    (directory / 'compatibility.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))
    assert all(value['all_20_features_exact'] for value in report.values() if isinstance(value, dict))


if __name__ == '__main__':
    main()
