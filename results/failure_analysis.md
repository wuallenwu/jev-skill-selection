# Failure / success analysis: 30 DeepSeek V4 Flash trajectories, read by hand (2026-11-29)

Sample (one run per task, seed 11, from the full grid + A/B runs): 10 failed with a curated skill given (no timeout), 4 timed out
with a curated skill, 4 full-list failures, 3 near-miss failures that opened a skill, 6 passes with a curated skill, 3 passes where
the logger saw no skill opened. Manifest: trial dirs on the jev-jobs volume. 29 of 30 analyzed: protein-expression-analysis's
passed run could not be downloaded. Categorization was done by a Claude subagent reading the trajectories and verifier output. Five
claims were spot-checked against the raw files (verifier messages for 02, 09, 14 and 19; MeshAnalyzer use and output in 24; the read in 14 that the logger missed).

## Why runs fail (21 failures)
| Category | n | Runs |
|---|---|---|
| Stuck in a search/debug loop until timeout | 5 | 10, 12, 15, 17, 20 |
| Read the curated skill, skipped/misapplied the detail the test checks | 4 (+2 timeouts) | 00, 03, 07, 16 (+12, 17) |
| Misread the task spec; no skill would help | 4 | 01, 05, 11, 13 |
| Followed the skill faithfully; its documented defaults weren't enough | 2 | 02, 14 |
| Deciding knowledge was in a curated skill the selector left out | 2 (+13, 19 as secondary) | 08, 18 |
| Ignored the curated skill | 1 | 09 |
| Followed a distractor (near-miss) | 1 | 19 |
| Side effect (left an http.server on the test port) | 1 | 04 |
| Output format | 1 | 06 |

## What passing runs do (8 verifiable passes)
- Import or run the skill's code: 3 (22 dapt-intrusion-detection with `pcap_utils.py`; 24 3d-scan-calc with `MeshAnalyzer`, 7 steps, 1.8 min; 28 with the plan validator).
- Solvable without any skill: 3 (23, 25, 27).
- Skill as background, rest built by the agent: 2 (21, 26).
- Verify with the task's own tool before finishing: at least 4 of 8.
- Short runs: 7 of 8 took ≤18 steps and ≤6.3 min.

## Logger check (`skills_opened`)
- Under-counts reads by ~15%: 20 of 29 runs read a skill, but the logger flagged 17. It missed reads through `/__modal/volumes/...` paths (14, 17) and relative `skills/` paths (28). No false positives.
- "Opened" ≠ "read in full": 6 runs note the SKILL.md output was truncated by the ~10 KB screen.
- The aggregate gap (opened 0.50 vs not 0.55) looks mostly like a selection effect: runs that skip skills are on tasks that don't need them.

## Full list
- 3 of 4 found the curated skill within 4 steps. The cost is context: the ~385K-character list is re-sent every turn, so a run uses 1.6M–9.4M prompt tokens, against 23K–860K for 3-skill runs.
- Outcomes match the paired top-3 runs: video-silence-remover got "6/12 detections correct" both ways (14 vs 02), and exam-block both timed out on heuristic search (17 vs 12).

## Poster/report examples (verified)
- **The right skill made the difference:** 3d-scan-calc imports the skill's `MeshAnalyzer`, reports 34.648 g, and passes in 7 steps.
- **Had the right skill and still failed:** protein-expression-analysis. The curated xlsx skill says "Recalculate formulas (MANDATORY IF USING FORMULAS)". The agent never opened it, and the verifier says "Only 0/100 cells filled".
- **Near-miss:** latex-formula-extraction. Given pdf-to-markdown and pdf-editing (not the curated `marker`), the agent hand-typed the formulas and the verifier says "Expected 5 formulas, found 4".
