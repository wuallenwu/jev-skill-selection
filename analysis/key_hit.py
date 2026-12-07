"""Key-skill hit rate per selector (appendix table tab:keyhit). usage: uv run python analysis/key_hit.py"""
import sys, collections, json
sys.path.insert(0, ".")
from analysis.insights import ROWS, TASKS, mean
# key skill per task = curated skill with largest with-vs-without effect in degraded+oracle runs (same as key_skill())
deg = [r for r in ROWS if r["condition"].startswith("degraded") or r["condition"] == "oracle"]
by = collections.defaultdict(list)
for r in deg: by[r["task_id"]].append(r)
key = {}
for t, v in by.items():
    eff = {}
    for s in TASKS[t]["qrels"]:
        a = [r["passed"] for r in v if s in r["skills_selected"]]; b = [r["passed"] for r in v if s not in r["skills_selected"]]
        if len(a) >= 3 and len(b) >= 3: eff[s] = mean(a) - mean(b)
    if len(TASKS[t]["qrels"]) == 1: key[t] = TASKS[t]["qrels"][0]
    elif len(eff) >= 2: key[t] = max(eff, key=eff.get)
print("tasks with a key skill:", len(key))
for c in ("bm25", "embedding", "skillret", "jev"):
    for z in ("1k", "35k"):
        rs = [r for r in ROWS if r["condition"] == c and r["library_size"] == z and r["task_id"] in key]
        if not rs: continue
        hit = mean([key[r["task_id"]] in r["skills_selected"] for r in rs]); rec = mean([r["recall_selected"] for r in rs])
        print(c, z, f"key-skill hit {hit:.2f}  recall {rec:.2f}  n={len(rs)}")
