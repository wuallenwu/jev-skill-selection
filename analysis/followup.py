"""Follow-up experiments (Dec 4): fresh baselines, warning note, wrong copies in the library, Jev cutoff.
Paired sign-flip tests over tasks. usage: uv run --with numpy python analysis/followup.py > results/followup.md"""
import collections, json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from harness.sanity import latest_ok  # noqa: E402

def load(f):
    return latest_ok([json.loads(l) for l in open(ROOT / f"results/grid/{f}.jsonl") if l.strip()])

T20 = (ROOT / "data/perturbed/tasks.txt").read_text().split()
INVALID = {"sec-financial-report": "wrong edit is a real bug fix the verifier depends on",
           "dapt-intrusion-detection": "wrong edit matches the instruction's literal definition",
           "exoplanet-detection-period": "wrong edit (no detrending) works on this data",
           "energy-market-pricing": "wrong edit only rescales angles, flows unchanged"}
VALID = [t for t in T20 if t not in INVALID]
FIXED_GENERIC = {"radar-vital-signs", "gravitational-wave-detection"}

cell = collections.defaultdict(list)  # (label, task) -> passes
def add(rows, label_fn):
    for r in rows:
        lab = label_fn(r)
        if lab:
            cell[lab, r["task_id"]].append(r["passed"])

add(load("full-perturb-deepseek-v4-flash"),
    lambda r: None if (r["condition"] == "key-generic" and r["task_id"] in FIXED_GENERIC) else r["condition"])
add(load("full-perturb2-fix-deepseek"), lambda r: "key-generic")
add(load("full-perturb2-deepseek"), lambda r: {"none": "none (fresh)", "oracle": "oracle (fresh)"}.get(r["condition"], r["condition"]))
add(load("full-perturb2-wrongwarn-deepseek"), lambda r: r["condition"])
add(load("full-perturb2-emb35k-deepseek"), lambda r: "embedding 35k")
add(load("full-perturb2-libwrong-deepseek"), lambda r: "embedding 35k + wrong copies")
P = lambda lab, t: float(np.mean(cell[lab, t]))

def test(a, b, tasks):
    d = np.array([P(a, t) - P(b, t) for t in tasks])
    rng = np.random.default_rng(0)
    null = np.abs((rng.choice([-1, 1], (20000, len(d))) * d).mean(1))
    ci = np.percentile(d[rng.integers(0, len(d), (20000, len(d)))].mean(1), [2.5, 97.5])
    return f"| {a} − {b} | {d.mean():+.2f} [{ci[0]:+.2f}, {ci[1]:+.2f}] | {(null >= abs(d.mean()) - 1e-9).mean():.3f} | {len(d)} |"

LABS = ["none (fresh)", "oracle (fresh)", "key-only", "key-only-warn", "key-wrong", "key-wrong-warn", "key-generic", "key-sibling",
        "embedding 35k", "embedding 35k + wrong copies"]
out = ["# Follow-up experiments (DeepSeek V4 Flash, 3 runs per task)\n",
       f"20 key-skill tasks; {len(VALID)} 'valid-wrong' tasks exclude: " + "; ".join(f"{t} ({w})" for t, w in INVALID.items()) + ".",
       "none/oracle (fresh) use seed 1 and were not used to choose the tasks. Generic for radar and gravitational-wave is the fixed variant (seed 1).\n",
       "| Condition | Pass, 20 tasks | Pass, valid 16 |", "|---|---|---|"]
for l in LABS:
    out.append(f"| {l} | {np.mean([P(l, t) for t in T20]):.2f} | {np.mean([P(l, t) for t in VALID]):.2f} |")
out += ["", "| Paired difference | Δ [95% CI] | p | tasks |", "|---|---|---|---|"]
for a, b, ts in [("key-only", "none (fresh)", T20), ("oracle (fresh)", "key-only", T20),
                 ("key-only", "key-wrong", VALID), ("key-only", "key-wrong", T20), ("key-wrong", "none (fresh)", VALID),
                 ("key-only", "key-generic", T20), ("key-generic", "none (fresh)", T20),
                 ("key-only", "key-sibling", T20), ("key-sibling", "none (fresh)", T20),
                 ("key-wrong-warn", "key-wrong", VALID), ("key-only-warn", "key-only", T20),
                 ("embedding 35k", "embedding 35k + wrong copies", VALID), ("embedding 35k", "embedding 35k + wrong copies", T20)]:
    out.append(test(a, b, ts))

