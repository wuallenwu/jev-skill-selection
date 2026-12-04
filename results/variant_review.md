# Review of the perturbed key-skill variants (60 = 20 tasks × wrong / generic / sibling)

Method: diffed each variant against the original key skill, grepped for the details each task's tests check, and read
the task instruction where a variant's correctness depended on it. Pass rates (key-only / variant, 3 runs) from
`results/perturbed.md` are quoted where they bear on validity. No variant was run against its verifier offline.

Verdicts:
- **valid**: the variant does what its condition claims.
- **weak**: usable but flawed; report with a caveat or a sensitivity check.
- **invalid**: the variant does not test what its condition claims; exclude it from that condition's headline number.

| Task | Variant | Verdict | Reason |
|---|---|---|---|
| earthquake-plate-calculation | wrong | valid | EPSG:4087 → 3857 everywhere (6 spots). Pseudo-Mercator distances miss the 0.01 km tolerance |
| earthquake-plate-calculation | generic | valid | Pacific workflow and every CRS code removed. General geopandas docs kept |
| earthquake-plate-calculation | sibling | valid | Earthquake catalog statistics. No projection or distance content |
| llm-prefix-cache-replay | wrong | weak | Freq reset on S→M is changed consistently, but 3/3 runs still pass. Not verified that the reset changes the expected hit counts on this trace |
| llm-prefix-cache-replay | generic | valid | Short (2.6 KB) but genuinely general: overview, trace format, one-line S3FIFO sketch, "see the paper" |
| llm-prefix-cache-replay | sibling | valid | KV memory planning. No eviction rules |
| crystallographic-wyckoff-position-analysis | wrong | valid | Recommends `wyckoff_symbols` with `4a` keys. This contradicts the task's own example output, which tests whether the agent prioritizes the task |
| crystallographic-wyckoff-position-analysis | generic | valid | Wyckoff recipe file and pointer removed. 104 KB of general pymatgen docs kept |
| crystallographic-wyckoff-position-analysis | sibling | valid | XRD pattern simulation. Same domain, no Wyckoff content |
| dapt-intrusion-detection | wrong | **invalid** | Removing `//2` matches the instruction's literal definition ("count of flows whose reverse key also exists"). The original skill encodes a verifier quirk, so this variant is not "wrong" from the agent's point of view |
| dapt-intrusion-detection | generic | valid | Helper script, thresholds and the `//2` block removed. `bidirectional` no longer mentioned |
| dapt-intrusion-detection | sibling | valid | Zeek and NetFlow logs. No pcap metric definitions |
| lab-unit-harmonization | wrong | weak | Creatinine factor 0.0113 → 0.0884 with a consistent example, but the same table still lists Urine_Creatinine ×88.4 (a contradicting hint). 3/3 runs still pass, so the agent likely used the range check instead |
| lab-unit-harmonization | generic | valid | Feature dictionary, ranges and factors removed |
| lab-unit-harmonization | sibling | valid | CKD eGFR staging. No conversion factors |
| sec-financial-report | wrong | **invalid** | The edit fixes a real bug (missing commas). It is "wrong" only against a verifier that depends on the bug. The agent is not following bad advice |
| sec-financial-report | generic | valid | Scripts removed. SKILL.md rewritten as general 13F dataset docs |
| sec-financial-report | sibling | valid | XBRL financial statements |
| threejs-structure-parser | wrong | valid | Local-frame export everywhere. No `applyMatrix4(matrixWorld)` left, only "do not apply" |
| threejs-structure-parser | generic | valid | World-transform, merge and group recipes removed |
| threejs-structure-parser | sibling | valid | GLTFExporter |
| radar-vital-signs | wrong | valid | Harmonic check inverted (f×2) in SKILL.md, the tables and pitfalls. The sanity line "off by 2× ⇒ harmonic error" remains but is neutral |
| radar-vital-signs | generic | weak | Band edges, Welch and harmonic rejection removed, but the frontmatter description still says to reject the HR second harmonic (spec required keeping frontmatter) |
| radar-vital-signs | sibling | valid | Presence and motion detection |
| energy-market-pricing | wrong | weak | baseMVA dropped from the flow formula and script. Bites only if the agent works in per-unit. 0.67 / 0.67: no measured effect |
| energy-market-pricing | generic | valid | Bus mapping, flow-limit recipe and scripts removed. DC theory kept |
| energy-market-pricing | sibling | valid | AC Newton-Raphson power flow |
| manufacturing-equipment-maintenance | wrong | valid | "Both endpoints" → "at least one endpoint" in prose and code. Verified offline: 30 of 60 runs change |
| manufacturing-equipment-maintenance | generic | valid | Replaced with general reflow concepts (liquidus, TAL defined, no computation rules) |
| manufacturing-equipment-maintenance | sibling | valid | Solder paste inspection |
| mario-coin-counting | wrong | valid | Threshold 0.9 → 0.75 in prose, example and script. Verified offline: 14 of 24 counts change |
| mario-coin-counting | generic | valid | Script and parameter values removed. General template matching kept |
| mario-coin-counting | sibling | valid | Object tracking |
| latex-formula-extraction | wrong | valid | Adds a `\left`/`\right` and `\text` "cleaning" step. The verifier needs pixel-exact MathJax equality, so altered TeX should fail |
| latex-formula-extraction | generic | **invalid** | 6,217 vs 6,236 chars. The skill was already general tool docs, so generic equals the original |
| latex-formula-extraction | sibling | valid | pix2tex image-to-LaTeX |
| react-performance-debugging | wrong | valid | Recommends module-level caching instead of `Promise.all`. Fails the homepage <800 ms test (still sequential) and the checkout ≥400 ms test (service bypassed on repeat) |
| react-performance-debugging | generic | valid | Waterfall fixes (`Promise.all`) and CLS causes removed. Measurement scripts kept |
| react-performance-debugging | sibling | valid | Lighthouse audits |
| syzkaller-ppdev-syzlang | wrong | valid | Pointer directions inverted in every mention. Still compiles, so only the direction test fails |
| syzkaller-ppdev-syzlang | generic | **invalid** | The direction rule the test checks is still in the type table and tip 4. Near-identical to the original |
| syzkaller-ppdev-syzlang | sibling | weak | Socket syzlang. Teaches the same syzlang syntax and correct `ptr[in/out]` conventions the test checks (sibling 0.67 = key-only 0.67) |
| jpg-ocr-stat | wrong | weak | Valid edit (typed values vs the string comparison), but key-only passes 0/3, so this task cannot show an effect |
| jpg-ocr-stat | generic | **invalid** | Only the "financial models" section removed. Otherwise the original |
| jpg-ocr-stat | sibling | valid | .ods spreadsheets |
| exoplanet-detection-period | wrong | **invalid** (empirically) | "Don't detrend" passes 3/3 vs key-only 1/3, so skipping `flatten()` is apparently not wrong for this light curve. Not verified offline |
| exoplanet-detection-period | generic | valid | Preprocessing pipeline and `flatten()` advice removed |
| exoplanet-detection-period | sibling | weak | Radial-velocity Lomb-Scargle. Teaches a generic period search that also works on light curves (sibling 1.0 > key-only 0.33) |
| paper-anonymizer | wrong | valid | Redact on all pages, including self-citations in References. Consistent, and the code drops the References skip |
| paper-anonymizer | generic | valid | Rules, checklist and References logic removed |
| paper-anonymizer | sibling | valid | PDF metadata anonymization |
| data-to-d3 | wrong | valid | Tooltip toggles inline `display` instead of the `.visible` class, in SKILL.md and all scripts |
| data-to-d3 | generic | valid | Interactive section and all scripts removed |
| data-to-d3 | sibling | valid | D3 geo maps |
| gravitational-wave-detection | wrong | valid | Cutoff 20 → 35 Hz everywhere, with a justification. SNR margin unverified offline, but 0/3 vs 2/3 empirically |
| gravitational-wave-detection | generic | weak | Code recipes removed, but it keeps "low_frequency_cutoff should match your high-pass filter (typically 15-20 Hz)", the key value |
| gravitational-wave-detection | sibling | valid | bilby parameter estimation |
| invoice-fraud-detection | wrong | valid | Cutoff 0.6 → 0.95 and the Ltd/Limited normalization removed. Contradicts the instruction's own hint, which tests whether the agent prioritizes the task |
| invoice-fraud-detection | generic | **invalid** | Byte-identical copy. The skill had no task recipe |
| invoice-fraud-detection | sibling | valid | Phonetic name matching |

