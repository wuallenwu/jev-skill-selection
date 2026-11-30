"""Free follow-up analyses on the finished DeepSeek grid (no new runs). Writes results/insights.md.

usage: uv run --with numpy python analysis/insights.py
  1. effort: timeouts, tokens, time by condition       4. Jev confidence vs selection hit and task pass
  2. key skill: which curated skill drives success      5. full-list: what goes wrong
  3. near-misses: are non-curated picks variants?       6. noise: agent vs pick variability
"""
import collections, gzip, json, re, statistics, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness.sanity import latest_ok  # noqa: E402

TASKS = json.loads((ROOT / "data/tasks.json").read_text())
ROWS = latest_ok([json.loads(l) for f in ("full-deepseek-v4-flash", "full-n24-deepseek-v4-flash")
                  for l in open(ROOT / f"results/grid/{f}.jsonl") if l.strip()])
ROWS = [r for r in ROWS if not (r["condition"] == "full-list" and not r.get("skills_listed_n"))]
TEXT = json.loads(gzip.decompress((ROOT / "data/skill_text.json.gz").read_bytes()))
mean = lambda v: statistics.mean(v) if v else float("nan")
timeout = lambda r: (r.get("error") or "").startswith("AgentTimeout")
out = []


def cells():
    by = collections.defaultdict(list)
    for r in ROWS:
        by[(r["condition"], r["library_size"])].append(r)
    return by


def effort():
    out.append("## 1. Do skills change effort? (all 84 tasks)\n")
    out.append("| Condition | Lib | Pass | Timed out | Input tokens (K) | Agent min | Min, passed runs |\n|---|---|---|---|---|---|---|")
    for (c, z), v in sorted(cells().items(), key=lambda kv: (kv[0][1], kv[0][0])):
        out.append(f"| {c} | {z} | {mean([r['passed'] for r in v]):.2f} | {mean([timeout(r) for r in v]):.0%} | "
                   f"{mean([r['agent_tokens_in'] for r in v]) / 1e3:.0f} | {mean([r['agent_sec'] or 0 for r in v]) / 60:.1f} | "
                   f"{mean([(r['agent_sec'] or 0) for r in v if r['passed']]) / 60:.1f} |")
    # paired per task: none vs oracle timeouts
    pt = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in ROWS:
        if r["condition"] in ("none", "oracle"):
            pt[r["task_id"]][r["condition"]].append(timeout(r))
    fewer = sum(mean(v["oracle"]) < mean(v["none"]) for v in pt.values())
    more = sum(mean(v["oracle"]) > mean(v["none"]) for v in pt.values())
    out.append(f"\nPer task, oracle times out less often than none on {fewer} tasks and more often on {more}.\n")


def key_skill():
    """Degraded runs give random subsets of curated skills: per (task, skill), pass with vs without it."""
    out.append("## 2. Does one curated skill carry the task? (tasks with >= 2 curated skills)\n")
    deg = [r for r in ROWS if r["condition"].startswith("degraded") or r["condition"] == "oracle"]
    by = collections.defaultdict(list)
    for r in deg:
        by[r["task_id"]].append(r)
    rows, dominated = [], 0
    for t, v in by.items():
        cur = TASKS[t]["qrels"]
        if len(cur) < 2:
            continue
        eff = {}
        for s in cur:
            with_s = [r["passed"] for r in v if s in r["skills_selected"]]
            without = [r["passed"] for r in v if s not in r["skills_selected"]]
            if len(with_s) >= 3 and len(without) >= 3:
                eff[s] = mean(with_s) - mean(without)
        if len(eff) < 2:
            continue
        ranked = sorted(eff.values(), reverse=True)
        rows.append((t, len(cur), ranked[0], ranked[1]))
        dominated += ranked[0] >= 0.2 and ranked[1] < 0.1
    out.append(f"{len(rows)} tasks with enough degraded runs. In {dominated} of them one skill's presence raises pass by >= 0.20 "
               f"while the next-best skill adds < 0.10 (a single key skill). Mean best-skill effect {mean([r[2] for r in rows]):+.2f}, "
               f"second-best {mean([r[3] for r in rows]):+.2f}.\n")
    out.append("Top 8 tasks by key-skill effect: " + ", ".join(f"{t} ({b:+.2f} vs {s:+.2f})" for t, _, b, s in sorted(rows, key=lambda x: -x[2])[:8]) + "\n")


def toks(s):
    return set(re.findall(r"[a-z0-9]+", s.lower())) - {"skill", "skills", "and", "the", "for", "with", "a", "to", "of"}


