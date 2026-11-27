"""
kg_embeddings.py  (Milestone 4, Option D: hybrid rule + embedding reasoning)

What it does
  1. Trains a small TransE model (numpy only) on our knowledge graph.
  2. Link prediction test: we hide 25% of the case -> principle and
     case -> law section links, then try to get them back with
       a) TransE only
       b) symbolic rules only
       c) hybrid: rules rank first, TransE breaks the ties between
          candidates the rules score the same (often zero)
     We repeat this on 10 random splits and report MRR and Hits@k.
  3. Trains TransE on the full graph and finds the most similar cases
     (embedding similarity + shared principles/sections).
  4. Suggests links that are probably missing from the graph.

The rules (used when the exact link is not in the graph):
  R1  cases of the same dispute type tend to use the same principles and sections
  R2  cases that already share a principle or section with this case
      tend to share others too

Run from the project folder (after reason.py):
    python Code/kg_embeddings.py
Outputs go to Results/m4/ and Visualization/.
"""

import csv
import json
from pathlib import Path

import numpy as np
from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import RDF, RDFS

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "Results" / "m4"
PG = Namespace("http://propertygraph.pk/ontology#")
RES = Namespace("http://propertygraph.pk/resource/")

TARGETS = [PG.discussesPrinciple, PG.appliesSection]   # the links we try to predict
DIM, EPOCHS, LR, MARGIN = 50, 400, 0.01, 1.0
SPLITS, HIDE = 10, 0.25
HYBRID_WEIGHT = 0.001  # tiny on purpose: rules decide first, TransE only breaks ties
                       # (mostly candidates that no rule supports, where all rule scores are 0)


def load_graph():
    g = Graph()
    g.parse(HERE / "Ontology" / "propertygraph_ontology.ttl")
    g.parse(HERE / "RDF_Knowledge_Graph" / "propertygraph_data.ttl")
    g.parse(HERE / "RDF_Knowledge_Graph" / "inferred_triples.ttl")
    return g


def short(uri):
    return str(uri).replace(str(RES), "").replace(str(PG), "pg:")


def label(g, uri):
    text = g.value(uri, PG.citation) or g.value(uri, RDFS.label)
    return str(text) if text else short(uri)


def graph_triples(g):
    """Only links between things (no text values). rdf:type to our own classes is kept,
    because 'this case is a gift dispute' style facts help the embeddings."""
    out = []
    for s, p, o in g:
        if not isinstance(o, URIRef) or not str(s).startswith(str(RES)):
            continue
        if p == RDF.type and not str(o).startswith(str(PG)):
            continue
        if p != RDF.type and not str(p).startswith(str(PG)):
            continue
        out.append((s, p, o))
    return sorted(out)   # fixed order so every run gives the same numbers


# TransE ------------------------------------------------------------------

class TransE:
    """head + relation should land close to tail. Plain numpy, margin loss, SGD."""

    def __init__(self, triples, seed=0):
        self.rng = np.random.default_rng(seed)
        ents = sorted({x for s, _, o in triples for x in (s, o)})
        rels = sorted({p for _, p, _ in triples})
        self.e_id = {e: i for i, e in enumerate(ents)}
        self.r_id = {r: i for i, r in enumerate(rels)}
        bound = 6 / np.sqrt(DIM)
        self.E = self.rng.uniform(-bound, bound, (len(ents), DIM))
        self.R = self.rng.uniform(-bound, bound, (len(rels), DIM))
        self.R /= np.linalg.norm(self.R, axis=1, keepdims=True)
        self.data = np.array([(self.e_id[s], self.r_id[p], self.e_id[o]) for s, p, o in triples])

    def train(self):
        n = len(self.E)
        for _ in range(EPOCHS):
            self.E /= np.maximum(np.linalg.norm(self.E, axis=1, keepdims=True), 1.0)
            for h, r, t in self.data[self.rng.permutation(len(self.data))]:
                # corrupt the head or the tail with a random entity
                h2, t2 = (self.rng.integers(n), t) if self.rng.random() < 0.5 else (h, self.rng.integers(n))
                pos = self.E[h] + self.R[r] - self.E[t]
                neg = self.E[h2] + self.R[r] - self.E[t2]
                if MARGIN + np.sum(pos ** 2) - np.sum(neg ** 2) > 0:
                    self.E[h] -= LR * 2 * pos
                    self.R[r] -= LR * 2 * (pos - neg)
                    self.E[t] += LR * 2 * pos
                    self.E[h2] += LR * 2 * neg
                    self.E[t2] -= LR * 2 * neg
        return self

    def score(self, h, r, t):
        """Higher is better (negative distance)."""
        if h not in self.e_id or t not in self.e_id:
            return -1e9
        d = self.E[self.e_id[h]] + self.R[self.r_id[r]] - self.E[self.e_id[t]]
        return -float(np.sqrt(np.sum(d ** 2)))

    def vector(self, e):
        return self.E[self.e_id[e]]


