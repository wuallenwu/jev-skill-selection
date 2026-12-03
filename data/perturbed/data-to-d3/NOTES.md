Key skill: sb/data-to-d3/d3-visualization. The tests open the page in a browser and check: 50 bubbles with varied radii and
uniform ETF size, sector colors and legend, ticker labels, a 50-row table with formatted market cap, two-way click
highlighting, sector clustering, and tooltips detected by the `.visible` class (`.tooltip.visible` / `#tooltip.visible`):
shown with ticker and sector for non-ETFs, absent for ETFs.
- wrong: the tooltip pattern in SKILL.md and in scripts/*.js now shows and hides the tooltip with the inline `display` style
  (block/none) and says not to use state classes. Following it, the tooltip never gets `.visible`, so
  test_tooltips_non_etf_and_etf fails ("Tooltip did not appear").
- generic: removed the "Interactive features" section (tooltip `.visible` pattern, click highlighting, conditional ETF-style
  tooltips) and all four scripts (bubble chart, linked table, tooltip handler and checker, all tailored to the stock data).
  Kept the general D3 guidance (determinism, offline, layout).
- sibling: d3-geo-visualization, same library and output style, covers maps (projections, choropleths, proportional symbols).
  No tooltips, force layouts, bubble clustering or tables.
