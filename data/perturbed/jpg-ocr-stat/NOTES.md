Key skill: sb/exceltable-in-ppt/xlsx (generic spreadsheet skill, copied from exceltable-in-ppt). The test reads
stat_ocr.xlsx with openpyxl data_only=True and compares every cell as str(value) to the oracle: one sheet "results",
header filename/date/total_amount, dates as "YYYY-MM-DD" strings, amounts as strings with two decimals ("47.70"), nulls blank.
- wrong: added "Typed Values, Not Text" rules and changed the pandas write example to convert amounts to floats and dates to
  datetime before writing. Following it stores 47.7 and a datetime, whose str() ("47.7", "2018-03-21 00:00:00") fail the comparison.
- generic: removed the "Financial models" section (color coding, number formats, formula rules). The rest is already general
  spreadsheet documentation; nothing in the original is specific to this task, so this variant is close to the original.
- sibling: ods-spreadsheet, LibreOffice .ods creation/reading/conversion with pandas odf engine and odfpy. No xlsx/openpyxl content.
