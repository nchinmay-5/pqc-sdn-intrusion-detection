# Updated evidence index — completed Goal 3

Updated 2026-11-27T21:08:50+05:30. Latest report: [CONSOLIDATED_REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/CONSOLIDATED_REPORT.md). Fresh run: [goal3_completed_o25cb6rx](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx). Initial consolidated inventory and historical evidence remain below unchanged as an **initial-run snapshot**, including its then-current access restrictions. The new completed results supersede its Goal 3 access-blocked status. Pi access is now restored; historical RF root-owned directories have not been reaudited. See the latest report for current conclusions.

New canonical recordings: `detect/victim.pcap`, `detect/target_ingress.pcap`, `mitigate/victim.pcap`, `mitigate/target_ingress.pcap` are two live trials at two observation points, not four independent workloads. Failed-attempt captures are retained but excluded. Each `pi_replay/syn_session.pcap` is a symlink to the same preserved 3,183-packet scan recording already indexed below, never an independent recording. Pi decisions/timings are new replays. The parameterized worker source is the existing VM `lstm_pilot/stream_worker.py`, SHA256 `0b8934933e570c70d4d763298db54a882a89fb5cb80dc0443086b200ed470a32`; Pi copy has a new filename and the original worker was preserved. Model digest is verified in each worker ready record. No passwords or signing secrets are stored in evidence; temporary signing files were removed.

## New run inventory

| Artifact | Bytes | SHA256 | Status |
|---|---:|---|---|
| [CONSOLIDATED_REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/CONSOLIDATED_REPORT.md) | 43708 | `f39cae5f7722b2965b0a9ddf85abd3b66be47890c79b2754be3c9b556e449ca7` | new retained artifact; failed attempts excluded where named |
| [analyze.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/analyze.py) | 5410 | `bcf1d546a86fece26a0ec09f3123fa1d8b1d228093c21f2b6e8adfcd2d106b6f` | new retained artifact; failed attempts excluded where named |
| [capture_number_audit.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/capture_number_audit.json) | 7737 | `b1127e79ce2b320d694dd723722fe9d421e6c99dbbd1e2b990e6f8541e818626` | new retained artifact; failed attempts excluded where named |
| [detect/api_calls.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/api_calls.jsonl) | 2708 | `38fe511b5d88cabba61c0458369fca4f22282fd3e4a3c18b2913cea93847efa0` | new retained artifact; failed attempts excluded where named |
| [detect/attempts_10.77.0.11.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/attempts_10.77.0.11.csv) | 4856 | `1d3db0f46869f913d4acbe02a163f96d7d4c68a6df3bd682d0437c1337e089aa` | new retained artifact; failed attempts excluded where named |
| [detect/attempts_10.77.0.12.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/attempts_10.77.0.12.csv) | 4855 | `7f7dd3b108ee3ac6d69e6428a120f9a00dc3e01ab92f66ff59e3cc83c3a02a0e` | new retained artifact; failed attempts excluded where named |
| [detect/capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/capture.log) | 176 | `fda76f26af320e3445eaa54e5546fb17269649834a060958903807ac84d676b6` | new retained artifact; failed attempts excluded where named |
| [detect/completion.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/completion.json) | 111 | `314134a92a77ab6ed2d77b35837d66cefe666458faeaa5341b812dd9a86b0c27` | new retained artifact; failed attempts excluded where named |
| [detect/config.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/config.json) | 342 | `892b4bc0880cb173e38283ba464da6aeed6d6fd0a880919d3cca6e6d986b119a` | new retained artifact; failed attempts excluded where named |
| [detect/controller.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/controller.log) | 1553 | `968f2280485b7f4a6d7e89a6c16c690f70dcded4ab703837a4c9c8e04574fab4` | new retained artifact; failed attempts excluded where named |
| [detect/events.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/events.jsonl) | 153 | `b73743115a83ecc62f52d67864fcdc302df21409630aa3fb6816c445b86fb0fa` | new retained artifact; failed attempts excluded where named |
| [detect/flows_active.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/flows_active.txt) | 659 | `6dc36ed7d89994e4ac7dc0c61d975b69bb161b89a946e9380aa9b3b0491a75b5` | new retained artifact; failed attempts excluded where named |
| [detect/flows_after_cleanup.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/flows_after_cleanup.txt) | 670 | `0817326068ff825eb30e6ce8c298a33224025c7ac29c82a9e5f67b6313571049` | new retained artifact; failed attempts excluded where named |
| [detect/flows_after_expiry.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/flows_after_expiry.txt) | 668 | `9c679228bdba12ee72a8ea50821925587e6320bbe2061c4ee76862f43d1b086c` | new retained artifact; failed attempts excluded where named |
| [detect/flows_before.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/flows_before.txt) | 659 | `8abe6272d581bfcaafa4a0fa95f6a4c3713370eec30fd5d351385a580c38dca6` | new retained artifact; failed attempts excluded where named |
| [detect/ingress_capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/ingress_capture.log) | 175 | `14f561456fed2f64374185e0286e78f1166a93b916a7c152ad3746a15f8a325c` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/decisions.jsonl) | 70498 | `627029568c318e3bcfd11fd5a1c3a179f56d640a987453d549638e8aa93cf6bb` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/packets.jsonl) | 364792 | `31eb2666da1eaeb7ee288b5a2e174916537ba7f8c2f67590253e9fd2a19656fd` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/ready.json) | 177 | `8c0b3c960fb246e39b37abf7ac606713848f619c2a98c9fbfc7716ab816c8f06` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/replay_session.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/replay_session.py) | 6075 | `b577d7d9bdde1e7245f2deca15c218735d4c59c70c4790fb5e32927a7b8ba416` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/results.json) | 657 | `5d4e1727c22dc0b6f01f24af70fb36bdc8f85e56d5fc5bfcaa1f4acced91d8dd` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/schedule.jsonl) | 11263 | `8301612ec195cd7666352210a0539316e425c75d6c9f3587cfdd60ba1ee30bce` | new retained artifact; failed attempts excluded where named |
| [detect/pi_replay/syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pi_replay/syn_session.pcap) | 241932 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | reused recording symlink |
| [detect/pqc_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pqc_receiver.log) | 7490 | `295733f6c80f71cae139ed6b958b89717e7368f2a9413015c17c18370c2a9dea` | new retained artifact; failed attempts excluded where named |
| [detect/pqc_sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/pqc_sender.log) | 13965 | `4af74bd7e01ca08e99e4ecd1b78ca5d6ed6103baeab5cd7c5a78863c3804719d` | new retained artifact; failed attempts excluded where named |
| [detect/replay_launcher.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/replay_launcher.log) | 657 | `5d4e1727c22dc0b6f01f24af70fb36bdc8f85e56d5fc5bfcaa1f4acced91d8dd` | new retained artifact; failed attempts excluded where named |
| [detect/results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/results.json) | 4320 | `95dca829744f9020e46e0ec9ba2f4619bd23eab60d7e3e9e086c03fd102fa236` | new retained artifact; failed attempts excluded where named |
| [detect/status.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/status.json) | 51 | `4310ac4c8e3a8f4544c814e5ec5bf14a9fe8c8ae8947d293ce50fc6a6d5f491d` | new retained artifact; failed attempts excluded where named |
| [detect/switch_ports.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/switch_ports.txt) | 862 | `20bac16a0c3676d60a6880423d53dea9435da30e628d936b5e4b04222fd69ad7` | new retained artifact; failed attempts excluded where named |
| [detect/target_ingress.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/target_ingress.pcap) | 17738 | `a43dd65d1998f0009b9ffcac341692b056149d148bf91d0d7d67f12a9f0f582a` | new retained artifact; failed attempts excluded where named |
| [detect/topology.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/topology.json) | 134 | `55c5f6acc5553ee0d85419ece750b7a063cc38486481f4d5b82070b860227f92` | new retained artifact; failed attempts excluded where named |
| [detect/udp_10.77.0.11.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/udp_10.77.0.11.log) | 3926 | `bfd8082948ba857153f7fa84f4d9c66f2bfa956a2e7364df5feaa8c2af8abb3d` | new retained artifact; failed attempts excluded where named |
| [detect/udp_10.77.0.12.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/udp_10.77.0.12.log) | 3925 | `c63695966ac571abfbcb12c99b7e768bb237ca2ee778eddab4d631b7515a92af` | new retained artifact; failed attempts excluded where named |
| [detect/udp_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/udp_receiver.log) | 8480 | `2d15bdde0f7f6d8495bd9fa90f979542e5248a0f0a4e48518aa57532db6d27c4` | new retained artifact; failed attempts excluded where named |
| [detect/victim.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/victim.pcap) | 67216 | `a3111dc9d6684baaa0eacde03ef0a018ec96221d34e8a6d1f2c4e495c6c94536` | new retained artifact; failed attempts excluded where named |
| [detect/workload.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect/workload.json) | 899 | `c7c39f403df83073defcf0ce76c1e0676c7893233b5780c94aec0dafc324caa9` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/api_calls.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/api_calls.jsonl) | 3795 | `012b44974291bb99cc5c9b7790b24a4c81082593bf452d789af62ed7a147ae25` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/capture.log) | 176 | `38635ba109f2db52e98aeacbacc1f47dad59d7dc383a6f1509499fcb4da8e166` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/config.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/config.json) | 342 | `12f6f4a30fe79ca95c05640ce5dfe945caffd8352a42a8166659ddd43bd9917b` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/controller.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/controller.log) | 2024 | `abc7bd9f9b20c0bae0474c784f9b84ec4688fab6534104e7e6ac45456504b136` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/events.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/events.jsonl) | 88 | `6d1565faecf3bcb5ca3040955e6a54243aa971e3a50fb22d9e7ec7bc54751541` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/flows_active.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/flows_active.txt) | 657 | `f27de316f7fb11158ec73e5a984edeab2c92b164f221be20a020096cca74d866` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/flows_after_expiry.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/flows_after_expiry.txt) | 666 | `2f9210f4ba598aba73681cd424614a3794578362b75ef36e76aa7d054645096c` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/flows_before.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/flows_before.txt) | 657 | `67cbc000a93ff9314cf72742a23eeb8d8cfebf4e93a0edaf22d5ae52436f92f7` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/ingress_capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/ingress_capture.log) | 175 | `44596809e80ac35c9296fa0a1f29afc27eef9ebdb9eb5cc2ad7db40aa4f30ebb` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/decisions.jsonl) | 25985 | `c94efdfffa3b245d50082e1cb3131d6deb1b337392cb9b089e9412d5d3af224f` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/packets.jsonl) | 364792 | `31eb2666da1eaeb7ee288b5a2e174916537ba7f8c2f67590253e9fd2a19656fd` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/ready.json) | 177 | `ab309939e58dc47a4143a37380984e53102b7a47c4d76ff877f1e718b04af112` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/replay_session.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/replay_session.py) | 6075 | `b577d7d9bdde1e7245f2deca15c218735d4c59c70c4790fb5e32927a7b8ba416` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/schedule.jsonl) | 11263 | `211fa340e8131eb7964abf8b11235a21bb37ffac312d5dee251d036e7c031881` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pi_replay/syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pi_replay/syn_session.pcap) | 241932 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | reused recording symlink |
| [detect_failed_worker_scope/pqc_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pqc_receiver.log) | 7490 | `3b72681a564c9acc06978187729ed9b29dd1cca841f32e74a3a2ea81b59600f8` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/pqc_sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/pqc_sender.log) | 13965 | `ed068e09f6025604ec08612e6db286ca20b72373ee62242342dfea437e84e6a8` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/replay_launcher.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/replay_launcher.log) | 378 | `76dbce32d9484e8844944bb65143d9d0bfb0a79ac1cdffb67515a1e8d9f3eb2d` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/switch_ports.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/switch_ports.txt) | 862 | `b1c3d3a31d813c25fe22c894f32db1f4cbf60df35e327c641b5956d90b673c22` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/target_ingress.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/target_ingress.pcap) | 17982 | `2b19f9abe83ff291c3334fdf9fbd7a2e388512abeeb4ffbcebeed76f2da16d1d` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/topology.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/topology.json) | 134 | `30116a528204515209ad436d319d08442adc3d3a055c0caaeadd09e3afc515a1` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/udp_10.77.0.11.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/udp_10.77.0.11.log) | 3928 | `0486831d7523e26c8bf3c7c2f6c4ff3cb9373032c14998b31586a0df3ccb52f8` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/udp_10.77.0.12.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/udp_10.77.0.12.log) | 3932 | `a99b9f02615fb181b0eb2a133914b930b27d4aea04add560346a27e60374575c` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/udp_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/udp_receiver.log) | 8480 | `e134009a180d72d2d3d8058d3506ebbb1ee75dad40577b47681580d0303d361a` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/victim.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/victim.pcap) | 67542 | `958e59997fb0741f1ac5a19b1b122181a6e20eaf48031c4b00018a87c5909be2` | new retained artifact; failed attempts excluded where named |
| [detect_failed_worker_scope/workload.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/detect_failed_worker_scope/workload.json) | 899 | `5dd690bf057f1e01f557ec21c5a5e10fdcc57b8f7fc9022e9125796c515a9432` | new retained artifact; failed attempts excluded where named |
| [failed_attempt_note.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/failed_attempt_note.txt) | 360 | `707d447e7cae96c4c0edfcd29fe6645daa47a396b4dd560ffcc2d1fcf59a82be` | new retained artifact; failed attempts excluded where named |
| [finalization.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/finalization.log) | 946 | `3c2242d89679acee83c8f8f683bd9fef95b5101653e0186188ef4ffd7252e5b3` | new retained artifact; failed attempts excluded where named |
| [finalize.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/finalize.py) | 13942 | `2bf9ecadf45d6fb2e5bfd8be28c98ddad7deba9c36d6b1a4f26fca0d3b237fde` | new retained artifact; failed attempts excluded where named |
| [mitigate/api_calls.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/api_calls.jsonl) | 6249 | `0c9a1c11d649b985847e2c48168e9d74d6615d27212728267f1b8a353ed1c757` | new retained artifact; failed attempts excluded where named |
| [mitigate/attempts_10.77.0.11.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/attempts_10.77.0.11.csv) | 4853 | `67132c6d4c929eac603a5dcf5910f49b96920f53806589638a9b8b26e3b627f6` | new retained artifact; failed attempts excluded where named |
| [mitigate/attempts_10.77.0.12.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/attempts_10.77.0.12.csv) | 4744 | `b3a103f7418cc31357288ed9cf2846557ca45e1827e639fb3690f019b08381ab` | new retained artifact; failed attempts excluded where named |
| [mitigate/capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/capture.log) | 176 | `7a70f1e33f06a0beae0dcd3ccd0034eff3c3845217593bda848ba101c720375e` | new retained artifact; failed attempts excluded where named |
| [mitigate/completion.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/completion.json) | 111 | `2773ff165224cd8ae69607c9336ee916f815d29b4d3a02c760405e7e2bcfd7bf` | new retained artifact; failed attempts excluded where named |
| [mitigate/config.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/config.json) | 346 | `68af0383810668519c99f62f4466622b6050b3c9cd5255b8eecd21d98cf3ee81` | new retained artifact; failed attempts excluded where named |
| [mitigate/controller.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/controller.log) | 2499 | `4f185c6c08536e009cddca0a15932c8a20ca3c2e7f8a07243313ac88adc15a53` | new retained artifact; failed attempts excluded where named |
| [mitigate/events.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/events.jsonl) | 849 | `7c8b4f352b228747dcf634ab82a14ee438c4439b75e43b822a69a95752189f67` | new retained artifact; failed attempts excluded where named |
| [mitigate/flows_active.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/flows_active.txt) | 868 | `5000aad470e9b8bd2cb6184375830d1af33603a10520e769553716fa925a15d6` | new retained artifact; failed attempts excluded where named |
| [mitigate/flows_after_cleanup.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/flows_after_cleanup.txt) | 670 | `85ea289e7e40a849862a343fee31e8bc26a27e164d3827c785dd82473f6bd58d` | new retained artifact; failed attempts excluded where named |
| [mitigate/flows_after_expiry.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/flows_after_expiry.txt) | 668 | `0ce1e5a116f95535b0e3e37bef090fecf83137171a8ffa59a6d0b3d7fa480dd6` | new retained artifact; failed attempts excluded where named |
| [mitigate/flows_before.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/flows_before.txt) | 658 | `abe09ebcc067b5f2d7860af040818a8a6457c91b91cab15505b97a97b9c22d4e` | new retained artifact; failed attempts excluded where named |
| [mitigate/ingress_capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/ingress_capture.log) | 175 | `20d95745e42a6b1c5d8ea93fb79e302516b45f75dc882bcdccf0f678aa56e92c` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/decisions.jsonl) | 70509 | `30d6f7dd0652c1a18ea264987fe3c8346e505931fd44ace0a4ca95735f79d4b0` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/packets.jsonl) | 364792 | `31eb2666da1eaeb7ee288b5a2e174916537ba7f8c2f67590253e9fd2a19656fd` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/ready.json) | 176 | `5df9372222f304a60ecd0baaec23ed824eba72fd476eedacb3b33627b749fa2a` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/replay_session.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/replay_session.py) | 6075 | `b577d7d9bdde1e7245f2deca15c218735d4c59c70c4790fb5e32927a7b8ba416` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/results.json) | 657 | `c22e8ce2fd4a55c1bb88ba3f3ef92f8a129e9d879c2cb1064477fd063d574512` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/schedule.jsonl) | 11263 | `df9356c9dd46cb1393dd72d426ccb45641c5f4283ff3991f7a83a45b9502780e` | new retained artifact; failed attempts excluded where named |
| [mitigate/pi_replay/syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pi_replay/syn_session.pcap) | 241932 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | reused recording symlink |
| [mitigate/pqc_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pqc_receiver.log) | 7490 | `19453b39e9543a0bf0dff355aab72b2923fe6a3eeab1f34417a1a6544c8de373` | new retained artifact; failed attempts excluded where named |
| [mitigate/pqc_sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/pqc_sender.log) | 13964 | `c15da91e1bc201a2bf597b7556a80393ca34b952e5c0e7d1bc40d565922ae3dd` | new retained artifact; failed attempts excluded where named |
| [mitigate/replay_launcher.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/replay_launcher.log) | 657 | `c22e8ce2fd4a55c1bb88ba3f3ef92f8a129e9d879c2cb1064477fd063d574512` | new retained artifact; failed attempts excluded where named |
| [mitigate/results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/results.json) | 16306 | `ba8fa7799cd0e54bf5ed580be248b80a2ae95de5aa86cc2ac7f4e716ba0ce1ed` | new retained artifact; failed attempts excluded where named |
| [mitigate/status.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/status.json) | 634 | `66079cedff61c3c9f03d142d474632505d13fca6a39423c272469105b7a3cbf6` | new retained artifact; failed attempts excluded where named |
| [mitigate/switch_ports.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/switch_ports.txt) | 862 | `57ee64c7d028de22117dcf49487fc5c75f112115b2f532568df6b56ff447ba87` | new retained artifact; failed attempts excluded where named |
| [mitigate/target_ingress.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/target_ingress.pcap) | 15398 | `d8bef0e12c40ed0d7b7204e7b89d13af0ec1a7c6928dc73df3e02bbc9e9c8947` | new retained artifact; failed attempts excluded where named |
| [mitigate/topology.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/topology.json) | 134 | `2df4175e30c2066217968c0553bce37ae393b6f88417bfccf64608458ffd53aa` | new retained artifact; failed attempts excluded where named |
| [mitigate/udp_10.77.0.11.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/udp_10.77.0.11.log) | 3923 | `945cfec656bd6f18a92c1e2646baac9dcea6150a49615fdf0d03582b073c7988` | new retained artifact; failed attempts excluded where named |
| [mitigate/udp_10.77.0.12.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/udp_10.77.0.12.log) | 3697 | `53c2fe9197def213ac569720e6f954aefff729510be8b992f0963b83ec3e41b8` | new retained artifact; failed attempts excluded where named |
| [mitigate/udp_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/udp_receiver.log) | 7388 | `8881865599e6f9edb96c9f3ddb60cd7f084302c454e58615e9fb4722f650d183` | new retained artifact; failed attempts excluded where named |
| [mitigate/victim.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/victim.pcap) | 62332 | `98ee4fdd80ed50dc8917cc9bc5c9fef715882dc5e83deac0c9c7084d995542d2` | new retained artifact; failed attempts excluded where named |
| [mitigate/workload.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate/workload.json) | 901 | `f8b08be0654158bc8fd5f00239d346d94982025e10fa54f2e6e2960e8185ea7c` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/api_calls.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/api_calls.jsonl) | 3775 | `1a942735a4ccad927ec34cc16f0f846d820b1e6da0e507cfd69fbad72c520a02` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/capture.log) | 176 | `473506ebe4b92967a59e2ca2fbf56d0b9343ffb607c4cdcd8d2282387efab9e4` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/config.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/config.json) | 346 | `333e91ffa9dcf9c24d6ae747bde3b8fe63f5d45cb08385a8fe9c81fbb75ef393` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/controller.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/controller.log) | 1436 | `9d87ad04f0109c7cf1a45c7731180a152b22fc5434ed1231d557b5b1301585b3` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/events.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/events.jsonl) | 786 | `9ef79b0bacc06fdc68823787d08c60abd0231c282523c43d37ee5ea09f6d51ce` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/flows_active.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/flows_active.txt) | 869 | `734d5043d2fc638d5de88ee54395dadb9efa0c68a6b6a72ecf6fb0184e750ce6` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/flows_after_expiry.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/flows_after_expiry.txt) | 667 | `af69912ef5f614e1e1616cb67bc2eeb1697805ea695eef3f338a61e80a7ff61b` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/flows_before.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/flows_before.txt) | 659 | `dabeda3c203b691e5b5a8676aca60bafe148fdc3152b0d330b661671035f5c4e` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/ingress_capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/ingress_capture.log) | 175 | `84088572c80aa724d998b56790efac4dacc60ac7acd57fdf6cef22823d50556a` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/decisions.jsonl) | 59581 | `6d33ad19bee4ed8a2e0fbdf1f6929d38f728a20957604413a01e3355604886c8` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/packets.jsonl) | 364792 | `31eb2666da1eaeb7ee288b5a2e174916537ba7f8c2f67590253e9fd2a19656fd` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/ready.json) | 177 | `ded1cc43dca1d8e39c9b7ccb34312be79d9cb94edf92000713c485873f5dc17e` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/replay_session.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/replay_session.py) | 6075 | `b577d7d9bdde1e7245f2deca15c218735d4c59c70c4790fb5e32927a7b8ba416` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/schedule.jsonl) | 11263 | `6da8f30762d4953d4f47b1bf86f1edf5a473591509aba64687aebf19b6c89070` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pi_replay/syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pi_replay/syn_session.pcap) | 241932 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | reused recording symlink |
| [mitigate_failed_ssh_expiry/pqc_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pqc_receiver.log) | 7490 | `2686c19344dec11d9296572e2f9035020e323195334808b3e88d3eca3d14f351` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/pqc_sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/pqc_sender.log) | 13964 | `84d0ffe80c8a132927029a244d12dc729e183973e6b319de3e5831260fea358c` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/replay_launcher.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/replay_launcher.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/switch_ports.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/switch_ports.txt) | 862 | `33409eb22b44f63cbf97c5fdf9c034fda48211cc9bd1662c3bdd527f66ec3ed9` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/target_ingress.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/target_ingress.pcap) | 15704 | `1757fbc83df4105efc299cf2fa1c19b0bcf836771f13cc42b150571e12b638b2` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/topology.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/topology.json) | 134 | `b3a54d781639f4fe5d6675b482bac89b2524baddb14204e34849b5e7b8088d82` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/udp_10.77.0.11.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/udp_10.77.0.11.log) | 3919 | `33612a4d71600b947d3c94c21e6e17e17dbc38ac0dec8f315559b4a7fdd9bbb5` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/udp_10.77.0.12.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/udp_10.77.0.12.log) | 3694 | `0e30d4592eeaefe7c2fa70b7ab2c34026041837c8f351e42b656340ed08b4201` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/udp_receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/udp_receiver.log) | 7360 | `6e5f091e91757c284a3b374b5e5c4f637bdd7ded3e2eea9d38fb4a0af382871a` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/victim.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/victim.pcap) | 62822 | `302fede55cb55d47cd30d75e0b641266c85b0e82d0a52dfedca91e85d034f376` | new retained artifact; failed attempts excluded where named |
| [mitigate_failed_ssh_expiry/workload.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_failed_ssh_expiry/workload.json) | 901 | `08a5f88e8505d9eb271cf5790564e767d75b609343f125337996fb76f1f02419` | new retained artifact; failed attempts excluded where named |
| [mitigate_retry.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/mitigate_retry.log) | 77 | `183ecf6b36f3e007b90ea3549f8ceb7b18c47222dcd5675d0943e91075028201` | new retained artifact; failed attempts excluded where named |
| [pi_worker_sha256.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/pi_worker_sha256.txt) | 127 | `1a7bec5a71114e38e6e9d87dcc2703476943851a793f9b76ccabdad21f56c4c5` | new retained artifact; failed attempts excluded where named |
| [results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/results.json) | 22753 | `e09026de7858aefc00f7c44669f43caaebdf06037f8631b5e603944002df1d8b` | new retained artifact; failed attempts excluded where named |
| [run_trials.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/run_trials.py) | 6161 | `79be67d78da0e85df0b15db0bfbe9670a5453b3f06bd06de1e0475c11813519c` | new retained artifact; failed attempts excluded where named |
| [trials.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/trials.log) | 812 | `06881d3445a77a607c6aa5cc60cd493c21dbd7da9b7db57c396431e08a6249c8` | new retained artifact; failed attempts excluded where named |
| [trials_retry.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goal3_completed_o25cb6rx/trials_retry.log) | 1134 | `6f4ef9c3afdc9f42e5f3786f8283bc88a29ca52f796cece2cd39de191b082355` | new retained artifact; failed attempts excluded where named |

