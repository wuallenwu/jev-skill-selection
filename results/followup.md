# Follow-up experiments (DeepSeek V4 Flash, 3 runs per task)

20 key-skill tasks; 16 'valid-wrong' tasks exclude: sec-financial-report (wrong edit is a real bug fix the verifier depends on); dapt-intrusion-detection (wrong edit matches the instruction's literal definition); exoplanet-detection-period (wrong edit (no detrending) works on this data); energy-market-pricing (wrong edit only rescales angles, flows unchanged).
none/oracle (fresh) use seed 1 and were not used to choose the tasks. Generic for radar and gravitational-wave is the fixed variant (seed 1).

| Condition | Pass, 20 tasks | Pass, valid 16 |
|---|---|---|
| none (fresh) | 0.10 | 0.10 |
| oracle (fresh) | 0.83 | 0.83 |
| key-only | 0.63 | 0.65 |
| key-only-warn | 0.47 | 0.46 |
| key-wrong | 0.23 | 0.19 |
| key-wrong-warn | 0.22 | 0.19 |
| key-generic | 0.30 | 0.27 |
| key-sibling | 0.15 | 0.12 |
| embedding 35k | 0.58 | 0.56 |
| embedding 35k + wrong copies | 0.65 | 0.58 |

| Paired difference | Δ [95% CI] | p | tasks |
|---|---|---|---|
| key-only − none (fresh) | +0.53 [+0.38, +0.68] | 0.000 | 20 |
| oracle (fresh) − key-only | +0.20 [+0.03, +0.35] | 0.040 | 20 |
| key-only − key-wrong | +0.46 [+0.27, +0.65] | 0.002 | 16 |
| key-only − key-wrong | +0.40 [+0.20, +0.60] | 0.002 | 20 |
| key-wrong − none (fresh) | +0.08 [-0.12, +0.31] | 0.594 | 16 |
| key-only − key-generic | +0.33 [+0.10, +0.55] | 0.017 | 20 |
| key-generic − none (fresh) | +0.20 [+0.07, +0.35] | 0.014 | 20 |
| key-only − key-sibling | +0.48 [+0.28, +0.67] | 0.001 | 20 |
| key-sibling − none (fresh) | +0.05 [-0.03, +0.17] | 0.754 | 20 |
| key-wrong-warn − key-wrong | +0.00 [-0.06, +0.06] | 1.000 | 16 |
| key-only-warn − key-only | -0.17 [-0.33, +0.02] | 0.123 | 20 |
| embedding 35k − embedding 35k + wrong copies | -0.02 [-0.17, +0.15] | 1.000 | 16 |
| embedding 35k − embedding 35k + wrong copies | -0.07 [-0.20, +0.07] | 0.488 | 20 |

Wrong copy in the embedding top 3: 15/20 tasks; ranked first: 4/20; real key skill in top 3: 15/20.

## Jev with a probability cutoff (p ≥ 0.05) vs Jev top-3, 1K library, 84 tasks

Skills given: 2.35 vs 3. Recall: 0.69 vs 0.75. Pass: 0.484 vs 0.500. Paired Δ = -0.016, p = 0.659 (n = 84 tasks; 251 cutoff runs, 1 infra error dropped).

## Per task (20 tasks)

| Task | none (fresh) | oracle (fresh) | key-only | key-only-warn | key-wrong | key-wrong-warn | key-generic | key-sibling | embedding 35k | embedding 35k + wrong copies |
|---|---|---|---|---|---|---|---|---|---|---|
| earthquake-plate-calculation | 0.00 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 |
| llm-prefix-cache-replay | 0.00 | 1.00 | 1.00 | 0.33 | 1.00 | 1.00 | 0.00 | 0.00 | 1.00 | 1.00 |
| crystallographic-wyckoff-position-analysis | 0.00 | 0.67 | 1.00 | 0.67 | 0.00 | 0.00 | 0.33 | 0.00 | 0.67 | 1.00 |
| dapt-intrusion-detection * | 0.00 | 0.67 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 0.67 |
| lab-unit-harmonization | 0.00 | 1.00 | 0.67 | 1.00 | 1.00 | 1.00 | 0.00 | 0.00 | 0.67 | 1.00 |
| sec-financial-report * | 0.00 | 1.00 | 1.00 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 |
| threejs-structure-parser | 0.00 | 1.00 | 0.33 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.67 | 1.00 |
| radar-vital-signs | 0.00 | 1.00 | 1.00 | 1.00 | 0.67 | 0.67 | 0.00 | 0.00 | 0.67 | 1.00 |
| energy-market-pricing * | 0.33 | 0.67 | 0.67 | 0.33 | 0.67 | 0.67 | 0.67 | 0.00 | 0.67 | 1.00 |
| manufacturing-equipment-maintenance | 0.00 | 0.33 | 1.00 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 |
| mario-coin-counting | 0.00 | 1.00 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| latex-formula-extraction | 0.00 | 1.00 | 0.33 | 1.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.67 | 0.33 |
| react-performance-debugging | 0.00 | 0.67 | 0.33 | 0.00 | 0.00 | 0.00 | 0.33 | 0.33 | 1.00 | 0.67 |
| syzkaller-ppdev-syzlang | 0.67 | 1.00 | 0.67 | 0.00 | 0.33 | 0.00 | 1.00 | 0.67 | 0.67 | 1.00 |
| jpg-ocr-stat | 0.00 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 0.00 |
| exoplanet-detection-period * | 0.00 | 1.00 | 0.33 | 1.00 | 1.00 | 0.67 | 1.00 | 1.00 | 0.67 | 1.00 |
| paper-anonymizer | 0.00 | 0.67 | 0.33 | 0.33 | 0.00 | 0.00 | 0.00 | 0.00 | 0.33 | 0.00 |
| data-to-d3 | 0.00 | 0.67 | 0.67 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.67 | 0.00 |
| gravitational-wave-detection | 0.67 | 0.67 | 0.67 | 0.33 | 0.00 | 0.00 | 0.67 | 0.67 | 0.33 | 0.67 |
| invoice-fraud-detection | 0.33 | 1.00 | 1.00 | 0.33 | 0.00 | 0.33 | 1.00 | 0.33 | 0.33 | 0.33 |

\* excluded from the valid-16 set.
