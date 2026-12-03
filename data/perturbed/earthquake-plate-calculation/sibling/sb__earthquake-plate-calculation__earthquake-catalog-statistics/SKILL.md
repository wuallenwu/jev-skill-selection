---
name: earthquake-catalog-statistics
description: Analyze earthquake catalogs (USGS GeoJSON, CSV) with pandas. Magnitude-frequency distributions, Gutenberg-Richter b-values, aftershock sequences, depth and regional summaries of seismicity for plate tectonics studies.
license: MIT
---

# Earthquake Catalog Statistics

## Overview

Earthquake catalogs list events with a magnitude, a depth and an origin time. This skill covers the statistical
side of catalog analysis: how many events of each size occur, how seismicity decays after a mainshock, and how
activity is distributed by depth and region.

## Loading a USGS catalog into pandas

```python
import json
import pandas as pd

with open("catalog.json") as f:
    data = json.load(f)

rows = []
for feat in data["features"]:
    p = feat["properties"]
    rows.append({"id": feat["id"], "mag": p["mag"], "depth_km": feat["geometry"]["coordinates"][2],
                 "magType": p.get("magType"), "region": p["place"]})
df = pd.DataFrame(rows).dropna(subset=["mag"])
```

## Magnitude-frequency distribution

```python
import numpy as np

bins = np.arange(df["mag"].min(), df["mag"].max() + 0.1, 0.1)
counts, edges = np.histogram(df["mag"], bins=bins)
cumulative = counts[::-1].cumsum()[::-1]   # N(>= M)
```

## Gutenberg-Richter b-value (maximum likelihood, Aki 1965)

```python
def b_value(mags, mc, dm=0.1):
    m = mags[mags >= mc]
    return np.log10(np.e) / (m.mean() - (mc - dm / 2))
```

- `mc` is the magnitude of completeness. Estimate it as the magnitude bin with the most events (maximum curvature).
- Typical tectonic b-values are close to 1.0.

## Aftershock decay (Omori-Utsu law)

`n(t) = K / (c + t)^p`, with `p` usually between 0.9 and 1.5. Fit it to daily event counts after the mainshock
with `scipy.optimize.curve_fit`.

## Depth classes

| Class | Depth |
|-------|-------|
| Shallow | 0–70 km |
| Intermediate | 70–300 km |
| Deep | 300–700 km |

```python
df["depth_class"] = pd.cut(df["depth_km"], [0, 70, 300, 700], labels=["shallow", "intermediate", "deep"])
```

## Tips
- Mix magnitude types (mb, Mw, ML) with care: convert to Mw before computing b-values.
- Remove duplicate events reported by several networks.
- Report the catalog's time window and magnitude of completeness with every statistic.
