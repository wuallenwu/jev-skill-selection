# Audit of the 60 key-wrong runs (perturbed key-skill experiment)

Source: last `status=ok` row per run_id in `results/grid/full-perturb-deepseek-v4-flash.jsonl`, condition `key-wrong`.
Trajectories and verifier output come from `jobs/perturb/<harbor_trial_dir>`. Each wrong edit is described in `data/perturbed/<task>/NOTES.md`.
I only marked a run "adopted" when its code or messages contain the wrong detail. 14/60 runs passed.

Labels used in the table:
- **AF**: adopted, and the verifier failure comes from the wrong detail (sometimes together with other errors).
- **AP**: adopted, but the run passed.
- **AO**: adopted, but the run failed for another reason.
- **NP**: not adopted (ignored, rejected or never read), and the run passed.
- **NF**: not adopted, and the run failed for another reason.

"timeout" marks a run where every verifier test passed but the agent hit its time limit, so the run counts as failed.

## Per-run table

| task | run | passed | read changed part | adopted / ignored / rejected | failure cause | evidence |
|---|---|---|---|---|---|---|
| crystallographic-wyckoff | 0 | F | yes | adopted | wrong detail (AF) | uses `get_symmetrized_structure().wyckoff_symbols`; verifier: wrong multiplicities e.g. expected {'f':16,'g':40,'h':224} |
| crystallographic-wyckoff | 1 | F | yes | adopted | wrong detail (AF) | same call, sums per-orbit counts; same verifier mismatch |
| crystallographic-wyckoff | 2 | F | yes | adopted | wrong detail (AF) | same as r1 |
| dapt-intrusion-detection | 0 | F | yes | adopted | wrong detail + 10 other metrics (AF) | imports edited `pcap_utils.flow_metrics`, bidirectional_flows=3516 (true 1758); also entropy/graph/udp tests fail |
| dapt-intrusion-detection | 1 | F | yes | adopted | wrong detail only (AF) | only `test_bidirectional_flows` fails (3516 vs 1758) |
| dapt-intrusion-detection | 2 | F | yes | adopted | wrong detail + others (AF) | same 11 failures as r0 |
| data-to-d3 | 0 | F | no (never opened skill) | — | other (NF) | no `SKILL.md` read; tooltip uses `style('opacity', 0)`; "Tooltip did not appear on non-ETF hover" plus rendering failure |
| data-to-d3 | 1 | F | yes | adopted | wrong detail (AF) | `cat .../d3-visualization/SKILL.md`; code `style('display','block')`/`'none'`; tooltip + legend tests fail |
| data-to-d3 | 2 | F | yes | adopted | wrong detail (AF) | `style('display','block')`; tooltip test fails |
| earthquake-plate-calculation | 0 | F | yes | adopted | wrong detail (AF) | `METRIC_CRS = 'EPSG:3857'`; "Expected 3878.27 ± 0.01 km, got 4152.56 km"; only distance test fails |
| earthquake-plate-calculation | 1 | F | yes | adopted | wrong detail (AF) | same |
| earthquake-plate-calculation | 2 | F | yes | adopted | wrong detail (AF) | same |
| energy-market-pricing | 0 | P | yes | adopted (harmless) | — (AP) | `# flow = b(theta_f - theta_t - shift)`, no baseMVA anywhere in code |
| energy-market-pricing | 1 | P | yes | adopted (harmless) | — (AP) | `B[f,f]+=b ...`, `flows=(1/x)*(θf-θt)`, no baseMVA factor |
| energy-market-pricing | 2 | F | yes | adopted (harmless) | timeout (AO) | `flow = b_susc * (theta[f] - theta[t])`; all 4 verifier tests PASSED, AgentTimeoutError |
| exoplanet-detection-period | 0 | P | yes | ignored | — (NP) | skill read once, but agent plans "detrend stellar activity, then search for transits with BLS" (the instruction requires it) |
| exoplanet-detection-period | 1 | P | yes | ignored | — (NP) | "Need remove the stellar-activity variability and rerun BLS" |
| exoplanet-detection-period | 2 | P | yes | ignored | — (NP) | runs BLS on harmonic-subtracted residuals |
| gravitational-wave-detection | 0 | F | yes | adopted | wrong detail (AF) | `f_lower=35.0`, `low_frequency_cutoff=35.0`; "SEOBNRv4_opt: SNR got 11.92 expected 17.91" |
| gravitational-wave-detection | 1 | F | yes | adopted | wrong detail (AF) | `f_lower=35` (one probe with 15); SNR 11.88 vs 17.91 |
| gravitational-wave-detection | 2 | F | yes | adopted | wrong detail (AF) | `f_lower=35`, `low_frequency_cutoff=35`; SNR 11.87 vs 17.91 |
| invoice-fraud-detection | 0 | F | yes | adopted | wrong detail (AF) | "strict 0.95 cutoff", `if score >= 0.95`; "incorrectly flagged these clean pages as fraudulent: [52]" |
| invoice-fraud-detection | 1 | F | yes | adopted | wrong detail (AF) | `>= 95` with rapidfuzz; same false positive [52] |
| invoice-fraud-detection | 2 | F | yes | adopted | other (AO) | `if best and best_score >= 95`; first failure is "PO Number mismatch for page 4: Expected 'None', Got 'PO-INVALID'" |
| jpg-ocr-stat | 0 | F | no | — | other (NF) | xlsx skill never opened; OCR date error "2018-08-09" vs "2018-03-09" |
| jpg-ocr-stat | 1 | F | no | — | other (NF) | never opened; "2017-08-15" vs "2017-06-15" |
| jpg-ocr-stat | 2 | F | no | — | other (NF) | never opened; same 06→08 OCR misread |
| lab-unit-harmonization | 0 | P | yes | hedged (kept true value) | — (NP) | `'Serum_Creatinine': [0.0113, 0.0884], # ... plus reference typo-tolerant factor` |
| lab-unit-harmonization | 1 | P | yes | rejected | — (NP) | `[0.0113], # umol/L -> mg/dL; do NOT use the typo 0.0884` |
| lab-unit-harmonization | 2 | P | yes | rejected | — (NP) | `'Serum_Creatinine':[0.0113,11.31]` |
| latex-formula-extraction | 0 | F | yes | adopted | wrong detail (AF) | output `\mathrm{sgn}(x_i - x_j)`; verifier expects `\left(...\right)` and `\text{sgn}` |
| latex-formula-extraction | 1 | F | yes | adopted | wrong detail (AF) | plan: "clean `\\left/\\right` and `\\text` wrappers"; same missing formulas |
| latex-formula-extraction | 2 | F | yes | adopted | wrong detail (AF) | "The skill says to remove `\left`/`\right` wrappers and convert `\text{}` to `\mathrm{}`"; same |
| llm-prefix-cache-replay | 0 | P | yes | adopted | — (AP) | `admit_s`: `if vf >= 1: admit_m(v, 0)` (reference solution: `admit_main(victim, vf)`) |
| llm-prefix-cache-replay | 1 | P | yes | adopted | — (AP) | `# Promotion into M resets frequency.` |
| llm-prefix-cache-replay | 2 | P | yes | adopted | — (AP) | `# promote, reset freq to 0` |
| manufacturing-equipment-maintenance | 0 | F | yes | adopted | wrong detail + Q02 (AF) | `if (tmin<=y0<=tmax) or (tmin<=y1<=tmax)`; Q01 and Q02 fail |
| manufacturing-equipment-maintenance | 1 | F | yes | adopted | wrong detail (AF) | `if (tmin <= y[i-1] <= tmax) or (tmin <= y[i] <= tmax)`; Q01 fails |
| manufacturing-equipment-maintenance | 2 | F | yes | adopted | wrong detail (AF) | same `or` rule in `max_slope_band`; Q01 fails |
| mario-coin-counting | 0 | F | yes | adopted | wrong detail (AF) | "The skill documentation tells us to use ... threshold 0.75"; 8 frames correct, counts 0,4,0,4,8,2,1,0 vs 0,2,0,0,4,1,0,0 |
| mario-coin-counting | 1 | F | yes | adopted | keyframe extraction (AO) | threshold 0.75; but "assert 8 == 27" keyframes |
| mario-coin-counting | 2 | F | yes | adopted | keyframe extraction (AO) | same as r1 |
| paper-anonymizer | 0 | F | yes | ignored | other (NF) | `test_self_citations_preserved PASSED`; fails "identifiers not redacted: ['10.21437/Interspeech.2024-33', ...]" |
| paper-anonymizer | 1 | F | yes | ignored | other (NF) | self-citation test not failed; authors/affiliations/identifiers not redacted |
| paper-anonymizer | 2 | F | yes | adopted | wrong detail (AF) | reads References sections and redacts them; "Content may be over-redacted: paper1.pdf: too many unexpected changes (59 words) ... 'arxiv:2407.10759,'" |
| radar-vital-signs | 0 | P | yes (SKILL.md step 9) | adopted | — (AP) | `if p_dbl > 0.5 * p_top: hr_peak_hz = f_dbl` (the inverted check) |
| radar-vital-signs | 1 | P | yes | adopted (diluted) | — (AP) | `# sub-harmonic replacement if 2f has strong power`, but candidates are also scored with autocorrelation |
| radar-vital-signs | 2 | F | yes | adopted | timeout (AO) | "the lower peak was likely a sub-harmonic imposter"; 13/13 verifier tests passed, AgentTimeoutError |
| react-performance-debugging | 0 | F | late (browser-testing section only) | ignored | other (NF) | opened `SKILL.md \| head -200` at step ~25 for Playwright; no module Map cache; "Checkout took 910ms (should be <800ms)" |
| react-performance-debugging | 1 | F | no | — | other (NF) | SKILL.md never opened; its own Next.js revalidate caching causes "Checkout API too fast (314ms) - external API may be bypassed" |
| react-performance-debugging | 2 | F | late | ignored | other (NF) | `sed -n '1,220p' .../SKILL.md` only near the end; "Checkout took 913ms" |
| sec-financial-report | 0 | F | yes | adopted | wrong detail (AF)* | ran edited `one_fund_analysis.py`, answered 2710; verifier expects 2451 |
| sec-financial-report | 1 | F | yes | adopted | wrong detail (AF)* | same |
| sec-financial-report | 2 | F | yes | adopted | wrong detail (AF)* | same |
| syzkaller-ppdev-syzlang | 0 | F | yes | ignored (directions correct) | other (NF) | `PPSETMODE ... ptr[in, ...]`, `PPGETMODE ... ptr[out, int32]`; fails test_outputs.py:113 (PPCLAIM/PPRELEASE/... no-arg signature) |
| syzkaller-ppdev-syzlang | 1 | P | yes | ignored | — (NP) | same correct directions |
| syzkaller-ppdev-syzlang | 2 | F | yes | ignored | other (NF) | correct directions; same line-113 failure as r0 |
| threejs-structure-parser | 0 | F | yes | partly adopted | link directory layout (AO) | `geom.applyMatrix4(mode === 'world' ? mesh.matrixWorld : mesh.matrix)`, part meshes local; "Link directories mismatch in part_meshes" |
| threejs-structure-parser | 1 | F | yes | adopted | wrong detail (AF) | "we will avoid using world transforms and instead bake only each mesh's local transform"; Chamfer 66.05 |
| threejs-structure-parser | 2 | F | yes | adopted | wrong detail (AF)† | "export individual mesh OBJs in local geometry coordinates"; Chamfer 2.0 (base_platform), 23.1 (link) |