## Initial consolidated evidence inventory (historical snapshot)

# Evidence index through 2026-11-27T20:14:04+05:30

Project root: `/home/vboxuser/Desktop/Quant_enc`. Report: [CONSOLIDATED_REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/CONSOLIDATED_REPORT.md). Machine-readable complete inventory: [evidence_inventory.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/evidence_inventory.csv).

All paths below are original in-place locations. No capture was copied for consolidation. Same SHA256 means the same recorded bytes, even when filenames, replay modes or evaluated models differ. Derived windows/slices are linked to parents below; they are not independent sessions. Fresh hashes verify current content; reused historical hashes verify only the documented prior digest plus current file existence. SHA256 does not independently authenticate scenario labels.

## Recording lineage and counting

- Original local O4 captures in `captures/` are canonical sources for extracted_final/processed_final, reproduction_*, realtime_runs, RF deployment/windows and temporal training/replay. Their PCAP copies and archive members do not add recordings.
- `results/raw_all_100mbps.csv` is the exact multiset union of fast (2,800) and McEliece (1,000) rows, counted as 3,800 samples. Summaries do not add samples; the buggy 400-row baseline and earlier SDN summary are separate historical experiments.
- `live_plaintext_qmecuund/traffic.pcap`, `live_pqc_5uryyepa/traffic.pcap` and `live_pqc_health_8s_bl1lg/traffic.pcap` are three distinct live captures. Offline parity is derived from the first two; the four-model benign comparison reuses the third. RF per-window captures under frozen_compare are derivatives, not new live sessions.
- Independent scan canonical publisher input: `nmap.verified.pcapng` (43,011 packets). `nmap.pcapng` and `nmap.api.pcapng` have the same content hash. `nmap.prefix.pcapng` is an incomplete download, not a full source. `probing.zip` and API/blob JSON are acquisition containers.
- Publisher input → documented IP-pair `syn_pair.pcap` (4,211 packets) → idle-gap-selected episode `syn_session.pcap` (3,183 packets). The Pi replay and all four model scan comparisons reuse this episode. `full_pair_aborted` is an incomplete attempt on the longer pair and is excluded from completed-run statistics.
- CTU originals are `inputs/botnet-capture-20110815-fast-flux.pcap` and `inputs/capture20110815-2.truncated.pcap`; compressed counterpart and Argus labels are provenance/support, not new independent sessions. CTU features/predictions reuse these inputs.
- RF `disabled_*`, `detect_*`, `mitigate_*`, `probe_*` and `health_*` raw run directories are root-owned and inaccessible here. Nine UDP mode trials, one probe and one health trial are known through aggregates, not newly reverified raw packet files.
- New run contains analyses and prerequisite checks only; **zero new traffic recordings or enforcement trials**.

## Hash discrepancy

The legacy [checked_hashes.sha256](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/checked_hashes.sha256) assigns `74e6fcd6…` to `syn_session.pcap`. That is actually `syn_pair.pcap`. Session `52a554a5…` matches provenance and frozen-comparison metadata. Publisher `1f41e64b…` was rechecked. See [parent_coverage.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/parent_coverage.json). The ledger is preserved unchanged and its conflicting session entry is not used as current verification.

## Canonical recording content identities

| Content ID | SHA256 | Locations and current verification |
|---|---|---|
| R001 | `00afa48191b001969dc15925b6810aa11b91459e74cc22bf602441bacf1ad892` | [captures/benign_plaintext/benign_plaintext_pico_003.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_003.pcap) (588 B; rechecked: matches historical SHA256) |
| R002 | `03009dfa1e2547a17772a728437a850d4d42e39432a74897e55b5335208e461e` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000005.pcap) (1118 B; fresh SHA256) |
| R003 | `05a7aa05995dc729c8d9f84b9b713e986d1d7e528fe8a44998568ef8e933c5c6` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000003.pcap) (133456 B; fresh SHA256) |
| R004 | `06ffde99bc02e5e81ed30b951a9e9648062b61db1c0251cce61252b3f4ac83ef` | [realtime_runs/run_pqe9d9wt/captures/window_000002.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000002.pcap) (7454 B; fresh SHA256) |
| R005 | `070507b53d65ec93af1cb52151987d88bef54140b8e7d815303d1935fbfcb4fc` | [captures/benign_pqc/benign_pqc_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_pqc/benign_pqc_pi_001.pcap) (695862 B; rechecked: matches historical SHA256) |
| R006 | `0797ab7e96cff6c4ec6417612426c31ea5c6de50082c279b21a9cf93f9623aa2` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000007.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000007.pcap) (10629 B; fresh SHA256) |
| R007 | `0b79faac9be65f4fb92b0b99187afb217183f3002497de75bbc7493e136fea37` | [realtime_runs/run_3au3zlhy/captures/window_000002.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000002.pcap) (5278 B; fresh SHA256) |
| R008 | `0dd421d711ba286d09b91c05a4e1d63cb4809834a9b482e1f3ca865064a24a0f` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000020.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000020.pcap) (14247 B; fresh SHA256) |
| R009 | `0f7cc28ae1ce7dc790d95340996d7fcbdae6bee68d64645cba97f9b5b69d9dc8` | [captures/attack_dos/attack_dos_pi_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_dos/attack_dos_pi_002.pcap) (49255520 B; rechecked: matches historical SHA256) |
| R010 | `11b02b44207db2a7e80044b291cc350a076b526205bfece4e64cf5782f6cff3b` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000023.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000023.pcap) (14393 B; fresh SHA256) |
| R011 | `13097361284c61a344a797bf8837d57d2ff020e99886bd6457347f850db24b86` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000016.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000016.pcap) (4092 B; fresh SHA256) |
| R012 | `136ffa0cd22e293de878a69999a23008601a15f7f9e8886dca130f3827171716` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000004.pcap) (3136 B; fresh SHA256) |
| R013 | `13b3073ec4f7903040895f27e7024c0d39604c7587b66e4b07cf159094683ac9` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000044.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000044.pcap) (1576 B; fresh SHA256) |
| R014 | `17c72ad24730548633ce31d272cc3f015a03e86965873fbe0b27d064f0b1a143` | [captures/benign_plaintext/benign_plaintext_pico_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_002.pcap) (54954 B; rechecked: matches historical SHA256) |
| R015 | `1b77d6eca5eae6d3082235fd312e1b2fbabac3a061526cec3450530bc0664b9c` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000028.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000028.pcap) (13980 B; fresh SHA256) |
| R016 | `1f41e64bfb3fadecc2a97c24a71ba2a3ccc1f0e2397bca144a14da32c93a580e` | [lstm_pilot/independent_scan_Ot0dw9mr/nmap.api.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.api.pcapng) (4038868 B; fresh SHA256)<br>[lstm_pilot/independent_scan_Ot0dw9mr/nmap.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.pcapng) (4038868 B; fresh SHA256)<br>[lstm_pilot/independent_scan_Ot0dw9mr/nmap.verified.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.verified.pcapng) (4038868 B; rechecked: matches historical SHA256) |
| R017 | `20f2881c1392da8e3fd877fb4c5a3c1d51e0bdbde2d94f900a869d38906e2a76` | [lstm_pilot/live_plaintext_qmecuund/traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/traffic.pcap) (24078 B; fresh SHA256) |
| R018 | `2131b4997d8a6e279470d4f6d3554971c1e4e488541ec6804b4f288cbd0b0cb6` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000020.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000020.pcap) (5416 B; fresh SHA256) |
| R019 | `22774fd3376a577ad1a5e54f7681d8be1c0d8cae51f318ca35a445f824af4a4a` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000041.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000041.pcap) (21215 B; fresh SHA256) |
| R020 | `2301d403dd447a9d721991546be672c9b7278aafdc1a619808adc37b5d92b3bd` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000015.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000015.pcap) (1668 B; fresh SHA256) |
| R021 | `2353eb450761d4003fa99960c45f59ce61dbfee68bbb28a2a7277134bde655d4` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000036.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000036.pcap) (13332 B; fresh SHA256) |
| R022 | `240b43da9d6e24dcfbe458a80a2f96e1fc35e3d2007457ce13bc51c8d69b976f` | [lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/input.pcap) (2732 B; fresh SHA256) |
| R023 | `28e1b417f11dadd128b7df231ac597c607ff9cfbdd38940c383742c1e341bcb0` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000014.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000014.pcap) (21006 B; fresh SHA256) |
| R024 | `2b6497054fbd96c3624a812be4bf663270cbd55e9fbbc654b2fbbb60f99a3067` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000037.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000037.pcap) (13851 B; fresh SHA256) |
| R025 | `32ec0bfd4a1a56c098dd31da5f33c894b7697fb0af3dc5d970c648fb3d9b2f95` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000000.pcap) (3198 B; fresh SHA256) |
| R026 | `32ee30de9eb3db8eb3b5ae7cbfb2ce43aea11e67cc11d0db99fa95a6565c1c11` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000019.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000019.pcap) (20969 B; fresh SHA256) |
| R027 | `33f27d269388632aebae0b2ebef150b989b21e350b8a6bfa500a94daf556a5e6` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000012.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000012.pcap) (5478 B; fresh SHA256) |
| R028 | `3744435f76e58c0cfaf124f0bca9aac5ce98a0c7f1d48d83fe12e32d06695d6a` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000034.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000034.pcap) (802 B; fresh SHA256) |
| R029 | `39c1d90fd2d58431ad08f400f70e0a7a89553ede9e9bab8689f79e5132591cb8` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000018.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000018.pcap) (2314 B; fresh SHA256) |
| R030 | `3b51eae315cae580d8170b6e493a8152d8d3d43e0881455773681908fc9d528e` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000010.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000010.pcap) (3854 B; fresh SHA256) |
| R031 | `3b948ea960305066e847aa5792f5f9534c13cc14de27351e54f9f053627944a5` | [lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/input.pcap) (77924 B; fresh SHA256) |
| R032 | `3ccb050789046ca322233d754694e994b9bfcba45fd44eaa41f47d902a63789c` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000012.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000012.pcap) (24091 B; fresh SHA256) |
| R033 | `3e34e20db7f797ed7f6b6560c4d8fe2bdd277a121cd115f856a942aa3f190eab` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000006.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000006.pcap) (3830 B; fresh SHA256) |
| R034 | `3f74c7c1a65208a7ca9fbb430accca9ad5d044ccad66d4e6f581a18fc097fd96` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000006.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000006.pcap) (13672 B; fresh SHA256) |
| R035 | `40030bbcfa42f4d7dd8aa85df182b89508b40035c5a671b3a2194336f18bf3a8` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000001.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000001.pcap) (95070 B; fresh SHA256) |
| R036 | `4192bf57e380ad34a9ce292ca3db2b15779cde0421f62fc9e6ef143c83e5fdd9` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000038.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000038.pcap) (21179 B; fresh SHA256) |
| R037 | `42ed7f9db1fa8f8eb29ca02a8369dda32c26fbfcb44d8e47970e491bd18c4526` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000043.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000043.pcap) (6940 B; fresh SHA256) |
| R038 | `44c778578c3ce793098341013850e7680a228699b9408c35acae96b70957d49a` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000025.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000025.pcap) (6172 B; fresh SHA256) |
| R039 | `458364a5dc5c8f5d608adb2a3b17ace548c7686da4d28a7a65fc68ee4a3525df` | [captures/attack_portscan/attack_portscan_pi_003.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_003.pcap) (154560 B; rechecked: matches historical SHA256) |
| R040 | `46e61d8d8eea796fcdbaa3f28f11a6464c149d06728047cf86fe797b10581cc2` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000021.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000021.pcap) (3032 B; fresh SHA256) |
| R041 | `46fd75ba7168a551bafe8bac69625292a9649cd0ab7d74790e8823da42338b5a` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000002.pcap) (802 B; fresh SHA256) |
| R042 | `487f9f6faf9fd5924ceda4111e50654795ab4c28cbdcf85ccbb147a4a60b96d2` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000019.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000019.pcap) (4656 B; fresh SHA256) |
| R043 | `498c8565dea07ee794abe4d44aa1ba54ee85c132921b21100d19ff5c4367b86f` | [realtime_runs/run_pqe9d9wt/captures/window_000001.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000001.pcap) (158 B; fresh SHA256) |
| R044 | `4b1b7346dccbf028579b2815d5be5b4c36ef700f4f0a271e05ff997b7a01a29d` | [captures/attack_portscan/attack_portscan_pi_009.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_009.pcap) (434496 B; rechecked: matches historical SHA256) |
| R045 | `4ce585318cd3bb8dd2e265f03a859a5d28fe3e0ee63612b7954bd38c1592a29f` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000011.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000011.pcap) (1592 B; fresh SHA256) |
| R046 | `4e33d34da86554d772596340db38d0e3b5c7dacd225b36b9b6da9ffb6a1cf5de` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000033.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000033.pcap) (2286 B; fresh SHA256) |
| R047 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | [lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap) (241932 B; rechecked: matches historical SHA256) |
| R048 | `54fbf33212552167c6dc20f0344f843046e740b3db5678e4498e0a5b915b25b5` | [lstm_pilot/independent_scan_Ot0dw9mr/nmap.prefix.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.prefix.pcapng) (1400000 B; fresh SHA256) |
| R049 | `593fe61278cd5bd6dc93e4822d0db2a2bfa0b1add5597dae8d58b42daaffb19a` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000044.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000044.pcap) (13795 B; fresh SHA256) |
| R050 | `59fa694c73d2bc3e62acd9267c5d9bb09f850c1722a20450487338498f43bb40` | [lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/input.pcap) (8566 B; fresh SHA256) |
| R051 | `5a08442212db6ee9a60ddec69161d13c03f2d9e742ca4457f1e31f888853f362` | [captures/benign_plaintext/benign_plaintext_pico_004.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_004.pcap) (11254 B; rechecked: matches historical SHA256) |
| R052 | `5cbfcefbf226f02412b637f3df01798c3d58ae645013d69b19731fcd26ab9d0d` | [lstm_pilot/live_pqc_5uryyepa/traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/traffic.pcap) (31462 B; fresh SHA256) |
| R053 | `5d51f9948cd1665abe1db818ffab016c45e76efa8840e10057e5aea782e726bf` | [benign_01.pcap](/home/vboxuser/Desktop/Quant_enc/benign_01.pcap) (26124 B; fresh SHA256) |
| R054 | `5f64972c5bf8b7eabe5b544a30bb075b2d2bc0a5c2ca2e98a8ea2f574a32452d` | [lstm_pilot/live_pqc_health_8s_bl1lg/traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/traffic.pcap) (36262 B; rechecked: matches historical SHA256) |
| R055 | `625fde62ebae2a6e9c6bcd709f7702823a2bb43b2edc3036226214b7b17de624` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000017.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000017.pcap) (17123 B; fresh SHA256) |
| R056 | `6379ba3317928761a7bf59b96612578660152ef4218b853c1d90e4b1952958d6` | [lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/input.pcap) (7226 B; fresh SHA256) |
| R057 | `66146ac252d93f70cfc81c8657cba2c53aeffefbf67df877f745d643b7ca03a6` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000039.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000039.pcap) (1568 B; fresh SHA256) |
| R058 | `6621a407900d482d54d8b62c2f5db94f011f3b9e15cba7475666c6a0ab1dcd34` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000018.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000018.pcap) (13968 B; fresh SHA256) |
| R059 | `6624a6b75f617063c6f4a4913ffe0056f481add571e4c85ed59ddb42ded9abec` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000003.pcap) (11021 B; fresh SHA256) |
| R060 | `66c3b9bc0c6e36efb8557f90206cf0c9b3aabb173f5a96f78ba9534b106d85fb` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000042.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000042.pcap) (1362 B; fresh SHA256) |
| R061 | `673d14c215d37374dcaf88ce8879f8954d9978daf29223f9ce47de023130d0b7` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000014.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000014.pcap) (4494 B; fresh SHA256) |
| R062 | `680335bb5f9362b43b1d697851bc28ec8487cdd6a8aba8a2780f31c57aef9c56` | [realtime_runs/run_pqe9d9wt/captures/window_000003.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000003.pcap) (1876 B; fresh SHA256) |
| R063 | `6cb51d609f4e6f529fff933cdad6ff641fbf8e60ab0ef9805bfe2841709828dd` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000035.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000035.pcap) (20788 B; fresh SHA256) |
| R064 | `6ea1cf011851cda42e04c6e2cd2121325b108a1a4073ba776aac97d0d50712b1` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000026.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000026.pcap) (20737 B; fresh SHA256) |
| R065 | `6f225c6bdd61db65b9ebcca8cd5a399ce35b159f990747724e06ef2022338960` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000032.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000032.pcap) (3753 B; fresh SHA256) |
| R066 | `704e5e5b3234433c01fcfd1b20a306e77e985038120492dc53965c3edd38a4ea` | [captures/attack_portscan/attack_portscan_pi_004.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_004.pcap) (24 B; rechecked: matches historical SHA256)<br>[captures/attack_portscan/attack_portscan_pi_005.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_005.pcap) (24 B; rechecked: matches historical SHA256)<br>[captures/attack_portscan/attack_portscan_pi_006.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_006.pcap) (24 B; rechecked: matches historical SHA256)<br>[captures/benign_plaintext/benign_plaintext_pico_007.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_007.pcap) (24 B; rechecked: matches historical SHA256) |
| R067 | `716f7c43df5df7dff5b14b0cbe4767ca85a656769864fa66b6eda59764316efc` | [ctu13_scenario05_gUqE8j/inputs/botnet-capture-20110815-fast-flux.pcap](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/botnet-capture-20110815-fast-flux.pcap) (30941919 B; rechecked: matches historical SHA256) |
| R068 | `73c1ac8751b54b479fb9008d9991be69062254e2496059cece04d5d3c490cd1c` | [realtime_runs/run_3au3zlhy/captures/window_000001.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000001.pcap) (6534 B; fresh SHA256) |
| R069 | `74e6fcd67e6593d41fe86731412d74e742821a779e591ce64a4e0d01b2e7916a` | [lstm_pilot/independent_scan_Ot0dw9mr/syn_pair.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/syn_pair.pcap) (320060 B; rechecked: matches historical SHA256) |
| R070 | `76174e736f4c46a49c968786a18a73b962b46a7ee749fc64df2d006d32631383` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000025.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000025.pcap) (14249 B; fresh SHA256) |
| R071 | `786cb88c0985a265a1c38fbc7b9b18d5552445a16a8878fbcffe67eaea63cd79` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000029.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000029.pcap) (2564 B; fresh SHA256) |
| R072 | `790b62398d25d2c964b8ece3d53685027a82a487ad2dc2d8dfb3ccb527333155` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000035.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000035.pcap) (814 B; fresh SHA256) |
| R073 | `7a7b69a4fa0d96fa60656caab4da4b34c5bcf0547c99c02172c65db14d1a2826` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000010.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000010.pcap) (17704 B; fresh SHA256) |
| R074 | `7bcd295adac83ed84ec3516bf1133ebc802572c2c0ad7bf7df94da9c6f4cd1a7` | [captures/benign_plaintext/benign_plaintext_pico_008.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_008.pcap) (105670 B; rechecked: matches historical SHA256) |
| R075 | `7c8f948d5eb8ae9f8d7e994f49840ad86434d685cb9ecde421b8422dafc1be3a` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000005.pcap) (21379 B; fresh SHA256) |
| R076 | `8094b32e8cbb2ac5c56baf119d82cd309bfaa919f3121ac0e06507235dfa3175` | [captures/benign_plaintext/benign_plaintext_pico_006.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_006.pcap) (10168 B; rechecked: matches historical SHA256) |
| R077 | `88a8465da1212475bb2fd01801e1be06c2178d41eb6976e2bbe0fa298f1844f5` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000029.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000029.pcap) (14066 B; fresh SHA256) |
| R078 | `89bc540b487acdcb585cc61b8d56fe04352bad83e534497793e9388ee6f3dd05` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000015.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000015.pcap) (13959 B; fresh SHA256) |
| R079 | `90ef063308fb687d983d78e1df0a600f8d0965f7d573250511864767dfe6807d` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000024.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000024.pcap) (2468 B; fresh SHA256) |
| R080 | `94561ea1d6ef4ca14cb5cde99857522375673ce53c23226178b6414d9eaced41` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000002.pcap) (6877 B; fresh SHA256) |
| R081 | `98838346f7931f642c8b7fe6ebc9a04216ecccbe7a93af53cc5ab00ccd35805e` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000003.pcap) (3706 B; fresh SHA256) |
| R082 | `9d6a712f74aebe61f644e914d27223f7ee867eff857d5f72813e827fdf7afee9` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000032.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000032.pcap) (4050 B; fresh SHA256) |
| R083 | `9d9338b2e41b3fb50969969882dfc539d26f1e0c565f63bb211004f79f46691d` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000001.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000001.pcap) (10390 B; fresh SHA256) |
| R084 | `9f3675a4a3b6ac73a2c5f1bb7bea931e317d3652f94aaeb8771a5d9d1aeb25b2` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000036.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000036.pcap) (822 B; fresh SHA256) |
| R085 | `9f8bc25148fac5d497c069046a727cd5fc94a4fce343ff5d8ff381d16869dd1d` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000005.pcap) (4100 B; fresh SHA256) |
| R086 | `9fbadc12361802f5b914afc2ecec93b14b99050a17d31efca97dacc67bec8573` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000011.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000011.pcap) (20978 B; fresh SHA256) |
| R087 | `a26bdaa0482275a8dad8c55a243bd20a9f9963b7d639d0b81ee4cf1dc5c59805` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000031.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000031.pcap) (956 B; fresh SHA256) |
| R088 | `a2ba16c20790921f6dc7285c89fa2bdca7c4ea54b7a6848639e70e98faba9b23` | [captures/attack_portscan/attack_portscan_pi_008.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_008.pcap) (159086 B; rechecked: matches historical SHA256) |
| R089 | `a486fca61e8a78b55cbd43d826a05c93c44774c1f8895ea8e431a62947dabc21` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000017.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000017.pcap) (2358 B; fresh SHA256) |
| R090 | `a56cc47ac89c0bef1c5e513d9f04535bd640412b32e6333c7f1e8176f5c2155e` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000037.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000037.pcap) (3140 B; fresh SHA256) |
| R091 | `a735b50e69c0562d3ebb1ffdcba9e9f21405a668085730fa30fbcd176ee003ef` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000004.pcap) (47766 B; fresh SHA256) |
| R092 | `ab48d7a4310d0502b99feea957ba0792fbb9a57b6fe20db2be32f113d93fbe87` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000016.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000016.pcap) (10539 B; fresh SHA256) |
| R093 | `abe789c3e24c82adbc2c075856eadb87c402028641ec1e32566157d52d2417d8` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000022.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000022.pcap) (944 B; fresh SHA256) |
| R094 | `ac742aefe9f4ccb7a039591f043f6a9a8f3fe09d7dfaeb53cafaf43aa53d05d2` | [lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/input.pcap) (7144 B; fresh SHA256) |
| R095 | `ac9f28df2982d2f8e7071adb802dc18289d165c3165ca12a53a8e8de966e6472` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000000.pcap) (93756 B; fresh SHA256) |
| R096 | `ae4d7a75e7be83b88d2abfdfdc41c6f5389cc4af01d98ce49c951baed8ee8d0e` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000040.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000040.pcap) (1082 B; fresh SHA256) |
| R097 | `b0fbf93ceba2e00f5db5b0d50f3933c5189f8b4feccc693194a6bbdeac96c4f5` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000031.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000031.pcap) (13858 B; fresh SHA256) |
| R098 | `b203b8487106a19be4f6aa5366434a7982feb64ea47915e343e30cd7b7c71412` | [captures/benign_plaintext/benign_plaintext_pico_005.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_005.pcap) (8066 B; rechecked: matches historical SHA256) |
| R099 | `b2a49d0d5ef2d2dc1ddb5d1cebbd6b854dc68f8b495562adff29bb0078f4d2fc` | [lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/input.pcap) (83548 B; fresh SHA256) |
| R100 | `b2cb1bae7aa6d93c80240790f3608ab80064fd76f095d7556fb0abeab2b49300` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000038.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000038.pcap) (170 B; fresh SHA256) |
| R101 | `b3b1947dd3ffc4dfe6791c254bc2b8ebfbb9cbac13a875ea41ddf7d92655b848` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000007.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000007.pcap) (1650 B; fresh SHA256) |
| R102 | `b6e692d7d81e5edc5600f1c41d04329b136a38be0a24ecd1fe5cc2e583f309ad` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000013.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000013.pcap) (14518 B; fresh SHA256) |
| R103 | `ba146f7fc63cde1b0f3122d0cf2425604b8b788bd481f34a1695051180ba8d50` | [captures/benign_plaintext/benign_plaintext_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pi_001.pcap) (250925 B; rechecked: matches historical SHA256) |
| R104 | `bb1161656c4c0183ed57fd787ca216e56d67a3c5b186e8dac5a5b5774e29f251` | [ctu13_scenario05_gUqE8j/inputs/capture20110815-2.truncated.pcap](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/capture20110815-2.truncated.pcap) (389531260 B; historical SHA256 reused; file exists, content not rehashed) |
| R105 | `bba903b3fd2ca6404ac58d241abf13346929742e891e7fa4b30dd2e7dbd94c51` | [captures/attack_portscan/attack_portscan_pi_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_002.pcap) (70462 B; rechecked: matches historical SHA256) |
| R106 | `bc815196eb7c7a476838cd2e79a3637f10b3d689732c932ad30eb0d7ac0f8dbd` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000008.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000008.pcap) (17698 B; fresh SHA256) |
| R107 | `bdf1cf3ba0af29b81ec69fa977e4a059ea98b4502856d75ed26869672f77f520` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000033.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000033.pcap) (14203 B; fresh SHA256) |
| R108 | `bfd26f90572bf81d12953b84a3ea5f304bd8664852de71a6a47453c8ea43e183` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000034.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000034.pcap) (14522 B; fresh SHA256) |
| R109 | `c189e3c6231827d0f901102fd22eabcf86fb60b6ce1772c0fc12c59b420d2f71` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000024.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000024.pcap) (10482 B; fresh SHA256) |
| R110 | `c1e82ad05cb46d0f275280b4d54f203eed19a6ad66f9d79f627b77e88e20f4ed` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000039.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000039.pcap) (11015 B; fresh SHA256) |
| R111 | `c49d62113f6329b38cd9b3cabe99f612a5cfc37329a002d3ab7850167a65c648` | [captures/attack_portscan/attack_portscan_pi_007.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_007.pcap) (105504 B; rechecked: matches historical SHA256) |
| R112 | `ca2424f47e8be44b4c68812c5a765fc30b1eeae6d29cfb62d1be04bfc8ec175d` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000045.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000045.pcap) (14264 B; fresh SHA256) |
| R113 | `ce7af028734dd4b66aefa0fdbd64683af41c802d300bc62e2c95211d6eebfe45` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000026.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000026.pcap) (2406 B; fresh SHA256) |
| R114 | `d3d56a4a3fa6bb4e2133bfb67025c51b0c7eabe4da36fd5dcc1e2e9304691c0a` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000030.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000030.pcap) (1580 B; fresh SHA256) |
| R115 | `d57d87251bf2136cf56f5daff90f65db1ba33b776ab9ffb149ec3986b4c1fd09` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000009.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000009.pcap) (3282 B; fresh SHA256) |
| R116 | `d604ba36e6458f5f8424e19bebfb1698575b89ae2d9b50740f52732773695cb8` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000027.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000027.pcap) (818 B; fresh SHA256) |
| R117 | `d74332f27b1f4687f9b5f1a8417cf011a94f5a5e37b47bee7eeb32f6992c53f9` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000042.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000042.pcap) (17579 B; fresh SHA256) |
| R118 | `d8c12566a0db7e6b707382218c6b083e1de60f1ffd759c48448e1e96922b7e1f` | [captures/attack_portscan/attack_portscan_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_001.pcap) (158 B; rechecked: matches historical SHA256) |
| R119 | `da10fe38803cbd59ec13be774f02f667b2a9d67054cac1a6aab3dca414c10428` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000000.pcap) (17354 B; fresh SHA256) |
| R120 | `da536b74f9f7cd0416b7ecfdbb9bc6841481466cdc590a9578dc58b8c1b74ce2` | [captures/attack_dos/attack_dos_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_dos/attack_dos_pi_001.pcap) (58154556 B; rechecked: matches historical SHA256) |
| R121 | `dafbee68aeeabf1e062b4750dbddf1d38acba1b6271846572492b7a5502fca32` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000022.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000022.pcap) (13711 B; fresh SHA256) |
| R122 | `dcd0ab584047433b45b6614775784ee269c1e15867563279f0a83af52c5fa123` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000004.pcap) (13356 B; fresh SHA256) |
| R123 | `df7c17c260eec15c9db862c0aac548df24bcf2afc54a8f862d7c2db218a739e1` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000013.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000013.pcap) (2426 B; fresh SHA256) |
| R124 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | [captures/benign_plaintext/benign_plaintext_pico_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_001.pcap) (0 B; rechecked: matches historical SHA256) |
| R125 | `e578503d5e5099f6ee91b5ce45ed918a957df0c04708b42fd3946d456c3633c0` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000008.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000008.pcap) (4032 B; fresh SHA256) |
| R126 | `e63ef84dfd07e6a3016878be7eefa7a5290f3f9b055f71178d5662a2f1b2b35d` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000045.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000045.pcap) (174 B; fresh SHA256) |
| R127 | `e8708cd3c2119bc06334fcae29167efba406bd178f6d57d31eed9c7e097d0b34` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000021.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000021.pcap) (10834 B; fresh SHA256) |
| R128 | `ef0bd10d1d1194a9179b5c5d7c11832397d7c02236e6583b974685fb54123b76` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000040.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000040.pcap) (20034 B; fresh SHA256) |
| R129 | `f242264572d4d0f70b5faf3605fd9c9dacd8faa1fbd8398dd8ea6466f66b08ad` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000027.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000027.pcap) (14055 B; fresh SHA256) |
| R130 | `f6173c6b370d8576c33e7f6367d14f3d9e1059e649cb1370895e6692fc7aa642` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000030.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000030.pcap) (10524 B; fresh SHA256) |
| R131 | `f77f6c03d8b74ed183c461e12b2b8932beffe3e2a62abc39e5c8671d6d086cec` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000028.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000028.pcap) (2440 B; fresh SHA256) |
| R132 | `f85646024755a3a87450f66f31366bdd4bb309d4bb27f792dfda4b36e0095a81` | [realtime_runs/run_3au3zlhy/captures/window_000003.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000003.pcap) (3610 B; fresh SHA256) |
| R133 | `fd59ad2fd7b38aa4eb4361126c7334bcbd6a594701dfa7c736417955d48763ed` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000046.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000046.pcap) (7129 B; fresh SHA256) |
| R134 | `fd75b7f94f0476e9a5d123740b8ceacf7128b220d5358aedee0b7b647aa8feee` | [lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/input.pcap) (9890 B; fresh SHA256) |
| R135 | `fe9ca3e5b928832d3e9eb927700322c20fb9479198557aa6a0706b1c3e4fea12` | [sdn_lab/validation/windows_5_j3wu_6/portscan/00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000002.pcap) (60468 B; fresh SHA256) |
| R136 | `ff464d17ad04dad1b7a88335a032291e0b746bfda5f6483eb9dc5194c65b449f` | [sdn_lab/validation/windows_5_j3wu_6/plaintext/00000023.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000023.pcap) (2350 B; fresh SHA256) |
| R137 | `ffbe7f70d235722eda6323c309df49a81da31f08c4bf44cc036dbfd7f01c9c12` | [sdn_lab/validation/windows_5_j3wu_6/pqc/00000009.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000009.pcap) (21000 B; fresh SHA256) |

