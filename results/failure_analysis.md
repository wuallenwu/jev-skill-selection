**Sampling caveat:** 14 of the 21 failures were *chosen* because a curated skill was given, so this sample cannot estimate how often retrieval causes failure. Use the oracle pass rate (0.54) for that: agents fail 46% of tasks even with perfect retrieval.

# Failure / success analysis: 30 DeepSeek V4 Flash trajectories, read by hand (2026-11-29)

Sample (one run per task, seed 11, from the full grid + A/B runs): 10 failed with a curated skill given (no timeout), 4 timed out
with a curated skill, 4 full-list failures, 3 near-miss failures that opened a skill, 6 passes with a curated skill, 3 passes where
the logger saw no skill opened. Manifest: trial dirs on the jev-jobs volume. 29 of 30 analyzed: protein-expression-analysis's
passed run could not be downloaded. Categorization was done by a Claude subagent reading the trajectories and verifier output. Five
claims were spot-checked against the raw files (verifier messages for 02, 09, 14 and 19; MeshAnalyzer use and output in 24; the read in 14 that the logger missed).

## Why runs fail (21 failures)
| Category | n | Runs |
|---|---|---|
Primary category per run (exclusive):

| Category | n | Runs |
|---|---|---|
| Stuck in a search/debug loop until timeout | 5 | 10, 12, 15, 17, 20 |
| Read the curated skill, misapplied the detail the test checks | 4 | 00, 03, 07, 16 |
| Misread the task spec; no skill would help | 4 | 01, 05, 11, 13 |
| Followed the skill faithfully; its documented defaults weren't enough | 2 | 02, 14 |
| Deciding knowledge was in a curated skill the selector left out | 2 | 08, 18 |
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

Overlaps (secondary causes): 12 and 17 also read the curated MIP skills and didn't follow them. 13 and 19 also lacked a curated
skill the selector left out. Judgment calls: the cause in 07 is unclear (bbox), as is the cause in 08 (threshold source vs day
boundary).

## Per-run table
"Logger missed" = the agent read the skill but `skills_opened` did not record it.