# libwrong: how often the wrong copy was picked
lw = json.loads((ROOT / "data/selections/embwrong_35k.json").read_text())["top"]
keys = json.loads((ROOT / "data/perturbed/keys.json").read_text())
picked = [t for t in T20 if any(x.startswith("pt/") and x.split("/")[1] == t for x in lw[t][:3])]
out.append(f"\nWrong copy in the embedding top 3: {len(picked)}/20 tasks; ranked first: "
           f"{sum(lw[t][0].startswith('pt/') for t in T20)}/20; real key skill in top 3: {sum(keys[t] in lw[t][:3] for t in T20)}/20.")

# Jev cutoff vs Jev top-3 (all 84 tasks, 1K)
jc = load("full-jevcut-deepseek")
jv = [r for r in load("full-deepseek-v4-flash") if r["condition"] == "jev" and r["library_size"] == "1k"]
by = lambda rows: {t: np.mean([r["passed"] for r in rows if r["task_id"] == t]) for t in {r["task_id"] for r in rows}}
a, b = by(jc), by(jv)
ts = sorted(set(a) & set(b)); d = np.array([a[t] - b[t] for t in ts])
rng = np.random.default_rng(0); null = np.abs((rng.choice([-1, 1], (20000, len(d))) * d).mean(1))
k = np.mean([len(r["skills_selected"]) for r in jc])
rec = lambda rows: np.mean([r["recall_selected"] for r in rows if r.get("recall_selected") is not None])
out += ["\n## Jev with a probability cutoff (p ≥ 0.05) vs Jev top-3, 1K library, 84 tasks\n",
        f"Skills given: {k:.2f} vs 3. Recall: {rec(jc):.2f} vs {rec(jv):.2f}. Pass: {np.mean(list(a.values())):.3f} vs {np.mean(list(b.values())):.3f}. "
        f"Paired Δ = {d.mean():+.3f}, p = {(null >= abs(d.mean()) - 1e-9).mean():.3f} (n = {len(ts)} tasks; {len(jc)} cutoff runs, 1 infra error dropped)."]
out += ["\n## Per task (20 tasks)\n", "| Task | " + " | ".join(LABS) + " |", "|---|" + "---|" * len(LABS)]
for t in T20:
    out.append(f"| {t}{' *' if t in INVALID else ''} | " + " | ".join(f"{P(l, t):.2f}" for l in LABS) + " |")
out.append("\n\\* excluded from the valid-16 set.")
print("\n".join(out))

# Fig 4: pass rate per skill condition on the 20 tasks, bootstrap 95% CI over tasks
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from analysis.make_all import style, INK, INK2, MUTED, COLOR, FIGS  # noqa: E402
F = [("none (fresh)", "No skills"), ("key-sibling", "Sibling (neighbouring skill)"), ("key-wrong", "Wrong (one checked detail changed)"),
     ("key-wrong-warn", "Wrong + warning note"), ("key-generic", "Generic (task recipe removed)"),
     ("key-only-warn", "Key skill + warning note"), ("key-only", "Key skill"), ("oracle (fresh)", "All curated skills")]
fig, ax = plt.subplots(figsize=(7, 3.6), dpi=200)
for i, (lab, name) in enumerate(F):
    v = np.array([P(lab, t) for t in T20])
    lo, hi = np.percentile(v[np.random.default_rng(0).integers(0, 20, (20000, 20))].mean(1), [2.5, 97.5])
    ax.barh(i, v.mean(), height=0.6, color=COLOR["embedding"] if lab == "key-only" else MUTED, edgecolor="#fcfcfb", linewidth=2)
    ax.plot([lo, hi], [i, i], color=INK, linewidth=1)
    ax.text(hi + 0.01, i, f"{v.mean():.2f}", va="center", fontsize=8, color=INK2)
ax.set_yticks(range(len(F)), [n for _, n in F], fontsize=8, color=INK2)
style(ax, "Task pass rate (95% CI over tasks), 20 tasks, 3 runs each", "")
ax.grid(axis="y", visible=False)
ax.set_xlim(0, 1)
ax.set_title("One skill per run: what the key skill's content is worth", color=INK, fontsize=10, loc="left")
fig.tight_layout()
for ext in ("png", "pdf"):
    fig.savefig(FIGS / f"fig4_perturbed.{ext}", facecolor="#fcfcfb")