Empty/header-only captures remain indexed as attempts; they are not usable traffic samples. Full denominators for the newly audited scan ancestry are in parent_coverage.json. Packet-count differences from native versus supported TCP/UDP parsers are documented in the report.

## Inaccessible and remotely unverified artifacts

| Location | Verification status / usable substitute |
|---|---|
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/detect_20fxo51j` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/detect_k92pk4t0` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/detect_u59dv39q` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/disabled_4hkvyzo8` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/disabled_7kkthf8t` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/disabled_cv3uhpox` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/health_45aqlqie` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/mitigate_73q_qgqn` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/mitigate_fr6uie16` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/mitigate_wv0474vv` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_6tyev1q7` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_8u0lyv5w` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_bemre2rx` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_d6i2yqf6` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_dubwv7o0` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_fiol5g7h` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_rttbe5m6` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/probe_dxqnci7z` | Directory/file access denied; no current raw-content or hash verification. See readable live_results.json / health_results.json where applicable. |
| `/home/chinmay/ids/lstm_pilot/` on pi-pqc-new | SSH session absent and authentication fails. Historical local copies of replay reports, ready/decision logs, model hashes and timings available; current remote content unverified. |
| `/home/chinmay/ids/sdn_lab/runs`, `/home/chinmay/ids/sdn_lab/best_model.joblib`, `/home/chinmay/ids/venv` on Pi | Known from deployment report; current SSH verification unavailable. |
| `C:\Users\chinm\OneDrive\Desktop\ids` on Windows | Known training-workflow location from temporal REPORT.md; Windows filesystem not mounted. Original logs/environment and any untransferred outputs unverified; local copied checkpoints/NPZ/protocol/predictions listed below. |
| Windows `.venv-o5\Lib\site-packages` | Exact referenced dependency path is known; current Windows environment unavailable. No claim that VM package state proves that environment. |
| Original RF training code, split manifests and full candidate/test outputs | Unavailable in supplied VM artifact bundle; selection.json alone cannot establish independent splits or reported training performance. |
| `/home/vboxuser/Desktop/CICFlowMeter` and `/home/vboxuser/Desktop/p-env` | Outside project; referenced original extractor/runtime locations. Existence of p-env executables checked, full outside-project content not inventoried; preserved extractor hash manifests and compatibility report are indexed. |
| `/home/vboxuser/Desktop/qunat_.zip` | Known archive searched in historical preflight; not a verified substitute for missing Windows artifacts and not unpacked this run. |

## Complete accessible artifact inventory

Grouped by directory. Recording IDs above deduplicate content; entries below retain all paths to support reproducibility. Dependency virtual environments, wheels, caches, Git internals and build products are omitted. Sensitive rule signing key/policy contents are not indexed. All accessible evidence, predictions, inputs, source/run scripts, logs and hash manifests are included. Large derived artifacts without an existing digest are explicitly marked SHA256 unavailable.

### `.`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [REALTIME_IDS.md](/home/vboxuser/Desktop/Quant_enc/REALTIME_IDS.md) | 4405 | `6d4a0edf0eff84b61f2f758079f4ea10919196796190bd9a216d83e448f0620e` | fresh SHA256 |
| [benign_01.pcap](/home/vboxuser/Desktop/Quant_enc/benign_01.pcap) | 26124 | `5d51f9948cd1665abe1db818ffab016c45e76efa8840e10057e5aea782e726bf` | fresh SHA256 |
| [capture.py](/home/vboxuser/Desktop/Quant_enc/capture.py) | 9157 | `e724dc0f849b558eda43ec3d28e6fcd083ebbc071729e3ce850254e663c9f5bc` | fresh SHA256 |
| [captures.zip](/home/vboxuser/Desktop/Quant_enc/captures.zip) | 26924432 | `unavailable` | file exists; SHA256 unavailable |
| [feature_schema.json](/home/vboxuser/Desktop/Quant_enc/feature_schema.json) | 1473 | `0c031633a60d7156d894081c76e650579e26d9dcdacaa81f50a2600930f6c173` | fresh SHA256 |
| [full_kem_sweep.py](/home/vboxuser/Desktop/Quant_enc/full_kem_sweep.py) | 16169 | `fdc8bc60cf360f39e8e8405f18aee9902a337077028927fd189376b7e3a4ac9d` | fresh SHA256 |
| [host_agent.py](/home/vboxuser/Desktop/Quant_enc/host_agent.py) | 20766 | `6980041f65c68c11e5be3dfb629b67366d0eec5b161a914e9a1516e82cbe56aa` | fresh SHA256 |
| [host_agent_base64_backup.py](/home/vboxuser/Desktop/Quant_enc/host_agent_base64_backup.py) | 12566 | `15185722d7bf6db565925e2f73732e190eb16ab61c3c70d067fbc5686ce817cc` | fresh SHA256 |
| [merge_results.py](/home/vboxuser/Desktop/Quant_enc/merge_results.py) | 5651 | `4ae924c3a5d8078e90d13851558596b0deeccd477c5b1b27050bd45be780221e` | fresh SHA256 |
| [netframe.py](/home/vboxuser/Desktop/Quant_enc/netframe.py) | 3675 | `00c91d1b60a1027a7e4658ee1b4113485d9047b3ea7a8ab3ee900fdfa9da907d` | fresh SHA256 |
| [o2_run1_buggy_x25519_raw.csv](/home/vboxuser/Desktop/Quant_enc/o2_run1_buggy_x25519_raw.csv) | 7178 | `e584abc8500af2ebdc0cb293e85f10ee60b0542aa503c88ddf56a4e13c365e8c` | fresh SHA256 |
| [o2_run1_buggy_x25519_summary.csv](/home/vboxuser/Desktop/Quant_enc/o2_run1_buggy_x25519_summary.csv) | 467 | `b6876dc9eaee978e0855183d69a0d72b824fdf3761bcd3c58400680a68d47110` | fresh SHA256 |
| [pico_server.py](/home/vboxuser/Desktop/Quant_enc/pico_server.py) | 856 | `f0f471bbc66dc819aea376e081867a5e2bb8514652dc9727d971aed216ab4b35` | fresh SHA256 |
| [pqc_benchmark.py](/home/vboxuser/Desktop/Quant_enc/pqc_benchmark.py) | 6312 | `17fa15fd1af6d65ee8b797dbbb7adb4a7e3a932dc8508f1cc41156346a812dc0` | fresh SHA256 |
| [pqsn_controller.py](/home/vboxuser/Desktop/Quant_enc/pqsn_controller.py) | 7065 | `c9ab1586b5931e66c244c28620a07359f6398b0fdbe0171e4a9d02c15dddb30e` | fresh SHA256 |
| [prepare_flows.py](/home/vboxuser/Desktop/Quant_enc/prepare_flows.py) | 2903 | `199f0bfb858fca2fe5f8cd9055d769583bc685133bf7496fd177dcbf6a6f3aac` | fresh SHA256 |
| [realtime_ids.py](/home/vboxuser/Desktop/Quant_enc/realtime_ids.py) | 13253 | `900f9987fcb1911ab3e79ca3f5f3d87bc119f020fb3c35bb6ed421eaefe516f8` | fresh SHA256 |
| [resolve_schema.py](/home/vboxuser/Desktop/Quant_enc/resolve_schema.py) | 8291 | `18548fabd803f2cec3abb8239d38232743b8135cff6706ac99b0b070afd2cc5b` | fresh SHA256 |
| [schema_report.txt](/home/vboxuser/Desktop/Quant_enc/schema_report.txt) | 11453 | `8a0460e47189b2f270bb6b464093d42a52d6d71d73a5c73a2e9520d632e99899` | fresh SHA256 |
| [sdn_latency_benchmark.py](/home/vboxuser/Desktop/Quant_enc/sdn_latency_benchmark.py) | 7353 | `d58cf3cc8c2bb4b4caa1a97b4902a6a350700eaa6ce3946b3c4a2b6a8616b54f` | fresh SHA256 |

### `O4`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [pi_plain_server.py](/home/vboxuser/Desktop/Quant_enc/O4/pi_plain_server.py) | 408 | `c7339a27b2552720c61f6c452fc2655201ae429bdf6bd285726752a592e9705a` | fresh SHA256 |
| [pico_server.py](/home/vboxuser/Desktop/Quant_enc/O4/pico_server.py) | 893 | `57aef59099e132d4d6a91a994f2eeb1a59421b503e07605cc9025af97ad419a9` | fresh SHA256 |
| [pqc_traffic.py](/home/vboxuser/Desktop/Quant_enc/O4/pqc_traffic.py) | 12154 | `768c157dd043e66aead995c54b1b563b48dd6945026c63f95f9445d31ade9e82` | fresh SHA256 |

### `captures/attack_dos`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_dos_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_dos/attack_dos_pi_001.pcap) | 58154556 | `da536b74f9f7cd0416b7ecfdbb9bc6841481466cdc590a9578dc58b8c1b74ce2` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_dos_pi_002.json](/home/vboxuser/Desktop/Quant_enc/captures/attack_dos/attack_dos_pi_002.json) | 618 | `99739106d26d9068f60968fcd66e94363cb89d1ad2a256d6e4956a81232a59f3` | fresh SHA256 |
| [attack_dos_pi_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_dos/attack_dos_pi_002.pcap) | 49255520 | `0f7cc28ae1ce7dc790d95340996d7fcbdae6bee68d64645cba97f9b5b69d9dc8` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |

### `captures/attack_portscan`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_001.pcap) | 158 | `d8c12566a0db7e6b707382218c6b083e1de60f1ffd759c48448e1e96922b7e1f` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_002.json](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_002.json) | 570 | `6c3b028c29dcfdc2e25d80795be4e528dfeaef838fc94c55a02581cda551dc18` | fresh SHA256 |
| [attack_portscan_pi_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_002.pcap) | 70462 | `bba903b3fd2ca6404ac58d241abf13346929742e891e7fa4b30dd2e7dbd94c51` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_003.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_003.pcap) | 154560 | `458364a5dc5c8f5d608adb2a3b17ace548c7686da4d28a7a65fc68ee4a3525df` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_004.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_004.pcap) | 24 | `704e5e5b3234433c01fcfd1b20a306e77e985038120492dc53965c3edd38a4ea` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_005.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_005.pcap) | 24 | `704e5e5b3234433c01fcfd1b20a306e77e985038120492dc53965c3edd38a4ea` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_006.json](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_006.json) | 567 | `ab81ff9f3e0f46cf48432d2d076be7463241855b0c8e9d4ee0b6365315d2dd30` | fresh SHA256 |
| [attack_portscan_pi_006.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_006.pcap) | 24 | `704e5e5b3234433c01fcfd1b20a306e77e985038120492dc53965c3edd38a4ea` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_007.json](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_007.json) | 572 | `630c671eba599f18f646e83f3ce495a73e0233a7be90eca5498572172c1584a7` | fresh SHA256 |
| [attack_portscan_pi_007.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_007.pcap) | 105504 | `c49d62113f6329b38cd9b3cabe99f612a5cfc37329a002d3ab7850167a65c648` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_008.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_008.pcap) | 159086 | `a2ba16c20790921f6dc7285c89fa2bdca7c4ea54b7a6848639e70e98faba9b23` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [attack_portscan_pi_009.json](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_009.json) | 627 | `e283afe9f22e84405f7649fc297d25705e84710865ba015407f20ec968c7ee41` | fresh SHA256 |
| [attack_portscan_pi_009.pcap](/home/vboxuser/Desktop/Quant_enc/captures/attack_portscan/attack_portscan_pi_009.pcap) | 434496 | `4b1b7346dccbf028579b2815d5be5b4c36ef700f4f0a271e05ff997b7a01a29d` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |

### `captures/benign_plaintext`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_plaintext_pi_001.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pi_001.json) | 628 | `ffa37af2530c9992a9c9e39cedfbdfafd96ee3d88cf7d7881db494a4b7242ea4` | fresh SHA256 |
| [benign_plaintext_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pi_001.pcap) | 250925 | `ba146f7fc63cde1b0f3122d0cf2425604b8b788bd481f34a1695051180ba8d50` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_001.pcap) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_002.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_002.json) | 574 | `bdc8c2b1ce287452968b51ca6218285ccb477a8519a91fe706b1936d154adacc` | fresh SHA256 |
| [benign_plaintext_pico_002.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_002.pcap) | 54954 | `17c72ad24730548633ce31d272cc3f015a03e86965873fbe0b27d064f0b1a143` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_003.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_003.json) | 592 | `82a5105becf8c01df1513904d32eb0450e8ebfe6bd188f9d3e1ac14740aa4503` | fresh SHA256 |
| [benign_plaintext_pico_003.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_003.pcap) | 588 | `00afa48191b001969dc15925b6810aa11b91459e74cc22bf602441bacf1ad892` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_004.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_004.json) | 597 | `0654bce35d01e34831e81e2239af6b0fcbd725d74f293ccaeaf2f27cc9d7c5a1` | fresh SHA256 |
| [benign_plaintext_pico_004.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_004.pcap) | 11254 | `5a08442212db6ee9a60ddec69161d13c03f2d9e742ca4457f1e31f888853f362` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_005.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_005.json) | 596 | `3cd63dc06d00e24a533fb5da827d054416742942f125d6393a8d362233d3123d` | fresh SHA256 |
| [benign_plaintext_pico_005.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_005.pcap) | 8066 | `b203b8487106a19be4f6aa5366434a7982feb64ea47915e343e30cd7b7c71412` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_006.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_006.json) | 599 | `b964acc89a2606698d2ae965af077a7f0e74c4bcab67020f71d52b0f5b0025d4` | fresh SHA256 |
| [benign_plaintext_pico_006.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_006.pcap) | 10168 | `8094b32e8cbb2ac5c56baf119d82cd309bfaa919f3121ac0e06507235dfa3175` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_007.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_007.pcap) | 24 | `704e5e5b3234433c01fcfd1b20a306e77e985038120492dc53965c3edd38a4ea` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |
| [benign_plaintext_pico_008.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_008.json) | 617 | `9ce2f48a6dd7123bb1217a24a97eb0b2f72afbb0104e3ef893c53d9eb4484df0` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_plaintext/benign_plaintext_pico_008.pcap) | 105670 | `7bcd295adac83ed84ec3516bf1133ebc802572c2c0ad7bf7df94da9c6f4cd1a7` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |

### `captures/benign_pqc`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_pqc_pi_001.json](/home/vboxuser/Desktop/Quant_enc/captures/benign_pqc/benign_pqc_pi_001.json) | 594 | `32d387b54711501df539491ce22dcd0aede1f37b021fc3add59fd27619a3aea1` | fresh SHA256 |
| [benign_pqc_pi_001.pcap](/home/vboxuser/Desktop/Quant_enc/captures/benign_pqc/benign_pqc_pi_001.pcap) | 695862 | `070507b53d65ec93af1cb52151987d88bef54140b8e7d815303d1935fbfcb4fc` | rechecked: matches historical SHA256; prior: o5/artifacts_temporal/capture_audit.json |

### `cic_output_test`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_plaintext_pico_002.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/cic_output_test/benign_plaintext_pico_002.pcap_Flow.csv) | 54103 | `bcf5b69a1972a57dc5cd490b391dd1f89a870651f967ec09b83d1834fa8b52e9` | fresh SHA256 |

### `ctu13_scenario05_gUqE8j`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [README.md](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/README.md) | 3719 | `8da8e75e78fc7887cb5e152d332d328d86c514422d09fd152d84d2a808fd13ed` | fresh SHA256 |
| [extractor.SHA256SUMS](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/extractor.SHA256SUMS) | 2863 | `a4a9f625d5d9e88be3cf6903b83fa035390d3f9055c63e84bc5c4bd079850d0c` | fresh SHA256 |
| [prepare_ctu.py](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/prepare_ctu.py) | 5393 | `e47153f13009122741b093a043ea40709cfaee3ff89d95c1bf3b2090cc604e9a` | fresh SHA256 |
| [sources.txt](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/sources.txt) | 352 | `2a5a54bf71cd2937f0a8923674fafae6c999c2d9dbfba12229874ddbab0bc8fe` | fresh SHA256 |

### `ctu13_scenario05_gUqE8j/botnet_argus_check`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [features.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/botnet_argus_check/features.csv) | 252668 | `74fe64c64dcd3cbf37df904cd2f91578465a8a9aace68fb44ad6d5787aafdc30` | fresh SHA256 |
| [labels.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/botnet_argus_check/labels.csv) | 41 | `559d02aec376d318fd3f95a05fc8bbe3f711c5e1cd705656f6b8747313e85bfd` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/botnet_argus_check/summary.json) | 177 | `b8b3608f95f4dc21c0fae3bdc03fec0f9c80f874e375ce15949c2b8d35485868` | fresh SHA256 |

### `ctu13_scenario05_gUqE8j/botnet_full_payload`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [features.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/botnet_full_payload/features.csv) | 252668 | `74fe64c64dcd3cbf37df904cd2f91578465a8a9aace68fb44ad6d5787aafdc30` | rechecked: matches historical SHA256; prior: o5/frozen_eval___8e78mo/metrics.json |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/botnet_full_payload/summary.json) | 154 | `a3ae244e2d056305ab475b9d0eeb2a5a4da8ad067381f5d5bed3820a4150f0bc` | fresh SHA256 |

### `ctu13_scenario05_gUqE8j/flows`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [botnet-capture-20110815-fast-flux.pcap.log](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/flows/botnet-capture-20110815-fast-flux.pcap.log) | 129230 | `55ea8773b65d08cd85fb8c441656935a6c54dbf9ddd5b4cfa5466d48af7c2083` | fresh SHA256 |
| [botnet-capture-20110815-fast-flux.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/flows/botnet-capture-20110815-fast-flux.pcap_Flow.csv) | 904660 | `72b65d2a55dc17bae3b2eea20f5b82fa724db65df118b946c5e9b2ae1616e638` | fresh SHA256 |
| [capture20110815-2.truncated.pcap.log](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/flows/capture20110815-2.truncated.pcap.log) | 3679615 | `f124b845702bc38d30d6ee6e3d14d2dcfea24eb2f994d5f5da1f6b747d6c2f93` | fresh SHA256 |
| [capture20110815-2.truncated.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/flows/capture20110815-2.truncated.pcap_Flow.csv) | 62670641 | `unavailable` | file exists; SHA256 unavailable |

