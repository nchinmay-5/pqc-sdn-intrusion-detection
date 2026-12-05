"""Consolidate preserved evidence; never rerun training, capture, or enforcement."""
from collections import Counter, defaultdict
import csv
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
from zoneinfo import ZoneInfo

RUN = Path(__file__).resolve().parent
ROOT = RUN.parents[1]


def read(p):
    return json.loads((ROOT/p).read_text())


def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        while b := f.read(1024*1024):
            h.update(b)
    return h.hexdigest()


def link(p, label=None):
    p = Path(p)
    if not p.is_absolute():
        p = ROOT/p
    return f'[{label or p.name}]({p})'


def main():
    attr = read(RUN/'attribution.json')
    parents = read(RUN/'parent_coverage.json')
    frozen = read('lstm_pilot/frozen_compare_oKbgepH5/results.json')
    live = read('lstm_pilot/live_results.json')
    oldlab = read('sdn_lab/validation/live_results.json')
    vm = read('lstm_pilot/vm_replay/report.json')
    pi = read('lstm_pilot/pi_replay/report.json')
    rfpi = read('sdn_lab/validation/pi_replay_xt0q91ip/report.json')
    preflight = read(RUN/'goal3_preflight.json')
    audit = read('o5/artifacts_temporal/capture_audit.json')
    hashes = {}
    sources = {}

    def known(path, digest, source):
        path = Path(path)
        if not path.is_absolute():
            path = ROOT/path
        hashes[str(path)] = digest
        sources[str(path)] = source

    for row in audit:
        for p in (ROOT/'captures').rglob(row['capture']):
            known(p,row['sha256'],'o5/artifacts_temporal/capture_audit.json')
    for row in read('o5/frozen_eval___8e78mo/metrics.json')['datasets'].values():
        known(row['source'],row['source_sha256'],'o5/frozen_eval___8e78mo/metrics.json')
    for kind,p in [('LSTM','o5/artifacts_temporal/LSTM/model.pt'),('GRU','o5/artifacts_temporal/GRU/model.pt'),
                   ('CNN','o5/artifacts_temporal/CNN/model.pt'),('Random Forest','o5/artifacts/binary/best_model.joblib')]:
        known(p,frozen['models'][kind],'lstm_pilot/frozen_compare_oKbgepH5/results.json')
    known('o5/train_temporal.py',frozen['source_sha256'],'temporal protocol and frozen comparison')
    for row in frozen['captures'].values():
        known(row['path'],row['sha256'],'lstm_pilot/frozen_compare_oKbgepH5/results.json')
    for name,row in parents.items():
        if 'sha256' in row:
            known(row['path'],row['sha256'],'scan provenance; rechecked this run')
    ctu = ROOT/'ctu13_scenario05_gUqE8j/inputs'
    for line in (ctu/'SHA256SUMS').read_text().splitlines():
        digest,name = line.split(maxsplit=1)
        known(ctu/name,digest,'ctu13_scenario05_gUqE8j/inputs/SHA256SUMS')
    known(ctu/'capture20110815-2.truncated.pcap','bb1161656c4c0183ed57fd787ca216e56d67a3c5b186e8dac5a5b5774e29f251',
          'independent_scan_Ot0dw9mr/checked_hashes.sha256 (this CTU entry has no identified conflict)')
    for name in ('benign_pqc_pi_001.pcap','attack_portscan_pi_009.pcap'):
        # These records bind the replay source, not a second independent capture.
        assert vm['captures'][name]['sha256'] == pi['captures'][name]['sha256']

    delivery = {}
    for label,folder in [('plaintext','live_plaintext_qmecuund'),('pqc','live_pqc_5uryyepa'),('pqc_health','live_pqc_health_8s_bl1lg')]:
        sides = {}
        for side in ('sender','receiver'):
            p = ROOT/'lstm_pilot'/folder/(side+'.log')
            events = [json.loads(s) for s in p.read_text().splitlines() if s.startswith('{')]
            sides[side] = dict(counts=dict(Counter(r['event'] for r in events)),
                sent_numbers=[r['number'] for r in events if r['event']=='sent'],
                acknowledged_numbers=[r['number'] for r in events if r['event']=='acknowledged'],
                received_numbers=[r['number'] for r in events if r['event']=='received'])
        sent = sides['sender']['sent_numbers']
        ack = sides['sender']['acknowledged_numbers']
        received = sides['receiver']['received_numbers']
        assert sent == ack == received == list(range(80))
        delivery[label] = dict(sent=80,acknowledged=80,received=80,missing=[],
                               numbering='0..79; reconnect between 39 and 40',event_counts=sides)
    (RUN/'archival_delivery_checks.json').write_text(json.dumps(delivery,indent=2)+'\n')
    schedule = [json.loads(s) for s in (ROOT/'lstm_pilot/independent_scan_Ot0dw9mr/schedule.jsonl').read_text().splitlines()]
    decision = attr['first_correct_decision']
    received_ns = attr['vm_alert_received_ns']
    onset = read('lstm_pilot/independent_scan_Ot0dw9mr/results.json')['onset_vm_monotonic_ns']
    timing = dict(source='archival paced file replay, not a new live trial',clock='one VM monotonic clock, nanoseconds',
        first_packet_replay_origin_ns=onset,window_release_deadline_ns=schedule[0]['deadline_ns'],
        chunk_send_ns=schedule[0]['sent_ns'],chunk_flushed_ns=schedule[0]['flushed_ns'],alert_received_ns=received_ns,
        onset_to_alert_ms=(received_ns-onset)/1e6,
        window_deadline_to_alert_ms=(received_ns-schedule[0]['deadline_ns'])/1e6,
        chunk_flush_to_alert_ms=(received_ns-schedule[0]['flushed_ns'])/1e6,
        lstm_detection_to_blocking_latency='unmeasured: replay alert and controlled switch rule concern different traffic')
    (RUN/'archival_replay_timing.json').write_text(json.dumps(timing,indent=2)+'\n')

    model_rows = []
    for label,data in frozen['captures'].items():
        for row in data['rows']:
            is_rf = row['model']=='Random Forest'
            count = sum(row['classes'].values())
            coverage = f"{data['packet_count']-row['unscored']}/{data['packet_count']} packets"
            decisions = ', '.join(f'{k} {v}' for k,v in row['classes'].items())
            first = 'unavailable' if row['first_correct'] is None else f"{row['first_correct']*1000:.3f} ms"
            if is_rf and row['first_attack'] is not None:
                first = f"ATTACK {row['first_attack']*1000:.3f} ms; type unavailable"
            model_rows.append(f"| {label} | {row['model']} | {row['windows']} {'time windows / '+str(count)+' flows' if is_rf else 'sequences'} | {coverage} | {decisions} | {first} |")
    model_table = '\n'.join(['| Recording | Model | Decision units | Coverage | Predictions | First correct type from SYN onset (trace time) |',
        '|---|---|---|---|---|---|',*model_rows])
    proc_rows = []
    for name in vm['captures']:
        v,p = vm['captures'][name],pi['captures'][name]
        proc_rows.append(f"| LSTM {name} ({v['sequences']} sequences) | {v['preprocessing_seconds']:.4f} / {v['inference_seconds']:.4f} / {v['peak_process_rss_kib']/1024:.1f} | {p['preprocessing_seconds']:.4f} / {p['inference_seconds']:.4f} / {p['peak_process_rss_kib']/1024:.1f} | Exact inputs; 0 label disagreements |")
    for name,row in rfpi['captures'].items():
        proc_rows.append(f"| RF {name} ({row['rows']} supported flows) | unavailable / unavailable / unavailable | {row['extraction_seconds']:.4f} / {row['inference_seconds']:.4f} / {row['python_peak_rss_kib']/1024:.1f} | All 20 features and predictions match VM |")
    processing_table = '\n'.join(['| Workload (offline) | VM prep or extraction s / inference s / peak RSS MiB | Pi prep or extraction s / inference s / peak RSS MiB | Agreement |',
        '|---|---:|---:|---|',*proc_rows])
    new_table = '\n'.join(['| Experiment / traffic mode | Detection or processing latency: origin → endpoint, units and clock | Enforcement / receiver evidence | PQC delivery and false blocks |',
        '|---|---|---|---|',
        '| Historical live RF benign UDP, 3 runs/mode | Complete 5 s window close → VM response: median 1.91 s; VM monotonic | Detect/mitigate: no attack decisions, no automatic blocks | PQC unavailable; 900/900 UDP deliveries in each mode |',
        '| Historical controlled benign UDP probe | Detection not involved; request → barrier latency unavailable in accessible aggregate | 8 s rule; targeted 0 during confirmed interval, 78 after expiry; control 39 during, 79 after; 41 switch matches | PQC unavailable; target 111/150 total, control 150/150 |',
        '| Historical live RF benign health check | First attempt → first submission 6.583578 s, VM monotonic | Next 7 s after confirmation: 0 victim SYNs / 7 attempts; 6 signed submissions | False block confirmed; PQC unavailable; both UDP streams 150/150 |',
        '| Historical live Pi LSTM plaintext | 32nd packet capture → VM receipt: median/p95 795.4/1181.1 ms; VM wall clock | Enforcement disabled | 80 sent/80 ACK/80 received; 0 missing; 0 alerts/8; 1 reconnect |',
        '| Historical live Pi LSTM PQC | 32nd packet capture → VM receipt: median/p95 729.2/1191.9 ms; VM wall clock | Enforcement disabled | 80 sent/80 ACK/80 received; 0 missing; 2/2 KEM handshakes each end; 1 reconnect; 0 alerts/8 |',
        '| Historical mixed live PQC + health | New end-to-end latency unavailable | Enforcement disabled; 10 mixed BENIGN sequences, no health-only sequence | 80 sent/80 ACK/80 received; 2/2 KEM handshakes each end; 0 false alerts/10 |',
        f"| Historical paced independent scan file replay on Pi | First SYN replay origin → alert received: {timing['onset_to_alert_ms']:.6f} ms; VM monotonic | No network injection; LSTM detection-to-blocking latency **unmeasured** | Simultaneous PQC unavailable |",
        '| This run: matched Goal 3 trials | unavailable; prerequisite checks only | Rule request → confirmation unavailable; receiver suppression/activation interval unavailable; no rules submitted | New PQC sent/ACK/missing, reconnects and false blocks unavailable |'])

    now = datetime.now(ZoneInfo('Asia/Kolkata')).isoformat(timespec='seconds')
    report = f'''# Consolidated project evidence through this run

Generated {now} (Asia/Kolkata). Project: `{ROOT}`. Fresh evidence: {link(RUN)}. Order followed: Goal 2 attribution → Goal 3 prerequisite checks → Goal 1 consolidation. Interactive demo, dashboard and paper edits remain deferred.

Goal 2 is complete as an attribution audit: the LSTM identifies a packet-sequence scenario, and an unambiguous enforceable connection is **not established**. Goal 3 is incomplete: the existing SSH session is unavailable, sudo requires a password, and the OVS database rejects this user's access. No new live trial ran. Goal 1 is complete for the accessible evidence, with inaccessible artifacts explicitly identified. Historical observations below are not presented as new trials.

## Hardware, models and evidence rules

The PC baseline is the Ubuntu-SDN VirtualBox x86_64 VM, historically reporting four vCPUs and AMD Ryzen 7 6800H. The physical device is Raspberry Pi 3 Model B Plus Rev 1.4, `pi-pqc-new`, aarch64, Debian 13, approximately 905 MiB RAM; its historical SSH endpoint is `chinmay@10.54.124.253`. The device was not newly authenticated this run. Mininet client/receiver namespaces and OVS run on the VM; fresh PQC endpoints in those namespaces are not physical Pi crypto endpoints. Pi involvement in the live LSTM pilot is inference over SSH. Original captures involve physical Pi/Pico traffic seen by the VM. Windows temporal training records identify CPU execution; exact training hardware is unavailable.

Frozen model SHA256: LSTM `{frozen['models']['LSTM']}`; GRU `{frozen['models']['GRU']}`; CNN `{frozen['models']['CNN']}`; RF `{frozen['models']['Random Forest']}`. Original temporal source SHA256: `{frozen['source_sha256']}`. Current model/source hashes are checked in the evidence index. No retraining or threshold change occurred.

The evidence index inventories recordings, derived replays, normalized inputs, predictions and logs **in place**, with canonical content identities and aliases. Replaying a recording, re-extracting features, or scoring another model does not create an independent recording. Capture-directory labels are scenario labels, not verified maliciousness for every packet. Original files and the legacy hash ledger were not edited.

## Model detection and coverage

{model_table}

This four-model comparison is **offline VM processing of two saved recordings**. Temporal models use identical normalized inputs, not identical architectures. The scan has 3,180 eligible packets, 99 complete sequences (3,168 packets), a 12-packet eligible tail and three SSH-excluded packets. All unscored counts include both exclusions and tails. The health recording has 336 eligible packets, 320 scored and 16 trailing unscored. RF coverage counts only packets represented in emitted flow rows in complete five-second windows; incomplete-window and singleton omissions explain its particularly low scan coverage (50/3,183). RF ATTACK rows and temporal sequence alerts have different denominators and must not be pooled.

First-correct-type times in this table are **capture trace time**, from the labelled outbound SYN to the last required packet/window close; they are not measured alert delivery or blocking latency. RF is binary and cannot identify PORTSCAN as a class. LSTM classifies seven scan sequences as DOS; GRU classifies 96 as DOS before its first PORTSCAN at 5,081.502 ms. These are attack-type errors, not benign false alarms. Source: {link('lstm_pilot/frozen_compare_oKbgepH5/results.json')} and per-model NPZ/JSON predictions in that directory.

## Pi versus VM processing and memory

{processing_table}

Prep/extraction and inference are local elapsed processing durations in seconds; they exclude packet accumulation and do not represent service/blocking latency. RSS is cumulative process high-water memory (MiB = KiB/1,024), not model-only or system memory. RF Python RSS excludes a simultaneous sum of Java and Python memory. RF VM timings for an exactly matched deployment measurement are unavailable in this table; VM feature/prediction parity is verified separately.

LSTM VM/Pi import durations were 1.034227/12.502237 s; model-load durations 0.004472/0.166526 s. Both used PyTorch 2.13.0+cpu, NumPy 2.4.3, batch size at most 128 and four PyTorch threads. VM/Pi Python versions were 3.12.3/3.13.5. The separate saved SSH capture transfer was 4.195154 s (VM monotonic elapsed); it must not be added selectively to compute comparisons. Maximum probability differences were 5.24e-10 (PQC) and 6.40e-10 (scan), with exact input tensors and 83/83 plus 185/185 labels agreeing. These are single runs, affected by startup/cache state. Source: {link('lstm_pilot/parity.json')}, {link('lstm_pilot/vm_replay/report.json')}, {link('lstm_pilot/pi_replay/report.json')}, {link('lstm_pilot/capture_transfer.json')}.

## Detection, enforcement and PQC delivery

{new_table}

The older LSTM live report's capture-to-receipt latencies use `vm_receive_unix_ns - last_packet_unix` ({link('lstm_pilot/report.py')}); these are VM wall-clock differences, not the monotonic measurements required for a new Goal 3 trial. Packet accumulation is additional: median 2.534105 s plaintext and 2.588777 s PQC (last minus first capture time within each 32-packet window). Historical traffic-launch → first decision was 3.663682 s plaintext and 2.737307 s PQC on the VM monotonic clock. Pi per-sequence inference medians were 6.544/6.657 ms (Pi-local elapsed duration). These different timing origins are not interchangeable.

## Experiment ledger

**E01 — PQC/SDN benchmarks.** Purpose: compare initiator KEM handshakes over the VM's isolated 100 Mbit/s Mininet links. Hardware: VM namespaces and software switch; physical Pi KEM timing is unavailable for this sweep. Workload: 28 fast algorithms × 100 successful samples and 10 McEliece algorithms × 100; all 38 summary rows report zero failures. {link('results/raw_all_100mbps.csv')} is exactly the multiset union of {link('results/raw_fast_100mbps.csv')} and {link('results/raw_mceliece_100mbps.csv')}: **3,800 unique measured samples, not 7,600**. Logs: {link('results/sweep_log.txt')}, {link('results/sweep_log_large.txt')}. Mean/median/p95 handshake latencies (ms) were ML-KEM-512 7.6286/7.5025/8.925, ML-KEM-768 8.7927/8.4860/11.234, ML-KEM-1024 8.6861/8.4570/10.349; McEliece means ranged 150.3611–1,568.3292 ms. Timing is client `perf_counter`, before KEM construction/keypair generation through TCP exchange and decapsulation; includes server encapsulation and network time, excludes interpreter startup. Framing and Nagle settings are in {link('host_agent.py')}; harness {link('full_kem_sweep.py')}. Limits: VM scheduling/shaping, no physical network generalization; saved logs include liboqs 0.15.0 versus wrapper 0.14.1 and HTB warnings.

**E02 — Earlier KEM measurements and baseline failure.** Purpose/hardware: earlier VM SDN handshake comparison; {link('results/sdn_kem_latency_results.csv')} retains 20 iterations per algorithm (ML-KEM-512 mean 9.0366 ms) from {link('sdn_latency_benchmark.py')}. {link('pqc_benchmark.py')} is the separate local primitive benchmark harness; no corresponding saved primitive-result artifact was identified. The 400 rows in {link('o2_run1_buggy_x25519_raw.csv')} and its summary cover NONE, X25519, Kyber512 and ML-KEM-512, 100 each. They are explicitly labelled buggy X25519 and are **not accepted as a corrected classical baseline**; corrected matched NONE/X25519 results are unavailable. The current source describes pre-generating X25519 keys, but current code cannot retroactively validate those old measurements. Timing origin in the KEM harness is initiator handshake start → completion, ms; exact historical baseline-code revision is unavailable.

**E03 — Original dataset/schema and physical recordings.** Purpose: align 20 flow features with InSDN and capture local benign/plaintext/PQC/scan/DoS scenarios. Hardware/workload: VM `enp0s3` captures physical Pi/Pico traffic, excluding SSH; Pi address in final capture metadata is 10.159.48.253, distinct from the later management network. {link('insdn/Normal_data.csv')}, {link('insdn/OVS.csv')}, {link('insdn/metasploitable-2.csv')}, {link('schema_report.txt')} and {link('feature_schema.json')} preserve the original schema inputs. {link('captures')} includes PCAP/JSON metadata and earlier empty/short attempts; {link('captures.zip')} is an archive, not extra independent sessions. Final PQC 001 has 2,659 captured packets over 240.66 s; scan 009 has 5,953 over 154.09 s; DoS 002 has 654,768 over 159.03 s, with zero kernel drops reported in those metadata. Durations are capture start → finish metadata, seconds, historical wall timestamps. {link('extracted_final')} holds full CICFlowMeter outputs; {link('processed_final')} holds ordered features and current (174,931 rows), deduplicated (157,711) and balanced (208) derived datasets. Earlier extraction checks remain in `cic_output_test`, `extracted_test`, `processed_test`, and `benign_01.pcap`. Limits: capture labels include background traffic; unsuccessful/empty attempts do not provide evaluation samples; InSDN-to-local training provenance is incomplete.

**E04 — Supplied frozen RF and local offline evaluation.** Purpose: verify checkpoint schema, immutable preprocessing and performance on preserved local rows. Hardware: VM, Python 3.12.3; frozen 20-feature pipeline in {link('o5/artifacts/binary')}, environment lock {link('o5/requirements-lock.txt')}. Selection metadata records 94,641 training, 31,546 validation and 31,547 test rows, with validation macro-F1 selection; original split manifests/training outputs are unavailable. Newer frozen evaluation {link('o5/frozen_eval___8e78mo/metrics.json')} scored current/dedup/balanced rows with attack recalls 99.8418%/99.9968%/100%, benign false-positive counts 1/1,080, 1/914 and 0/104, macro-F1 0.942906/0.998353/1.0. Current local DoS/scan/PQC predictions were 170,601/170,876, 2,975/2,975 and 0/243 ATTACK. Per-row prediction CSVs are retained alongside metrics; hashes and dependencies match the frozen checkpoint, with zero cleaning changes. Limits: overlapping datasets and unknown training overlap prevent independent-holdout interpretation. Offline timing is not detection latency.

**E05 — CTU-13 external extraction and RF evaluation.** Purpose: external generalization audit. Hardware: VM, Java 8/CICFlowMeter 4.0, frozen RF on VM. {link('ctu13_scenario05_gUqE8j/README.md')}, `sources.txt`, `inputs/SHA256SUMS`, extractor manifests and per-extract logs preserve provenance. Botnet full payload: 45,853 packets, 1,879 flows, 1,440 zero-payload flows, 40 extractor-discarded packets; RF alerts 1,031/1,879 (54.8696%) with **recall unavailable** because no verified flow labels transferred. Mixed header-only capture: 4,479,658 packets, 147,489 flows, all zero payload, 2,169,694 extractor-discarded packets. Conservative unique Argus join yielded 2,956 benign/3 attack flows; TN/FP/FN/TP = 543/2,413/2/1; attack recall 1/3 and benign FPR 2,413/2,956 (81.6306%). Whole-file alert fraction 85,538/147,489 (57.9962%) is not recall. Workloads, labels/features and unmatched counts are indexed under {link('ctu13_scenario05_gUqE8j')}; predictions in E04's directory. Limits: truncation, capture-point and segmentation mismatch, tiny attack support and biased join.

**E06 — VM extractor reproduction and streaming integration.** Purpose: reproduce original 20 flow features and integrate persistent RF with capture windows. Hardware: VM. Two native reproduction directories {link('reproduction_a7cbOx')} and {link('reproduction_t5Fnm5')} reuse the final plaintext/scan/PQC PCAPs. Whole-file RF replay {link('realtime_runs/run_jauym7u5/summary.json')} scored 271/2,975/243 rows, with 1/2,975/0 alerts, total 3,489 rows/2,976 alerts; original non-IP parsing artifacts remain separate from supported TCP/UDP parity. Other replay attempts are indexed in `realtime_runs`. `run_pqe9d9wt` is a **synthetic packet-stream plumbing test**, despite its stored `mode=live`: 121 records, three 0.25 s windows, 26 rows/one alert, no kernel drops in the test source. Actual interface attempt `run_333tudqw` failed for capture permission. {link('REALTIME_IDS.md')} describes queue limit eight and retained failures. Limits: these integration runs do not measure actual attack-to-blocking latency.

**E07 — RF deployment on physical Pi and controller API.** Purpose: preserve features/predictions across architectures, then validate authenticated control requests. Hardware: VM versus physical Pi with native-free Java 21 decoder and persistent RF worker. {link('sdn_lab/validation/compatibility.json')} and {link('sdn_lab/validation/pi_replay_xt0q91ip/report.json')} show exact 20-feature and label parity for supported IPv4 TCP/UDP plaintext 270/270, scan 2,974/2,974, PQC 243/243, maximum probability difference 1.11e-16. Original native outputs have one extra protocol-0 row for plaintext and scan; this is an explicit scope difference. Pi extraction/inference and memory are tabulated above. `pi_monitor_1q9zb697/summary.json` confirms 243 PQC flows/zero alerts through the SSH monitor. {link('sdn_lab/validation/controller_api_9hchahyw/report.json')} passes signed status, malformed/signature handling, management/SSH exclusions and disconnected-switch rejection. Limits: API checks alone do not establish switch enforcement; fragments, truncation, IPv6 and other link types need separate validation. Failed API attempt remains indexed.

**E08 — Live RF benign UDP repeats.** Purpose: compare IDS disabled/detection/mitigation overhead and continuity. Hardware: VM Mininet/OVS client+receiver, physical Pi extraction/inference. Workload: two benign clients, 150 numbered datagrams each at 5/s for 30 s; three trials per mode. Aggregate {link('sdn_lab/validation/live_results.json')} records 900/900 delivery in each mode, 42 scored flow rows/zero alerts each in detect and mitigate (21 nonempty time windows), median complete-window-close → VM-response 1.91 s, VM monotonic. Peak pending windows one, kernel drops zero. Pi median extraction/inference ~1.53/0.24 s detect and ~1.52/0.24 s mitigate; Python peak RSS ~154.9/155.0 MiB. `pi_vmstat.txt` has 259 one-second samples, median/peak CPU 5%/55%, including idle periods. Limits: benign traffic only, mitigation enabled but no alerts; root-owned per-trial raw directories are unreadable this run and aggregate-only status is explicit in the index.

**E09 — Controlled benign enforcement probe.** Purpose: independently prove exact scoped switch suppression and expiry. Hardware/workload: VM OVS/controller and same two benign UDP streams, eight-second rule for 10.77.0.12:41000 → 10.77.0.20:8080, UDP, ingress 2, priority 200. Existing aggregate E08/probe shows target 111/150 received, control 150/150; target before/during/after the barrier-confirmed→removal partition totals 33/0/78, control 32/39/79. Before counts are subtraction from saved totals; individual attempt IDs and activation bounds are unavailable because raw `probe_dxqnci7z` logs cannot be opened. Switch removal reports 41 matching packets, distinct from 39 missing numbered payloads; do not equate these counters. Expiry/restored delivery is supported by 78 post-removal target deliveries. Request → switch-confirmation latency and post-cleanup rule-table verification are unavailable in the accessible aggregate. No simultaneous PQC; no LSTM connection to this rule.

**E10 — RF window effects, benign false block and passive DoS.** Purpose: test representation changes and a narrow benign health service. Hardware: VM/Pi RF; three existing PCAPs reused for offline window comparison, then VM live benign health checks. {link('sdn_lab/validation/windows_5_j3wu_6/report.json')} shows whole versus 5 s flow rows/alerts: plaintext 270/0 → 278/4; scan 2,974/2,974 unchanged; PQC 243/0 → 254/4. With inherited labels, TP/FN/FP/TN=2,974/0/8/524; macro-F1 0.9955; benign FPR 1.50%. Window close uses capture timestamps, not an observed attacker onset. {link('sdn_lab/validation/health_results.json')} records 30 benign closed-service attempts, seven victim SYNs, six signed rule submissions and **a false block**: 6.583578 s first attempt → first submission (VM monotonic); seven following attempts over seven seconds after confirmation yielded zero victim SYNs. Both UDP services delivered 150/150. Rule removal listed reason 2 (delete), 23 packets: it is not evidence of natural expiry for this health run. {link('sdn_lab/validation/dos_passive.json')} separately flags 170,600/170,875 supported previously extracted DoS flows; 275 misses only if every flow inherits the attack label. Limits: closed-service false positives, scope differences, and no live attack recall or malicious PQC.

**E11 — Temporal training and artifact recovery.** Purpose: capture-held-out BENIGN/DOS/PORTSCAN scenario learning. Hardware: Windows Python 3.12.0 AMD64, CPU PyTorch 2.13.0; exact training machine unavailable. {link('o5/artifacts_temporal/REPORT.md')}, `protocol.json`, `capture_audit.json`, `sequences.npz`, and per-model checkpoints/predictions preserve 30 fixed epochs, seed 42, inverse-frequency sampling of 6,000 windows/epoch, train-only normalization and no validation selection. Train BENIGN/DOS/PORTSCAN=120/24,149/209; held-out=42/20,460/185; separate PQC=83. CNN/GRU/LSTM each scored all 20,687 test and 83 PQC windows correctly, macro-F1 1.0, no discarded duplicate training windows. Limits: one held-out recording per class, weak labels, correlated windows, shared lab/date and no shuffled/summary baseline. The failed original-artifact preflight {link('lstm_pilot/preflight_pzoukbq2/REPORT.md')} and partial-recovery inventory `artifact_check_h9tmxcj0` are historical stages superseded by recovered source/checkpoint plus parity; they are not current proof of missing models.

**E12 — LSTM offline Pi/VM parity and input verification.** Purpose: establish implementation equivalence before live inference. Hardware/workload: VM and physical Pi on original PQC/scan PCAPs, 83/185 sequences, 2/28 eligible trailing packets. Models/runtime and results are in the processing table. {link('lstm_pilot/inputs_5g_m_bqh/report.json')}, `vm_original_parity.json`, and `parity.json` bind recovered preprocessing to reference tensors/probabilities; offline inputs/predictions remain indexed in each replay directory. Limits: file processing, not paced traffic or network enforcement; peak RSS cumulative and single-run timing only.

**E13 — Matched live plaintext/PQC detection-only trials.** Purpose: test Pi LSTM during ongoing benign service. Hardware: VM namespaces run framed TCP or ML-KEM-512/AES-GCM, physical Pi scores VM-captured chunks. Workload is identical payloads, 4 readings/s, readings 0–79 in two 40-reading sessions, one reconnect between 39/40; PQC additionally uses KEM TCP/9000 and telemetry TCP/9001. Logs in {link('lstm_pilot/live_plaintext_qmecuund')} and {link('lstm_pilot/live_pqc_5uryyepa')}, summarized by {link('lstm_pilot/live_results.json')}, retain 80 sent/ACK/received each, zero missing, two successful PQC handshakes at each end, 8 BENIGN decisions each, plaintext/PQC unscored 0/20 packets. This run rechecked exact numbered arrays against all three logs in {link(RUN/'archival_delivery_checks.json')}. Inputs/labels match offline; max probability differences 7.57e-10/4.66e-10. Limits: no switch controller attached, no attacks, one low-rate matched pair, no enforcement-enabled PQC continuity trial. Historical latency clock domains are specified above.

**E14 — Mixed live PQC and single-service health check.** Purpose: probe benign mixed-connection false alarms. Hardware: VM traffic/physical Pi LSTM, same PQC workload plus 30 health attempts at 1/s to closed TCP/8081, fixed source port 42000. {link('lstm_pilot/live_pqc_health_8s_bl1lg/results.json')} records 336 packets: 256 telemetry, 20 KEM, 60 health. Ten complete sequences all BENIGN; all ten mix connections; health packets scored/unscored 44/16, with zero health-only sequences. PQC delivery/ACK 80/80, KEM 2/2 each end, one reconnect; 30 expected service refusals are not mitigations. All blocking disabled. Limits: zero sequence-level alerts does not independently prove health-only recognition, and no mitigation continuity was tested.

**E15 — Independent scan provenance and paced Pi replay.** Purpose: test frozen LSTM on a publisher-documented independent scan rather than reusing the original held-out scan. Source/provenance: {link('lstm_pilot/independent_scan_Ot0dw9mr/provenance.json')}, documented 2019 Windows-VM probing capture, pair 192.168.181.140 → 192.168.181.1. Local parent `nmap.verified.pcapng` has 43,011 packets; `syn_pair.pcap` has 4,211; the predetermined idle-gap episode selection produces `syn_session.pcap`, 3,183 packets spanning 11.407651 s. It was selected as the only episode at least one RF five-second window, without using predictions. Hardware/workload: VM schedules **saved file chunks** at their last recorded packet time and sends them over SSH to physical Pi, no packet injection. Pi classifies 99 sequences: 92 PORTSCAN/7 DOS, 12 trailing eligible packets, first correct alert {timing['onset_to_alert_ms']:.6f} ms from VM replay-origin first SYN. Capture accumulation is 15.708 ms; release deadline → VM alert {timing['window_deadline_to_alert_ms']:.6f} ms, including scheduling, serialization, SSH and processing; first Pi inference was 8.875680 ms Pi-local elapsed. {link(RUN/'archival_replay_timing.json')} preserves exact VM monotonic ns endpoints. The longer-pair attempt in `full_pair_aborted` is incomplete and excluded from final metrics. Limits: hash independence from known supplied captures/manifests, no separate LSTM external manifest found, scenario truth rather than packet-level truth, no observed scan crossing the lab switch.

**E16 — Four-model frozen comparison.** Purpose: compare detection, type and coverage on identical available records, with models frozen. Hardware: VM offline; same E14 and E15 recordings, counted once. Eight model/workload rows and their exact coverage are in the first table. {link('lstm_pilot/frozen_compare_oKbgepH5')} retains temporal input/probability NPZs, label JSONs, RF five-second PCAP/features/predictions and logs. VM scan preprocessing 13.948 ms; LSTM/GRU/CNN inference totals 16.232/3.292/4.183 ms for 99 sequences. These are local processing durations, not trace detection times. RF scan extraction/inference totals 607.920/290.383 ms; different flow scope and windowing prevent a simple speed/accuracy ranking. Limits: two reused recordings, RF binary versus three temporal labels, uneven coverage and correlated windows.

## Goal 2 — Exact alert attribution and rule coverage

**E17, new analysis.** Purpose: reconstruct the first correct independent-scan PORTSCAN and test its relation to the existing temporary rule. Hardware: VM, existing frozen tensors/checkpoint and saved Pi decisions; no new inference on the Pi. {link(RUN/'attribute.py')} reconstructs input exactly against the frozen first LSTM tensor and the Pi decision input SHA256 `{attr['window_input_sha256']}`. It is sequence 0, pair packet indices 0–31, PCAP records **1–21 and 23–33** (one-based; record 22 is an SSH-port packet excluded before windowing). Probability vector BENIGN/DOS/PORTSCAN is 0.0001666265/0.0003276349/0.9995057583. Captured first/last ns are {decision['first_packet_unix']:.6f} and {decision['last_packet_unix']:.6f} UNIX seconds; integer ns and every connection/flag are in {link(RUN/'alert_window_packets.csv')}.

All 32 packets travel **192.168.181.140:54746 → 192.168.181.1**, across **30 distinct TCP destination ports**, comprising 30 SYNs and two RSTs (RSTs on ports 135 and 445). Model direction is 0 for every packet because the scanner sorts after the target. No reverse-direction packet occurs in this window. These are scan attempts/packet tuples, not 30 successful established connections. Model inputs carry length, gaps, direction and flags; destination/source port values and a rule target are absent from the decision output.

The existing {link('sdn_lab/controller.py')} installs a table-0 priority-200 empty-instruction drop with exact `in_port`, `eth_type=0x0800`, `ipv4_src`, `ipv4_dst`, `ip_proto` and TCP/UDP source/destination ports. Hard timeout is request TTL 1–30 s, idle timeout zero, run cookie and barrier confirmation. {link('sdn_lab/security.py')} gets ingress from the configured client inventory; {link('sdn_lab/live_trial.py')} maps 10.77.0.11→1, 10.77.0.12→2 with victim 10.77.0.20. It rejects the original 192.168.181.* endpoints and SSH destination 22. The LSTM replay worker emits no signed rule request, and Ethernet PCAPs do not carry this lab's switch ingress mapping.

{(RUN/'attribution_table.md').read_text()}

For clarity, a **hypothetical first-packet rule** would be IPv4 TCP 192.168.181.140:54746 → 192.168.181.1:443 plus an unknown ingress. Its header matches are **1/32 alert packets, 1/3,183 session packets (also 1/3,180 eligible), 1/4,211 pair-parent packets, and 1/43,011 full publisher packets**. The last-packet candidate targets port 1164 and has the same counts. Across all 30 candidates, any one tuple covers only 1–2/32 alert packets and 1–2/3,183 session packets. {link(RUN/'candidate_rule_coverage.csv')} and {link(RUN/'candidate_rule_parent_coverage.csv')} enumerate every candidate and full-recording denominator. These are exact **header counts conditional on the missing ingress association**, not installed-switch match counts. There is no uniquely selected actual LSTM rule, so exact installed-rule coverage is **unavailable**.

The saved actual PQC connections are 10.77.0.11:52000 and :42974 → 10.77.0.20:9001 (telemetry) and :39306 and :40672 → :9000 (KEM), plus reverse packets. Literal scan candidate headers match **0/276 PQC packets and 0/336 mixed PQC+health packets**. Even hypothetically rewriting only scan IPs to lab client/victim preserves source port 54746 and the scan destination port, yielding 0/276 PQC packet matches. The historical controlled rule is UDP/41000→8080 on client .12/ingress 2, so it also cannot match these TCP PQC connections. A future exact rule chosen from a PQC connection would match that connection; a broader IP-pair policy would overlap PQC and health. Neither broader rule nor a new live connection mapping has been justified by this alert.

Verdict: **the alert identifies a 32-packet scan-like scenario across several connections; it does not unambiguously identify one enforceable offending connection or a switch ingress port. Linked LSTM enforcement is not justified.** Publisher/episode/parent hash checks are saved in {link(RUN/'parent_coverage.json')}. The preserved `checked_hashes.sha256` incorrectly assigns parent `74e6…` to `syn_session.pcap`; actual session hash `52a554…` agrees with provenance and the frozen comparison, and actual `syn_pair.pcap` hash is `74e6…`. The old ledger is indexed with this conflict rather than silently reused as current session verification.

## Goal 3 — New trial status and exact remaining work

**E18, new prerequisite checks.** Intended purpose/workload: matched detection-only and controlled-enforcement trials using readings 0–79, 4/s, identical payloads and reconnect after reading 39, with the existing controlled benign UDP stream continuing numbered attempts across activation and expiry. Required hardware: VM Mininet/OVS/controller plus physical Pi file-replay worker. The correct branch is **controlled enforcement measured separately from Pi replay detection** because E17 found ambiguous attribution and file-only scoring.

{link(RUN/'goal3_preflight.json')} records command start/end timestamps using VM `time.monotonic_ns` (ns). Existing `/tmp/lstm-pi-resume` is absent; `ssh -O check` fails; noninteractive SSH to the Pi returns `Permission denied (publickey,password)`; `sudo -n true` requires a password; `ovs-vsctl list-br` returns OVS socket permission denied. The app had no attached terminal session. Therefore no new packet sender, capture, rule or live PQC trial was launched. The sandbox launcher initially failed before execution; subsequent read/analysis commands ran through the approved execution path, which does not grant root or Pi authentication.

New request→barrier timing, activation/expiry suppression interval, before/during/after receiver attempt IDs, PQC sent/ACK/missing counts, handshake/reconnect outcomes, false blocks and restored-delivery/cleanup verification are **unavailable**. No rule was submitted this run, so new cleanup is not applicable rather than a successful cleanup test. E09 provides existing independent controlled-switch evidence, but lacks simultaneous PQC and accessible request timing; E15 provides existing Pi detection, but concerns different traffic. **LSTM detection-to-blocking latency is unmeasured.** No latencies from these separate experiments were added together.

To finish Goal 3: restore authenticated VM→Pi SSH and privileged Mininet/OVS access; execute the same PQC workload once with detection only and once with the eight-second scoped benign-stream rule; keep the 5/s numbered benign sender running before/during/after activation and expiry. Retain sender-attempt and receiver-number logs plus VM-monotonic rule-request, controller submission, barrier, removal and cleanup timestamps. Report request→barrier ms separately from receiver-supported blocking bounds (last delivered attempt/first suppressed attempt with path-health evidence and finite sampling uncertainty), count all attempt numbers in each period, audit PQC sent/ACK/missing and both handshake/reconnect outcomes, and verify expired/removed rule plus restored delivery. Replay the preserved scan to the Pi independently with VM-monotonic onset/release/alert endpoints. A **linked** LSTM latency additionally requires a justified connection+direction+ingress attribution and observation of the same traffic crossing the switch; it remains unavailable under the current sequence contract.

## Verification and inaccessible evidence

This run rechecked the first-window tensor/hash, full scan parent/session/publisher counts, every candidate header coverage, numbered historical plaintext/PQC/mixed delivery 0–79, and merged benchmark sample identity. The evidence index records fresh hashes versus reused historical hashes separately and flags missing mappings. No existing frozen models, captures, logs or reports were overwritten. Root-owned RF trial and Pi-monitor directories were found but could not be opened: aggregates are readable, raw sequence/timestamp verification is unavailable this run. Pi-side `/home/chinmay/ids/lstm_pilot` and `/home/chinmay/ids/sdn_lab/runs` remain remote-unverified. Windows training workflow known location is `C:\\Users\\chinm\\OneDrive\\Desktop\\ids` (including `.venv-o5\\Lib\\site-packages`); no Windows filesystem is mounted here, so original training-session logs and any other Windows-only outputs are unverified. Their copied temporal checkpoints, tensors, protocol and predictions are locally available and indexed; original RF split manifests remain unavailable. Full indexed status: {link(RUN/'EVIDENCE_INDEX.md')}.
'''
    report = report.replace('Captured first/last ns are ', 'Captured first/last timestamps are ')
    report = report.replace(' UNIX seconds; integer ns', ' UNIX seconds; integer ns')
    report = report.replace('C:\\\\Users\\\\chinm\\\\OneDrive\\\\Desktop\\\\ids', 'C:\\Users\\chinm\\OneDrive\\Desktop\\ids')
    report = report.replace('.venv-o5\\\\Lib\\\\site-packages', '.venv-o5\\Lib\\site-packages')
    (RUN/'CONSOLIDATED_REPORT.md').write_text(report)

    files = []
    blocked = []
    excluded = {'venv','eval-env','__pycache__','wheels','.git','build'}
    def error(exc):
        blocked.append(str(exc.filename))
    for base,dirs,names in os.walk(ROOT,onerror=error):
        dirs[:] = [d for d in dirs if d not in excluded]
        for name in sorted(names):
            p = Path(base)/name
            if p in (RUN/'EVIDENCE_INDEX.md',RUN/'evidence_inventory.csv',RUN/'verification.json',RUN/'new_evidence.sha256'):
                continue
            if name in ('secret','policy'):
                continue
            try:
                size = p.stat().st_size
                prior = hashes.get(str(p))
                # Hash all raw captures under 64 MiB and all modest-sized evidence.
                fresh = sha(p) if size <= 8*1024*1024 or (p.suffix in ('.pcap','.pcapng') and size <= 64*1024*1024) else None
                if prior and fresh:
                    status = 'rechecked: matches historical SHA256' if prior==fresh else 'MISMATCH with historical SHA256'
                    assert prior==fresh,(p,prior,fresh)
                else:
                    status = 'fresh SHA256' if fresh else 'historical SHA256 reused; file exists, content not rehashed' if prior else 'file exists; SHA256 unavailable'
                files.append(dict(path=str(p),bytes=size,sha256=fresh or prior or '',verification=status,
                    historical_hash_source=sources.get(str(p),''),kind='recording' if p.suffix in ('.pcap','.pcapng') else 'artifact'))
            except PermissionError:
                blocked.append(str(p))
    files.sort(key=lambda r:r['path'])
    with (RUN/'evidence_inventory.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(files[0]));w.writeheader();w.writerows(files)
    recordings=defaultdict(list)
    for row in files:
        if row['kind']=='recording':
            recordings[row['sha256'] or row['path']].append(row)
    index = [f'# Evidence index through {now}', '',
        f'Project root: `{ROOT}`. Report: {link(RUN/"CONSOLIDATED_REPORT.md")}. Machine-readable complete inventory: {link(RUN/"evidence_inventory.csv")}.', '',
        'All paths below are original in-place locations. No capture was copied for consolidation. Same SHA256 means the same recorded bytes, even when filenames, replay modes or evaluated models differ. Derived windows/slices are linked to parents below; they are not independent sessions. Fresh hashes verify current content; reused historical hashes verify only the documented prior digest plus current file existence. SHA256 does not independently authenticate scenario labels.', '',
        '## Recording lineage and counting', '',
        '- Original local O4 captures in `captures/` are canonical sources for extracted_final/processed_final, reproduction_*, realtime_runs, RF deployment/windows and temporal training/replay. Their PCAP copies and archive members do not add recordings.',
        '- `results/raw_all_100mbps.csv` is the exact multiset union of fast (2,800) and McEliece (1,000) rows, counted as 3,800 samples. Summaries do not add samples; the buggy 400-row baseline and earlier SDN summary are separate historical experiments.',
        '- `live_plaintext_qmecuund/traffic.pcap`, `live_pqc_5uryyepa/traffic.pcap` and `live_pqc_health_8s_bl1lg/traffic.pcap` are three distinct live captures. Offline parity is derived from the first two; the four-model benign comparison reuses the third. RF per-window captures under frozen_compare are derivatives, not new live sessions.',
        '- Independent scan canonical publisher input: `nmap.verified.pcapng` (43,011 packets). `nmap.pcapng` and `nmap.api.pcapng` have the same content hash. `nmap.prefix.pcapng` is an incomplete download, not a full source. `probing.zip` and API/blob JSON are acquisition containers.',
        '- Publisher input → documented IP-pair `syn_pair.pcap` (4,211 packets) → idle-gap-selected episode `syn_session.pcap` (3,183 packets). The Pi replay and all four model scan comparisons reuse this episode. `full_pair_aborted` is an incomplete attempt on the longer pair and is excluded from completed-run statistics.',
        '- CTU originals are `inputs/botnet-capture-20110815-fast-flux.pcap` and `inputs/capture20110815-2.truncated.pcap`; compressed counterpart and Argus labels are provenance/support, not new independent sessions. CTU features/predictions reuse these inputs.',
        '- RF `disabled_*`, `detect_*`, `mitigate_*`, `probe_*` and `health_*` raw run directories are root-owned and inaccessible here. Nine UDP mode trials, one probe and one health trial are known through aggregates, not newly reverified raw packet files.',
        '- New run contains analyses and prerequisite checks only; **zero new traffic recordings or enforcement trials**.', '',
        '## Hash discrepancy', '',
        f'The legacy {link("lstm_pilot/independent_scan_Ot0dw9mr/checked_hashes.sha256")} assigns `74e6fcd6…` to `syn_session.pcap`. That is actually `syn_pair.pcap`. Session `52a554a5…` matches provenance and frozen-comparison metadata. Publisher `1f41e64b…` was rechecked. See {link(RUN/"parent_coverage.json")}. The ledger is preserved unchanged and its conflicting session entry is not used as current verification.', '',
        '## Canonical recording content identities', '',
        '| Content ID | SHA256 | Locations and current verification |', '|---|---|---|']
    for number,(digest,rows) in enumerate(sorted(recordings.items()),1):
        locations='<br>'.join(f"{link(r['path'],str(Path(r['path']).relative_to(ROOT)))} ({r['bytes']} B; {r['verification']})" for r in rows)
        index.append(f'| R{number:03} | `{digest}` | {locations} |')
    index += ['', 'Empty/header-only captures remain indexed as attempts; they are not usable traffic samples. Full denominators for the newly audited scan ancestry are in parent_coverage.json. Packet-count differences from native versus supported TCP/UDP parsers are documented in the report.', '',
        '## Inaccessible and remotely unverified artifacts', '',
        '| Location | Verification status / usable substitute |','|---|---|']
    for path in sorted(set(blocked)):
        index.append(f'| `{path}` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |')
    index += [
        '| `/home/chinmay/ids/lstm_pilot/` on pi-pqc-new | SSH session absent and authentication fails. Historical local copies of replay reports, ready/decision logs, model hashes and timings available; current remote content unverified. |',
        '| `/home/chinmay/ids/sdn_lab/runs`, `/home/chinmay/ids/sdn_lab/best_model.joblib`, `/home/chinmay/ids/venv` on Pi | Known from deployment report; current SSH verification unavailable. |',
        '| `C:\\Users\\chinm\\OneDrive\\Desktop\\ids` on Windows | Known training-workflow location from temporal REPORT.md; Windows filesystem not mounted. Original logs/environment and any untransferred outputs unverified; local copied checkpoints/NPZ/protocol/predictions listed below. |',
        '| Windows `.venv-o5\\Lib\\site-packages` | Exact referenced dependency path is known; current Windows environment unavailable. No claim that VM package state proves that environment. |',
        '| Original RF training code, split manifests and full candidate/test outputs | Unavailable in supplied VM artifact bundle; selection.json alone cannot establish independent splits or reported training performance. |',
        '| `/home/vboxuser/Desktop/CICFlowMeter` and `/home/vboxuser/Desktop/p-env` | Outside project; referenced original extractor/runtime locations. Existence of p-env executables checked, full outside-project content not inventoried; preserved extractor hash manifests and compatibility report are indexed. |',
        '| `/home/vboxuser/Desktop/qunat_.zip` | Known archive searched in historical preflight; not a verified substitute for missing Windows artifacts and not unpacked this run. |', '',
        '## Complete accessible artifact inventory', '',
        'Grouped by directory. Recording IDs above deduplicate content; entries below retain all paths to support reproducibility. Dependency virtual environments, wheels, caches, Git internals and build products are omitted. Sensitive rule signing key/policy contents are not indexed. All accessible evidence, predictions, inputs, source/run scripts, logs and hash manifests are included. Large derived artifacts without an existing digest are explicitly marked SHA256 unavailable.', '']
    grouped=defaultdict(list)
    for r in files:grouped[str(Path(r['path']).parent.relative_to(ROOT))].append(r)
    for folder,rows in sorted(grouped.items()):
        index += [f'### `{folder}`', '', '| Artifact | Bytes | SHA256 | Verification / prior hash source |', '|---|---:|---|---|']
        for r in rows:
            prior=f"; prior: {r['historical_hash_source']}" if r['historical_hash_source'] else ''
            index.append(f"| {link(r['path'])} | {r['bytes']} | `{r['sha256'] or 'unavailable'}` | {r['verification']}{prior} |")
        index += ['']
    index += ['## New evidence and self-verification', '',
        f'{link(RUN/"verification.json")} records completion/limitations and consistency checks. {link(RUN/"new_evidence.sha256")} hashes the final report, index, inventory and new analysis outputs (excluding itself). The index and inventory do not recursively contain their own hashes. Regeneration script: {link(RUN/"consolidate.py")}.', '']
    (RUN/'EVIDENCE_INDEX.md').write_text('\n'.join(index))
    missing_links = [p for body in (report,'\n'.join(index)) for p in re.findall(r'\]\((/[^)]+)\)',body) if not Path(p).exists()]
    assert not missing_links, missing_links
    coverage_rows = list(csv.DictReader((RUN/'candidate_rule_coverage.csv').open()))
    assert len(coverage_rows) == 30 and sum(int(r['window_header_matches']) for r in coverage_rows) == 32
    assert all(int(r['live_pqc_literal_matches']) == int(r['health_pqc_literal_matches']) == int(r['mapped_lab_pqc_header_matches']) == 0 for r in coverage_rows)
    verification = dict(generated_at=now,goal_order=[2,3,1],goals={'2':'complete: attribution audited; linked rule ambiguous',
        '3':'incomplete: SSH/privileged-lab prerequisites unavailable; no new matched trials',
        '1':'complete for accessible evidence; inaccessible artifacts marked'},
        final_broken_local_links=missing_links,candidate_coverage_sum_verified=32,all_candidate_pqc_nonmatches_verified=True,
        first_alert_tensor_exact=True,first_alert_input_sha256=attr['window_input_sha256'],
        publisher_packets=43011,parent_pair_packets=4211,replay_packets=3183,alert_packets=32,
        candidate_rules=30,numbered_delivery_logs_verified=list(delivery),
        new_live_trials=0,new_rules=0,lstm_detection_to_blocking_latency='unmeasured',
        accessible_inventory_files=len(files),inaccessible_paths=sorted(set(blocked)),
        historical_hash_entries_rechecked=sum(r['verification']=='rechecked: matches historical SHA256' for r in files),
        historical_hash_entries_reused_without_rehash=sum(r['verification'].startswith('historical SHA256 reused') for r in files),
        known_legacy_hash_ledger_conflict=True,report=str(RUN/'CONSOLIDATED_REPORT.md'),index=str(RUN/'EVIDENCE_INDEX.md'))
    (RUN/'verification.json').write_text(json.dumps(verification,indent=2)+'\n')
    manifest=[]
    for p in sorted(RUN.iterdir()):
        if p.is_file() and p.name!='new_evidence.sha256':manifest.append(f'{sha(p)}  {p.name}')
    (RUN/'new_evidence.sha256').write_text('\n'.join(manifest)+'\n')
    print(json.dumps({k:verification[k] for k in ('goals','accessible_inventory_files','historical_hash_entries_rechecked','historical_hash_entries_reused_without_rehash','report','index')},indent=2))


if __name__ == '__main__':
    main()
