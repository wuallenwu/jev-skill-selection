# Follow-up analyses (DeepSeek V4 Flash grid)

## 1. Do skills change effort? (all 84 tasks)

| Condition | Lib | Pass | Timed out | Input tokens (K) | Agent min | Min, passed runs |
|---|---|---|---|---|---|---|
| none | - | 0.29 | 27% | 396 | 14.7 | 8.6 |
| oracle | - | 0.54 | 18% | 430 | 13.6 | 9.1 |
| bm25 | 1k | 0.45 | 20% | 448 | 13.3 | 9.3 |
| degraded-25 | 1k | 0.36 | 20% | 454 | 14.5 | 9.8 |
| degraded-50 | 1k | 0.41 | 20% | 422 | 14.0 | 8.8 |
| degraded-75 | 1k | 0.43 | 21% | 437 | 13.8 | 10.1 |
| embedding | 1k | 0.50 | 17% | 470 | 13.4 | 9.5 |
| full-list | 1k | 0.38 | 31% | 2523 | 17.8 | 12.4 |
| jev | 1k | 0.50 | 17% | 467 | 13.4 | 10.3 |
| skillret | 1k | 0.50 | 22% | 493 | 14.3 | 9.7 |
| bm25 | 35k | 0.46 | 16% | 433 | 13.4 | 10.3 |
| degraded-25 | 35k | 0.40 | 23% | 463 | 14.7 | 10.8 |
| degraded-50 | 35k | 0.47 | 17% | 432 | 13.8 | 10.3 |
| degraded-75 | 35k | 0.45 | 20% | 462 | 14.9 | 9.5 |
| embedding | 35k | 0.51 | 16% | 439 | 13.2 | 10.0 |
| jev | 35k | 0.48 | 18% | 438 | 13.7 | 10.3 |
| skillret | 35k | 0.48 | 18% | 445 | 14.1 | 10.1 |

Per task, oracle times out less often than none on 20 tasks and more often on 8.

## 2. Does one curated skill carry the task? (tasks with >= 2 curated skills)

61 tasks with enough degraded runs. In 7 of them one skill's presence raises pass by >= 0.20 while the next-best skill adds < 0.10 (a single key skill). Mean best-skill effect +0.23, second-best +0.10.

Top 8 tasks by key-skill effect: llm-prefix-cache-replay (+1.00 vs +0.72), crystallographic-wyckoff-position-analysis (+0.92 vs +0.16), dapt-intrusion-detection (+0.91 vs +0.36), sec-financial-report (+0.86 vs +0.43), threejs-structure-parser (+0.80 vs +0.54), radar-vital-signs (+0.75 vs +0.72), powerlifting-coef-calc (+0.73 vs +0.04), energy-market-pricing (+0.72 vs +0.36)

## 3. Are non-curated picks near-duplicates of curated skills?

Similarity = best Jaccard overlap between a non-curated pick's name+description tokens and any curated skill's. Random baseline = degraded-run distractors.

| Picks from | Lib | n | Mean best overlap | Share >= 0.3 | Pass when 0 curated picked |
|---|---|---|---|---|---|
| bm25 | 1k | 363 | 0.10 | 7% | 0.23 (n=39) |
| bm25 | 35k | 294 | 0.15 | 9% | 0.36 (n=78) |
| degraded-25 | 1k | 593 | 0.04 | 0% | 0.31 (n=117) |
| degraded-25 | 35k | 82 | 0.03 | 0% | 0.31 (n=108) |
| embedding | 1k | 318 | 0.13 | 11% | 0.28 (n=18) |
| embedding | 35k | 414 | 0.13 | 6% | 0.47 (n=57) |
| jev | 1k | 321 | 0.15 | 12% | 0.33 (n=6) |
| jev | 35k | 399 | 0.16 | 8% | 0.44 (n=39) |
| skillret | 1k | 312 | 0.15 | 13% | 0.33 (n=6) |
| skillret | 35k | 339 | 0.15 | 11% | 0.41 (n=54) |

## 4. Is Jev's confidence informative?

