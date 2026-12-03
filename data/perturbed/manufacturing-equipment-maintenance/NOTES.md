Key skill: sb/manufacturing-equipment-maintenance/reflow-profile-compliance-toolkit. The tests recompute: Q1 max preheat
ramp per run (preheat = 100–150 °C, slope only on segments with BOTH endpoints in the band, max over TCs, limit 2 °C/s),
Q2 min TAL per run with linear interpolation at crossings (window 30–60 s), Q3 failing runs where min-TC peak < liquidus
+ 20 °C, Q4 conveyor feasibility (loose), Q5 best run per family.
- wrong: the ramp region rule now includes segments where AT LEAST ONE endpoint is in the band (text and code), "so entry
  and exit segments are not dropped". Checked on the task's thermocouples.csv: 30 of 60 runs get a different max ramp,
  so Q1 fails.
- generic: replaced the body with general reflow-profile concepts (phases, metric names) and data-handling advice. Removed
  the handbook checklist, cfg object, slope/region rules, TAL interpolation code, tie-breaks, peak rule, conveyor formulas,
  output scaffold and guardrails. The skill was entirely task-specific.
- sibling: solder-paste-inspection-toolkit, SPI paste volume/area/offset compliance and Cpk on the same SMT line. No
  reflow profile computations.
