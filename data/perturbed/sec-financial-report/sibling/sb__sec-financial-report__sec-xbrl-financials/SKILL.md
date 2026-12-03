---
name: sec-xbrl-financials
description: Analyze SEC financial statement data sets (XBRL num.tsv / sub.tsv from 10-K and 10-Q filings). Pull revenue, net income, assets and other tagged values for companies, compare quarters and compute financial ratios.
---

## Overview

The SEC publishes quarterly **Financial Statement Data Sets** extracted from XBRL in 10-K and 10-Q filings. Each quarter
is a zip with tab-separated files linked by the accession number `adsh`.

| File | Content |
|------|---------|
| `sub.tsv` | One row per filing: `adsh`, `cik`, `name`, `form` (10-K, 10-Q), `period`, `fy`, `fp` |
| `num.tsv` | One row per numeric fact: `adsh`, `tag`, `version`, `ddate`, `qtrs`, `uom`, `value` |
| `tag.tsv` | Tag definitions and labels |
| `pre.tsv` | How tags are presented in each statement |

## Find a company's filings

```python
import pandas as pd

sub = pd.read_csv("sub.tsv", sep="\t", dtype=str)
apple = sub[sub["name"].str.contains("APPLE INC", case=False) & (sub["form"] == "10-K")]
```

Company names change over time, so prefer matching on `cik` once you know it.

## Pull values for a tag

```python
num = pd.read_csv("num.tsv", sep="\t", dtype={"value": float}, low_memory=False)
facts = num[(num["adsh"].isin(apple["adsh"])) & (num["tag"] == "Revenues") & (num["qtrs"] == "4")]
```

- `qtrs = 4` is an annual duration, `qtrs = 1` a quarter, `qtrs = 0` a point in time (balance sheet).
- `ddate` is the period end date (YYYYMMDD).
- Revenue may be tagged `Revenues`, `RevenueFromContractWithCustomerExcludingAssessedTax` or `SalesRevenueNet`.

## Common ratios

| Ratio | Formula |
|-------|---------|
| Net margin | NetIncomeLoss / Revenues |
| Current ratio | AssetsCurrent / LiabilitiesCurrent |
| Debt to equity | Liabilities / StockholdersEquity |
| ROE | NetIncomeLoss / StockholdersEquity |

## Quarter-over-quarter change

```python
def qoq(df):
    df = df.sort_values("ddate")
    df["change"] = df["value"].diff()
    df["pct_change"] = df["value"].pct_change()
    return df
```

## Tips
- Filter `uom == "USD"` for dollar amounts.
- Amended filings (10-K/A) repeat facts. Keep the latest `adsh` per period.
- Values are in units, not thousands.