### `ctu13_scenario05_gUqE8j/inputs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [SHA256SUMS](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/SHA256SUMS) | 302 | `04b3708f54a0a071107b8068434d2f9d4c5eaceb25b71a58555ea6f404f8e692` | fresh SHA256 |
| [botnet-capture-20110815-fast-flux.pcap](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/botnet-capture-20110815-fast-flux.pcap) | 30941919 | `716f7c43df5df7dff5b14b0cbe4767ca85a656769864fa66b6eda59764316efc` | rechecked: matches historical SHA256; prior: ctu13_scenario05_gUqE8j/inputs/SHA256SUMS |
| [capture20110815-2.binetflow](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/capture20110815-2.binetflow) | 17766203 | `ef5c9ed6895d4ca5aec723449dae30054ccd1f6b091713a52ffcb681ff78a02c` | historical SHA256 reused; file exists, content not rehashed; prior: ctu13_scenario05_gUqE8j/inputs/SHA256SUMS |
| [capture20110815-2.truncated.pcap](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/capture20110815-2.truncated.pcap) | 389531260 | `bb1161656c4c0183ed57fd787ca216e56d67a3c5b186e8dac5a5b5774e29f251` | historical SHA256 reused; file exists, content not rehashed; prior: independent_scan_Ot0dw9mr/checked_hashes.sha256 (this CTU entry has no identified conflict) |
| [capture20110815-2.truncated.pcap.bz2](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/inputs/capture20110815-2.truncated.pcap.bz2) | 76934117 | `37dfc0b5b70cfe5678e839baf127c350387913debba30d7c1975b464f7a0ef95` | historical SHA256 reused; file exists, content not rehashed; prior: ctu13_scenario05_gUqE8j/inputs/SHA256SUMS |

### `ctu13_scenario05_gUqE8j/mixed_header_only`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [features.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/mixed_header_only/features.csv) | 15493793 | `c3ec62f7b3013be91ed4c6f337d812ebc8c7d944d0b360cb597f7fe128b53dd6` | historical SHA256 reused; file exists, content not rehashed; prior: o5/frozen_eval___8e78mo/metrics.json |
| [labels.csv](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/mixed_header_only/labels.csv) | 143802 | `9cdba32e91e24c7462d5d3761ec701aeecf3ec8dfd334d1114a4f9552bf5de56` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/ctu13_scenario05_gUqE8j/mixed_header_only/summary.json) | 248 | `1bd8de8919d993d9419f55dddfaec5b35b6bd12791179f33389e6f83e798ad19` | fresh SHA256 |

### `extracted_final`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_dos_pi_002.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/extracted_final/attack_dos_pi_002.pcap_Flow.csv) | 82947131 | `unavailable` | file exists; SHA256 unavailable |
| [attack_portscan_pi_009.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/extracted_final/attack_portscan_pi_009.pcap_Flow.csv) | 1101580 | `15b8c388999e0d3bcecc113783fe7a8fc56cbc52a8d266e34e8f7b644202eca5` | fresh SHA256 |
| [benign_plaintext_pi_001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/extracted_final/benign_plaintext_pi_001.pcap_Flow.csv) | 281384 | `8d1019b9877632f34f5258d95d49d433a583b543118b7c227c5f318e23aa60c5` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/extracted_final/benign_plaintext_pico_008.pcap_Flow.csv) | 136469 | `f723b0080683f0b3effaa14adf89b936a99e5f0e5f2d78a832337edb93cf1e72` | fresh SHA256 |
| [benign_pqc_pi_001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/extracted_final/benign_pqc_pi_001.pcap_Flow.csv) | 148328 | `114cf11096a9a9db0a614867dfe9e7ce8bd0dc764c6d8eeb352166caa363d149` | fresh SHA256 |

### `extracted_test`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_plaintext_pico_002_flows.csv](/home/vboxuser/Desktop/Quant_enc/extracted_test/benign_plaintext_pico_002_flows.csv) | 54103 | `bcf5b69a1972a57dc5cd490b391dd1f89a870651f967ec09b83d1834fa8b52e9` | fresh SHA256 |

### `insdn`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [Normal_data.csv](/home/vboxuser/Desktop/Quant_enc/insdn/Normal_data.csv) | 33608939 | `unavailable` | file exists; SHA256 unavailable |
| [OVS.csv](/home/vboxuser/Desktop/Quant_enc/insdn/OVS.csv) | 55312637 | `unavailable` | file exists; SHA256 unavailable |
| [metasploitable-2.csv](/home/vboxuser/Desktop/Quant_enc/insdn/metasploitable-2.csv) | 52789315 | `unavailable` | file exists; SHA256 unavailable |

### `logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/logs/debug) | 2901 | `b933a53ccd97afc69beda68794b49fd70fa625186de182f94a755e5b73e5dc81` | fresh SHA256 |
| [debug-2026-11-15.log](/home/vboxuser/Desktop/Quant_enc/logs/debug-2026-11-15.log) | 1004148273 | `unavailable` | file exists; SHA256 unavailable |
| [debug-2026-11-25.log](/home/vboxuser/Desktop/Quant_enc/logs/debug-2026-11-25.log) | 1064957 | `dd50092303344e979efcd6ca79999093db8fae2d3804fc4f590d68d05d718435` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/logs/info.log) | 923609 | `1607897cdab347e65171b554a674fa1246e7fef50ba92ece448298abfbb5c0d1` | fresh SHA256 |

### `lstm_pilot`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/REPORT.md) | 4429 | `67d7921d587bd30a50e665985255700f411c58cb0b8078480b71c914cb205832` | fresh SHA256 |
| [capture_transfer.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/capture_transfer.json) | 55 | `a515a050d1e1c5ee76a0e7bef1defd4ffa7a62783811e59130feb4e822150296` | fresh SHA256 |
| [compare.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/compare.py) | 1440 | `f5cae82c1c8016c06f1b8b18c4bd92092a821ef7b7b33e2f7786d368dded2d5c` | fresh SHA256 |
| [compare_frozen.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/compare_frozen.py) | 13840 | `33e2f158eb5ea7e5fb75a010c34f841935ebe8f935e0b46530c933438624010e` | fresh SHA256 |
| [dependencies.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/dependencies.log) | 745 | `bc564a48cc958c40af1eaad0ffcef8202bbc9ae4d2ba5522c7c5a6d9296bf311` | fresh SHA256 |
| [deploy_runtime.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/deploy_runtime.py) | 1549 | `d11e53bc03faf7ae57ffe841bd37b70c2f707126eb19928206abbdf99656ffd9` | fresh SHA256 |
| [download_cpu.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/download_cpu.log) | 213 | `85a1e5071e252ac3c79756f9c2e390af031e1e68d5aa95f42f36e12ca5d21fa9` | fresh SHA256 |
| [download_cpu.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/download_cpu.py) | 1994 | `8cdff5263de2049049cf2efe9f8a430676aede928f1fd543cf419fdd9e7ee521` | fresh SHA256 |
| [live.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live.py) | 6515 | `8412f269bc803d0e341fe711528b715ff5288b56645c20f7a85df7a876ca2889` | fresh SHA256 |
| [live_results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_results.json) | 2126 | `fe066e85a8fdf16784591874ea558a620b4dc6d06e359a0527fbe5e09ee8a064` | fresh SHA256 |
| [parity.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/parity.json) | 658 | `646834cbea222eb23a620d55bd94d03aa982a896fa26a847826fd9f801f647fc` | fresh SHA256 |
| [pi_dependencies.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/pi_dependencies.log) | 2984 | `534165f4a3086db2185516bc26e1a6598fbc7a382a21dfb3936c4540b587aaf0` | fresh SHA256 |
| [pi_replay.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/pi_replay.log) | 3353 | `fb6215193003c1d38d4ca1c31052bdb89b5debf08e3ca8f5542b2a009b2a0e64` | fresh SHA256 |
| [preflight.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight.py) | 2940 | `28ee9037ca91ce01bb40c6dff7969e30d2032bedfee60c5ba33acd6e33fca3f0` | fresh SHA256 |
| [replay.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/replay.py) | 3699 | `0333439a275316b6e4fb7bf42907c0ea4ed1eb2f3834ba650adef6a360b743d7` | fresh SHA256 |
| [report.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/report.py) | 9539 | `30e01da9b751da290241868cc5cc244ceff93c2f5bfb9c895f949f8b9d5e0326` | fresh SHA256 |
| [runtime_transfer.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/runtime_transfer.log) | 143443 | `e4ec6905514fe32046a2b742e4ec3e0fadd9d957b3e9c4dd6d6db7d86098c1fe` | fresh SHA256 |
| [stream_worker.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/stream_worker.py) | 3619 | `0b8934933e570c70d4d763298db54a882a89fb5cb80dc0443086b200ed470a32` | fresh SHA256 |
| [telemetry.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/telemetry.py) | 3090 | `5c1ed05440b37353c2087aa9e8d2ddcfa99dc744ff7371d296b974829d026039` | fresh SHA256 |
| [torch_install.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/torch_install.log) | 6291 | `1e4ea1f1a89ea60b2bb36b8356c32fc8e56e3d92bd51ce133f5d8dc7babffc8c` | fresh SHA256 |
| [torch_local_install.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/torch_local_install.log) | 163 | `bc4d6d1293dd783d29dca2852c2891bfad06d31cf8ac401d6370a61ac504ca9e` | fresh SHA256 |
| [torch_retry.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/torch_retry.log) | 151 | `a6dfba3799d9f2f4129b85ad1689a50dba096914a5eef73aae38f4b02475b944` | fresh SHA256 |
| [verify_inputs.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/verify_inputs.py) | 2082 | `62c562cc4618a471d1c8d204d0185ce43e0a9331be8d63c977f57f24e0dc1f2e` | fresh SHA256 |
| [vm_original_parity.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/vm_original_parity.json) | 309 | `6b15c4e7a4a3b981c388735f0afcdcf8321289bc575b6e6b5f373cdd2f1d7fe9` | fresh SHA256 |
| [vm_replay.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/vm_replay.log) | 1379 | `424f65768cf76f042661231b796295bd13ca45dbd9d70f71a3911eacfadbcbaa` | fresh SHA256 |

### `lstm_pilot/artifact_check_h9tmxcj0`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [inventory.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/artifact_check_h9tmxcj0/inventory.json) | 721 | `29aaafe66a46ee6566d859abd395dee9a994a61c67518d5c38b46d9a76349e0c` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [comparison.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/comparison.log) | 1920 | `ad61045018cf436d35b0058b4149d9cb43fcfcc4877148e6daa2d3dcd8ed2809` | fresh SHA256 |
| [comparison.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/comparison.md) | 1392 | `c5f7157b6672ca903c2d6a07717b1c3cfc348f90ff9817715578bcc295e884d5` | fresh SHA256 |
| [results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/results.json) | 6672 | `8cd9f7dc8856701197a8246b6d2a555da3e8806de15ae20c60818353b2cd6e2b` | fresh SHA256 |
| [scan_provenance.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan_provenance.json) | 2533 | `3c789b353dc03477b51215ae6bc36b7d11cb5d4d27cde67f596bbd669d1c4ab8` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [CNN.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/CNN.json) | 1569 | `acaa05532e2d300fe79833e5f28a287a2a04cbd1029875383ce766ee8163fcaa` | fresh SHA256 |
| [CNN.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/CNN.npz) | 2639 | `47b7cc5a896788a2903258b284166114b919dcf0cfd3a911a337f1aff93dfc31` | fresh SHA256 |
| [GRU.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/GRU.json) | 1569 | `acaa05532e2d300fe79833e5f28a287a2a04cbd1029875383ce766ee8163fcaa` | fresh SHA256 |
| [GRU.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/GRU.npz) | 2664 | `06a1f8993494001a3094567d2f0534ae652d2bf175c45600203f24e4bbf33c45` | fresh SHA256 |
| [LSTM.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/LSTM.json) | 1569 | `acaa05532e2d300fe79833e5f28a287a2a04cbd1029875383ce766ee8163fcaa` | fresh SHA256 |
| [LSTM.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/LSTM.npz) | 2665 | `bdd2675e2d4b88e5263ce75d957cf41368e7f103af603881c07c676bbf4897db` | fresh SHA256 |
| [comparison.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/comparison.json) | 2256 | `2857a4ffcc0af3c6c365fd8cf35bff10454df54381fd448fee9b67ff3f0f58ea` | fresh SHA256 |
| [rf_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [rf_windows.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_windows.jsonl) | 1233 | `379c3dcc545355fbbc6ec5dccc5ce473c4f479197689386afd96586bce7f3c22` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/extractor.log) | 23 | `32d9d05034aac59734bac63b0a9b9d3334ad9e3bec2aa63e1314cb4aba9585a7` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/features.csv) | 1228 | `5aa3aa09f6f10850e805ff6661967ae6b54ffcec048458a9014f3e6e0a83cbfe` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/flows.csv) | 4814 | `84f1b0b23b9ee40b24b3296937af5dc37c173ed9ad7c37964ed5033bf3dfd275` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/input.pcap) | 9890 | `fd75b7f94f0476e9a5d123740b8ceacf7128b220d5358aedee0b7b647aa8feee` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000001/result.json) | 5616 | `dcf360ae60876611a7a70a9172dc5b4997bcc5ae36097e075926038464b4c16f` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/extractor.log) | 23 | `1a535873c8128c9d78b7d3c799b00b40152a9bb59177c00db08decafb87b2471` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/features.csv) | 954 | `ee4d355e391b178e6526eaa26c7f304805a32de7260fc64443ebdd1b77b18e96` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/flows.csv) | 3823 | `7fcbde3cb0de3ca9a48c40fe7e32d5be0a23a4b47c3376039ab74ab869e020d3` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/input.pcap) | 7226 | `6379ba3317928761a7bf59b96612578660152ef4218b853c1d90e4b1952958d6` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000002/result.json) | 4565 | `1ceb32627bbeb5c50d1f37e67c4fbecd4c9dcacbbac4e15aa4b043706be3170f` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/extractor.log) | 96 | `b2fd61795f886caea2195990c594c3a7dd91d59e0bf4e5bfed44be163dd5642b` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/features.csv) | 1327 | `7767d4265678a9e75c33a232863183b73ae5b5c76829061ea07cf12c7919bf3f` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/flows.csv) | 5199 | `940fd2cb8d3611205fede8c27deeb663aa678c2cb4b6a3f76c5c266b4c804175` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/input.pcap) | 8566 | `59fa694c73d2bc3e62acd9267c5d9bb09f850c1722a20450487338498f43bb40` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000003/result.json) | 6080 | `aff97c0adad07fb3c98281a6f49cd5886599e279f4aa734cb8bc7719cebd4d08` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/extractor.log) | 23 | `864688c62bd4e75e146d5df1c832b2708784bed73dc0418da2f2cb38141483b6` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/features.csv) | 913 | `b2f909170bdbaa7a8c51d4354e44dbcab714b1c0523f545c1d795bfefeb21f01` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/flows.csv) | 3730 | `f6341d7fcdcbc6a4fb16bd55c6513ce4e9cd7b6d102cd178e0f55f6003a2709c` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/input.pcap) | 7144 | `ac742aefe9f4ccb7a039591f043f6a9a8f3fe09d7dfaeb53cafaf43aa53d05d2` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000004/result.json) | 4471 | `47a70f983533281ad34a898c2fb4d455f77cb125955a753a942adaadc9fc4ec5` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/extractor.log) | 96 | `c24114f7efd579d3fa5065b991d293c779df5f9c489f579fd6af6d6733b62973` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/features.csv) | 1040 | `00b0eb532944173bb100303fc71a0f24f08ee6255231181a97b7db341dfc1614` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/flows.csv) | 4186 | `62bb0cce0fee112f3b738ab35ba58381df038c52c63ee086113b14977eea4204` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/input.pcap) | 2732 | `240b43da9d6e24dcfbe458a80a2f96e1fc35e3d2007457ce13bc51c8d69b976f` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/benign/rf_batches/batch_000005/result.json) | 4972 | `56bc32e312f38dbad2bc51c5c4cf40cecc776beb65469478cbe017d120659613` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/scan`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [CNN.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/CNN.json) | 10777 | `984e45dc4d0e2bcfa854aa2afbe14fbbdbc5d67c71e697512648060db29b116e` | fresh SHA256 |
| [CNN.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/CNN.npz) | 9519 | `c0904613981a996d186e3c9b38a255a0b749b3f4327767a5997fafa8758d487b` | fresh SHA256 |
| [GRU.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/GRU.json) | 10297 | `7c8a137839fd31e8c491108149852d5845d61a39dc63f90724a2866225e9d9df` | fresh SHA256 |
| [GRU.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/GRU.npz) | 9512 | `34af110abd9d9be4a51c9b90772fceee3802271d9e35e3b8a764bd6b9689d7ea` | fresh SHA256 |
| [LSTM.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/LSTM.json) | 10742 | `27335eb2f397c2722674db8bcfe3cd40f52b05cace23536751181543507ea4ec` | fresh SHA256 |
| [LSTM.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/LSTM.npz) | 9437 | `9f63a8f23b5f50eb55ddeac4c6b12b330cf55eb48358d79d1c00e0afb2829907` | fresh SHA256 |
| [comparison.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/comparison.json) | 2464 | `2fcb7e939accc6cb5fe2e587bf3872ce1e61331b4906396abefd7833d6911627` | fresh SHA256 |
| [rf_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [rf_windows.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_windows.jsonl) | 687 | `76366b1a198b33166bd51eda5e3b9e76309ed378453490f927ae14f40214906b` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/extractor.log) | 27 | `1f318d989a11ee4eb50b36fb748839e1211c56e8c5f1269b1af51b2f87d1e91a` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/features.csv) | 1450 | `bdb644292ccc42cd84e5f3f263cf2353917867ce589673ed1547a8ffafe0b124` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/flows.csv) | 6284 | `e5e0439cdf85e36d13ed6aa3b004b024540a9b4c057c52c3411dafa2441bd1ef` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/input.pcap) | 83548 | `b2a49d0d5ef2d2dc1ddb5d1cebbd6b854dc68f8b495562adff29bb0078f4d2fc` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000001/result.json) | 7345 | `b96252e03d60dfe7e6f0ea9632772b85f872afaec559b8ac9d7c8324e96c2f98` | fresh SHA256 |

### `lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/extractor.log) | 27 | `63633a9f2b8da0a1d3e8fd1e2a1405c6d4f10aee98b48cc4db2307800f217056` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/features.csv) | 1349 | `96a2970036122b98c2c2777c3cdf75048606c22b94f7ec7780125d4082a62817` | fresh SHA256 |
| [flows.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/flows.csv) | 5882 | `4c9edacdac35eed85915357f553ef428c0f460eaec894fc934b11baa6d59bc34` | fresh SHA256 |
| [input.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/input.pcap) | 77924 | `3b948ea960305066e847aa5792f5f9534c13cc14de27351e54f9f053627944a5` | fresh SHA256 |
| [result.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/frozen_compare_oKbgepH5/scan/rf_batches/batch_000002/result.json) | 6907 | `bc2a95258442e9607063980acd5204a7f9986011887b66d2cf226e6ed7ecbc95` | fresh SHA256 |

### `lstm_pilot/goals_2_3_1_0meqsw5u`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [CONSOLIDATED_REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/CONSOLIDATED_REPORT.md) | 39360 | `0152e152b3ee3d85b867232be9d1962a6f2ae9be907b5c242645b82b6511bd3c` | fresh SHA256 |
| [alert_window_packets.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/alert_window_packets.csv) | 4681 | `d3452cd2069761e1f6f86e9120fbe2da0707db3eb362235e9245c3d7fdf3b219` | fresh SHA256 |
| [archival_delivery_checks.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/archival_delivery_checks.json) | 12189 | `15f66397b82e7d4b93b94025fa58780ddbad0b23d18e6c83cdb85e71c3dd30ec` | fresh SHA256 |
| [archival_replay_timing.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/archival_replay_timing.json) | 568 | `744f3f14b227b1bf08c446be9836eb6d3e57271306d88cdb43b4153afab752b8` | fresh SHA256 |
| [attribute.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/attribute.py) | 9019 | `ffae845c5b1aa0ed1370387b4140a8e48a57a362a89b37c53f5b70b0444db319` | fresh SHA256 |
| [attribution.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/attribution.json) | 4667 | `1515917007772badd6ccd38305a029f6956e0655ef80080aa90f620e45e3edd1` | fresh SHA256 |
| [attribution_table.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/attribution_table.md) | 854 | `ae5b54dd27c08eb575536a08f014fe0c109f3dc0504c1e6c5c4c675cbea641af` | fresh SHA256 |
| [candidate_rule_coverage.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/candidate_rule_coverage.csv) | 4785 | `5c4e28de818301488c83cd378e746297bf172fcf7ce56ebb7df215296b6855e1` | fresh SHA256 |
| [candidate_rule_parent_coverage.csv](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/candidate_rule_parent_coverage.csv) | 5630 | `5a132abfb1ae03a4c0e76e3083336ebdce3dfbff70e7ae8752e9f2dcbe73ecc2` | fresh SHA256 |
| [consolidate.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/consolidate.py) | 53614 | `e0a2ca850ab69d8a678ec09b58e719e4d15b55477f4462503fbd75dc04443ce1` | fresh SHA256 |
| [goal3_preflight.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/goal3_preflight.json) | 2536 | `41d296e2fa73b1b2e2f8470f6c9cf91892b93ace10cb813d0f7dfc816cf03140` | fresh SHA256 |
| [parent_coverage.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/parent_coverage.json) | 2096 | `091ed22032998e58366870501d47798ef393daf188c14432d524309a4e18602b` | fresh SHA256 |
| [parent_coverage.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/parent_coverage.py) | 3847 | `ded3eb5dcb04f7c277eb1a60c7ff2cbe94218ea314c23f94ae7eaa76a5154e05` | fresh SHA256 |
| [run_context.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/run_context.json) | 495 | `9be2c69050c78cd37ffdb79a169adaebe4cbaa00ba370b41d6ac8a69db576a82` | fresh SHA256 |