# Rules ---------------------------------------------------------------------

def rule_score(case, rel, cand, known, dispute):
    """R1 + R2 from the top of the file. known = {(case, rel): set(targets)} without hidden links."""
    others = [c for c in dispute if c != case]
    same_type = [c for c in others if dispute[c] == dispute[case]]
    r1 = np.mean([cand in known.get((c, rel), set()) for c in same_type]) if same_type else 0.0

    mine = set().union(*[known.get((case, r), set()) for r in TARGETS])
    neighbours = [c for c in others
                  if mine & set().union(*[known.get((c, r), set()) for r in TARGETS])]
    r2 = np.mean([cand in known.get((c, rel), set()) for c in neighbours]) if neighbours else 0.0
    return 0.5 * r1 + 0.5 * r2


def zscore(values):
    v = np.array(values, dtype=float)
    return (v - v.mean()) / (v.std() + 1e-9)


def rank_of(true_item, cands, scores, skip):
    """Filtered rank: other true links of the same case are left out.
    Ties get the average position, so a method gets no luck from the candidate order."""
    s_true = scores[cands.index(true_item)]
    rest = [s for c, s in zip(cands, scores) if c != true_item and c not in skip]
    better = sum(1 for s in rest if s > s_true)
    ties = sum(1 for s in rest if s == s_true)
    return 1 + better + ties / 2


def metrics(ranks):
    r = np.array(ranks, dtype=float)
    return {"MRR": float(np.mean(1 / r)), "Hits@1": float(np.mean(r <= 1)),
            "Hits@3": float(np.mean(r <= 3)), "Hits@10": float(np.mean(r <= 10))}


