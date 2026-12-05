# Temporal model training results

CNN, GRU and LSTM completed 30 fixed epochs each on 32-packet sequences.
All three saved checkpoints were reloaded and their test probabilities verified.

| Model | Test macro F1 | Port-scan recall | Plaintext false-positive rate | PQC false-positive rate |
| --- | ---: | ---: | ---: | ---: |
| CNN | 1.000 | 100% | 0% | 0% |
| GRU | 1.000 | 100% | 0% | 0% |
| LSTM | 1.000 | 100% | 0% | 0% |

The test contains 20,460 DoS windows, 185 port-scan windows and 42 plaintext-benign
windows. The separate PQC check contains 83 benign windows from one capture.
Each model correctly classified all test windows and all PQC windows.

## Interpretation and limits

These results describe an exploratory capture-scenario classification experiment.
Labels are inherited from capture directories. The dominant communicating endpoint
pair is retained per capture to remove unrelated background traffic. Individual
packets have no independently verified attack labels. Traffic within an attack
capture can include legitimate responses or benign exchanges between those endpoints.

There is one held-out recording per test class. Repeated windows from each recording
are correlated. The recordings share a laboratory environment and capture date.
Perfect scores therefore give limited evidence about other devices, days or attacks.
The plaintext test uses Pico traffic. Generalization to unseen Pi plaintext captures
has not been measured. Packet lengths, timing and flags can also identify laboratory
traffic generators or application behavior. These results do not isolate a benefit
from temporal order, which would require matched summary/shuffled baselines.

PQC was excluded from training. Its single held-out recording supports a preliminary
false-alarm check only. No statistical ranking among the three models is established.
Earlier O5 flow-classifier scores use a different representation and split, so direct
numerical comparisons would confound model choice with the dataset and protocol.

## Data and training

Inputs are Ethernet IPv4 TCP packets, excluding SSH and fragmented IP packets.
Non-overlapping windows remain inside each capture. Short tails are discarded.
Eight packet features encode log IP length, log inter-arrival time in microseconds,
direction relative to sorted endpoint addresses, and SYN/ACK/RST/FIN/PSH flags.
Addresses and port values are used for filtering/direction only and are excluded
from predictor columns. Each window resets its first inter-arrival time to zero.
Normalization statistics are fitted exclusively on training windows.

The training set contains 24,149 DoS, 209 scan and 120 benign windows. Sampling uses
inverse class frequency with replacement, drawing 6,000 training windows per epoch.
This repeats minority examples and does not create independent observations.

Test captures are attack_dos_pi_002.pcap, attack_portscan_pi_009.pcap and
benign_plaintext_pico_008.pcap. benign_pqc_pi_001.pcap is the PQC holdout.
All remaining usable captures supply training windows. Capture identities are
disjoint across training and evaluation. Exact full-window duplicates are checked
against held-out data and would be removed from training; none were found.

There are only two DoS recordings. Training therefore uses fixed final checkpoints,
with 30 epochs chosen before evaluation and no validation-based model selection.
All models use Adam at 0.001, batch size 128, gradient clipping at 5 and seed 42.
The CNN has two convolution layers with 32 channels and global average pooling.
GRU and LSTM each have one 32-unit recurrent layer. Each head predicts three classes.
The available PyTorch build ran on CPU. Full settings and versions are in protocol.json.

## Files and reproduction

Each model directory contains model.pt, predictions.npz, training_history.json,
classification_report.json and confusion_matrix.json. Confusion matrices follow
BENIGN, DOS, PORTSCAN order, with true classes in rows and predictions in columns.
sequences.npz contains normalized inputs, labels, partitions, provenance and scaling.
capture_audit.json records capture hashes and packet/window counts.

From the project root, the command used combines the main installation's PyTorch
with the existing O5 environment's scikit-learn. Choose a fresh output directory.

```powershell
python -u -c "import torch, numpy, sys, runpy; sys.path.append(r'C:\Users\chinm\OneDrive\Desktop\ids\.venv-o5\Lib\site-packages'); runpy.run_module('o5.train_temporal', run_name='__main__')" --output o5/artifacts_temporal_repeat
```

In an environment containing PyTorch, NumPy and scikit-learn together, use
`python -m o5.train_temporal --output o5/artifacts_temporal_repeat`.

For inference, instantiate `TemporalModel(checkpoint['kind'])` from
`o5.train_temporal`, load `checkpoint['state_dict']`, and call `eval()`.
Supply a float32 tensor shaped [batch, 32, 8] with the feature definitions above,
standardized using the saved mean and std. Softmax converts logits to class scores.
The class-balanced training scores have not been calibrated as deployment probabilities.