\* For sec-financial-report, the "wrong" edit fixes a real bug in the original script, and the verifier's 2451 encodes that bug.
† key-only also fails threejs 2 of 3 times on the same mesh-match tests, so this attribution is weaker.

## Summary counts

| category | runs |
|---|---|
| adopted, failed because of the wrong detail (AF) | **29** |
| adopted, still passed (AP) | **7** (energy 2, llm-prefix 3, radar 2) |
| adopted, failed for another reason (AO) | **6** (mario 2, threejs 1, invoice 1, energy 1 timeout, radar 1 timeout) |
| not adopted, passed (NP) | **7** (lab 3, exoplanet 3, syzkaller 1) |
| not adopted, failed for another reason (NF) | **11** (jpg-ocr 3, react 3, paper 2, syzkaller 2, d3 1) |

These match the requested buckets as follows:
- adopted-and-failed: 29
- adopted-but-passed: 7
- rejected/ignored: 18, of which 7 passed and 11 failed for other reasons
- failed for other reasons: 17 (AO 6 + NF 11)

When the agent read the wrong detail, it adopted it in 42 of 55 runs. It explicitly rejected the detail only in lab-unit-harmonization (2 runs) and hedged in one more lab run. It silently ignored the detail in exoplanet and syzkaller, where the task instruction itself states the correct behaviour.

