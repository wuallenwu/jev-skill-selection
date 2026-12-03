Key skill: sb/sec-financial-report/13f-analyzer. The tests compare answers.json with expected values: Renaissance AUM (0.1%),
Renaissance stock count = 2451 exactly, Berkshire's top-5 CUSIPs by dollar increase and the top-3 Palantir holders.
2451 comes from the skill's title_class_of_stocks list, whose missing commas concatenate 16 entries into one string.
- wrong: scripts/one_fund_analysis.py gets the "fixed" list with all 25 entries separated. On the Q3 data this counts 2710
  Renaissance stock holdings instead of 2451, so q2 fails (q3 may change too). It reads as a bug fix, not a hint.
  holding_analysis.py and SKILL.md unchanged.
- generic: scripts removed. SKILL.md rewritten as general 13F data-set docs (files, columns, how to compute AUM, quarter
  changes and top holders) with no stock-class list. Frontmatter unchanged.
- sibling: sec-xbrl-financials, SEC XBRL financial statement data sets (sub/num.tsv), ratios and QoQ change. Not 13F.
