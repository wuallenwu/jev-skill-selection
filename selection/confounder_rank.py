"""Can selectors tell a key skill from its hand-made confounders? Offline, no agent runs.

For each task in data/perturbed/keys.json, add its sibling / wrong / generic SKILL.md to the 35K library and record, per
selector, where the original key skill and each variant rank. Reuses the cached doc embeddings on the jev-data volume.

  uv run modal run selection/confounder_rank.py           # -> results/confounder_rank.csv
  uv run modal run selection/confounder_rank.py --top     # -> data/selections/embwrong_35k.json (library + all 20 wrong copies)
"""
import json, re
from pathlib import Path
import modal

from offline_sweep import MODELS, MAX_TOK, doc_text, load_docs, frontmatter, V, cpu, gpu  # same text, prefixes, images

ROOT = Path(__file__).resolve().parents[1]
VARIANTS = ("wrong", "generic", "sibling")
app = modal.App("jev-confounder-rank")


def local_inputs():
    keys = json.loads((ROOT / "data/perturbed/keys.json").read_text())
    tasks = json.loads((ROOT / "data/tasks.json").read_text())
    extra = []
    for t, key in keys.items():
        for v in VARIANTS:
            (d,) = (ROOT / f"data/perturbed/{t}/{v}").iterdir()
            text = (d / "SKILL.md").read_text(errors="replace")
            fm, _ = frontmatter(text)
            extra.append({"id": f"pt/{t}/{v}", "task": t, "variant": v, "name": str(fm.get("name", "")),
                          "description": str(fm.get("description", "")), "text": text})
    return keys, {t: tasks[t]["query"] for t in keys}, extra


def ranks(scores_lib, lib_ids, scores_extra, extra, keys):
    """Rank (1 = best) of the key skill and of each variant against the 35K library plus that task's own variants."""
    import numpy as np
    out = []
    for r, (t, key) in enumerate(keys.items()):
        lib = scores_lib[r]
        mine = [(e["variant"], scores_extra[r][i]) for i, e in enumerate(extra) if e["task"] == t]
        key_s = lib[lib_ids.index(key)]
        for name, s in [("key", key_s)] + mine:
            rank = 1 + int((lib > s).sum()) + sum(1 for v, x in mine if x > s and v != name)
            out.append({"task": t, "skill": name, "score": float(s), "rank": rank,
                        "above_key": None if name == "key" else bool(s > key_s)})
    return out


@app.function(image=cpu.add_local_python_source("offline_sweep"), volumes=V, timeout=3600, memory=16384)
def bm25_rank(keys, queries, extra):
    import numpy as np
    from rank_bm25 import BM25Okapi
    ids = set(json.load(open("/data/out/library_35k.json"))["ids"])
    docs = [d for d in load_docs() if d["id"] in ids]
    tok = lambda s: re.findall(r"\w+", s.lower())
    bm = BM25Okapi([tok(doc_text(d)) for d in docs + extra])  # variants join the corpus, so IDF sees them too
    n = len(docs)
    S = np.array([bm.get_scores(tok(queries[t])) for t in keys])
    return ranks(S[:, :n], [d["id"] for d in docs], S[:, n:], extra, keys)


@app.function(image=gpu.add_local_python_source("offline_sweep"), volumes=V, gpu="H100", timeout=3600)
def embed_rank(selector, keys, queries, extra):
    import numpy as np, torch
    from sentence_transformers import SentenceTransformer
    name, prefix = MODELS[selector]
    m = SentenceTransformer(name, device="cuda", model_kwargs={"torch_dtype": torch.bfloat16})
    m.max_seq_length = MAX_TOK
    enc = lambda xs: m.encode(xs, batch_size=8, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
    docs = load_docs()
    D = np.load(f"/data/emb_{selector}.npy")
    keep = set(json.load(open("/data/out/library_35k.json"))["ids"])
    cols = [i for i, d in enumerate(docs) if d["id"] in keep]
    Q = enc([prefix + queries[t] for t in keys])
    E = enc([doc_text(e) for e in extra])
    return ranks(Q @ D[cols].T, [docs[i]["id"] for i in cols], Q @ E.T, extra, keys)


@app.function(image=gpu.add_local_python_source("offline_sweep"), volumes=V, gpu="H100", timeout=3600)
def embed_top(keys, queries, extra, k=10):
    """Embedding (Qwen3) top-k over the 35K library with the extra docs added, for the libwrong agent runs."""
    import numpy as np, torch
    from sentence_transformers import SentenceTransformer
    name, prefix = MODELS["embedding"]
    m = SentenceTransformer(name, device="cuda", model_kwargs={"torch_dtype": torch.bfloat16})
    m.max_seq_length = MAX_TOK
    enc = lambda xs: m.encode(xs, batch_size=8, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
    docs = load_docs()
    keep = set(json.load(open("/data/out/library_35k.json"))["ids"])
    cols = [i for i, d in enumerate(docs) if d["id"] in keep]
    ids = [docs[i]["id"] for i in cols] + [e["id"] for e in extra]
    D = np.vstack([np.load("/data/emb_embedding.npy")[cols], enc([doc_text(e) for e in extra])])
    S = enc([prefix + queries[t] for t in keys]) @ D.T
    return {t: [ids[j] for j in np.argsort(-S[r])[:k]] for r, t in enumerate(keys)}


@app.local_entrypoint()
def main(top: bool = False):
    if top:
        keys, queries, _ = local_inputs()
        extra = []
        for t in keys:
            (d,) = (ROOT / f"data/perturbed/{t}/libwrong").iterdir()
            text = (d / "SKILL.md").read_text(errors="replace")
            fm, _ = frontmatter(text)
            extra.append({"id": f"pt/{t}/libwrong/{d.name}", "name": str(fm.get("name", "")),
                          "description": str(fm.get("description", "")), "text": text})
        res = embed_top.remote(keys, queries, extra)
        (ROOT / "data/selections/embwrong_35k.json").write_text(json.dumps({"selector": "embedding+wrong-copies", "library_size": "35k", "top": res}))
        for t, v in res.items():
            print(t[:40], [("WRONG" if x.startswith("pt/") else "KEY" if x == keys[t] else "-") for x in v[:3]])
        return
    keys, queries, extra = local_inputs()
    calls = {"bm25": bm25_rank.spawn(keys, queries, extra)} | {s: embed_rank.spawn(s, keys, queries, extra) for s in MODELS}
    rows = [{"selector": s, **r} for s, c in calls.items() for r in c.get()]
    out = ROOT / "results/confounder_rank.csv"
    cols = ["selector", "task", "skill", "score", "rank", "above_key"]
    out.write_text("\n".join([",".join(cols)] + [",".join(str(r[c]) for c in cols) for r in rows]) + "\n")
    for s in calls:
        for v in VARIANTS:
            rs = [r for r in rows if r["selector"] == s and r["skill"] == v]
            print(f"{s:10s} {v:8s} above key {sum(r['above_key'] for r in rs)}/{len(rs)}, "
                  f"in top 3 {sum(r['rank'] <= 3 for r in rs)}/{len(rs)}")
        ks = [r for r in rows if r["selector"] == s and r["skill"] == "key"]
        print(f"{s:10s} key      in top 3 {sum(r['rank'] <= 3 for r in ks)}/{len(ks)}")
