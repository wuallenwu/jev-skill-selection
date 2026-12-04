"""Perturbed key-skill experiment: pass rates and paired sign-flip tests over tasks.
usage: uv run --with numpy python analysis/perturbed.py"""
import collections, json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness.sanity import latest_ok  # noqa: E402

load = lambda f: latest_ok([json.loads(l) for l in open(ROOT / f"results/grid/{f}.jsonl") if l.strip()])
NEW = load("full-perturb-deepseek-v4-flash")
TASKS = (ROOT / "data/perturbed/tasks.txt").read_text().split()
OLD = [r for r in load("full-deepseek-v4-flash") if r["condition"] in ("none", "oracle") and r["task_id"] in TASKS]
C = ["none", "oracle", "key-only", "key-wrong", "key-generic", "key-sibling"]
by = collections.defaultdict(list)
for r in NEW + OLD:
    by[r["condition"], r["task_id"]].append(r)
P = {(c, t): np.mean([r["passed"] for r in v]) for (c, t), v in by.items()}


def test(a, b, tasks):
    d = np.array([P[a, t] - P[b, t] for t in tasks])
    rng = np.random.default_rng(0)
    null = np.abs((rng.choice([-1, 1], (20000, len(d))) * d).mean(1))
    ci = np.percentile(d[rng.integers(0, len(d), (20000, len(d)))].mean(1), [2.5, 97.5])
    return f"{a} - {b}: {d.mean():+.3f} [{ci[0]:+.2f}, {ci[1]:+.2f}] p={(null >= abs(d.mean()) - 1e-9).mean():.4f} n={len(d)}"


for c in C:
    v = [r for t in TASKS for r in by[c, t]]
    print(f"{c:12s} n={len(v)} pass={np.mean([P[c, t] for t in TASKS]):.3f} opened={np.mean([bool(r.get('skills_opened')) for r in v]):.2f} "
          f"timeout={np.mean([(r.get('error') or '').startswith('AgentTimeout') for r in v]):.2f}")
WEAK = {"latex-formula-extraction", "syzkaller-ppdev-syzlang", "jpg-ocr-stat", "invoice-fraud-detection"}  # generic ~ original
for name, ts in (("all", TASKS), ("no weak generics", [t for t in TASKS if t not in WEAK])):
    print(name)
    for a, b in (("key-only", "key-wrong"), ("key-only", "key-generic"), ("key-only", "key-sibling"), ("key-only", "oracle"), ("key-sibling", "none"), ("key-wrong", "none"), ("key-generic", "none")):
        print("  ", test(a, b, ts))
print("task", *C)
for t in TASKS:
    print(f"{t[:42]:42s}", *(f"{P[c, t]:.2f}" for c in C))
print("cost", sum(r["agent_cost_usd"] for r in NEW))
