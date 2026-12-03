Key skill: sb/dapt-intrusion-detection/pcap-analysis. The tests compare about 40 metrics in network_stats.csv against fixed
values (exact for counts, 1–5% tolerance for rates and entropies), including bidirectional_flows = 1758, which is the number
of flows with a reverse flow divided by 2 (the skill and pcap_utils both divide by 2).
- wrong: the bidirectional-flow code in SKILL.md and pcap_utils.flow_metrics no longer divides by 2 (comment says count
  flows, not pairs). Following it gives 3516 instead of 1758. Every other helper is unchanged.
- generic: removed pcap_utils.py, the helper-module quick start, the CSV-writing section, all calibrated detection sections
  (port scan, DoS, beaconing, benign, dominant protocol), the bidirectional-flow block with its //2, the "38 nodes" hint and
  the CV < 0.5 / > 1.0 comments. Kept scapy loading, counts, entropy, graph degree definitions, IAT, PCR, flow set, time
  buckets. Frontmatter unchanged (its description still mentions tested utility functions).
- sibling: zeek-log-analysis, pandas analysis of Zeek conn/dns logs and NetFlow CSV. No pcap parsing or the task's metrics.