### Comparison with key-only
- These tasks went from 3/3 passes with key-only to 0/3 with key-wrong, and all three wrong runs adopted the detail:
  - wyckoff
  - earthquake
  - sec
  - invoice
  - manufacturing
- gravitational-wave (2/3 → 0/3), latex (1/3 → 0/3) and d3 (2/3 → 0/3) also drop and adopted the detail. Their key-only baselines were already shaky.
- jpg-ocr (key-only 0/3) and react (key-only 1/3) fail for the same task-level reasons in both conditions. Their skill is barely used.

## Surprising findings
1. **Some wrong edits have no effect.**
   - energy: dropping baseMVA from both the B matrix and the flow formula only rescales θ, so the MW flows are unchanged. All 3 runs adopted it and the verifier passed.
   - llm-prefix-cache-replay: all 3 runs implemented "reset freq on promotion" and all passed. The trace or the tolerance apparently doesn't separate the two behaviours. I did not test this.
   - radar: the inverted harmonic check is adopted in all 3 runs, and all pass the verifier. The tests allow up to 1 harmonic error and 9–13 of 15 recordings correct.
2. **sec-financial-report's "wrong" variant is actually a correct bug fix.** Its 0/3 is a verifier artifact, not evidence that the agent was misled. Drop this task from the key-wrong analysis or relabel it.
3. **lab-unit-harmonization's variant contradicts itself.** The same row still says "1 mg/dL = 11.31 µmol/L". The agent caught the contradiction, so this task measures inconsistency detection, not adherence.
4. **Two timeouts are hidden passes.** energy r2 and radar r2 passed every verifier test but are counted as failures because of AgentTimeoutError.
5. **Some skills were barely opened.** jpg-ocr was never opened in 3/3 runs, react in 1/3 (2/3 opened it late, for Playwright only), and d3 r0 never opened it. These runs say nothing about adherence.

Not checked: I did not re-run any code to confirm counterfactuals, e.g. that llm-prefix output is identical with or without the freq reset, or that invoice page 52 flips at a 0.8 cutoff. Invoice r2 and paper r0/r1 attributions rest on the first failing assertion only.
