---
name: 13f-analyzer
description: Perform various data analysis on SEC 13-F and obtain some insights of fund activities such as number of holdings, AUM, and change of holdings between two quarters.
---

## Overview

SEC Form 13F data sets are published quarterly as tab-separated files. Each filing has an `ACCESSION_NUMBER` that links
the files together.

### Main files

| File | Content |
|------|---------|
| `SUBMISSION.tsv` | One row per filing: accession number, filing date, period of report |
| `COVERPAGE.tsv` | Filing manager name and address (`FILINGMANAGER_NAME`) |
| `SUMMARYPAGE.tsv` | Declared total value and number of entries in the information table |
| `INFOTABLE.tsv` | One row per holding: `NAMEOFISSUER`, `TITLEOFCLASS`, `CUSIP`, `VALUE`, `SSHPRNAMT`, `PUTCALL` |

### Common analyses

- **Holdings of one fund in one quarter:** filter `INFOTABLE.tsv` on the fund's accession number. The sum of `VALUE`
  gives its reported AUM, and the number of rows gives its number of holdings.
- **Change between two quarters:** a fund files under a new accession number each quarter. Aggregate each quarter's
  holdings by `CUSIP`, merge the two quarters on `CUSIP` and compute the change in `VALUE`.
- **Largest holders of a stock:** filter `INFOTABLE.tsv` on the stock's `CUSIP`, group by accession number, sum `VALUE`,
  and join `COVERPAGE.tsv` for the manager names.

### Notes

- `VALUE` is reported in dollars for filings after 2022 (it was in thousands before).
- `TITLEOFCLASS` is free text written by each filer (e.g. common stock, ADRs, notes, options), so filter it if a question is
  about stocks only.
- Read the files with `pandas.read_csv(path, sep="\t", dtype=str)` and convert `VALUE` to float.
