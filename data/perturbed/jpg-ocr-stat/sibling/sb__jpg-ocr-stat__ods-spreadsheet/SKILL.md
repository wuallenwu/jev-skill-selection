---
name: ods-spreadsheet
description: "OpenDocument spreadsheet (.ods) creation, reading and conversion with pandas, odfpy and LibreOffice. When Claude needs to work with LibreOffice Calc files for: (1) Creating .ods spreadsheets from data, (2) Reading .ods sheets into DataFrames, (3) Converting between .ods, .csv and other office formats"
---

# ODS Spreadsheets (LibreOffice Calc)

## Overview
OpenDocument Spreadsheet (`.ods`) is LibreOffice Calc's native format. pandas reads and writes it through the `odf`
engine (package `odfpy`), and LibreOffice's headless mode converts it to and from other formats.

## Requirements
- `pip install odfpy` for pandas' `odf` engine
- LibreOffice (`soffice`) for format conversion

## Writing an ODS File

```python
import pandas as pd

df = pd.DataFrame({"item": ["A", "B"], "qty": [3, 5]})
with pd.ExcelWriter("report.ods", engine="odf") as w:
    df.to_excel(w, sheet_name="data", index=False)
```

Multiple sheets: call `to_excel` once per DataFrame with a different `sheet_name` inside the same writer.

## Reading an ODS File

```python
df = pd.read_excel("report.ods", engine="odf")                  # first sheet
sheets = pd.read_excel("report.ods", engine="odf", sheet_name=None)  # dict of all sheets
```

- Empty trailing rows in ODS files are sometimes read as NaN rows; drop them with `df.dropna(how="all")`.
- Merged cells are read as a value in the top-left cell and NaN elsewhere.

## Converting with LibreOffice

```bash
soffice --headless --convert-to csv report.ods --outdir out/
soffice --headless --convert-to ods data.csv --outdir out/
```

- `--convert-to csv` exports only the first sheet.
- For a specific CSV encoding and delimiter use `--convert-to 'csv:Text - txt - csv (StarCalc):44,34,76'`.

## Low-level Access with odfpy

```python
from odf.opendocument import load
from odf.table import Table, TableRow, TableCell
from odf import teletype

doc = load("report.ods")
for table in doc.spreadsheet.getElementsByType(Table):
    for row in table.getElementsByType(TableRow):
        print([teletype.extractText(c) for c in row.getElementsByType(TableCell)])
```

## Tips
- ODS stores cell types explicitly (`office:value-type`); strings, floats and dates round-trip through pandas.
- Keep sheet names under 31 characters for compatibility with other office suites.
