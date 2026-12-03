---
name: radar-presence-detection
description: Detect human presence, occupancy and gross body motion from short-range radar I/Q captures (24 GHz CW and 60/77 GHz FMCW). Use when Claude needs to parse radar binary files, compute motion energy, classify empty vs occupied vs moving, or segment recordings into still and active periods.
---

# Radar Presence and Motion Detection

Pipeline: raw radar I/Q → motion energy over time → presence / motion labels.

## When to Use
- Deciding whether a room or bed is occupied from radar recordings
- Flagging periods of large body movement (turning, standing up, walking)
- Segmenting a long capture into "still" and "active" windows before other analysis

## 1. Load the capture

Read the sidecar (JSON/YAML) for sample rate, sample count and sample format, then load the binary:

```python
import json, numpy as np
meta = json.load(open("rec.json"))
raw = np.fromfile("rec.bin", dtype=np.float32)
iq = raw[0::2] + 1j * raw[1::2]
fs = meta["sample_rate_hz"]
```

## 2. Motion energy

Large motion shows up as fast changes in the complex signal. Compute the energy of the sample-to-sample difference in
short windows:

```python
win = int(0.5 * fs)
d = np.abs(np.diff(iq)) ** 2
energy = np.convolve(d, np.ones(win) / win, mode="same")
energy_db = 10 * np.log10(energy + 1e-12)
```

## 3. Classify

| State | Rule of thumb |
|---|---|
| Empty | energy near the noise floor for the whole window |
| Occupied, still | energy a few dB above the floor, no bursts |
| Moving | bursts more than ~10 dB above the still level |

Estimate the noise floor from a known-empty recording, or from the 5th percentile of `energy_db`.

```python
floor = np.percentile(energy_db, 5)
moving = energy_db > floor + 10
```

## 4. Segment

Merge consecutive `moving` samples into events, drop events shorter than 1 s, and report start and end times in seconds.

## Tips
- Remove the DC offset (`iq -= iq.mean()`) before computing energy on CW captures.
- For FMCW, compute energy per range bin and keep only bins in the expected occupancy range.
- Fans, curtains and pets cause false "moving" events; require a minimum event duration.
