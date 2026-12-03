---
name: zeek-log-analysis
description: "Guidance for analyzing network traffic logs (Zeek conn.log, dns.log, NetFlow/IPFIX CSV) with pandas: top talkers, service breakdowns, connection states, byte volumes and summary statistics for network security investigations."
---

# Network Log Analysis with Zeek and pandas

This skill covers traffic analysis from **connection logs** rather than raw packets. Zeek (formerly Bro) and NetFlow
exporters summarize each connection as one record, which is much smaller than a packet capture.

## Loading a Zeek conn.log

Zeek logs are tab-separated with `#`-prefixed header lines.

```python
import pandas as pd

def read_zeek(path):
    with open(path) as f:
        fields = next(l for l in f if l.startswith("#fields")).strip().split("\t")[1:]
    return pd.read_csv(path, sep="\t", comment="#", names=fields, na_values="-")

conn = read_zeek("conn.log")
```

Key columns: `ts`, `id.orig_h`, `id.resp_h`, `id.orig_p`, `id.resp_p`, `proto`, `service`, `duration`,
`orig_bytes`, `resp_bytes`, `conn_state`.

## Loading NetFlow / IPFIX CSV

```python
flows = pd.read_csv("flows.csv", parse_dates=["start_time"])
flows["bytes"] = flows["in_bytes"] + flows["out_bytes"]
```

## Top talkers

```python
top_src = conn.groupby("id.orig_h")[["orig_bytes", "resp_bytes"]].sum().sum(axis=1).nlargest(10)
top_pairs = conn.groupby(["id.orig_h", "id.resp_h"]).size().nlargest(10)
```

## Service and protocol breakdown

```python
by_service = conn["service"].fillna("unknown").value_counts()
by_proto = conn["proto"].value_counts(normalize=True)
```

## Connection states

| conn_state | Meaning |
|------------|---------|
| S0 | Connection attempt seen, no reply |
| SF | Normal establishment and termination |
| REJ | Connection attempt rejected |
| RSTO / RSTR | Reset by originator / responder |

A large share of `S0` and `REJ` records from one host is worth a closer look.

## Hourly activity

```python
conn["hour"] = pd.to_datetime(conn["ts"], unit="s").dt.floor("h")
hourly = conn.groupby("hour").size()
```

## DNS log questions

```python
dns = read_zeek("dns.log")
dns["query"].value_counts().head(20)          # most queried names
dns[dns["rcode_name"] == "NXDOMAIN"]           # failed lookups
```

## Tips
- Zeek timestamps are epoch seconds as floats.
- `orig_bytes` and `resp_bytes` count payload only; use `orig_ip_bytes` for IP-level volume.
- Join conn.log and dns.log on `uid` to attach query names to connections.