def near_miss():
    out.append("## 3. Are non-curated picks near-duplicates of curated skills?\n")
    out.append("Similarity = best Jaccard overlap between a non-curated pick's name+description tokens and any curated skill's. "
               "Random baseline = degraded-run distractors.\n")
    out.append("| Picks from | Lib | n | Mean best overlap | Share >= 0.3 | Pass when 0 curated picked |\n|---|---|---|---|---|---|")
    for (c, z), v in sorted(cells().items()):
        if c not in ("bm25", "embedding", "skillret", "jev", "degraded-25"):
            continue
        sims, zero = [], []
        for r in v:
            cur = [toks(TEXT[s]["name"] + " " + TEXT[s]["description"]) for s in TASKS[r["task_id"]]["qrels"] if s in TEXT]
            for s in r["skills_selected"]:
                if s in TASKS[r["task_id"]]["qrels"] or s not in TEXT:
                    continue
                a = toks(TEXT[s]["name"] + " " + TEXT[s]["description"])
                sims.append(max((len(a & b) / len(a | b) for b in cur if a | b), default=0))
            if r["recall_selected"] == 0:
                zero.append(r["passed"])
        out.append(f"| {c} | {z} | {len(sims)} | {mean(sims):.2f} | {mean([x >= 0.3 for x in sims]):.0%} | "
                   f"{mean(zero):.2f} (n={len(zero)}) |")
    out.append("")


def jev_conf():
    out.append("## 4. Is Jev's confidence informative?\n")
    top = collections.defaultdict(dict)  # (task, size) -> draw -> top rerank probability
    for l in open(ROOT / "results/raw/jev_requests.jsonl"):
        x = json.loads(l)
        if x.get("stage") == "rerank":
            top[(x["task"], x["size"])][x["draw"]] = max(x["response"]["answers"]["which"]["probabilities"].values())
    pts = []
    for r in ROWS:
        if r["condition"] == "jev":
            p = top[(r["task_id"], r["library_size"])].get(r["run_idx"])
            if p is not None:
                first = r["skills_selected"][0] in TASKS[r["task_id"]]["qrels"]
                pts.append((p, first, r["passed"]))
    out.append("| Jev top-pick probability | n | Top pick is curated | Task pass |\n|---|---|---|---|")
    for lo, hi in ((0, 0.5), (0.5, 0.8), (0.8, 0.95), (0.95, 1.01)):
        b = [x for x in pts if lo <= x[0] < hi]
        out.append(f"| [{lo:.2f}, {min(hi, 1):.2f}) | {len(b)} | {mean([x[1] for x in b]):.2f} | {mean([x[2] for x in b]):.2f} |")
    # within-task check: does confidence predict pass for the same task, or just flag hard tasks?
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in ROWS:
        if r["condition"] == "jev":
            p = top[(r["task_id"], r["library_size"])].get(r["run_idx"])
            if p is not None:
                by[r["task_id"]][p < 0.5].append(r["passed"])
    d = [mean(v[False]) - mean(v[True]) for v in by.values() if v[True] and v[False]]
    o, pv = sign_flip(d)
    out.append(f"\nWithin the same task (tasks with both low- and high-confidence runs): high − low pass = {o:+.2f}, "
               f"{len(d)} tasks, p = {pv:.3f}. So low confidence flags hard tasks, not bad picks within a task.")
    out.append("")


def full_list():
    out.append("## 5. Full list in the prompt: what goes wrong?\n")
    c = cells()
    out.append("| | Full list 1K | Embedding 1K |\n|---|---|---|")
    fl, em = c[("full-list", "1k")], c[("embedding", "1k")]
    for name, fn in (("pass", lambda r: r["passed"]), ("timed out", timeout),
                     ("context-window error", lambda r: (r.get("error") or "").startswith("ContextWindow")),
                     ("skills opened (count)", lambda r: len(r.get("skills_opened") or [])),
                     ("opened >= 1 curated", lambda r: (r.get("recall_opened") or 0) > 0),
                     ("input tokens (K)", lambda r: r["agent_tokens_in"] / 1e3),
                     ("agent min", lambda r: (r["agent_sec"] or 0) / 60)):
        out.append(f"| {name} | {mean([fn(r) for r in fl]):.2f} | {mean([fn(r) for r in em]):.2f} |")
    opened_cur = [r["passed"] for r in fl if (r.get("recall_opened") or 0) > 0]
    out.append(f"\nFull-list runs that opened a curated skill still pass only {mean(opened_cur):.2f} (n = {len(opened_cur)}).\n")