| run | task | condition | label | passed | read skill? | read curated? | followed? | category | evidence |
|---|---|---|---|---|---|---|---|---|---|
| 00 | debug-trl-grpo | skillret | fail_had_curated | no | yes | yes (grpo, trl) | partly | skill-misapplied (+premature-finish) | Step 4: "The TRL skill output was truncated", never re-read. Fixed only the epsilon bug and missed 2 of 3 bugs named in the trl skill. Reward 0.25 |
| 01 | syzkaller-ppdev-syzlang | embedding | fail_had_curated | no | yes | yes | yes | task-error-unrelated-to-skills | PPCLAIM etc. written with an arg; the test wants no-arg ioctls. The skill shows only ioctls with args. 6/7 tests |
| 02 | video-silence-remover | embedding | fail_had_curated | no | yes | yes (3 of 7) | yes (documented defaults) | followed-skill-still-failed | "6/12 detections correct" (precision 50% < 60%). Used the documented 0.5 threshold; the oracle uses 0.55 |
| 03 | r2r-mpc-control | jev | fail_had_curated | no | yes | yes | no (key detail) | skill-misapplied | The skill gives `A_d = I + dt*A_c`; the agent saved the continuous A: "max error: 2356.2" |
| 04 | data-to-d3 | embedding | fail_had_curated | no | no | no | n/a | env-issue (agent-caused) | Left `http.server 8765` running, so 7 tests fail with "Address already in use" |
| 05 | powerlifting-coef-calc | bm25 | fail_had_curated | no | yes | yes | yes | task-error-unrelated-to-skills | Extra `Event` column; "Expected formula, got: 260" |
| 06 | enterprise-information-search | skillret | fail_had_curated | no | yes | yes | unclear | output-format (+wrong answer) | "q1 tokens not numeric. Got 13700"; 8 of 11 ids |
| 07 | ada-bathroom-plan-repair | skillret | fail_had_curated | no | yes | yes | partly | skill-misapplied (cause unclear) | WC1 bbox IoU 0.493 < 0.8; 5/6 tests |
| 08 | flood-risk-analysis | jev | fail_had_curated | no | yes | yes (2 of 3; not nws-flood-thresholds) | yes | key-skill-not-selected | Used the NWPS "minor stage" instead; 3 station counts off by one (cause unclear) |
| 09 | protein-expression-analysis | bm25 | fail_had_curated | no | no | no | n/a | skill-ignored | Recalculated only /tmp copies: "Only 0/100 cells filled". The skill says recalc is "MANDATORY" |
| 10 | python-scala-translation | jev | timeout_had_curated | no | no | no | n/a | timeout-slow-loop | Steps 3–15 re-print a truncated file; missing `package tokenizer`. 600 s timeout |
| 11 | financial-modeling-qa | embedding | timeout_had_curated | no | no | no | n/a | task-error-unrelated-to-skills | Answered −10, expected 23 (misread "ordered subset") |
| 12 | exam-block-sequencing | skillret | timeout_had_curated | no | yes | yes (MIP skills) | no (local search instead of MIP) | timeout-slow-loop | "Missing schedule file"; 1500 s timeout |
| 13 | flink-query | skillret | timeout_had_curated | no | no | no (pdf skill not selected) | n/a | task-error-unrelated-to-skills | "Extra 54 lines" (count-0 jobs) |
| 14 | video-silence-remover | full-list | fail_full_list | no | yes (logger missed, `/__modal/volumes`) | yes (all 7) | yes | followed-skill-still-failed | Identical to run 02: "6/12 detections correct" |
| 15 | fix-build-google-auto | full-list | fail_full_list | no | no | no (maven skills were listed) | n/a | timeout-slow-loop | 69 steps patching JDK-11; verifier builds with openjdk7: NoClassDefFoundError. 1800 s timeout |
| 16 | gravitational-wave-detection | full-list | fail_full_list | no | yes | yes | partly (`np.roll` vs `cyclic_time_shift`) | skill-misapplied | "SNR got 17.8130 expected 18.0700, diff=0.2570 > tolerance=0.25" |
| 17 | exam-block-sequencing | full-list | fail_full_list | no | yes (logger missed) | yes | no (local search) | timeout-slow-loop | Same failure as run 12 |
| 18 | dynamic-object-aware-egomotion | nearmiss | fail_nearmiss_opened | no | yes (distractors) | no | n/a | key-skill-not-selected | `fps=5` gave 17 frames: "Expected 18 predicted masks, got 17"; the unselected sampling skill covers this |
| 19 | latex-formula-extraction | nearmiss | fail_nearmiss_opened | no | yes | no | followed the distractor | wrong-skill-followed | "Expected 5 formulas, found 4"; the test expects the curated `marker` output |
| 20 | energy-unit-commitment | nearmiss | fail_nearmiss_opened | no | yes | no | no ("economic-dispatch skill does not cover unit commitment") | timeout-slow-loop | Own MILP; no report.json. 900 s timeout |
| 21 | exceltable-in-ppt | embedding | pass_had_curated | yes | yes | yes | partly | skill-partially-helped | 8/8 in 3.8 min |
| 22 | dapt-intrusion-detection | embedding | pass_had_curated | yes | yes | yes | yes (imported `pcap_utils.py`) | followed-skill | 14/14 in 4.1 min, 11 steps |
| 23 | organize-messy-files | bm25 | pass_had_curated | yes | no | no | n/a | solved-without-skill | Titles from the arXiv API; 6/6 |
| 24 | 3d-scan-calc | embedding | pass_had_curated | yes | yes | yes | yes (imported `MeshAnalyzer`) | followed-skill | 34.648 g; 2/2 in 1.8 min, 7 steps |
| 25 | lean4-proof | embedding | pass_had_curated | yes | no | no | n/a | solved-without-skill | Induction proof checked with `lake env lean`; 4/4 |
| 26 | adaptive-cruise-control | embedding | pass_had_curated | yes | yes | yes | partly | skill-partially-helped | 12/12 after 28 steps, 22 min |
| 27 | organize-messy-files | bm25 | pass_curated_not_opened | yes | no | no | n/a | solved-without-skill | pdftotext titles and keywords; 6/6 |
| 28 | pddl-airport-planning | bm25 | pass_curated_not_opened | yes | yes (logger missed, relative path) | yes | yes | followed-skill | Plans validated; 2/2 in 2.0 min |
| 29 | protein-expression-analysis | skillret | pass_curated_not_opened | yes | unclear | unclear | unclear | unclear | Trajectory not downloaded |