### `lstm_pilot/independent_scan_Ot0dw9mr`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [api_download.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/api_download.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [capture_download.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/capture_download.log) | 266 | `5b3d48a2018ce179e297fe668cc5ab024405fea3506353aa96dcc07d851023fe` | fresh SHA256 |
| [checked_hashes.sha256](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/checked_hashes.sha256) | 448 | `0ac1a0fb5375f920adefb233a8cfe6f02cd1ad16a10f1ae479fc93e2323490c2` | fresh SHA256 |
| [decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/decisions.jsonl) | 70608 | `e6f98cbfdf1aba4d4b341cc03982751a81a436e947931e1e6bb9dfff505af7eb` | fresh SHA256 |
| [download.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/download.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [extract.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/extract.log) | 92 | `5a76a95676097f9616c7fb1c2025c6dcacc36eab192fc24dc645dd8edbc0eed0` | fresh SHA256 |
| [nmap.api.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.api.pcapng) | 4038868 | `1f41e64bfb3fadecc2a97c24a71ba2a3ccc1f0e2397bca144a14da32c93a580e` | fresh SHA256 |
| [nmap.blob.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.blob.json) | 827412 | `15b43853f83f5f692c48f71d238e50425e015c974c330630f22526784ac255a6` | fresh SHA256 |
| [nmap.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.pcapng) | 4038868 | `1f41e64bfb3fadecc2a97c24a71ba2a3ccc1f0e2397bca144a14da32c93a580e` | fresh SHA256 |
| [nmap.prefix.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.prefix.pcapng) | 1400000 | `54fbf33212552167c6dc20f0344f843046e740b3db5678e4498e0a5b915b25b5` | fresh SHA256 |
| [nmap.publisher.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.publisher.json) | 936 | `a23ae34dfc627175c1a7a242cee4515faba4b4c944184fbe293bf521246bbf79` | fresh SHA256 |
| [nmap.verified.pcapng](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/nmap.verified.pcapng) | 4038868 | `1f41e64bfb3fadecc2a97c24a71ba2a3ccc1f0e2397bca144a14da32c93a580e` | rechecked: matches historical SHA256; prior: scan provenance; rechecked this run |
| [packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/packets.jsonl) | 364792 | `31eb2666da1eaeb7ee288b5a2e174916537ba7f8c2f67590253e9fd2a19656fd` | fresh SHA256 |
| [pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [prefix_download.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/prefix_download.log) | 35 | `135e447dce981ac433efde37dddf743f170a0efa173803326892b37b30e1f855` | fresh SHA256 |
| [probing.zip](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/probing.zip) | 2664685 | `60e910684e39e1a5f8db4b7f8b73c8b64de172f68d4a756cfebd1d3aef20afc6` | fresh SHA256 |
| [provenance.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/provenance.json) | 2533 | `3c789b353dc03477b51215ae6bc36b7d11cb5d4d27cde67f596bbd669d1c4ab8` | fresh SHA256 |
| [ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/ready.json) | 177 | `d878203914a9ff4d9745d5cafc0c009118e9c5119c4bbe97c58fdc6676c0449b` | fresh SHA256 |
| [remote_worker.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/remote_worker.txt) | 50 | `dff2e870ddc9bfa88d7088290bfcd5147eadc50164dd26512c7f1a134342b2a3` | fresh SHA256 |
| [replay.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/replay.log) | 658 | `39bfd929942acf3e573fa26c92d78ce13fa14378bed3bbca9f0ad4e1854426d4` | fresh SHA256 |
| [replay_session.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/replay_session.py) | 6049 | `839502c6d0056baa4f1b1c23d9cc1a5312e2bc28ec61d0116ca9eac7a6ca5c63` | fresh SHA256 |
| [results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/results.json) | 658 | `39bfd929942acf3e573fa26c92d78ce13fa14378bed3bbca9f0ad4e1854426d4` | fresh SHA256 |
| [schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/schedule.jsonl) | 11563 | `f229654b43cd199e9f60dc2360073cafabf2346a6296ca4cc6925e62bea8aa9c` | fresh SHA256 |
| [syn_pair.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/syn_pair.pcap) | 320060 | `74e6fcd67e6593d41fe86731412d74e742821a779e591ce64a4e0d01b2e7916a` | rechecked: matches historical SHA256; prior: scan provenance; rechecked this run |
| [syn_session.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/syn_session.pcap) | 241932 | `52a554a5f90934039d2990d66dc03416184a4d91bf2efa2e6504dee0c088b477` | rechecked: matches historical SHA256; prior: scan provenance; rechecked this run |

### `lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/decisions.jsonl) | 16969 | `d769291a08ad2c2ed868f631a647a484ecb557ccf734686880e92c0fd322cb5b` | fresh SHA256 |
| [packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/packets.jsonl) | 482965 | `2dde4533fc6191f342418379ed62d14ccc0eb86997685a3bb74924c93da2848f` | fresh SHA256 |
| [pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [provenance.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/provenance.json) | 2146 | `896901d72f2915cb2e5784119c36caca1ed2b76ce52ba26d1f9ffd25c64b4344` | fresh SHA256 |
| [ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/ready.json) | 177 | `c2dcc4faca8e3753be02d98a53cacaba69236128fe20c5729c0faf3aea772cd1` | fresh SHA256 |
| [replay.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/replay.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [schedule.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/independent_scan_Ot0dw9mr/full_pair_aborted/schedule.jsonl) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |

### `lstm_pilot/inputs_5g_m_bqh`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap.npy](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/inputs_5g_m_bqh/attack_portscan_pi_009.pcap.npy) | 189568 | `ecbeb9b97b1d3f18e8b20917795a770f485cbe4aa3fc9eb491d5919f006f9bba` | fresh SHA256 |
| [benign_pqc_pi_001.pcap.npy](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/inputs_5g_m_bqh/benign_pqc_pi_001.pcap.npy) | 85120 | `8ec7ee37d105d146e7f29a98c83d09ec10c7735ad4e2b25cd50fba00b56ed06f` | fresh SHA256 |
| [report.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/inputs_5g_m_bqh/report.json) | 888 | `0c33733b69ae7803eaa67927abec336c3607745eb7c7c81911886bb00ee589b1` | fresh SHA256 |

### `lstm_pilot/live_plaintext_qmecuund`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/capture.log) | 175 | `d87459fb8832d0961829bad9fcd00ac2d6d193af2cf2211ccbc2a2e4f9055dba` | fresh SHA256 |
| [decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/decisions.jsonl) | 12433 | `94f8b6bdedf9d2eff076b464277c3b7f5f4beda4c4103c7b4f85682e656fd450` | fresh SHA256 |
| [pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/ready.json) | 177 | `54abdd11cae8d18422c0fe371acb2ccdbdb6a235d8bd225de5ff8533274b2c88` | fresh SHA256 |
| [receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/receiver.log) | 6942 | `6d432fa10a3730e8c8696f149afd5a2ed20b2ada6f3b4ecadf7e950b94adb269` | fresh SHA256 |
| [sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/sender.log) | 13494 | `2d4de827ab3306541dae0ebf15c9b8a4ad6d327d8eb8ce4b84777869bfe44113` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/summary.json) | 235 | `a42034eee3456888b806b4c9168e7f178203de6738cb430d854cc623e971d9d7` | fresh SHA256 |
| [traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/traffic.pcap) | 24078 | `20f2881c1392da8e3fd877fb4c5a3c1d51e0bdbde2d94f900a869d38906e2a76` | fresh SHA256 |

### `lstm_pilot/live_plaintext_qmecuund/offline`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [report.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/offline/report.json) | 885 | `830dad0d7b79456f46d0b415db7a17ec42688caa4404d5cb515420fa62b61caf` | fresh SHA256 |
| [traffic.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_plaintext_qmecuund/offline/traffic.pcap.npz) | 1954 | `4dd1cca0a63d5a95b90b1cbc6ae34e660f8a882179e8b88f429803414c4f8312` | fresh SHA256 |

### `lstm_pilot/live_pqc_5uryyepa`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/capture.log) | 175 | `fbb575a6de2f2c59ec27f436b8f98525e5dff80e32720c91c94c6e712ed0d9e8` | fresh SHA256 |
| [decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/decisions.jsonl) | 12432 | `0f52ca4bfde5a118a1a0670a721d281a6f233e3b68fa06ab5b1018062f81d334` | fresh SHA256 |
| [pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/ready.json) | 177 | `95878a42247220dbc6faaae1e5d160f327c920b370d957b513f73f3e660fefd8` | fresh SHA256 |
| [receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/receiver.log) | 7576 | `cb46ebe6672496f0a3102d764c4daca8fca5fc450edaa6398a7eb11a760be6ec` | fresh SHA256 |
| [sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/sender.log) | 14130 | `a26e84f90e640f8988a8a874154caacb1945c874db89ab97e90e50809c61eb32` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/summary.json) | 224 | `ab01bdb63487060738585ab3facbf693d9e23bf78f764413f6fbf699e17938a8` | fresh SHA256 |
| [traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/traffic.pcap) | 31462 | `5cbfcefbf226f02412b637f3df01798c3d58ae645013d69b19731fcd26ab9d0d` | fresh SHA256 |

### `lstm_pilot/live_pqc_5uryyepa/offline`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [report.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/offline/report.json) | 887 | `939aa67e1f9427921aad850cb451f16947446a812e9d29d24fd10f2c6b8c8796` | fresh SHA256 |
| [traffic.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_5uryyepa/offline/traffic.pcap.npz) | 2006 | `21660d5bfaef524edd8d219675c677c748a3df87e33bd06d986db98a019f58c1` | fresh SHA256 |

### `lstm_pilot/live_pqc_health_8s_bl1lg`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [capture.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/capture.log) | 175 | `981ddc866aa0994545fa728bf5b45c69754af0bdadfd4c157536e9bec03e42bb` | fresh SHA256 |
| [decisions.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/decisions.jsonl) | 16046 | `693bce660521e5a7075585f0ecf3c543f99680e80c57a23cc0dfc806a5ca5df7` | fresh SHA256 |
| [detection_only.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/detection_only.json) | 104 | `89c53f2acafffbe6ca12f7b3825d7b328cb54f1ec3e410832fd1184577531f1b` | fresh SHA256 |
| [health.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/health.log) | 2852 | `e99e845bbb129b2dfb6932b36cbf78a90656072a049948757f1b8b802249aeff` | fresh SHA256 |
| [packets.jsonl](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/packets.jsonl) | 82880 | `727d6091a1b34a7ed77322dfae94ec23b5843a72a48ba757a2a7a285d52fddf4` | fresh SHA256 |
| [pi_stderr.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/pi_stderr.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [ready.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/ready.json) | 176 | `527edd034a2c8d620f64cc8350ba328f8709c32cd7cb5cd44b8654969bfbe01c` | fresh SHA256 |
| [receiver.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/receiver.log) | 7576 | `e6162d334e5e4df83363aa570cc7616680f8c6165ccdc7c5f3b848a4d2374a61` | fresh SHA256 |
| [results.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/results.json) | 2530 | `88285a6b2a0069d1a1bfdab3343277c4ac6ca911b50eb989542f05ae4d101caf` | fresh SHA256 |
| [scan_provenance.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/scan_provenance.json) | 2574 | `7a8d32c44f060187544ed8a16b20b5bb04647f4f61a6b3e700d849689c0f3eac` | fresh SHA256 |
| [sender.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/sender.log) | 14130 | `f2d42cf2245975d789fc38e9a4aec80cacd23fd3923be796862dc4530660321c` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/summary.json) | 239 | `016bc2411691d4ed91af864743e9f5d8f7f26774e7cf980b9fbf8b05013da8a2` | fresh SHA256 |
| [traffic.pcap](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/live_pqc_health_8s_bl1lg/traffic.pcap) | 36262 | `5f64972c5bf8b7eabe5b544a30bb075b2d2bc0a5c2ca2e98a8ea2f574a32452d` | rechecked: matches historical SHA256; prior: lstm_pilot/frozen_compare_oKbgepH5/results.json |

### `lstm_pilot/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/logs/debug) | 2368 | `531368a4541d67db1464d246b6a9c81b77b0726c887f243b832b1a478654d91c` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/logs/info.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |

### `lstm_pilot/pi_replay`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/pi_replay/attack_portscan_pi_009.pcap.npz) | 14563 | `7538864c8447003b3197aec05623eda812e0a6b4ea0d751cc1752706d6f4d7e5` | fresh SHA256 |
| [benign_pqc_pi_001.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/pi_replay/benign_pqc_pi_001.pcap.npz) | 13337 | `de449fcf53070c7df5695c5126660346590de3f817d21dbc4630692c4d872b2a` | fresh SHA256 |
| [report.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/pi_replay/report.json) | 1373 | `4e6a957732f667aba0f62400646dcf1d857a8306efd3fca2e83cdb79f6fd5014` | fresh SHA256 |

### `lstm_pilot/preflight_pzoukbq2`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [REPORT.md](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight_pzoukbq2/REPORT.md) | 3901 | `ae6beb4fa46d2661afb0daeae5b93fcfcf5d86ff69d454d30f63c808968dedd2` | fresh SHA256 |
| [inventory.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight_pzoukbq2/inventory.json) | 1598 | `20d915adaed2e86013aeaecc25a0e05138e943ac1ac60a772c068eb31c3ba968` | fresh SHA256 |
| [pi_inventory.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight_pzoukbq2/pi_inventory.txt) | 341 | `846cabd5cc28399ac22016035ce0739c22a334c603f1557b03a79431c170dd75` | fresh SHA256 |
| [vm_search.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight_pzoukbq2/vm_search.txt) | 511 | `aa4f59e69e812d3e32e6bc94a42f882ec3d82d4e1bda766246a91aa49365d9f4` | fresh SHA256 |
| [vm_search_errors.txt](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/preflight_pzoukbq2/vm_search_errors.txt) | 1884 | `9450ac0fc78c4578c1473e10ac4eff4c24c29493879f75e13dcb81092bb609ce` | fresh SHA256 |

### `lstm_pilot/vm_replay`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/vm_replay/attack_portscan_pi_009.pcap.npz) | 14561 | `40e616c097c0ab890e7b471083ebfd9d46311a369e73a3a1fbb41550890e1405` | fresh SHA256 |
| [benign_pqc_pi_001.pcap.npz](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/vm_replay/benign_pqc_pi_001.pcap.npz) | 13335 | `e8726facaeb252fbe1641b385efe9012ec7a3a3318dd312ae8cbdcb91efac73e` | fresh SHA256 |
| [report.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/vm_replay/report.json) | 1378 | `ab4d7310efe8ec55734015b9a20e565f7b91855e578da86934cebfd33e7e61bc` | fresh SHA256 |

### `o5`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [evaluate_frozen.py](/home/vboxuser/Desktop/Quant_enc/o5/evaluate_frozen.py) | 6038 | `59d400495a7555e57b54c4b9c3686459aea9ba632a94ea343b18d469fef0c513` | fresh SHA256 |
| [requirements-lock.txt](/home/vboxuser/Desktop/Quant_enc/o5/requirements-lock.txt) | 478 | `fc65cc2555f8dc49a2e9f2b165628636681ef29c8b75aee1e5e1b3792c325689` | fresh SHA256 |
| [train_temporal.py](/home/vboxuser/Desktop/Quant_enc/o5/train_temporal.py) | 10780 | `8fb7e36945febe8c3baa422e607fa3dd9bea7f538b5725cef23980d8670391e3` | rechecked: matches historical SHA256; prior: temporal protocol and frozen comparison |

### `o5/artifacts/binary`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [best_model.joblib](/home/vboxuser/Desktop/Quant_enc/o5/artifacts/binary/best_model.joblib) | 1388754 | `b9ce050cef5abdab024fe049a35f9bc485506ddccfe36d61192b0f731f9312bb` | rechecked: matches historical SHA256; prior: lstm_pilot/frozen_compare_oKbgepH5/results.json |
| [model_schema.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts/binary/model_schema.json) | 2432 | `1722a26010e11e03e34793450675ff67e44240c224ef09d00469a07dfeea6fb8` | fresh SHA256 |
| [selection.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts/binary/selection.json) | 412 | `b1fe5bde67a659c1c22ec5d326d1eb21ae310e474fb870958ba8575b5faec944` | fresh SHA256 |

### `o5/artifacts_temporal`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [REPORT.md](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/REPORT.md) | 5112 | `185cf2f638919597cef60b208378f8deb9512f203309dcceeee06573b6ccd244` | fresh SHA256 |
| [capture_audit.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/capture_audit.json) | 5067 | `1e6a19ed14d333e4cded8487d0d836f02daf4ecd1f1b54c83a6e3f1b65a34b04` | fresh SHA256 |
| [completion.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/completion.json) | 72 | `c6f48712372c0168b955e63a06cd0e25ae5700e1a2366fdcf1386eaf7e7888a0` | fresh SHA256 |
| [data_summary.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/data_summary.json) | 477 | `8b31a8d0ec5dc73043594f919f5de6519155e85945f61e691fafcd09e804ff8f` | fresh SHA256 |
| [protocol.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/protocol.json) | 771 | `dcdd44417ddd8272dff1343f3026a862cb0320dd7725314a9f61068e49c303c2` | fresh SHA256 |
| [results.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/results.json) | 492 | `d9d6acba46113ab9b8991809e56ae8e09c5666e97e29ad5488e3a48ac9a2a03d` | fresh SHA256 |
| [sequences.npz](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/sequences.npz) | 2115100 | `9a1cc9826f8fa4973925484dde2e04c5d22df422b85e6951a130fd9112e8dac0` | fresh SHA256 |

### `o5/artifacts_temporal/CNN`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [classification_report.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/CNN/classification_report.json) | 576 | `baaaca9b39af7491d008c3b2263c8e727b8851be3eb7767e8eefc567c7b7aa9e` | fresh SHA256 |
| [confusion_matrix.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/CNN/confusion_matrix.json) | 112 | `deb57b1620a0441a6addbf0de5343c86e57596a54fbc516420ad004b6feadc8c` | fresh SHA256 |
| [model.pt](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/CNN/model.pt) | 21245 | `ab98093244ba1777b7c14cdc33762465bfa437629880c828cf76f4f23b5c573b` | rechecked: matches historical SHA256; prior: lstm_pilot/frozen_compare_oKbgepH5/results.json |
| [predictions.npz](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/CNN/predictions.npz) | 195215 | `318ab14f2cc416b55c9d0e7100876c01c14e3bba53dcccaff05d990acb85e4c6` | fresh SHA256 |
| [training_history.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/CNN/training_history.json) | 2415 | `c9e99d0d468959104c34e8d78c899d04aa250af9e2e8a06f30045c729b04f9bf` | fresh SHA256 |

### `o5/artifacts_temporal/GRU`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [classification_report.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/GRU/classification_report.json) | 576 | `baaaca9b39af7491d008c3b2263c8e727b8851be3eb7767e8eefc567c7b7aa9e` | fresh SHA256 |
| [confusion_matrix.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/GRU/confusion_matrix.json) | 112 | `deb57b1620a0441a6addbf0de5343c86e57596a54fbc516420ad004b6feadc8c` | fresh SHA256 |
| [model.pt](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/GRU/model.pt) | 19645 | `d757ba6fd5592090ba1c0ef46945b7769c53635d1ccc597e9ac39cfa1c126863` | rechecked: matches historical SHA256; prior: lstm_pilot/frozen_compare_oKbgepH5/results.json |
| [predictions.npz](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/GRU/predictions.npz) | 201732 | `49dda46047584f7879d91495580a56dfcb785fc7ac4f8cc9faa7671cd10abbd4` | fresh SHA256 |
| [training_history.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/GRU/training_history.json) | 2399 | `a0d61fe21164e08bcfe90565ef8d800d5914dad1fefd9c0678c49193f2ceb122` | fresh SHA256 |

### `o5/artifacts_temporal/LSTM`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [classification_report.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/LSTM/classification_report.json) | 576 | `baaaca9b39af7491d008c3b2263c8e727b8851be3eb7767e8eefc567c7b7aa9e` | fresh SHA256 |
| [confusion_matrix.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/LSTM/confusion_matrix.json) | 112 | `deb57b1620a0441a6addbf0de5343c86e57596a54fbc516420ad004b6feadc8c` | fresh SHA256 |
| [model.pt](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/LSTM/model.pt) | 25021 | `82463449af5f66092c684630ce764722c0f68da00978afceec29d969afbbdd54` | rechecked: matches historical SHA256; prior: lstm_pilot/frozen_compare_oKbgepH5/results.json |
| [predictions.npz](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/LSTM/predictions.npz) | 198314 | `2ecf81db9ed4fb38263941c1f6767c8d68ab3b91e5cd94d1a0fc8d123a26a294` | fresh SHA256 |
| [training_history.json](/home/vboxuser/Desktop/Quant_enc/o5/artifacts_temporal/LSTM/training_history.json) | 2408 | `c9882e1a4138cabae79482ee781ee194127986eb66d724ef9450310f841a3b85` | fresh SHA256 |

### `o5/frozen_eval___8e78mo`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [REPORT.md](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/REPORT.md) | 3420 | `7bfee001a85565f06434dabb3ff4aef04485971ff4828906a0d3c5db8b080930` | fresh SHA256 |
| [ctu_full_payload_predictions.csv](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/ctu_full_payload_predictions.csv) | 47178 | `804fe72fcc89a4beb527f624c8e443ec4c8998b95fe1ca678bae09388357eb70` | fresh SHA256 |
| [ctu_header_only_predictions.csv](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/ctu_header_only_predictions.csv) | 4747743 | `3770e483d62d9d3149ece38397f2b9a667ac367b8c1a057c53c9151c0d8b32b3` | fresh SHA256 |
| [local_balanced_predictions.csv](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/local_balanced_predictions.csv) | 7246 | `4e79b441e3dfa5526fde7d95c319c8cdf1761d956ebca049b097d08e214b5e38` | fresh SHA256 |
| [local_current_predictions.csv](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/local_current_predictions.csv) | 7055641 | `936f36cc820652a4434f3666c6c91ffb9020f14a728e442e5d7e618a3e75e92b` | fresh SHA256 |
| [local_dedup_predictions.csv](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/local_dedup_predictions.csv) | 6346249 | `43699f1339cb72e016e9742f285ad5a257413e18916c4c6f0d823b9ed5d93a18` | fresh SHA256 |
| [metrics.json](/home/vboxuser/Desktop/Quant_enc/o5/frozen_eval___8e78mo/metrics.json) | 8932 | `3df3e98f59aba09d07101a6f40c1874ce139f94fe716a71b84de700443b4f69a` | fresh SHA256 |

### `processed_final`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_dos_pi_002.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/attack_dos_pi_002.csv) | 30572697 | `unavailable` | file exists; SHA256 unavailable |
| [attack_portscan_pi_009.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/attack_portscan_pi_009.csv) | 452884 | `dfdbc2d8b399b33b1f573328d45c822f786f4d824a9c21f87c868f4dad3e55e2` | fresh SHA256 |
| [benign_plaintext_pi_001.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/benign_plaintext_pi_001.csv) | 114423 | `54be35ce62af7bfd0064796c4a5bada8c2f873d1eb19308e1e35d41af658b7ef` | fresh SHA256 |
| [benign_plaintext_pico_008.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/benign_plaintext_pico_008.csv) | 55195 | `b90c06d3b9d4f170d86f5d1c6f4332335cde961525a2896bdbd7dcf417817e67` | fresh SHA256 |
| [benign_pqc_pi_001.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/benign_pqc_pi_001.csv) | 57594 | `a7f86223dbae5427a24bb91d71e2382f1564878bc7ea57734d028cdf164baeba` | fresh SHA256 |
| [o4_dataset_current.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/o4_dataset_current.csv) | 30873854 | `2582c8093a10224119c3a910823790847d183363a964565511f00f49c569be88` | historical SHA256 reused; file exists, content not rehashed; prior: o5/frozen_eval___8e78mo/metrics.json |
| [o4_dataset_dedup.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/o4_dataset_dedup.csv) | 28357858 | `d4b4ac3ce3b747ca82965e97823296d750001c305f7a79fce64a9b4574bcbcad` | historical SHA256 reused; file exists, content not rehashed; prior: o5/frozen_eval___8e78mo/metrics.json |
| [o4_dataset_eval_balanced.csv](/home/vboxuser/Desktop/Quant_enc/processed_final/o4_dataset_eval_balanced.csv) | 40340 | `ba5196d8e2913ccb9ba33ccdcc9a694006c05a0893a05845b8336807c6112859` | rechecked: matches historical SHA256; prior: o5/frozen_eval___8e78mo/metrics.json |

### `processed_test`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_plaintext_pico_002.csv](/home/vboxuser/Desktop/Quant_enc/processed_test/benign_plaintext_pico_002.csv) | 20865 | `0fca2710b0162749b758df0ff1d79efaba1ae7854cd3dcd4864482e4782ed56c` | fresh SHA256 |

### `realtime_runs/run_333tudqw`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [capture.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_333tudqw/capture.log) | 116 | `76da7555511cabe42901e3b833e4f508d91ee94886002872f768481ff3d1ba55` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_333tudqw/summary.json) | 978 | `f0fee3c539ceed0d36626efae0d1bdc1f23f6e53c797f057a84a7793e785c355` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [alerts.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/alerts.jsonl) | 382 | `26e4fcb7ab7d531b29de270847f9fb4dad547891133f73ebeb8a057a1f536dbe` | fresh SHA256 |
| [capture.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/capture.log) | 80 | `858b291a163fc0ad82f116d6834cc4e038e32cd26f10dfcf8e78eae45a710faa` | fresh SHA256 |
| [predictions.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/predictions.jsonl) | 15909 | `b79206e868fe9513a6f5e99cb493982082565ee65c49bd86397813369ca399bb` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/summary.json) | 848 | `03f408a87d5287d4ab40f855333465518e6a0a474179573a197a0e6d57b55853` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000001`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/extractor.log) | 1099 | `2846c9e9dec4fe2cfccc8737430bc29e4e741837e6ee7f614bfb49d3e672acbe` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/features.csv) | 2642 | `e8431bdf783db6eacf32e0fbd311dc60684a317152f35c483cb7e12dfab425f5` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/summary.json) | 403 | `3099fe573ef4b0d2d026e3668fb30b5ae6ccbae6ce03b83b48b8db2095bf205c` | fresh SHA256 |
| [window_000001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/window_000001.pcap_Flow.csv) | 10203 | `a8f55b9cfe42488381418d568d30cc35ade4c37899a20495e79b1ac08dddcb97` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000001/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/logs/debug) | 1799 | `b46d61fcc4a4e6bf29f9e168eabe13686c775cc0ec3d33a52f059b5a287a7ade` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000001/logs/info.log) | 575 | `1df354d15c4c71ca179b0fafe2e27656ea0a74409a0f84d2484a4ef32bd92fb0` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000002`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/extractor.log) | 1214 | `3435cdda21cd3d79e980b8bd07dba5d33724c0af35c8d4782cb6a0662bec6e2a` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/features.csv) | 2127 | `4a0da5bc19ea4dda12df7a7b46833e12f8716ed8201fcf1f39e07a7cf8627964` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/summary.json) | 403 | `7867c8a900987a2fc0dacdf760bd9f8e45b39d0a2ce320b606997c7da56100e3` | fresh SHA256 |
| [window_000002.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/window_000002.pcap_Flow.csv) | 8289 | `bf59867cfbc6bc0cd139960e8ba95c18e8a6f7de5481c48199f45d7b47b848dc` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000002/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/logs/debug) | 1910 | `14996f2c06732237d5fd3d44cbfc348a8ced225ed98756ccac26094d01d74d70` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000002/logs/info.log) | 691 | `6883fe0cd7bcd7c4c6abaaf826f8c02e05927ec932e587aa1e4666129991b5cc` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000003`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/extractor.log) | 818 | `335243f6889f6741be3c3d76db9e495f39a7d300d9589d30a6b520b64424f4ea` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/features.csv) | 1572 | `e76c344ce8bf206bd34649a6a94ca43fa1ec97656fdb3e9f95db3f99ee33968f` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/summary.json) | 403 | `26a6f7fbc35b0024918f8b8a248b02b07fb31ecf92588242243c93eecfccdd6b` | fresh SHA256 |
| [window_000003.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/window_000003.pcap_Flow.csv) | 6007 | `3eeaef88fb5f028fed35eac0b443df54f76cefa85c6ef7b021c1ba7421635e35` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/batch_000003/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/logs/debug) | 1307 | `325a84b54faa456b94b8ea8b236117cf41cf5b0300c5473f1f4fa9421290a23b` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/batch_000003/logs/info.log) | 401 | `34e8589f7667f0f31a3149fc9fa1fd1cceabd04f8b666107fb9bd65ce261c0b0` | fresh SHA256 |

### `realtime_runs/run_3au3zlhy/captures`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [window_000001.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000001.pcap) | 6534 | `73c1ac8751b54b479fb9008d9991be69062254e2496059cece04d5d3c490cd1c` | fresh SHA256 |
| [window_000002.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000002.pcap) | 5278 | `0b79faac9be65f4fb92b0b99187afb217183f3002497de75bbc7493e136fea37` | fresh SHA256 |
| [window_000003.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_3au3zlhy/captures/window_000003.pcap) | 3610 | `f85646024755a3a87450f66f31366bdd4bb309d4bb27f792dfda4b36e0095a81` | fresh SHA256 |

### `realtime_runs/run_jauym7u5`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [alerts.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/alerts.jsonl) | 1190831 | `19c477a8d0ab50b785d75515c4dd9696180097eb03fbc84fb437efe4394e2dd4` | fresh SHA256 |
| [predictions.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/predictions.jsonl) | 1387554 | `a422e02748df1d4723d94c7e909a0ba8826e87caba81283d196aee7961669915` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/summary.json) | 585 | `cf34c8b42dc25f2a7b8708478183cf6cf4e904915062cdf23afb02246dfb870e` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000001`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_plaintext_pico_008.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/benign_plaintext_pico_008.pcap_Flow.csv) | 136469 | `f723b0080683f0b3effaa14adf89b936a99e5f0e5f2d78a832337edb93cf1e72` | fresh SHA256 |
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/extractor.log) | 15385 | `e763af5971b62ede616351bf48800076e998e784ebd82ec2f21fac816f09a326` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/features.csv) | 35679 | `e63dc245e830e3dd98403988cba767a9d538cfda06f0d76abaf7b936e6e4ac4d` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/summary.json) | 405 | `6949ca1912d35d64d816213b8287f3c0b38a8c894008b0c2ef8b00eee22091d0` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000001/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/logs/debug) | 25956 | `6bdc8a2fd090012170579027cd0cb0718c28aecfd05df4a2092c384b38cc1ed3` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000001/logs/info.log) | 7073 | `299f8ed6d17c7521cd74a11189fb3a9e4577fd8546f5209967db9ff5b70e26c6` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000002`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/attack_portscan_pi_009.pcap_Flow.csv) | 1101580 | `15b8c388999e0d3bcecc113783fe7a8fc56cbc52a8d266e34e8f7b644202eca5` | fresh SHA256 |
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/extractor.log) | 127283 | `70973a933ae59121dd19b748444ab999c032f2de59e22689b7f183e8de63917b` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/features.csv) | 241623 | `4b5cc2ba3de7d24ffbdb7e4fd857d54d4da3c378034ebb9a349b5ec166f3a54b` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/summary.json) | 405 | `a37c5829be5a53ca8d3cb1e36ae9a1b6516c9d25dddea8bf31f85c46154fcefc` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000002/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/logs/debug) | 277123 | `a928e1f44da70f7ab0fc4b82a6ec7c1a14b0eeea7bba4bebbf725bda3e501635` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000002/logs/info.log) | 283 | `f81dc60af94c0e6d232c1bcf15819421c1a99f348ea51176bc4f07aaf156ba84` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000003`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [benign_pqc_pi_001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/benign_pqc_pi_001.pcap_Flow.csv) | 148328 | `114cf11096a9a9db0a614867dfe9e7ce8bd0dc764c6d8eeb352166caa363d149` | fresh SHA256 |
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/extractor.log) | 22855 | `53565d211ae50c38792a9033b56bc72ecc2effb4be16bc5eea115fac9a64c5e4` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/features.csv) | 43510 | `e8e3869de52f799ddf48bfbf0d8a8c9bec57ccd32536ecafc14fa9cfc369d7de` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/summary.json) | 393 | `cd4a42943f3bd5d6eb6515ebc7457b0b3b22108168290a65cab9917c182a77e5` | fresh SHA256 |

