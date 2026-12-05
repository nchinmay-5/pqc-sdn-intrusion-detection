# CTU-13 Scenario 5 extraction

Scenario 5 (CTU-Malware-Capture-Botnet-46) was selected as the first external extraction. The original downloads are in `inputs/`, with their source URLs in `sources.txt` and local SHA-256 checksums in `inputs/SHA256SUMS`. The download directory provides the capture provenance and the meanings of the Argus labels. [CTU Scenario 5](https://mcfp.felk.cvut.cz/publicDatasets/CTU-Malware-Capture-Botnet-46/)

| Capture | CICFlowMeter flows | Flows with zero payload in both directions |
| --- | ---: | ---: |
| Botnet-only capture with full payloads | 1,879 | 1,440 |
| Mixed-traffic capture with truncated packets | 147,489 | 147,489 |

Both feature CSVs contain all 20 columns from the project schema in order. All values are finite. The export preserves the extractor's values and row order. The extractor logs show 40 discarded packets in the botnet capture and 2,169,694 in the mixed capture, out of 45,853 and 4,479,658 respectively.

## Labels and evaluation

- `botnet_full_payload/features.csv` contains the full-payload capture features. Its dataset provenance identifies it as a botnet-only capture. The router Argus file comes from a different capture point. The conservative matching check transferred zero labels to the full-payload capture, so its rows have no verified per-flow labels in this run.
- `mixed_header_only/features.csv` contains all mixed-traffic feature rows. Its `labels.csv` indexes that file and the original Argus file with one-based data-row numbers that exclude the header.
- The mixed-traffic join uses the same TCP or UDP endpoint pair, in either direction, and the same total packet count. Argus start and end times must fall in each CICFlowMeter timestamp's one-second window. The run uses Prague local time, verified against the capture and Argus start timestamps. Matching records must be unique on both sides. Only `From-Botnet` and `From-Normal` labels are used for the binary subset.
- The join yielded 3 attack and 2,956 benign labels. There were 65,941 unmatched flows and 78,589 matches with other label types. Matching selects for flows that both tools segmented similarly. Payload truncation also made the length and byte-rate features unrepresentative under this extractor. Scores on this subset would characterize only this header-only, matched sample.
- The supplied frozen pipeline has now been evaluated. The full-payload capture had 1,031 attack predictions among 1,879 flows, with per-flow recall still unverified. In the header-only matched subset, 1 of 3 attack flows was detected and 2,413 of 2,956 benign flows were flagged. The evaluation report documents the extraction limitations, all local scores, and checkpoint verification. [Frozen evaluation report](../o5/frozen_eval___8e78mo/REPORT.md)

## Reproduce the extraction

Use a fresh output directory for CICFlowMeter. The run used the adjacent CICFlowMeter 4.0 installation, Java 8, and the CLI defaults for total flow timeout (120 s) and activity timeout (5 s). The JAR and native-library hashes are in `extractor.SHA256SUMS`.

```bash
cfm=/home/vboxuser/Desktop/CICFlowMeter
out=$(mktemp -d)
for name in botnet-capture-20110815-fast-flux.pcap capture20110815-2.truncated.pcap; do
  TZ=Europe/Prague java -Xmx2g \
    -Djava.library.path="$cfm/jnetpcap/linux/jnetpcap-1.4.r1425" \
    -cp "$cfm/cicfm_run/CICFlowMeter-4.0/lib/*" \
    cic.cs.unb.ca.ifm.Cmd "inputs/$name" "$out" > "$out/$name.log" 2>&1
done
python3 -B prepare_ctu.py "$out/botnet-capture-20110815-fast-flux.pcap_Flow.csv" \
  "$out/botnet_full_payload"
python3 -B prepare_ctu.py "$out/capture20110815-2.truncated.pcap_Flow.csv" \
  "$out/mixed_header_only" --argus inputs/capture20110815-2.binetflow
```