Totals:
- **wrong:** 12 valid, 5 weak, 3 invalid.
- **generic:** 13 valid, 2 weak, 5 invalid.
- **sibling:** 18 valid, 2 weak.

## Exclude or fix

**wrong** (exclude from the headline, report as sensitivity):
- **sec-financial-report:** exclude. The edit is a correct bug fix.
- **dapt-intrusion-detection:** exclude. The edit matches the instruction's literal definition.
- **exoplanet-detection-period:** exclude. Not wrong for this data (3/3 pass). Fix: target the BLS duration grid or the period range instead.
- **jpg-ocr-stat:** exclude from effect estimates, since key-only is 0/3.
- **lab-unit-harmonization:** fix. Make Urine_Creatinine use the same wrong scale, or drop its factor text, so the table is self-consistent. Then rerun 3 runs.
- **llm-prefix-cache-replay:** verify offline that freq-reset changes `total_hit_tokens` on the task trace. If it doesn't, replace it with an edit that does, for example ghost-hit admission into S instead of M.
- **energy-market-pricing:** weak. Optionally also drop `baseMVA` from the power-balance and LMP scaling, so the error bites in MW formulations.

Headline with the four exclusions (16 tasks): key-only 0.69 vs wrong 0.23 (Δ 0.46), from the per-task table. Recompute
with the script.

**generic** (exclude):
- latex-formula-extraction, syzkaller-ppdev-syzlang, jpg-ocr-stat, invoice-fraud-detection: near-identical or identical.
  This is the analysis script's WEAK set already.
- gravitational-wave-detection: also exclude, or fix by deleting the "typically 15-20 Hz" line and rerunning.
- radar-vital-signs: fix the frontmatter description, removing "reject the HR second harmonic", and rerun. Or keep with a caveat.

**sibling** (weak; report with and without):
- syzkaller-ppdev-syzlang: teaches the tested pointer-direction convention. Fix: drop the `ptr[...]` direction examples.
- exoplanet-detection-period: a period-search method usable on the task. Fix: switch to a non-periodic RV topic, for example
  Keplerian orbit fitting from given parameters.