| Jev top-pick probability | n | Top pick is curated | Task pass |
|---|---|---|---|
| [0.00, 0.50) | 104 | 0.50 | 0.38 |
| [0.50, 0.80) | 163 | 0.87 | 0.51 |
| [0.80, 0.95) | 90 | 0.87 | 0.52 |
| [0.95, 1.00) | 147 | 0.98 | 0.53 |

Within the same task (tasks with both low- and high-confidence runs): high − low pass = +0.02, 24 tasks, p = 0.562. So low confidence flags hard tasks, not bad picks within a task.

## 5. Full list in the prompt: what goes wrong?

| | Full list 1K | Embedding 1K |
|---|---|---|
| pass | 0.38 | 0.50 |
| timed out | 0.31 | 0.17 |
| context-window error | 0.00 | 0.00 |
| skills opened (count) | 1.48 | 1.77 |
| opened >= 1 curated | 0.68 | 0.83 |
| input tokens (K) | 2523.07 | 470.39 |
| agent min | 17.80 | 13.45 |

Full-list runs that opened a curated skill still pass only 0.40 (n = 166).

## 6. Agent noise vs pick variability (3 runs per task)

Within-task outcome variance: embedding/BM25/SKILLRET give the same picks every run (agent noise only); Jev and degraded give different picks per run.

| Condition | Lib | Tasks with mixed outcomes | Mean within-task variance |
|---|---|---|---|
| bm25 | 1k | 26% | 0.058 |
| bm25 | 35k | 32% | 0.071 |
| degraded-25 | 1k | 35% | 0.077 |
| degraded-25 | 35k | 29% | 0.063 |
| degraded-50 | 1k | 35% | 0.077 |
| degraded-50 | 35k | 38% | 0.085 |
| degraded-75 | 1k | 38% | 0.085 |
| degraded-75 | 35k | 29% | 0.063 |
| embedding | 1k | 23% | 0.050 |
| embedding | 35k | 36% | 0.079 |
| full-list | 1k | 31% | 0.069 |
| jev | 1k | 33% | 0.074 |
| jev | 35k | 32% | 0.071 |
| none | - | 26% | 0.058 |
| oracle | - | 30% | 0.066 |
| skillret | 1k | 40% | 0.090 |
| skillret | 35k | 29% | 0.063 |

## 7. Within-task effect of getting a curated skill

Degraded runs swap curated skills in at random, so comparing runs of the *same task* with vs without a curated skill is a randomized test. Jev's 3 draws differ per run too (not randomized). Sign-flip test over tasks.

- 1k, degraded: +0.12 pass, 79 tasks, p = 0.002
- 1k, jev draws: +0.13 pass, 15 tasks, p = 0.397
- 35k, degraded: +0.12 pass, 73 tasks, p = 0.006
- 35k, jev draws: +0.10 pass, 15 tasks, p = 0.561

## 8. Jev with a score cutoff instead of top-3 (offline, rerank probabilities)

| Library | Keep p >= | Skills kept | Recall | Precision |
|---|---|---|---|---|
| 1k | 0.01 | 4.5 | 0.87 | 0.63 |
| 1k | 0.05 | 2.4 | 0.72 | 0.82 |
| 1k | 0.1 | 1.8 | 0.66 | 0.88 |
| 1k | 0.2 | 1.3 | 0.57 | 0.91 |
| 35k | 0.01 | 6.3 | 0.75 | 0.47 |
| 35k | 0.05 | 2.9 | 0.63 | 0.66 |
| 35k | 0.1 | 1.9 | 0.55 | 0.73 |
| 35k | 0.2 | 1.3 | 0.47 | 0.79 |

Fixed top-3 recall for comparison: 0.75 (1K), 0.60 (35K). 35K candidates = embedding top-100 (ceiling 0.87).

## 9. Given a curated skill: does opening it predict a pass?

Opened a curated skill: pass 0.50 (n = 1508); did not (per logger): 0.55 (n = 211). See results/failure_analysis.md for whether the logger misses reads.