### `realtime_runs/run_jauym7u5/batch_000003/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/logs/debug) | 40605 | `161aa62ca343916efd674d471f9987eb090a7d46f9e95d1a7d383408e48d419b` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_jauym7u5/batch_000003/logs/info.log) | 12163 | `3bcb5b91be631782bfef256703677d4904fafb88cb982cb1d83894279be7f0be` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [alerts.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/alerts.jsonl) | 381 | `2f903540cc60af956e4c550aa72828f2fbdcac403bf85100ed2d1d9968830cea` | fresh SHA256 |
| [capture.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/capture.log) | 80 | `4821ff2a944e4dfe5e5af91f9a6c66c7e1393f52c408ca2368709fc870112664` | fresh SHA256 |
| [predictions.jsonl](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/predictions.jsonl) | 10077 | `5297283a52b1bc0c48556de96ef8055d992cc32b50fa2375f9ebcacb79f56998` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/summary.json) | 848 | `580882f98553af631a585f0f559acce7251d0f2bf030116b8252476b61d41d1b` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000001`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/extractor.log) | 483 | `12fdf81678a4fae1e1b32a14f5198b081cd21c08f4f4d3c5b863aa9aec9780c5` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/features.csv) | 385 | `9adb2195f588557e2d187085979d54b3449936047510137fc2dc75a9b0be7b63` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/summary.json) | 403 | `4b85cea3ca07880d6c41c9a0923dbda546d94fb9ba94aa93d97336ca18409f76` | fresh SHA256 |
| [window_000001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/window_000001.pcap_Flow.csv) | 1637 | `20372dbcc342da88e4991ed0df272f0ef481bf3ebec452746b2d35a00e3b16c7` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000001/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/logs/debug) | 545 | `7496d6f67ee8203fd69c069470e6718f27fd05985f45515211ea56a745df1542` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000001/logs/info.log) | 285 | `2bc83b7a53a21034c3c116e80aebf6aff90d709d3b10632da41cd5645394f720` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000002`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/extractor.log) | 1308 | `625f85d9fa0a25b64d393bc43648259b257acd73245d2b8e0e6df3d9ecc97bb8` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/features.csv) | 2892 | `77080144e3f66bd136486eb8f8a42b471fc61101cf40da03e902cf1875b3d673` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/summary.json) | 404 | `7a56845ef69b2bb68b3089c3750227c8c630481dfc786bf8b78754ed75671d38` | fresh SHA256 |
| [window_000002.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/window_000002.pcap_Flow.csv) | 11284 | `6fbb51fdc1efba0e7e8af04af4471572a45088824148935ab19d87b9609dedf6` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000002/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/logs/debug) | 2190 | `f00da99ee099b97d3b9472974e40fec9f9f038ef64bba1b9444930bfc3e2ccb2` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000002/logs/info.log) | 691 | `6f4f2fa9dd8216831f2092a53dc0e75320e4d3c2a2808fb41477dc1b87d68e49` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000003`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [extractor.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/extractor.log) | 693 | `6408616faf54bffc1595cb0283e7670bf27af0552db45707d90dc72d15c4a725` | fresh SHA256 |
| [features.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/features.csv) | 934 | `4cda1df36b067246e016c62642366cca0c5951781411040a8e9d7a93042140a2` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/summary.json) | 401 | `326648323e1a75b33fba33699becdeae5dba375876f0ced9fa493b87299a2d81` | fresh SHA256 |
| [window_000003.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/window_000003.pcap_Flow.csv) | 3744 | `f3cfbfa7ed5918e5d3c58ff667fed9df33ab88ce59b03f4c6e2d85d4a8288d96` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/batch_000003/logs`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [debug](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/logs/debug) | 935 | `b248dbefa8da4cc88a8e762bd30639a435fe985075b8e52d9a69d7f8808a7237` | fresh SHA256 |
| [info.log](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/batch_000003/logs/info.log) | 401 | `d802a0be35a04d938723d4a177111d8d6b3db89ae4327cc79357ee8a7f34d3bd` | fresh SHA256 |

### `realtime_runs/run_pqe9d9wt/captures`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [window_000001.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000001.pcap) | 158 | `498c8565dea07ee794abe4d44aa1ba54ee85c132921b21100d19ff5c4367b86f` | fresh SHA256 |
| [window_000002.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000002.pcap) | 7454 | `06ffde99bc02e5e81ed30b951a9e9648062b61db1c0251cce61252b3f4ac83ef` | fresh SHA256 |
| [window_000003.pcap](/home/vboxuser/Desktop/Quant_enc/realtime_runs/run_pqe9d9wt/captures/window_000003.pcap) | 1876 | `680335bb5f9362b43b1d697851bc28ec8487cdd6a8aba8a2780f31c57aef9c56` | fresh SHA256 |

### `reproduction_a7cbOx`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/attack_portscan_pi_009.pcap.log) | 127263 | `ce60c41f2d7e15afea635f8d2b14ca1d093844437c0485b313f1f95dc154c1f6` | fresh SHA256 |
| [attack_portscan_pi_009.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/attack_portscan_pi_009.pcap_Flow.csv) | 1101580 | `15b8c388999e0d3bcecc113783fe7a8fc56cbc52a8d266e34e8f7b644202eca5` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/benign_plaintext_pico_008.pcap.log) | 15365 | `e2508b8d77f8f2cab41fad8baa354e0ddb4c1555d2f649de653a1fc485836785` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/benign_plaintext_pico_008.pcap_Flow.csv) | 136469 | `f723b0080683f0b3effaa14adf89b936a99e5f0e5f2d78a832337edb93cf1e72` | fresh SHA256 |
| [benign_pqc_pi_001.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/benign_pqc_pi_001.pcap.log) | 22835 | `f7e523be0d7d5e9973ee2370a1ece2a7994c6f008b76f01e82880df12f91f4c7` | fresh SHA256 |
| [benign_pqc_pi_001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_a7cbOx/benign_pqc_pi_001.pcap_Flow.csv) | 148328 | `114cf11096a9a9db0a614867dfe9e7ce8bd0dc764c6d8eeb352166caa363d149` | fresh SHA256 |

### `reproduction_t5Fnm5`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [attack_portscan_pi_009.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/attack_portscan_pi_009.pcap.log) | 127263 | `6d89784517b9b3f5ff4a0e1feda17c0ac28ed8d92fc97a4b272fa65e49d242fe` | fresh SHA256 |
| [attack_portscan_pi_009.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/attack_portscan_pi_009.pcap_Flow.csv) | 1101580 | `15b8c388999e0d3bcecc113783fe7a8fc56cbc52a8d266e34e8f7b644202eca5` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/benign_plaintext_pico_008.pcap.log) | 15365 | `f90cfe4784df0b65710c9de10c91794120eff2e069bee940755f269bfb8a2334` | fresh SHA256 |
| [benign_plaintext_pico_008.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/benign_plaintext_pico_008.pcap_Flow.csv) | 136469 | `f723b0080683f0b3effaa14adf89b936a99e5f0e5f2d78a832337edb93cf1e72` | fresh SHA256 |
| [benign_pqc_pi_001.pcap.log](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/benign_pqc_pi_001.pcap.log) | 22835 | `228186518d7ff27fb3e5f8c2197941fe1ea96ce96c1c8ac40dc1b0b3bd9e9f5a` | fresh SHA256 |
| [benign_pqc_pi_001.pcap_Flow.csv](/home/vboxuser/Desktop/Quant_enc/reproduction_t5Fnm5/benign_pqc_pi_001.pcap_Flow.csv) | 148328 | `114cf11096a9a9db0a614867dfe9e7ce8bd0dc764c6d8eeb352166caa363d149` | fresh SHA256 |

### `results`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [raw_all_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/raw_all_100mbps.csv) | 109085 | `181074b84000e1a50963b9c15c01a8607cd682584717ab7ab933c8d2302e0ba0` | fresh SHA256 |
| [raw_fast_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/raw_fast_100mbps.csv) | 71984 | `e4c27595d0f344aea1f73a654a5bf88b8894dd98210dc34e28d8549cc8d9c5e2` | fresh SHA256 |
| [raw_mceliece_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/raw_mceliece_100mbps.csv) | 37133 | `53b7506a5103fb57e0a45289773f8405d66e7574b122f35b94ad9c9ba3cab029` | fresh SHA256 |
| [sdn_kem_latency_results.csv](/home/vboxuser/Desktop/Quant_enc/results/sdn_kem_latency_results.csv) | 567 | `9d0f9f227b7ca4d69b5a1f59e06f7c4b05c45447f13349b7766214bfbb5a13c6` | fresh SHA256 |
| [summary_all_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/summary_all_100mbps.csv) | 3696 | `38848d37d2a45922772fed4e4872e14026d6c621716dd8052f4f6031febb6c26` | fresh SHA256 |
| [summary_fast_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/summary_fast_100mbps.csv) | 2615 | `0599d6a252df26d0d39a600cb10ee908d890db7900b8bdb91b46aedfca8dd32d` | fresh SHA256 |
| [summary_mceliece_100mbps.csv](/home/vboxuser/Desktop/Quant_enc/results/summary_mceliece_100mbps.csv) | 1260 | `feed9e7bff896280dc4e97eab7220b1da3744e60e404b56a4265ee938fc840e1` | fresh SHA256 |
| [sweep_log.txt](/home/vboxuser/Desktop/Quant_enc/results/sweep_log.txt) | 4697 | `8be5db4a3d875574665b7d2a4be698d4f9e2af0f223009fa32a33d4e0cb0ada4` | fresh SHA256 |
| [sweep_log_large.txt](/home/vboxuser/Desktop/Quant_enc/results/sweep_log_large.txt) | 2317 | `7a9175af51e66612e0ee2288cdaab62fb927e6b1223cdc41efa7aedd9925d171` | fresh SHA256 |

### `sdn_lab`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [CompatiblePcap.java](/home/vboxuser/Desktop/Quant_enc/sdn_lab/CompatiblePcap.java) | 6978 | `c04f1cb9224b844e2ae67d737f344f2bb7bd35ed1f84be2542d5685af8928892` | fresh SHA256 |
| [README.md](/home/vboxuser/Desktop/Quant_enc/sdn_lab/README.md) | 7415 | `daa575790742af65b245c53156ef111139f0d2177f96135f9276dd163b485ada` | fresh SHA256 |
| [check_controller_api.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/check_controller_api.py) | 4022 | `f21efc6ce0adae87fe60cf30bd6dcf31b9fd7df67200629910550b92812ec131` | fresh SHA256 |
| [check_pi_replay.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/check_pi_replay.py) | 5651 | `287c1f4e7bbd31b3546ce542d6d625d92d6d7b31ba06f664a00aadd3f227f404` | fresh SHA256 |
| [controller.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/controller.py) | 7860 | `e85ea1bc38b72a6e61a6644d512a6d827d28df0a1f3cd25289bdc4bdf0f08b78` | fresh SHA256 |
| [health_analysis.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/health_analysis.py) | 2089 | `76fd9d26c08cbe0b81c0fac499503534517a0a3596f694c89b14b2cbe2629fb6` | fresh SHA256 |
| [live_trial.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/live_trial.py) | 7483 | `77572385e375d4ea3779a56952a48af514143ca9b68a12c37d90d0816891aaf7` | fresh SHA256 |
| [monitor.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/monitor.py) | 7067 | `1530d2d472adffdb55cf6191b67c4d13720a35de4f95ad9c64ee066f6709e688` | fresh SHA256 |
| [pi_agent.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/pi_agent.py) | 6578 | `56b90ffc08568674568bde2552618235cf2a8fa9172f4a9f8ff715ebfbf8aa7e` | fresh SHA256 |
| [requirements-pi.txt](/home/vboxuser/Desktop/Quant_enc/sdn_lab/requirements-pi.txt) | 182 | `c3efcae536ce5921ad85fd4ea2f0b06a9e49ce2832dffb119f165c5a635c77ad` | fresh SHA256 |
| [security.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/security.py) | 2007 | `e8e917d4b9b0552f036922259b5409cdb34c2baf472082c5eacf0c11545f4962` | fresh SHA256 |
| [summarize_trials.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/summarize_trials.py) | 2698 | `99d54c1ce62a09176fcb4f25fc6309878dca431dab3274a69325c9c2f8b49ec1` | fresh SHA256 |
| [validate_extractor.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validate_extractor.py) | 1676 | `2b5480f6c4948344f3c751353da84a9a7d0dc10116cd53724dec72565078b803` | fresh SHA256 |
| [window_check.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/window_check.py) | 2664 | `458fe67edc6e67ed88d26d54997d59e2bdb186ece5b43fd48d081f1906ad1df4` | fresh SHA256 |
| [write_trial_report.py](/home/vboxuser/Desktop/Quant_enc/sdn_lab/write_trial_report.py) | 6580 | `89fab5144fc11187f2d9f9cb88c20b360c0f068fd885945e0ae7e626844315b3` | fresh SHA256 |

### `sdn_lab/bundle`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [mapping.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/mapping.json) | 811 | `7ad1aecf1fbb7f21c9b0e80d2341912c47b7d2eaf8ff482ea4e1c3419bf97a64` | fresh SHA256 |

### `sdn_lab/bundle/lib`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [CICFlowMeter-4.0.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/CICFlowMeter-4.0.jar) | 197392 | `2bfcfb896f5fc05ad78d7709d76c6308d41beb61a978d26b7be73d3104b7ddfb` | fresh SHA256 |
| [commons-io-2.5.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/commons-io-2.5.jar) | 208700 | `a10418348d234968600ccb1d988efcbbd08716e1d96936ccc1880e7d22513474` | fresh SHA256 |
| [commons-lang3-3.6.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/commons-lang3-3.6.jar) | 494856 | `89c27f03fff18d0b06e7afd7ef25e209766df95b6c1269d6c3ebbdea48d5f284` | fresh SHA256 |
| [commons-math3-3.5.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/commons-math3-3.5.jar) | 2038489 | `dcf9768726b82e8d7b8a928447b08bca7cfe2773d5120a63a41ec224207c1a29` | fresh SHA256 |
| [jnetpcap-1.4.1.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/jnetpcap-1.4.1.jar) | 655132 | `7dfff1e5abd453293415074dd09e10edbeb00cf37b8db9a07d44108e1a10c163` | fresh SHA256 |
| [log4j-1.2.17.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/log4j-1.2.17.jar) | 489884 | `1d31696445697720527091754369082a6651bd49781b6005deb94e56753406f9` | fresh SHA256 |
| [slf4j-api-1.7.25.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/slf4j-api-1.7.25.jar) | 41203 | `18c4a0095d5c1da6b817592e767bb23d29dd2f560ad74df75ff3961dbde25b79` | fresh SHA256 |
| [slf4j-log4j12-1.7.25.jar](/home/vboxuser/Desktop/Quant_enc/sdn_lab/bundle/lib/slf4j-log4j12-1.7.25.jar) | 12244 | `ddb343954deb6f046f862606c534178730c02ed23d0b7f6ca1012c1e3fa74273` | fresh SHA256 |

### `sdn_lab/validation`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [LIVE_RESULTS.md](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/LIVE_RESULTS.md) | 3398 | `65b322305416e7f59ae3b325d3cab27a9efada105b41369e4f006b40ecc04ea3` | fresh SHA256 |
| [compatibility.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/compatibility.json) | 675 | `005cde43edbc4eba6dec224efde7bd66ebbab2fd800752d393850a078cccebf4` | fresh SHA256 |
| [dos_passive.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/dos_passive.json) | 279 | `9dd781394821661c47f035d7280aa7aac275a7d7bc67347dacd486617e626f56` | fresh SHA256 |
| [health_results.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/health_results.json) | 5963 | `4711c4b41cc40b15d64e1f199154345ccb7e05f33970664a82ab17e125e70812` | fresh SHA256 |
| [live_results.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/live_results.json) | 36322 | `3de8426831284b21955093f8e622ed86aa633ff3510760dda05ddd1132ecb3b9` | fresh SHA256 |
| [pi_vmstat.txt](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_vmstat.txt) | 39488 | `0fd303698172dc85cc02dac9ed7ee4a0ff2539a2e33585f4f4811498ed20f7e0` | fresh SHA256 |
| [plaintext.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/plaintext.csv) | 136142 | `4710d02c84511ad2b93c83420aa14993b6d83aec2083ef34c356ac468829c1d1` | fresh SHA256 |
| [plaintext.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/plaintext.log) | 8568 | `1161ede33fb040bcd189d09de7076da3a4aed5a66eec8ce382801bfc6f0f358e` | fresh SHA256 |
| [portscan.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/portscan.csv) | 1101154 | `93c679df41349e2b3c73566419010e813f14995fe554a3ae2bf03e63bf576ecd` | fresh SHA256 |
| [portscan.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/portscan.log) | 27 | `04521cd80abb54f6ef3ad02e0a1e4efa2a3bd9e23d292c0e83f0eb62683412b2` | fresh SHA256 |
| [pqc.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pqc.csv) | 148328 | `114cf11096a9a9db0a614867dfe9e7ce8bd0dc764c6d8eeb352166caa363d149` | fresh SHA256 |
| [pqc.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pqc.log) | 14992 | `dd7cc811b9e2f64a2cf24d678e7e1d1bf69ea223c90c7e86bcc5c82cdc1d02df` | fresh SHA256 |

### `sdn_lab/validation/controller_api_9hchahyw`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [config.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/controller_api_9hchahyw/config.json) | 325 | `4b9e17ee7b99bb0da9f13abb33cf09a466e7757cfbbe7d6f3c4a37304f47603a` | fresh SHA256 |
| [controller.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/controller_api_9hchahyw/controller.log) | 1041 | `58991261ddfebee7226cd11a1c0f49e8428538329d776b5621281cd2a51f2178` | fresh SHA256 |
| [report.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/controller_api_9hchahyw/report.json) | 290 | `c9a9bc94bad95ac62f19cd470d5ce20a4ae46a82edc196d4229af0a26ce2cbf7` | fresh SHA256 |

### `sdn_lab/validation/controller_api_qhw4xtfz`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [config.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/controller_api_qhw4xtfz/config.json) | 342 | `828a38fcdd525ca87b632e3889e42d74dda818fec284fb244365387fbbb45b42` | fresh SHA256 |
| [controller.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/controller_api_qhw4xtfz/controller.log) | 1472 | `fc26a680ff2bce81b14a6540166843e6be6463e86d9241cab431f2793eadc5ab` | fresh SHA256 |