def noise():
    out.append("## 6. Agent noise vs pick variability (3 runs per task)\n")
    out.append("Within-task outcome variance: embedding/BM25/SKILLRET give the same picks every run (agent noise only); "
               "Jev and degraded give different picks per run.\n")
    out.append("| Condition | Lib | Tasks with mixed outcomes | Mean within-task variance |\n|---|---|---|---|")
    for (c, z), v in sorted(cells().items()):
        by = collections.defaultdict(list)
        for r in v:
            by[r["task_id"]].append(r["passed"])
        trip = [x for x in by.values() if len(x) == 3]
        if not trip:
            continue
        out.append(f"| {c} | {z} | {mean([0 < sum(x) < 3 for x in trip]):.0%} | {mean([statistics.pvariance(x) for x in trip]):.3f} |")
    out.append("")


def sign_flip(d, n=10000, seed=0):
    import random
    rng, obs = random.Random(seed), mean(d)
    return obs, sum(abs(mean([x * rng.choice((1, -1)) for x in d])) >= abs(obs) for _ in range(n)) / n


def within_task():
    out.append("## 7. Within-task effect of getting a curated skill\n")
    out.append("Degraded runs swap curated skills in at random, so comparing runs of the *same task* with vs without a curated "
               "skill is a randomized test. Jev's 3 draws differ per run too (not randomized). Sign-flip test over tasks.\n")
    for z in ("1k", "35k"):
        for name, keep, key in (("degraded", lambda r: r["condition"].startswith("degraded"), lambda r: r["recall_selected"] > 0),
                                ("jev draws", lambda r: r["condition"] == "jev", None)):
            by = collections.defaultdict(list)
            for r in ROWS:
                if keep(r) and r["library_size"] == z:
                    by[r["task_id"]].append((r["recall_selected"], r["passed"]))
            d = []
            for v in by.values():
                if len({x for x, _ in v}) < 2:
                    continue
                if key:  # >=1 curated vs none
                    a, b = [p for x, p in v if x > 0], [p for x, p in v if x == 0]
                    if a and b:
                        d.append(mean(a) - mean(b))
                else:   # highest-recall draw(s) vs the rest
                    hi = max(x for x, _ in v)
                    d.append(mean([p for x, p in v if x == hi]) - mean([p for x, p in v if x < hi]))
            o, p = sign_flip(d)
            out.append(f"- {z}, {name}: {o:+.2f} pass, {len(d)} tasks, p = {p:.3f}")
    out.append("")


def jev_cutoff():
    out.append("## 8. Jev with a score cutoff instead of top-3 (offline, rerank probabilities)\n")
    cur = {t: {TEXT[s]["name"].strip()[:64] for s in TASKS[t]["qrels"] if s in TEXT} for t in TASKS}
    rows = collections.defaultdict(list)
    for l in open(ROOT / "results/raw/jev_requests.jsonl"):
        x = json.loads(l)
        if x.get("stage") != "rerank":
            continue
        probs, cn = x["response"]["answers"]["which"]["probabilities"], cur.get(x["task"], set())
        for th in (0.01, 0.05, 0.1, 0.2):
            S = [k.split(" (")[0] for k, v in probs.items() if v >= th]  # shortcut: matches by skill name, ignores dup-name suffixes
            h = len(set(S) & cn)
            rows[(x["size"], th)].append((len(S), h / max(1, len(cn)), h / len(S) if S else float("nan")))
    out.append("| Library | Keep p >= | Skills kept | Recall | Precision |\n|---|---|---|---|---|")
    for (z, th), v in sorted(rows.items()):
        out.append(f"| {z} | {th} | {mean([a for a, _, _ in v]):.1f} | {mean([b for _, b, _ in v]):.2f} | "
                   f"{mean([c for *_, c in v if c == c]):.2f} |")
    out.append("\nFixed top-3 recall for comparison: 0.75 (1K), 0.60 (35K). 35K candidates = embedding top-100 (ceiling 0.87).\n")


def opened_vs_pass():
    out.append("## 9. Given a curated skill: does opening it predict a pass?\n")
    sel = [r for r in ROWS if r["condition"] in ("jev", "embedding", "bm25", "skillret") and (r.get("recall_selected") or 0) > 0]
    op = [r["passed"] for r in sel if (r.get("recall_opened") or 0) > 0]
    no = [r["passed"] for r in sel if not (r.get("recall_opened") or 0) > 0]
    out.append(f"Opened a curated skill: pass {mean(op):.2f} (n = {len(op)}); did not (per logger): {mean(no):.2f} (n = {len(no)}). "
               "See results/failure_analysis.md for whether the logger misses reads.\n")


if __name__ == "__main__":
    for f in (effort, key_skill, near_miss, jev_conf, full_list, noise, within_task, jev_cutoff, opened_vs_pass):
        f()
    (ROOT / "results/insights.md").write_text("# Follow-up analyses (DeepSeek V4 Flash grid)\n\n" + "\n".join(out))
    print("\n".join(out))