# Main ------------------------------------------------------------------------

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    g = load_graph()
    triples = graph_triples(g)
    cases = sorted(g.subjects(RDF.type, PG.SupremeCourtCase))
    dispute = {c: g.value(c, PG.hasDisputeType) for c in cases}
    candidates = {PG.discussesPrinciple: sorted(g.subjects(RDF.type, PG.LegalPrinciple)),
                  PG.appliesSection: sorted(g.subjects(RDF.type, PG.Section))}
    target_links = [(c, r, o) for c in cases for r in TARGETS for o in g.objects(c, r)]
    print("Triples used:", len(triples), " target links:", len(target_links))

    # 1. link prediction on random splits
    all_ranks = {"TransE only": [], "Rules only": [], "Hybrid (rules + TransE)": []}
    per_split = {k: [] for k in all_ranks}
    examples = []
    for split in range(SPLITS):
        rng = np.random.default_rng(100 + split)
        hidden = [target_links[i] for i in rng.choice(len(target_links), int(HIDE * len(target_links)), replace=False)]
        hidden_set = set(hidden)
        train = [t for t in triples if t not in hidden_set]
        model = TransE(train, seed=split).train()

        known = {}
        for c, r, o in target_links:
            if (c, r, o) not in hidden_set:
                known.setdefault((c, r), set()).add(o)

        split_ranks = {k: [] for k in all_ranks}
        for c, r, o in hidden:
            cands = candidates[r]
            skip = known.get((c, r), set())
            te = [model.score(c, r, x) for x in cands]
            ru = [rule_score(c, r, x, known, dispute) for x in cands]
            hy = list(np.array(ru) + HYBRID_WEIGHT * zscore(te))
            ranks = {"TransE only": rank_of(o, cands, te, skip),
                     "Rules only": rank_of(o, cands, ru, skip),
                     "Hybrid (rules + TransE)": rank_of(o, cands, hy, skip)}
            for k, v in ranks.items():
                split_ranks[k].append(v)
            if split == 0:
                top = [x for _, x in sorted(zip(hy, cands), key=lambda z: -z[0]) if x not in skip][:3]
                examples.append({"case": label(g, c), "relation": short(r), "hidden link": label(g, o),
                                 "TransE rank": ranks["TransE only"], "Rules rank": ranks["Rules only"],
                                 "Hybrid rank": ranks["Hybrid (rules + TransE)"],
                                 "hybrid top 3": "; ".join(label(g, x) for x in top)})
        for k in all_ranks:
            all_ranks[k] += split_ranks[k]
            per_split[k].append(metrics(split_ranks[k]))
        print("split", split, {k: round(metrics(v)["MRR"], 3) for k, v in split_ranks.items()})

    summary = {}
    for k, runs in per_split.items():
        summary[k] = {m: (float(np.mean([r[m] for r in runs])), float(np.std([r[m] for r in runs])))
                      for m in runs[0]}
    with open(OUT / "link_prediction_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["method", "MRR", "Hits@1", "Hits@3", "Hits@10"])
        for k, v in summary.items():
            w.writerow([k] + [f"{v[m][0]:.3f} +/- {v[m][1]:.3f}" for m in ("MRR", "Hits@1", "Hits@3", "Hits@10")])
    with open(OUT / "link_prediction_examples.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(examples[0]))
        w.writeheader()
        w.writerows(examples)

    # 2. full model: similar cases and suggested links
    full = TransE(triples, seed=42).train()
    known_full = {}
    for c, r, o in target_links:
        known_full.setdefault((c, r), set()).add(o)

    def links(c):
        return set().union(*[known_full.get((c, r), set()) for r in TARGETS]) | {dispute[c]}

    similar = {}
    rows = []
    for c in cases:
        scored = []
        for d in cases:
            if d == c:
                continue
            a, b = full.vector(c), full.vector(d)
            cos = float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
            shared = links(c) & links(d)
            jac = len(shared) / len(links(c) | links(d))
            scored.append((0.5 * cos + 0.5 * jac, cos, jac, d, shared))
        scored.sort(key=lambda x: -x[0])
        similar[label(g, c)] = []
        for score, cos, jac, d, shared in scored[:3]:
            shared_names = sorted(label(g, x) for x in shared)
            similar[label(g, c)].append({"case": label(g, d), "score": round(score, 3), "transe_cosine": round(cos, 3),
                                         "jaccard": round(jac, 3), "shared": shared_names})
            rows.append([label(g, c), label(g, d), round(score, 3), round(cos, 3), round(jac, 3), "; ".join(shared_names)])
    (OUT / "similar_cases.json").write_text(json.dumps(similar, indent=2), encoding="utf-8")
    with open(OUT / "similar_cases.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "similar case", "hybrid score", "TransE cosine", "Jaccard", "shared principles/sections/type"])
        w.writerows(rows)

    suggestions = []
    for c in cases:
        for r in TARGETS:
            cands = [x for x in candidates[r] if x not in known_full.get((c, r), set())]
            te = [full.score(c, r, x) for x in cands]
            ru = [rule_score(c, r, x, known_full, dispute) for x in cands]
            hy = np.array(ru) + HYBRID_WEIGHT * zscore(te)
            best = int(np.argmax(hy))
            if ru[best] > 0:   # only suggest when at least one rule supports it
                suggestions.append([label(g, c), short(r), label(g, cands[best]), round(float(hy[best]), 3), round(ru[best], 3)])
    with open(OUT / "suggested_missing_links.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "relation", "suggested target", "hybrid score", "rule score"])
        w.writerows(suggestions)

    np.savez(OUT / "transe_full_model.npz", E=full.E, R=full.R,
             entities=np.array([str(e) for e in full.e_id]), relations=np.array([str(r) for r in full.r_id]))
    (OUT / "summary.json").write_text(json.dumps({
        "setup": {"dim": DIM, "epochs": EPOCHS, "lr": LR, "margin": MARGIN, "splits": SPLITS,
                  "hidden share": HIDE, "hybrid weight": HYBRID_WEIGHT, "train triples": len(triples),
                  "target links": len(target_links), "hidden per split": int(HIDE * len(target_links))},
        "results": summary}, indent=2), encoding="utf-8")

    print()
    for k, v in summary.items():
        print(f"{k:26s} " + "  ".join(f"{m} {v[m][0]:.3f}" for m in v))
    print("Saved to", OUT)
    return summary, full, cases, g


# Pictures --------------------------------------------------------------------

COLOURS = ["#2a78d6", "#eb6834", "#1baf7a"]   # blue, orange, aqua


def plot_results(summary, full, cases, g):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    vis = HERE / "Visualization"
    vis.mkdir(exist_ok=True)

    # grouped bars: one group per metric, one bar per method
    names = list(summary)
    mets = ["MRR", "Hits@1", "Hits@3", "Hits@10"]
    x = np.arange(len(mets))
    w = 0.26
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for i, name in enumerate(names):
        means = [summary[name][m][0] for m in mets]
        stds = [summary[name][m][1] for m in mets]
        ax.bar(x + (i - 1) * w, means, w - 0.02, yerr=stds, capsize=3, color=COLOURS[i],
               label=name, error_kw={"elinewidth": 1, "ecolor": "#555"})
    ax.set_xticks(x, mets)
    ax.set_ylim(0, 1)
    ax.set_ylabel("score (mean of 10 splits)")
    ax.set_title("Recovering hidden case-principle and case-section links", loc="left", fontsize=11)
    ax.grid(axis="y", color="#e5e5e5")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    fig.tight_layout()
    fig.savefig(vis / "m4_link_prediction.png", dpi=160)
    plt.close(fig)

    # case embeddings squashed to 2D with PCA, coloured by dispute type
    X = np.array([full.vector(c) for c in cases])
    X = X - X.mean(axis=0)
    _, _, vt = np.linalg.svd(X, full_matrices=False)
    xy = X @ vt[:2].T
    types = sorted({g.value(c, PG.hasDisputeType) for c in cases}, key=str)
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    for i, ty in enumerate(types):
        idx = [k for k, c in enumerate(cases) if g.value(c, PG.hasDisputeType) == ty]
        ax.scatter(xy[idx, 0], xy[idx, 1], s=70, color=COLOURS[i], edgecolor="white", linewidth=1.5,
                   label=str(g.value(ty, RDFS.label)), zorder=3)
    # labels: right of the point, but left of it near the right edge or when a
    # point just above already has its label on the right
    span = np.ptp(xy[:, 0])
    placed = []
    for k in np.argsort(-xy[:, 1]):
        left = xy[k, 0] > xy[:, 0].min() + 0.75 * span
        for j, was_left in placed:
            if abs(xy[j, 0] - xy[k, 0]) < 0.3 * span and abs(xy[j, 1] - xy[k, 1]) < 0.08 * np.ptp(xy[:, 1]):
                left = not was_left
        placed.append((k, left))
        ax.annotate(str(g.value(cases[k], PG.citation)), xy[k], xytext=(-7 if left else 7, 3),
                    textcoords="offset points", fontsize=8, ha="right" if left else "left")
    ax.set_title("TransE case vectors in 2D (PCA)", loc="left", fontsize=11)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_color("#cccccc")
    ax.legend(frameon=False, fontsize=8, loc="best")
    fig.tight_layout()
    fig.savefig(vis / "m4_case_embeddings_pca.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    plot_results(*main())
