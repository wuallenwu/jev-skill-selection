# Perturbed key-skill variants (reviewer follow-up, Dec 2026)

Question: which part of a curated key skill carries the benefit, and do agents follow a skill that is close but wrong?
Subset: 20 tasks in `data/perturbed/tasks.txt`, key skill per task in `data/perturbed/keys.json`
(the curated skill whose presence most raised pass in the degraded runs; oracle ≥ 0.67, none ≤ 0.33).

Conditions (one skill per run, DeepSeek V4 Flash, 3 runs per task): `key-only` (the original key skill),
`key-wrong`, `key-generic`, `key-sibling`. Compare with the existing `none` and `oracle` runs.

## Layout
`data/perturbed/<task>/<variant>/<dirname>/` holds exactly one skill dir per variant, plus `data/perturbed/<task>/NOTES.md`.
- `wrong` and `generic`: `<dirname>` = the key skill's dirname, `sb__<origtask>__<skillname>` (same as `key-only` sees).
  Keep the frontmatter `name` and `description` unchanged.
- `sibling`: `<dirname>` = `sb__<task>__<siblingname>`. Its own frontmatter.
- Never edit the originals under `data/harbor_tasks/` or anything in `tests/`.

## How to build each variant
Read the task's `instruction.md`, `tests/test_outputs.py` (or the test files) and `solution/solve.sh` first, so you know the
exact detail the verifier checks.
- **wrong**: copy the whole key skill dir. Make the smallest consistent edit that changes the one detail the tests check
  (a threshold, a formula, an argument, a key format, a recommended function) to a plausible but wrong value. Change every
  mention so the skill stays internally consistent and confident. Do not add hints that it is wrong.
- **generic**: copy the whole key skill dir. Remove task-specific content: worked recipes for this task, the exact files,
  thresholds, output formats or answers the tests check, and scripts that solve the task directly. Keep general tool or
  library documentation. If the skill is entirely task-specific, keep only the general description of the tool and its API.
- **sibling**: write a new SKILL.md (40–120 lines, same style) for a neighbouring tool or problem in the same domain. Name and
  description should overlap enough that a retriever could confuse it with the key skill. It must not contain the knowledge
  the tests check. No scripts.
- NOTES.md: the key skill id, what the tests check, and one line per variant saying exactly what changed.

## Check
`uv run python -c "from harness import conditions as C; [C.select(c,t,'-',0,0) for t in open('data/perturbed/tasks.txt').read().split() for c in ('key-only','key-wrong','key-generic','key-sibling')]"`
must run without error, and every variant dir must contain a SKILL.md with `name` and `description` frontmatter.