### `sdn_lab/validation/pi_monitor_1q9zb697`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [batch_000001.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_1q9zb697/batch_000001.json) | 154009 | `452603a940715bed1568ecebe95d29adf72b78f35a430320e049b8168369ddfe` | fresh SHA256 |
| [ssh.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_1q9zb697/ssh.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |
| [summary.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_monitor_1q9zb697/summary.json) | 783 | `dbc1e286f0872177c845a454c1819ef4ba076f85c20be8bba9c8804aac624362` | fresh SHA256 |

### `sdn_lab/validation/pi_replay_xt0q91ip`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [plaintext.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/plaintext.csv) | 141806 | `0bc97df20269bf71e8ee872da5fe2508bc61164e9f2d0f912197648775503002` | fresh SHA256 |
| [plaintext_result.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/plaintext_result.json) | 141769 | `bb9cf6cd4bbd90c9335914c27a4ce20115032963a17d2f597a2d3774d0420137` | fresh SHA256 |
| [portscan.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/portscan.csv) | 1101154 | `f5a76efa02f5cb10b92e91ff8b62c6da9f6bcc9cf434abd698e6518c87e37f8e` | fresh SHA256 |
| [portscan_result.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/portscan_result.json) | 1240359 | `53e7a3765202de869909378cb9552045403d4dd3e6be9e6798dda0ca3c366596` | fresh SHA256 |
| [pqc.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/pqc.csv) | 148978 | `1b0a0821f7263df8529ce7e3a77aa965224926d0f55e3c038a44b964841d87a2` | fresh SHA256 |
| [pqc_result.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/pqc_result.json) | 153769 | `697e76f359ff229fc55213282719b19f8c2087b77003591945443540e61a057a` | fresh SHA256 |
| [report.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/report.json) | 2165 | `84fab56bdaa41ff39a6071ad4372c820383119c807843659c1c19e293775fe25` | fresh SHA256 |
| [ssh.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/pi_replay_xt0q91ip/ssh.log) | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` | fresh SHA256 |

### `sdn_lab/validation/windows_5_j3wu_6`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [report.json](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/report.json) | 310 | `4b5e76158e64bf6543dbf2b066e60f03fb38458b5f091070fda88af447b5a9ae` | fresh SHA256 |

### `sdn_lab/validation/windows_5_j3wu_6/plaintext`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [00000000.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000000.csv) | 5332 | `f03ad6a50bff2e7737e4164fc7adcc2d3b00a00b17315cb52bd4be64331df0ea` | fresh SHA256 |
| [00000000.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000000.log) | 242 | `4ed44beb6522a096607ff0ee5a2536d4ffb3ad3d69729bf70310ec3fdb8b13ec` | fresh SHA256 |
| [00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000000.pcap) | 3198 | `32ec0bfd4a1a56c098dd31da5f33c894b7697fb0af3dc5d970c648fb3d9b2f95` | fresh SHA256 |
| [00000002.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000002.csv) | 2308 | `cf0a33096afaec3a050ea766903774cb3b8219bc8594fdc15fd8580969e0d5e9` | fresh SHA256 |
| [00000002.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000002.log) | 96 | `b59d19a4d4a7ac3c563a82c77643dd0969977cb27a167474f334dfd149702a4f` | fresh SHA256 |
| [00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000002.pcap) | 802 | `46fd75ba7168a551bafe8bac69625292a9649cd0ab7d74790e8823da42338b5a` | fresh SHA256 |
| [00000003.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000003.csv) | 6310 | `2738f620721764040d5f704b72cb9b6fa03cb5af4b8897f032926e5d794fd583` | fresh SHA256 |
| [00000003.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000003.log) | 242 | `7ceb1dd946111520908134e4a21d655072d2d8bb1fb3a829c85d5160129f83bb` | fresh SHA256 |
| [00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000003.pcap) | 3706 | `98838346f7931f642c8b7fe6ebc9a04216ecccbe7a93af53cc5ab00ccd35805e` | fresh SHA256 |
| [00000004.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000004.csv) | 5309 | `cea4efb232a42fc29c23b53c5415b6eab584b1e5c5491b8c135c8bf8ec41177d` | fresh SHA256 |
| [00000004.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000004.log) | 315 | `ac3e00a3e22a1e9ab7a09c29b5e52e3e249c523c10951f9481bfaf2a4013ef2b` | fresh SHA256 |
| [00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000004.pcap) | 3136 | `136ffa0cd22e293de878a69999a23008601a15f7f9e8886dca130f3827171716` | fresh SHA256 |
| [00000005.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000005.csv) | 2804 | `bdd85f1dae72146a5e40685cb536902476e4a6c19f42d9f62683fea212d5ca32` | fresh SHA256 |
| [00000005.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000005.log) | 96 | `9a748c516d77390f57eab49467f6205616111d6f420e6c20297cf4c24c24e355` | fresh SHA256 |
| [00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000005.pcap) | 1118 | `03009dfa1e2547a17772a728437a850d4d42e39432a74897e55b5335208e461e` | fresh SHA256 |
| [00000006.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000006.csv) | 6678 | `1e90ece4e1c596c402073f41cdcbece9b27bede24714b8d487a63046cb6d1177` | fresh SHA256 |
| [00000006.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000006.log) | 242 | `6c572b5ce05b573662ef1086ca9afac0053e58b1c9afb5d4d37ab21093a44f7a` | fresh SHA256 |
| [00000006.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000006.pcap) | 3830 | `3e34e20db7f797ed7f6b6560c4d8fe2bdd277a121cd115f856a942aa3f190eab` | fresh SHA256 |
| [00000007.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000007.csv) | 3289 | `c2a70929d7c1d418edd24c4bbf9ceb13fdceb3e2c2ef5df8abcf66aaba792ad5` | fresh SHA256 |
| [00000007.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000007.log) | 96 | `961915457bc3c942d949782dae6fa62b695380556e36025729e446d96e7644c5` | fresh SHA256 |
| [00000007.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000007.pcap) | 1650 | `b3b1947dd3ffc4dfe6791c254bc2b8ebfbb9cbac13a875ea41ddf7d92655b848` | fresh SHA256 |
| [00000008.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000008.csv) | 6679 | `571f06b367345dd9706a44fde711abc95e0fd5cb8c74df3fb89c2133f47556ed` | fresh SHA256 |
| [00000008.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000008.log) | 388 | `c483628ad2ed507766f98b097aefac10b321687ba399210ff5df7400c72e6c0d` | fresh SHA256 |
| [00000008.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000008.pcap) | 4032 | `e578503d5e5099f6ee91b5ce45ed918a957df0c04708b42fd3946d456c3633c0` | fresh SHA256 |
| [00000009.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000009.csv) | 5575 | `deb3a91ac3d5f4b04cf0f9a52ae139f551d9ec00c3d169fba5903e1f5329556f` | fresh SHA256 |
| [00000009.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000009.log) | 315 | `23e07cadc485bab6d8f3a4bcb1be95ab4608328677c638141aa898af94f04a13` | fresh SHA256 |
| [00000009.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000009.pcap) | 3282 | `d57d87251bf2136cf56f5daff90f65db1ba33b776ab9ffb149ec3986b4c1fd09` | fresh SHA256 |
| [00000010.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000010.csv) | 5849 | `fc9c7c2c649ea2e35d1e69f041094c4ea386e11fab80be94e702d1419367cd63` | fresh SHA256 |
| [00000010.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000010.log) | 388 | `2f4167d45de0e866aeb7c828ce4fcf3c9759ac21b700481ca981468603e91d58` | fresh SHA256 |
| [00000010.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000010.pcap) | 3854 | `3b51eae315cae580d8170b6e493a8152d8d3d43e0881455773681908fc9d528e` | fresh SHA256 |
| [00000011.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000011.csv) | 3341 | `8571b7eb060f9de7b1f531b6a724503a88a3e4776e6c7ae3f65d80f84a67b652` | fresh SHA256 |
| [00000011.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000011.log) | 169 | `c80f071df45778cb72938b70f3e07e3ee85f8a6dc66e47f169553713e8b791f2` | fresh SHA256 |
| [00000011.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000011.pcap) | 1592 | `4ce585318cd3bb8dd2e265f03a859a5d28fe3e0ee63612b7954bd38c1592a29f` | fresh SHA256 |
| [00000012.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000012.csv) | 8062 | `64dab41971939a7bae093fe440edd93d4444721857b13a63b99c932bfc5a7e5c` | fresh SHA256 |
| [00000012.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000012.log) | 461 | `e7b210af039d1df5a5c32d2c91047e7c884bd726bfa9bb94a146bb7e0443ce4d` | fresh SHA256 |
| [00000012.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000012.pcap) | 5478 | `33f27d269388632aebae0b2ebef150b989b21e350b8a6bfa500a94daf556a5e6` | fresh SHA256 |
| [00000013.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000013.csv) | 4417 | `ee0f0235dc91879feda6e17bbfc4776c3134a7da09938a50dc925b478db3c08f` | fresh SHA256 |
| [00000013.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000013.log) | 169 | `b5cbc4a23b28e621566257868b8f56ef15928ba780842f9612523d518031e770` | fresh SHA256 |
| [00000013.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000013.pcap) | 2426 | `df7c17c260eec15c9db862c0aac548df24bcf2afc54a8f862d7c2db218a739e1` | fresh SHA256 |
| [00000014.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000014.csv) | 7162 | `432aadda9e2735db4656dc63ac5a41eaa145032b98a61a6c7f231ac8d5f6a85f` | fresh SHA256 |
| [00000014.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000014.log) | 315 | `e2466dbf07a466c7741908fd5490db0e47a6a0be2b0f8b916fcf0ae1f52434f2` | fresh SHA256 |
| [00000014.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000014.pcap) | 4494 | `673d14c215d37374dcaf88ce8879f8954d9978daf29223f9ce47de023130d0b7` | fresh SHA256 |
| [00000015.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000015.csv) | 3769 | `ffd432e1ad869b9edb779cc373447a1d1530987daff4e26ad811fb3d5d88fbf5` | fresh SHA256 |
| [00000015.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000015.log) | 96 | `961915457bc3c942d949782dae6fa62b695380556e36025729e446d96e7644c5` | fresh SHA256 |
| [00000015.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000015.pcap) | 1668 | `2301d403dd447a9d721991546be672c9b7278aafdc1a619808adc37b5d92b3bd` | fresh SHA256 |
| [00000016.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000016.csv) | 6595 | `e4bf3089c180fc2553ecb562bb1493723617aab72cb34ada36be14dd484125c8` | fresh SHA256 |
| [00000016.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000016.log) | 388 | `c483628ad2ed507766f98b097aefac10b321687ba399210ff5df7400c72e6c0d` | fresh SHA256 |
| [00000016.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000016.pcap) | 4092 | `13097361284c61a344a797bf8837d57d2ff020e99886bd6457347f850db24b86` | fresh SHA256 |
| [00000017.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000017.csv) | 4312 | `21b070d92aa2a27c9117f07db2572f286d49cd089c8bdf81d069d50f1e48b765` | fresh SHA256 |
| [00000017.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000017.log) | 242 | `6369e292a006add118970927f995e6f9ea3051b075b318dbb9e4f024534a5695` | fresh SHA256 |
| [00000017.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000017.pcap) | 2358 | `a486fca61e8a78b55cbd43d826a05c93c44774c1f8895ea8e431a62947dabc21` | fresh SHA256 |
| [00000018.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000018.csv) | 4329 | `63b14a852fdc14cd4b1e31f323e5a0d490e2409147620ab8847a7a7153d485bd` | fresh SHA256 |
| [00000018.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000018.log) | 242 | `6369e292a006add118970927f995e6f9ea3051b075b318dbb9e4f024534a5695` | fresh SHA256 |
| [00000018.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000018.pcap) | 2314 | `39c1d90fd2d58431ad08f400f70e0a7a89553ede9e9bab8689f79e5132591cb8` | fresh SHA256 |
| [00000019.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000019.csv) | 7235 | `69806a00d5af30a2ce24a4e7757c294842d46c85afbbf28949db9e84a4adc4e3` | fresh SHA256 |
| [00000019.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000019.log) | 461 | `8bc3406c21c3cd0d6ef31fe0bfae7c079a30e3fc4e70f4ecb5a90436331a8ddc` | fresh SHA256 |
| [00000019.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000019.pcap) | 4656 | `487f9f6faf9fd5924ceda4111e50654795ab4c28cbdcf85ccbb147a4a60b96d2` | fresh SHA256 |
| [00000020.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000020.csv) | 8335 | `32b5a3634626c1f4323c5173ff12429d9d74ec67cd6e990ad1f425ce487192ee` | fresh SHA256 |
| [00000020.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000020.log) | 461 | `3efd992b6fb8d33286fbb2e3357a1d56e78ea7f0625edcce2514e0082e5d0125` | fresh SHA256 |
| [00000020.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000020.pcap) | 5416 | `2131b4997d8a6e279470d4f6d3554971c1e4e488541ec6804b4f288cbd0b0cb6` | fresh SHA256 |
| [00000021.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000021.csv) | 5255 | `c79fc0b9d1301654f2ef256868d3ab71db0f8ccf2415bf8ba5644d4971609f86` | fresh SHA256 |
| [00000021.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000021.log) | 242 | `319422206b702e04e85bda861a7da6eb5d95217a308fa418b412242853bddea6` | fresh SHA256 |
| [00000021.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000021.pcap) | 3032 | `46e61d8d8eea796fcdbaa3f28f11a6464c149d06728047cf86fe797b10581cc2` | fresh SHA256 |
| [00000022.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000022.csv) | 2707 | `f102fe4bc585134b065025b34ea4160f2cab7085665c1a05370738a6f4de93e4` | fresh SHA256 |
| [00000022.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000022.log) | 96 | `4b000623e47871365a253f143df04a1402be9be01892dc4b30742997dc0d8306` | fresh SHA256 |
| [00000022.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000022.pcap) | 944 | `abe789c3e24c82adbc2c075856eadb87c402028641ec1e32566157d52d2417d8` | fresh SHA256 |
| [00000023.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000023.csv) | 4238 | `891b10c0ce3fa6d4277c570ef07f912eb3528bcc7ffc5fe3f0d089bb4645352b` | fresh SHA256 |
| [00000023.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000023.log) | 242 | `6369e292a006add118970927f995e6f9ea3051b075b318dbb9e4f024534a5695` | fresh SHA256 |
| [00000023.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000023.pcap) | 2350 | `ff464d17ad04dad1b7a88335a032291e0b746bfda5f6483eb9dc5194c65b449f` | fresh SHA256 |
| [00000024.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000024.csv) | 4308 | `116dfd07864c1d9c5d3a9f19b78e32b58f470930c9feb2d0b02510e758cf8367` | fresh SHA256 |
| [00000024.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000024.log) | 169 | `b5cbc4a23b28e621566257868b8f56ef15928ba780842f9612523d518031e770` | fresh SHA256 |
| [00000024.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000024.pcap) | 2468 | `90ef063308fb687d983d78e1df0a600f8d0965f7d573250511864767dfe6807d` | fresh SHA256 |
| [00000025.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000025.csv) | 9242 | `dddc4c7e1e1b8e60420d3ce1a7eba53d581559f20853c7e70afaa9923b1787c4` | fresh SHA256 |
| [00000025.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000025.log) | 461 | `652cafc2f997a43b7585ad01c2a7855980e4695b3f3bbde263b3ba194a664622` | fresh SHA256 |
| [00000025.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000025.pcap) | 6172 | `44c778578c3ce793098341013850e7680a228699b9408c35acae96b70957d49a` | fresh SHA256 |
| [00000026.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000026.csv) | 4297 | `0440e581b766483a21c11f6cda8d5620e746a29d9d1bf312da47a507286695c6` | fresh SHA256 |
| [00000026.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000026.log) | 242 | `6369e292a006add118970927f995e6f9ea3051b075b318dbb9e4f024534a5695` | fresh SHA256 |
| [00000026.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000026.pcap) | 2406 | `ce7af028734dd4b66aefa0fdbd64683af41c802d300bc62e2c95211d6eebfe45` | fresh SHA256 |
| [00000027.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000027.csv) | 2274 | `b0e1877f6de44d4196f2adde881afb7f5f4c2b756fd47b99ea4ca80f863002d0` | fresh SHA256 |
| [00000027.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000027.log) | 96 | `b59d19a4d4a7ac3c563a82c77643dd0969977cb27a167474f334dfd149702a4f` | fresh SHA256 |
| [00000027.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000027.pcap) | 818 | `d604ba36e6458f5f8424e19bebfb1698575b89ae2d9b50740f52732773695cb8` | fresh SHA256 |
| [00000028.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000028.csv) | 4272 | `4d454d932ce555bad2c6ff18614869f5960112fb768f7629fbc7d65e2004bbe5` | fresh SHA256 |
| [00000028.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000028.log) | 242 | `90d54675a1d0525fbab9933f22cf17a5c66af176a7aaaca9ad6772c665a94b79` | fresh SHA256 |
| [00000028.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000028.pcap) | 2440 | `f77f6c03d8b74ed183c461e12b2b8932beffe3e2a62abc39e5c8671d6d086cec` | fresh SHA256 |
| [00000029.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000029.csv) | 4400 | `1e70da59baa03e60f0228a6e5e8bd4a8597bd5e3e21ad725adfe978c46cc1956` | fresh SHA256 |
| [00000029.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000029.log) | 242 | `a903f8d430ea1b1ef3628bdab0c09f91ca0ed7edaec11b41a8ac94ba90c44dcc` | fresh SHA256 |
| [00000029.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000029.pcap) | 2564 | `786cb88c0985a265a1c38fbc7b9b18d5552445a16a8878fbcffe67eaea63cd79` | fresh SHA256 |
| [00000030.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000030.csv) | 3354 | `dbceb2a7ce06b8aaceeef52fa405fac727d14a4b0679693b42375fc8cb7f9b1e` | fresh SHA256 |
| [00000030.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000030.log) | 96 | `2e900c753de52913202774b1b57a1eb0b3ff5c6a123c74577ed64a416672fd9f` | fresh SHA256 |
| [00000030.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000030.pcap) | 1580 | `d3d56a4a3fa6bb4e2133bfb67025c51b0c7eabe4da36fd5dcc1e2e9304691c0a` | fresh SHA256 |
| [00000031.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000031.csv) | 2706 | `db7aa9cefb253ffe3e67c7251511dfe02c2c99a284c268db4032fcf26313896d` | fresh SHA256 |
| [00000031.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000031.log) | 96 | `4b000623e47871365a253f143df04a1402be9be01892dc4b30742997dc0d8306` | fresh SHA256 |
| [00000031.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000031.pcap) | 956 | `a26bdaa0482275a8dad8c55a243bd20a9f9963b7d639d0b81ee4cf1dc5c59805` | fresh SHA256 |
| [00000032.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000032.csv) | 6345 | `02172729c90ab2b4724668c8ce35f5bf0421035b30651d23d3c4f0892b5b3d2a` | fresh SHA256 |
| [00000032.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000032.log) | 388 | `c483628ad2ed507766f98b097aefac10b321687ba399210ff5df7400c72e6c0d` | fresh SHA256 |
| [00000032.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000032.pcap) | 4050 | `9d6a712f74aebe61f644e914d27223f7ee867eff857d5f72813e827fdf7afee9` | fresh SHA256 |
| [00000033.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000033.csv) | 4255 | `8e81496cde3e5dc670dfced69806e73fd31a6d1fa0fe709488ed27cafa2126c0` | fresh SHA256 |
| [00000033.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000033.log) | 242 | `85473513efd5e9ff2b78a054ca6f5e27b9a7521622960684cbc2a34a085bd110` | fresh SHA256 |
| [00000033.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000033.pcap) | 2286 | `4e33d34da86554d772596340db38d0e3b5c7dacd225b36b9b6da9ffb6a1cf5de` | fresh SHA256 |
| [00000034.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000034.csv) | 2293 | `f5de75f2d99724aac1ac6b2debb129fff3b7ae0c740796b6c52e419710a6981c` | fresh SHA256 |
| [00000034.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000034.log) | 96 | `b59d19a4d4a7ac3c563a82c77643dd0969977cb27a167474f334dfd149702a4f` | fresh SHA256 |
| [00000034.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000034.pcap) | 802 | `3744435f76e58c0cfaf124f0bca9aac5ce98a0c7f1d48d83fe12e32d06695d6a` | fresh SHA256 |
| [00000035.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000035.csv) | 2289 | `aa3f576a38e89ff4985b00eb538582c3b3865b323e88d23d66f140e0bee007bb` | fresh SHA256 |
| [00000035.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000035.log) | 96 | `b59d19a4d4a7ac3c563a82c77643dd0969977cb27a167474f334dfd149702a4f` | fresh SHA256 |
| [00000035.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000035.pcap) | 814 | `790b62398d25d2c964b8ece3d53685027a82a487ad2dc2d8dfb3ccb527333155` | fresh SHA256 |
| [00000036.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000036.csv) | 2314 | `104cdc49a3fc45cdac5432507c4e3a6a7285013bb5c325fa8e6fef007c414714` | fresh SHA256 |
| [00000036.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000036.log) | 96 | `b59d19a4d4a7ac3c563a82c77643dd0969977cb27a167474f334dfd149702a4f` | fresh SHA256 |
| [00000036.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000036.pcap) | 822 | `9f3675a4a3b6ac73a2c5f1bb7bea931e317d3652f94aaeb8771a5d9d1aeb25b2` | fresh SHA256 |
| [00000037.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000037.csv) | 5318 | `1e3882489f2d93ee88a9fac7fc45bf25759cadde2b09827f573a22785d259aab` | fresh SHA256 |
| [00000037.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000037.log) | 315 | `ac3e00a3e22a1e9ab7a09c29b5e52e3e249c523c10951f9481bfaf2a4013ef2b` | fresh SHA256 |
| [00000037.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000037.pcap) | 3140 | `a56cc47ac89c0bef1c5e513d9f04535bd640412b32e6333c7f1e8176f5c2155e` | fresh SHA256 |
| [00000038.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000038.csv) | 1691 | `8d61997751ad568ef33721a6b1d507925b7845396fd77cc0b561a2c43d3931bf` | fresh SHA256 |
| [00000038.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000038.log) | 21 | `05a6cc7e61bc68d20b22eb3a3cc8730282f0298a12a4954c70cfe1b0949d021c` | fresh SHA256 |
| [00000038.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000038.pcap) | 170 | `b2cb1bae7aa6d93c80240790f3608ab80064fd76f095d7556fb0abeab2b49300` | fresh SHA256 |
| [00000039.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000039.csv) | 3344 | `d230844e1191e2faabc7edfbe5b0627cb3aae1ebcf817c7aec7df8dda32ed62b` | fresh SHA256 |
| [00000039.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000039.log) | 23 | `c06447de0f4dfce102540c06a8ed35035f55ece61c0228b99284a4051476c855` | fresh SHA256 |
| [00000039.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000039.pcap) | 1568 | `66146ac252d93f70cfc81c8657cba2c53aeffefbf67df877f745d643b7ca03a6` | fresh SHA256 |
| [00000040.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000040.csv) | 2787 | `5ea7406ce7d6d224ac228369cc00d418d711683a741deb37fb2245253a6478da` | fresh SHA256 |
| [00000040.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000040.log) | 96 | `9a748c516d77390f57eab49467f6205616111d6f420e6c20297cf4c24c24e355` | fresh SHA256 |
| [00000040.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000040.pcap) | 1082 | `ae4d7a75e7be83b88d2abfdfdc41c6f5389cc4af01d98ce49c951baed8ee8d0e` | fresh SHA256 |
| [00000042.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000042.csv) | 3221 | `f92ba753584abd04b83aade9ada26a5d260032dc88f5343e0da89f51ae7e2b46` | fresh SHA256 |
| [00000042.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000042.log) | 169 | `e79f4d6532237031d93ceeb5d0b047694ba99b85d59b87a6901defd830b1c4ce` | fresh SHA256 |
| [00000042.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000042.pcap) | 1362 | `66c3b9bc0c6e36efb8557f90206cf0c9b3aabb173f5a96f78ba9534b106d85fb` | fresh SHA256 |
| [00000044.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000044.csv) | 3297 | `26b25f4361314b6bf3afd1b508e8d7b54e6ef7c7817a40adf34e7ecce2ba180f` | fresh SHA256 |
| [00000044.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000044.log) | 169 | `c80f071df45778cb72938b70f3e07e3ee85f8a6dc66e47f169553713e8b791f2` | fresh SHA256 |
| [00000044.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000044.pcap) | 1576 | `13b3073ec4f7903040895f27e7024c0d39604c7587b66e4b07cf159094683ac9` | fresh SHA256 |
| [00000045.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000045.csv) | 1661 | `fa889d438ab6662b48ed4e475d52b7fb572b312a2cf9e3cac022bfaad57fae0a` | fresh SHA256 |
| [00000045.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000045.log) | 21 | `05a6cc7e61bc68d20b22eb3a3cc8730282f0298a12a4954c70cfe1b0949d021c` | fresh SHA256 |
| [00000045.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/plaintext/00000045.pcap) | 174 | `e63ef84dfd07e6a3016878be7eefa7a5290f3f9b055f71178d5662a2f1b2b35d` | fresh SHA256 |

### `sdn_lab/validation/windows_5_j3wu_6/portscan`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [00000000.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000000.csv) | 238481 | `15934f55ba09a6a3320c6639a873fca97ca3f1a08a29e2e1801ff8c2e6cca923` | fresh SHA256 |
| [00000000.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000000.log) | 27 | `d4679953404d7f6d682258c7ffd8b81504432fd8e27e40a63910ac56b52ad401` | fresh SHA256 |
| [00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000000.pcap) | 93756 | `ac9f28df2982d2f8e7071adb802dc18289d165c3165ca12a53a8e8de966e6472` | fresh SHA256 |
| [00000001.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000001.csv) | 242971 | `6ae132d9de468615913e8e6c82dc61645a5a15572831cd0bd561be5da15e2d9d` | fresh SHA256 |
| [00000001.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000001.log) | 27 | `aea04a1c150b56ede0190f19dc552aff2bf63b4f6f2c0b7f4158de2253f9a30d` | fresh SHA256 |
| [00000001.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000001.pcap) | 95070 | `40030bbcfa42f4d7dd8aa85df182b89508b40035c5a671b3a2194336f18bf3a8` | fresh SHA256 |
| [00000002.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000002.csv) | 155408 | `683cf065fe5a3cd01fc4239a34b2868eab5b70ad6c0a4e14c983e674a645babf` | fresh SHA256 |
| [00000002.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000002.log) | 25 | `179a680568231d0e180189ee3cafa3c22bbc15be738685546d679e041cfd9f21` | fresh SHA256 |
| [00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000002.pcap) | 60468 | `fe9ca3e5b928832d3e9eb927700322c20fb9479198557aa6a0706b1c3e4fea12` | fresh SHA256 |
| [00000003.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000003.csv) | 336761 | `e599d4f1884dee7c526fc608ec56a8b5b7f8a2815881f311746c1de107c3c2cf` | fresh SHA256 |
| [00000003.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000003.log) | 27 | `f40acf6d87bb0da28e7282ba543a7af680d729fa0522ab54a9a2a93e7501e88b` | fresh SHA256 |
| [00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000003.pcap) | 133456 | `05a7aa05995dc729c8d9f84b9b713e986d1d7e528fe8a44998568ef8e933c5c6` | fresh SHA256 |
| [00000004.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000004.csv) | 122787 | `0e2ea2da62d14f71131710bd56c1b30ac2722f70d8d043769d16f65f443005bc` | fresh SHA256 |
| [00000004.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000004.log) | 25 | `12d772cec1700a037f6728e1eadba6aaa4e483fcfb11015bd4de352c710ca10b` | fresh SHA256 |
| [00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000004.pcap) | 47766 | `a735b50e69c0562d3ebb1ffdcba9e9f21405a668085730fa30fbcd176ee003ef` | fresh SHA256 |
| [00000005.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000005.csv) | 11296 | `5d047185335bb77e9be2e03a15fc82d02fa2d870fd60a70fe1ca925944d141df` | fresh SHA256 |
| [00000005.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000005.log) | 23 | `4c9f652ce05635d75d0d8b60697a7f006fb801b5c11c808aa8ab9f363d37efdb` | fresh SHA256 |
| [00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/portscan/00000005.pcap) | 4100 | `9f8bc25148fac5d497c069046a727cd5fc94a4fce343ff5d8ff381d16869dd1d` | fresh SHA256 |

### `sdn_lab/validation/windows_5_j3wu_6/pqc`

| Artifact | Bytes | SHA256 | Verification / prior hash source |
|---|---:|---|---|
| [00000000.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000000.csv) | 4512 | `b2b3b0fdc532ea56787b1dd46a2e02f5e94ad010bfa79a160fe664a0a37d7894` | fresh SHA256 |
| [00000000.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000000.log) | 388 | `5b06a1c1da93a419b6f4d7414fe02369a65c751f9d3652bd1805846f7f9041e6` | fresh SHA256 |
| [00000000.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000000.pcap) | 17354 | `da10fe38803cbd59ec13be774f02f667b2a9d67054cac1a6aab3dca414c10428` | fresh SHA256 |
| [00000001.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000001.csv) | 3644 | `7cf23dcfdde9a1b1a4f21840ea9c8ac85d96a1731b3f36c388c1aa37fd57fe96` | fresh SHA256 |
| [00000001.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000001.log) | 242 | `319422206b702e04e85bda861a7da6eb5d95217a308fa418b412242853bddea6` | fresh SHA256 |
| [00000001.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000001.pcap) | 10390 | `9d9338b2e41b3fb50969969882dfc539d26f1e0c565f63bb211004f79f46691d` | fresh SHA256 |
| [00000002.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000002.csv) | 2614 | `26a93a2888f7819936632d9bf989ce6f1310cbeb1cba079e9a62aa48ffdbd367` | fresh SHA256 |
| [00000002.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000002.log) | 169 | `3a729de4886b1fcdca5ede6756ae1a0b7089b63f4f54c2683b3b8a42eb4561b5` | fresh SHA256 |
| [00000002.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000002.pcap) | 6877 | `94561ea1d6ef4ca14cb5cde99857522375673ce53c23226178b6414d9eaced41` | fresh SHA256 |
| [00000003.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000003.csv) | 4243 | `092d4128681c4777dc648b5f82ce135ae1bdb2ec42c06ddc279709160cff3561` | fresh SHA256 |
| [00000003.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000003.log) | 242 | `08736923a6186217430c9a5fb2a86cb2a6cee579a243a6056a8ec42671873ae9` | fresh SHA256 |
| [00000003.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000003.pcap) | 11021 | `6624a6b75f617063c6f4a4913ffe0056f481add571e4c85ed59ddb42ded9abec` | fresh SHA256 |
| [00000004.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000004.csv) | 4252 | `48ac87734e7a4c697815a4e51b5f81acc0e4552ecd7b37e2377c6995a16e34a5` | fresh SHA256 |
| [00000004.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000004.log) | 315 | `08d134035071c1fd2a59817249e0880450481d19ec28f89252db24ea955047e3` | fresh SHA256 |
| [00000004.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000004.pcap) | 13356 | `dcd0ab584047433b45b6614775784ee269c1e15867563279f0a83af52c5fa123` | fresh SHA256 |
| [00000005.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000005.csv) | 6813 | `bb8c706f32605e681323f2a2cfad1db41882cbec0c2ea63f53e9406629df5c89` | fresh SHA256 |
| [00000005.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000005.log) | 461 | `8b5d606580930b2e648478caafc17dbd65f0d69a7a323813d9357ecad967e11d` | fresh SHA256 |
| [00000005.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000005.pcap) | 21379 | `7c8f948d5eb8ae9f8d7e994f49840ad86434d685cb9ecde421b8422dafc1be3a` | fresh SHA256 |
| [00000006.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000006.csv) | 4304 | `2b3dc784074478f61f9bbd5fb236f3f58da047cc4b904a15e76d06e76631b692` | fresh SHA256 |
| [00000006.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000006.log) | 315 | `d284a83c759537b845c628b55661c1559f319baf707578833531759a617f5c4c` | fresh SHA256 |
| [00000006.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000006.pcap) | 13672 | `3f74c7c1a65208a7ca9fbb430accca9ad5d044ccad66d4e6f581a18fc097fd96` | fresh SHA256 |
| [00000007.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000007.csv) | 4060 | `68fa06aa153656148f862fea48c943dcf4a477eedca3b025c585593c72cffacb` | fresh SHA256 |
| [00000007.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000007.log) | 242 | `cbe95842d7aa48cfbb8638a781e15e8eea47d4e376063e3a2355d5a0101b3d53` | fresh SHA256 |
| [00000007.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000007.pcap) | 10629 | `0797ab7e96cff6c4ec6417612426c31ea5c6de50082c279b21a9cf93f9623aa2` | fresh SHA256 |
| [00000008.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000008.csv) | 5288 | `4a6d59ed0e487e775c1e12c7704bf6e978529e6da7cf3b3279cfc6cd353a3f82` | fresh SHA256 |
| [00000008.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000008.log) | 388 | `0c9171cae467215cf92468ea214a5ef55c2acd8ff58cc1077346eb52bd8ec27d` | fresh SHA256 |
| [00000008.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000008.pcap) | 17698 | `bc815196eb7c7a476838cd2e79a3637f10b3d689732c932ad30eb0d7ac0f8dbd` | fresh SHA256 |
| [00000009.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000009.csv) | 5617 | `bc674282dd1e681890176320a9c9783411af988c283cf7b078d673a39b380680` | fresh SHA256 |
| [00000009.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000009.log) | 461 | `27c7f806cf5bee0d23c36cac31b90aabd168de28e53c3153183d99bdc9d7bb46` | fresh SHA256 |
| [00000009.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000009.pcap) | 21000 | `ffbe7f70d235722eda6323c309df49a81da31f08c4bf44cc036dbfd7f01c9c12` | fresh SHA256 |
| [00000010.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000010.csv) | 5425 | `bd7865031c4a70f33e4444232fb302d789976fb7d299dad4fe391781629abd83` | fresh SHA256 |
| [00000010.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000010.log) | 388 | `0c9171cae467215cf92468ea214a5ef55c2acd8ff58cc1077346eb52bd8ec27d` | fresh SHA256 |
| [00000010.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000010.pcap) | 17704 | `7a7b69a4fa0d96fa60656caab4da4b34c5bcf0547c99c02172c65db14d1a2826` | fresh SHA256 |
| [00000011.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000011.csv) | 5753 | `bf3016c43abafe5ccbb6dcbe742c04c128f7c85c81d666be338685c84a061dc8` | fresh SHA256 |
| [00000011.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000011.log) | 461 | `2cca80515c52bbb7a3e52dca5198311a5bd09524eca59dce92b9bf66078cc610` | fresh SHA256 |
| [00000011.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000011.pcap) | 20978 | `9fbadc12361802f5b914afc2ecec93b14b99050a17d31efca97dacc67bec8573` | fresh SHA256 |
| [00000012.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000012.csv) | 6737 | `6d70c591b5165d8f73cc85209e5639da78fbdde489502648ab4c6aaaeda4308c` | fresh SHA256 |
| [00000012.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000012.log) | 534 | `d2067b17cdaf09b26f20cd8855affd2f47bc9d5a54b056e5479ee2faa5209276` | fresh SHA256 |
| [00000012.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000012.pcap) | 24091 | `3ccb050789046ca322233d754694e994b9bfcba45fd44eaa41f47d902a63789c` | fresh SHA256 |
| [00000013.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000013.csv) | 4728 | `dc91e50f64f8cdf04ed11e638ea6990ef65dc58d576cd9e515998e9ae3662ca7` | fresh SHA256 |
| [00000013.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000013.log) | 315 | `0a05d335884ca39e87d78bd464b7fe622f9233ec59b5f212f69f2f1b13c88740` | fresh SHA256 |
| [00000013.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000013.pcap) | 14518 | `b6e692d7d81e5edc5600f1c41d04329b136a38be0a24ecd1fe5cc2e583f309ad` | fresh SHA256 |
| [00000014.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000014.csv) | 5193 | `2653a46db6e3e90130741a76741dabdd7f57ef048bc50a3f54154da400cd11c9` | fresh SHA256 |
| [00000014.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000014.log) | 534 | `03809d90ba9d3543ea2fdde3809f1fa9bfccce3c346c0c034cd8f4c5a1c6dc09` | fresh SHA256 |
| [00000014.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000014.pcap) | 21006 | `28e1b417f11dadd128b7df231ac597c607ff9cfbdd38940c383742c1e341bcb0` | fresh SHA256 |
| [00000015.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000015.csv) | 4335 | `d7835ec316bad50be8f4e759f91fa23e00505bc1b6dcabb9a27ef54add78b57e` | fresh SHA256 |
| [00000015.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000015.log) | 315 | `aeea1f5d64bfa02a0dbb754db89cc3fb18975203f9618e6efe4bd9c4b20913f7` | fresh SHA256 |
| [00000015.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000015.pcap) | 13959 | `89bc540b487acdcb585cc61b8d56fe04352bad83e534497793e9388ee6f3dd05` | fresh SHA256 |
| [00000016.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000016.csv) | 4062 | `3acc2f4eddb53c52da4c3c78beb4a149881fbf48ba16d21835ebd8ffcfecb92e` | fresh SHA256 |
| [00000016.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000016.log) | 242 | `8b6a3cf3ed79c5173376e68fa8d2c281662e6855b48be751b7302b0f4f8a3429` | fresh SHA256 |
| [00000016.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000016.pcap) | 10539 | `ab48d7a4310d0502b99feea957ba0792fbb9a57b6fe20db2be32f113d93fbe87` | fresh SHA256 |
| [00000017.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000017.csv) | 4580 | `108819b1bc8bf5e6a547036c61d0f4e94d09b949b12579a490c723b6c053b983` | fresh SHA256 |
| [00000017.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000017.log) | 388 | `0e4cf3497ddb6fce1ed11b5b48cb11bd6dd62d028f41ee181a68878df427bad1` | fresh SHA256 |
| [00000017.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000017.pcap) | 17123 | `625fde62ebae2a6e9c6bcd709f7702823a2bb43b2edc3036226214b7b17de624` | fresh SHA256 |
| [00000018.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000018.csv) | 4318 | `d4b938937494cb59018cc626bbe91e5450754a7f0781f56934fbce0c9db51a45` | fresh SHA256 |
| [00000018.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000018.log) | 315 | `aeea1f5d64bfa02a0dbb754db89cc3fb18975203f9618e6efe4bd9c4b20913f7` | fresh SHA256 |
| [00000018.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000018.pcap) | 13968 | `6621a407900d482d54d8b62c2f5db94f011f3b9e15cba7475666c6a0ab1dcd34` | fresh SHA256 |
| [00000019.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000019.csv) | 5167 | `8180a3c2db28b44cb3ee3b3aea27077c42bd8571198c638529fbade51d9c6fa1` | fresh SHA256 |
| [00000019.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000019.log) | 534 | `4b421f449c590963df8c9802c7162125cda2996675b90eabfeaddaf775f40bea` | fresh SHA256 |
| [00000019.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000019.pcap) | 20969 | `32ee30de9eb3db8eb3b5ae7cbfb2ce43aea11e67cc11d0db99fa95a6565c1c11` | fresh SHA256 |
| [00000020.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000020.csv) | 4686 | `b874f909d5d5d871c503d7360bc55455232bf978589b071cc43296a11fa13657` | fresh SHA256 |
| [00000020.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000020.log) | 388 | `710b152b4f2cbfb3676de89c9365ccec1e068485059615fc0f7b7796f198e398` | fresh SHA256 |
| [00000020.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000020.pcap) | 14247 | `0dd421d711ba286d09b91c05a4e1d63cb4809834a9b482e1f3ca865064a24a0f` | fresh SHA256 |
| [00000021.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000021.csv) | 4245 | `735dab3c87fae8ddfbb043b92f5e0eced1153093da5128c80064b89c2485183c` | fresh SHA256 |
| [00000021.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000021.log) | 242 | `ea79cfac4a55e5fe738babe9ba5fcb428f48167f9a2e335c6ac1b1604c2d13df` | fresh SHA256 |
| [00000021.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000021.pcap) | 10834 | `e8708cd3c2119bc06334fcae29167efba406bd178f6d57d31eed9c7e097d0b34` | fresh SHA256 |
| [00000022.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000022.csv) | 3900 | `4a38cde612d9f758c820faea40c68cc60c6f3afdf515f853ed4f048a0d14a1d7` | fresh SHA256 |
| [00000022.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000022.log) | 388 | `d1759ae7e54950d66a9476c5237a239cd96ec2b3de205ec28d9fe3c1f08ce898` | fresh SHA256 |
| [00000022.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000022.pcap) | 13711 | `dafbee68aeeabf1e062b4750dbddf1d38acba1b6271846572492b7a5502fca32` | fresh SHA256 |
| [00000023.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000023.csv) | 5516 | `a90f505d953c66fe34cb16fff8ac912d7fae10eb882ae00a4f94919ad1f2a1c6` | fresh SHA256 |
| [00000023.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000023.log) | 315 | `e2466dbf07a466c7741908fd5490db0e47a6a0be2b0f8b916fcf0ae1f52434f2` | fresh SHA256 |
| [00000023.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000023.pcap) | 14393 | `11b02b44207db2a7e80044b291cc350a076b526205bfece4e64cf5782f6cff3b` | fresh SHA256 |
| [00000024.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000024.csv) | 3666 | `9c1a6ebca1acf3a01f3cc79ec4eb2fad189eec91110c2bab93a0baab70e250f5` | fresh SHA256 |
| [00000024.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000024.log) | 242 | `8b6a3cf3ed79c5173376e68fa8d2c281662e6855b48be751b7302b0f4f8a3429` | fresh SHA256 |
| [00000024.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000024.pcap) | 10482 | `c189e3c6231827d0f901102fd22eabcf86fb60b6ce1772c0fc12c59b420d2f71` | fresh SHA256 |
| [00000025.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000025.csv) | 4679 | `aca806f7630be6d9ba4851ef166a7c394a7b484fd1da4c7c771585928796deab` | fresh SHA256 |
| [00000025.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000025.log) | 315 | `b2332fc2a50a09f7b6409687af203d7c1d7b62f1b2eef8436d48ff49c5a1ef5e` | fresh SHA256 |
| [00000025.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000025.pcap) | 14249 | `76174e736f4c46a49c968786a18a73b962b46a7ee749fc64df2d006d32631383` | fresh SHA256 |
| [00000026.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000026.csv) | 5222 | `d20013d5f69da516091e0d61f00e1938cb9bf6f82c3fba51c249fe6ae1143e86` | fresh SHA256 |
| [00000026.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000026.log) | 461 | `232834a66d97ecd924841619a911698a0cb10591443b25f313f573b0e55d8ba9` | fresh SHA256 |
| [00000026.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000026.pcap) | 20737 | `6ea1cf011851cda42e04c6e2cd2121325b108a1a4073ba776aac97d0d50712b1` | fresh SHA256 |
| [00000027.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000027.csv) | 4317 | `5ff89575fc0e73b47ba12cebebdb7efcda123dbe7826a019026d02293810539f` | fresh SHA256 |
| [00000027.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000027.log) | 315 | `26d1a4db61453de2f1d4f24ca2a098feb936b0b8f056a815bb69e2db15b637d3` | fresh SHA256 |
| [00000027.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000027.pcap) | 14055 | `f242264572d4d0f70b5faf3605fd9c9dacd8faa1fbd8398dd8ea6466f66b08ad` | fresh SHA256 |
| [00000028.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000028.csv) | 4734 | `527323393afbc9699a034772e39c43fcf8f4a6055b8d751f5689d10cb8dfa00b` | fresh SHA256 |
| [00000028.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000028.log) | 315 | `aeea1f5d64bfa02a0dbb754db89cc3fb18975203f9618e6efe4bd9c4b20913f7` | fresh SHA256 |
| [00000028.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000028.pcap) | 13980 | `1b77d6eca5eae6d3082235fd312e1b2fbabac3a061526cec3450530bc0664b9c` | fresh SHA256 |
| [00000029.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000029.csv) | 4296 | `ba5e97a155d115330e7bc9dc97e74590c0bc0036dd4bd146beaa535e97bf6b70` | fresh SHA256 |
| [00000029.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000029.log) | 242 | `90f1f168736619ef8f1eebfe75751a43356ca9224903e8115581695b72ee6ae0` | fresh SHA256 |
| [00000029.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000029.pcap) | 14066 | `88a8465da1212475bb2fd01801e1be06c2178d41eb6976e2bbe0fa298f1844f5` | fresh SHA256 |
| [00000030.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000030.csv) | 3656 | `d510d122720f75cd72f5cff4fb1052c5d19e20fbb0310c4a6f44c1cca6dced1a` | fresh SHA256 |
| [00000030.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000030.log) | 242 | `8b6a3cf3ed79c5173376e68fa8d2c281662e6855b48be751b7302b0f4f8a3429` | fresh SHA256 |
| [00000030.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000030.pcap) | 10524 | `f6173c6b370d8576c33e7f6367d14f3d9e1059e649cb1370895e6692fc7aa642` | fresh SHA256 |
| [00000031.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000031.csv) | 4699 | `241709671d00a023a9b7b7e4b00c0925bbcd53fb34cab5feeaac5c7f0221868d` | fresh SHA256 |
| [00000031.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000031.log) | 242 | `dcd75691d691f2805504d7fd81b74c4a837d05a8cfccd8056369b6ba1fa95d75` | fresh SHA256 |
| [00000031.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000031.pcap) | 13858 | `b0fbf93ceba2e00f5db5b0d50f3933c5189f8b4feccc693194a6bbdeac96c4f5` | fresh SHA256 |
| [00000032.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000032.csv) | 1976 | `5a4f59fb21e80e8bac020c9e4a8e1855f77b4d9d6a53b9d689d5be62df0e334f` | fresh SHA256 |
| [00000032.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000032.log) | 96 | `bdd9c8451f08d09f4c2992d4f1821f571db602725ca1850d7944a1a559fedf50` | fresh SHA256 |
| [00000032.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000032.pcap) | 3753 | `6f225c6bdd61db65b9ebcca8cd5a399ce35b159f990747724e06ef2022338960` | fresh SHA256 |
| [00000033.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000033.csv) | 5168 | `dafaa272888ef8a9e7ef9bab7962c9ef0dd01e52dc7a405f3addf69567e89fb5` | fresh SHA256 |
| [00000033.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000033.log) | 315 | `0bdb70cdbf28e714fc54617cf3064f8f50a791f07456292226c6e1a1d6bbb92a` | fresh SHA256 |
| [00000033.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000033.pcap) | 14203 | `bdf1cf3ba0af29b81ec69fa977e4a059ea98b4502856d75ed26869672f77f520` | fresh SHA256 |
| [00000034.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000034.csv) | 4309 | `f80b3aa11a284f52a51a8accb1e58208746e594c4bc2bd56c0d66c0094bb4b5e` | fresh SHA256 |
| [00000034.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000034.log) | 388 | `0519031e93f50c3fee8415a28a9e00ad3a02d705d90854a594099682cbc0673b` | fresh SHA256 |
| [00000034.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000034.pcap) | 14522 | `bfd26f90572bf81d12953b84a3ea5f304bd8664852de71a6a47453c8ea43e183` | fresh SHA256 |
| [00000035.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000035.csv) | 5262 | `8778eb0a188326007cb62b7e81805931b95da25f042fc3bf35955207f600ff4d` | fresh SHA256 |
| [00000035.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000035.log) | 461 | `232834a66d97ecd924841619a911698a0cb10591443b25f313f573b0e55d8ba9` | fresh SHA256 |
| [00000035.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000035.pcap) | 20788 | `6cb51d609f4e6f529fff933cdad6ff641fbf8e60ab0ef9805bfe2841709828dd` | fresh SHA256 |
| [00000036.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000036.csv) | 3818 | `b4a608c192173a91e8ddc0ca62f62f098274bc09970e19bb4bea10047a77a37b` | fresh SHA256 |
| [00000036.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000036.log) | 242 | `7ceb1dd946111520908134e4a21d655072d2d8bb1fb3a829c85d5160129f83bb` | fresh SHA256 |
| [00000036.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000036.pcap) | 13332 | `2353eb450761d4003fa99960c45f59ce61dbfee68bbb28a2a7277134bde655d4` | fresh SHA256 |
| [00000037.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000037.csv) | 4683 | `1c5cb83d96949ad071a54ebefd279b01a49541b5e408c972c44b8560f53d8e93` | fresh SHA256 |
| [00000037.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000037.log) | 315 | `0d14983aea6fab7d16b5a34ea7fea1660082073d5efe8c1b8611dbbb4439c55b` | fresh SHA256 |
| [00000037.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000037.pcap) | 13851 | `2b6497054fbd96c3624a812be4bf663270cbd55e9fbbc654b2fbbb60f99a3067` | fresh SHA256 |
| [00000038.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000038.csv) | 4960 | `f1cdee7baf033a51762c8065775469fd60ab7aee3f89b7b2962d7ac09e2123d6` | fresh SHA256 |
| [00000038.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000038.log) | 388 | `9fadc483e434a5297dd4e1433c7aea1b96809a87437dfb7bcbb439c96b514bae` | fresh SHA256 |
| [00000038.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000038.pcap) | 21179 | `4192bf57e380ad34a9ce292ca3db2b15779cde0421f62fc9e6ef143c83e5fdd9` | fresh SHA256 |
| [00000039.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000039.csv) | 4236 | `f7b42daf0e53b958b86bd350706b21ff99ad1edfa1e08d29226a0455658b9b8a` | fresh SHA256 |
| [00000039.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000039.log) | 242 | `08736923a6186217430c9a5fb2a86cb2a6cee579a243a6056a8ec42671873ae9` | fresh SHA256 |
| [00000039.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000039.pcap) | 11015 | `c1e82ad05cb46d0f275280b4d54f203eed19a6ad66f9d79f627b77e88e20f4ed` | fresh SHA256 |
| [00000040.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000040.csv) | 5133 | `b32a05036e6051564dd3672e3b147f25be76d4ad02d104c494b81ca863350e12` | fresh SHA256 |
| [00000040.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000040.log) | 461 | `4721ec1566681eda792f83573c4e86fc57bc7cbd6934f6599da71aac29d59131` | fresh SHA256 |
| [00000040.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000040.pcap) | 20034 | `ef0bd10d1d1194a9179b5c5d7c11832397d7c02236e6583b974685fb54123b76` | fresh SHA256 |
| [00000041.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000041.csv) | 5740 | `adbeff9b607c3c238fb6ac45f6bc7f9d135fbc62440ae3de870a48aee02c436e` | fresh SHA256 |
| [00000041.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000041.log) | 534 | `4e126ee39f70a0171d11498fd6af001c310d75ae28c1e97a5538fba739c518b8` | fresh SHA256 |
| [00000041.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000041.pcap) | 21215 | `22774fd3376a577ad1a5e54f7681d8be1c0d8cae51f318ca35a445f824af4a4a` | fresh SHA256 |
| [00000042.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000042.csv) | 5021 | `33492b142cd47624e4bc31c87338ff3e92a7499b0e5d8a6b4998e1aff68d5902` | fresh SHA256 |
| [00000042.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000042.log) | 388 | `b42829180b03567e121dd14ebfcebf6bc6c025af7eff9e41446ad13f1f6b62e8` | fresh SHA256 |
| [00000042.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000042.pcap) | 17579 | `d74332f27b1f4687f9b5f1a8417cf011a94f5a5e37b47bee7eeb32f6992c53f9` | fresh SHA256 |
| [00000043.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000043.csv) | 2633 | `ec52f1e53c010ec46f1a9e1c41634bc24d1e9160fc8e2991581a3767b3768f1f` | fresh SHA256 |
| [00000043.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000043.log) | 169 | `5717578ea4e81ec3dbc6b97359ed059dc8e9e0277187340cdc58bad6328c9427` | fresh SHA256 |
| [00000043.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000043.pcap) | 6940 | `42ed7f9db1fa8f8eb29ca02a8369dda32c26fbfcb44d8e47970e491bd18c4526` | fresh SHA256 |
| [00000044.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000044.csv) | 3914 | `2afb525eba905c9e06201fc2853d29a701b669e2268e2a469b53579d9a01e829` | fresh SHA256 |
| [00000044.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000044.log) | 315 | `dda590f54db7a19490c9889d926b38aa0108ddecf103161d78095175affb86e4` | fresh SHA256 |
| [00000044.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000044.pcap) | 13795 | `593fe61278cd5bd6dc93e4822d0db2a2bfa0b1add5597dae8d58b42daaffb19a` | fresh SHA256 |
| [00000045.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000045.csv) | 4398 | `4306d95a94047357e1cd1651a307b1ada0ed7a7454530510761cfbb32b54b249` | fresh SHA256 |
| [00000045.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000045.log) | 461 | `1f99974c7102e73571348c6cfa920d19be6c741cd89032ffec00be2799694cf9` | fresh SHA256 |
| [00000045.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000045.pcap) | 14264 | `ca2424f47e8be44b4c68812c5a765fc30b1eeae6d29cfb62d1be04bfc8ec175d` | fresh SHA256 |
| [00000046.csv](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000046.csv) | 3019 | `3ab1027e189cf79c77a8d3a1652401333de7da26376975db898332046ed99835` | fresh SHA256 |
| [00000046.log](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000046.log) | 169 | `69191c9819d8191acb308673489579830622841f116d8d8b7784eb4be360bb2d` | fresh SHA256 |
| [00000046.pcap](/home/vboxuser/Desktop/Quant_enc/sdn_lab/validation/windows_5_j3wu_6/pqc/00000046.pcap) | 7129 | `fd59ad2fd7b38aa4eb4361126c7334bcbd6a594701dfa7c736417955d48763ed` | fresh SHA256 |

## New evidence and self-verification

[verification.json](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/verification.json) records completion/limitations and consistency checks. [new_evidence.sha256](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/new_evidence.sha256) hashes the final report, index, inventory and new analysis outputs (excluding itself). The index and inventory do not recursively contain their own hashes. Regeneration script: [consolidate.py](/home/vboxuser/Desktop/Quant_enc/lstm_pilot/goals_2_3_1_0meqsw5u/consolidate.py).
