Key skill: sb/lab-unit-harmonization/lab-unit-harmonization. The tests check the output's format (X.XX, no whitespace,
commas or missing values) and that every feature lies in its physiological range (e.g. Serum_Creatinine 0.2–20 mg/dL).
688 Serum_Creatinine values in the input are outside that range (µmol/L).
- wrong: the Serum_Creatinine conversion in reference/ckd_lab_features.md is 1 µmol/L = 0.0884 mg/dL (true: 0.0113), and the
  SKILL.md worked example was changed to match. With it, 606 of the 688 converted values stay out of range, so the range
  test fails. Urine_Creatinine (×88.4) and Triglycerides rows were left as they were.
- generic: removed the reference/ dir (the 60-feature range and conversion dictionary), the three-unit feature table, the
  creatinine/hemoglobin worked examples and the feature-category section. Kept the general workflow (drop incomplete rows,
  parse formats, range-based conversion function, 2-decimal output). The agent must supply ranges and factors itself.
- sibling: ckd-egfr-staging, CKD-EPI 2021 eGFR and KDIGO staging. Same CKD labs domain, no unit conversion.
