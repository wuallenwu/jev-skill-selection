---
name: ckd-egfr-staging
description: Clinical chronic kidney disease (CKD) lab analytics. Compute eGFR with the CKD-EPI 2021 race-free equation, assign KDIGO G and A stages from eGFR and urine albumin-to-creatinine ratio, and flag progression across a patient's lab history. Use for CKD cohort building and nephrology research datasets.
---

# CKD eGFR and Staging

## Overview

CKD is staged on two axes defined by KDIGO: kidney filtration (G stage, from eGFR) and kidney damage (A stage, from
albuminuria). This skill computes both from routine labs and summarizes them per patient.

## CKD-EPI 2021 creatinine equation (race-free)

```python
def egfr_ckd_epi_2021(scr_mg_dl, age, female):
    k = 0.7 if female else 0.9
    a = -0.241 if female else -0.302
    egfr = 142 * min(scr_mg_dl / k, 1) ** a * max(scr_mg_dl / k, 1) ** -1.200 * 0.9938 ** age
    return egfr * 1.012 if female else egfr
```

- Input creatinine must be in mg/dL and age in years.
- The result is in mL/min/1.73m².

## KDIGO G stages

| Stage | eGFR (mL/min/1.73m²) | Description |
|-------|----------------------|-------------|
| G1 | ≥ 90 | Normal or high |
| G2 | 60–89 | Mildly decreased |
| G3a | 45–59 | Mildly to moderately decreased |
| G3b | 30–44 | Moderately to severely decreased |
| G4 | 15–29 | Severely decreased |
| G5 | < 15 | Kidney failure |

## KDIGO A stages (UACR, mg/g)

| Stage | UACR | Description |
|-------|------|-------------|
| A1 | < 30 | Normal to mildly increased |
| A2 | 30–300 | Moderately increased |
| A3 | > 300 | Severely increased |

```python
import pandas as pd

def g_stage(egfr):
    bins = [-float("inf"), 15, 30, 45, 60, 90, float("inf")]
    labels = ["G5", "G4", "G3b", "G3a", "G2", "G1"]
    return pd.cut([egfr], bins=bins, labels=labels, right=False)[0]

def a_stage(uacr):
    return "A1" if uacr < 30 else "A2" if uacr <= 300 else "A3"
```

## Progression

A sustained eGFR decline of more than 5 mL/min/1.73m² per year, or a drop of one G category with a 25% fall in eGFR,
is commonly treated as progression.

```python
def annual_slope(dates, egfr_values):
    import numpy as np
    years = (pd.to_datetime(dates) - pd.to_datetime(dates).min()).days / 365.25
    return np.polyfit(years, egfr_values, 1)[0]
```

## Tips
- Use the same creatinine assay (IDMS-traceable) across time points.
- Confirm CKD only when abnormalities persist for more than 3 months.
- Report both G and A stages, e.g. "G3a/A2".
