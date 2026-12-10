"""Pilot P-13: do the course paper's label-free warning signs foretell a worse pick?

Usage: python scripts/publication/pilot_warning_signs.py

The course paper (latex/sections/07_discussion.tex, "Spotting an unreliable choice without labels")
showed that when the two readings of the stability rule pick counts 5 or more apart, their picks
differ in ARI by 0.471 on average, against 0.088 otherwise. A gap between two picks does not show that
either pick is poor. This pilot asks the question a warning sign has to answer: is the pick worse
than it could have been? For each run (one small dataset, confirmatory seed 3 to 9 and method, on the
matched design with 25 subsamples, scorer S0) and each reading, the loss is the ARI of the best
candidate in the same matched grid minus the ARI of the pick. It then compares the loss with and
without each sign:
- flat: at least half of the candidates score within 0.01 of the best stability,
- disagree: the two readings pick counts 5 or more apart,
- floor: the pick is the smallest count the method's matched grid reaches,
- any: one of the three fires.
It also reports how the disagreements spread over methods and datasets, and the area under the ROC
curve of each sign for a loss of 0.2 or more, with a 95 percent interval from resampling whole datasets
(the picks of one dataset move together). From the same resampling it estimates how many independent
datasets a domain would need for the interval to clear 0.5 with 80 percent power, if the true area were
the one seen here. It also recomputes each sign's gap in loss with one dataset left out at a time, to show whether a pooled
gap rests on single datasets. Last, it shows why a ranking test built on the same variant as a sign is circular:
for every pair of methods on one dataset and seed, it counts how often the winner differs between the
two readings when one of the pair's readings disagree, against the other pairs. Everything here was looked at after the course paper's
results, so it is exploratory. It only informs the test that protocol v2 fixes in advance.

It first rebuilds the course paper's numbers (189 runs, 29 disagreements, 0.471 and 0.088) from the
same files with the same code, and stops if they do not match. No clustering is run.

Writes results/publication/warning_signs_v1.csv (one row per run and reading) and
results/publication/warning_signs_v1.json (the summaries).
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from a4_protocol_v1 import F, M, SMALL, label_free_signals, load  # noqa: E402

from scminer_clust.paths import RESULTS  # noqa: E402

OUT = RESULTS / "publication"
SEEDS = list(range(3, 10))
DESIGN, B, GAP, FLAT, BAD = "mid", 25, 5, 0.5, 0.2
N_BOOT, BOOT_SEED, SIZES = 2000, 0, (9, 20, 30, 40)


def runs(p, c):
    """One row per small dataset, seed and method, as label_free_signals builds them."""
    cs = c[(c.scorer == "ours") & (c.b == B) & c[f"in_{DESIGN}"] & c.seed.isin(SEEDS) & c.ds.isin(SMALL)]
    rows = []
    for (ds, seed, m), g in cs.groupby(["ds", "seed", "method"]):
        t = g[g.stability >= g.stability.max() - 0.01]
        rows.append({"ds": ds, "seed": int(seed), "method": m, "n_candidates": len(g),
                     "share_tied": len(t) / len(g), "k_floor": int(g.n_clusters.min()),
                     "best_ari": float(g.ari.max())})
    R = pd.DataFrame(rows)
    pk = p[(p.S == "S0") & (p.design == DESIGN) & p.seed.isin(SEEDS) & p.ds.isin(SMALL)]
    w = pk.pivot_table(index=["ds", "seed", "method"], columns="reading", values=["n_clusters", "ari"])
    w.columns = [f"{a}_{'F' if r == F else 'M'}" for a, r in w.columns]
    R = R.merge(w.reset_index(), on=["ds", "seed", "method"]).dropna(subset=["ari_F", "ari_M"])
    R["k_gap"] = (R.n_clusters_F - R.n_clusters_M).abs()
    R["ari_gap"] = (R.ari_F - R.ari_M).abs()
    return R


def long_form(R):
    """One row per run and reading, with the signs and the loss."""
    out = []
    for tag, reading in (("F", "finest_stable"), ("M", "plain_maximum")):
        d = R[["ds", "seed", "method", "share_tied", "k_floor", "best_ari", "k_gap"]].copy()
        d["reading"] = reading
        d["k_pick"] = R[f"n_clusters_{tag}"].astype(int)
        d["ari_pick"] = R[f"ari_{tag}"]
        d["loss"] = d.best_ari - d.ari_pick
        d["flat"] = d.share_tied >= FLAT
        d["disagree"] = d.k_gap >= GAP
        d["floor"] = d.k_pick == d.k_floor
        d["any"] = d.flat | d.disagree | d.floor
        d["bad"] = d.loss >= BAD
        out.append(d)
    return pd.concat(out, ignore_index=True)


def compare(d, sign):
    on, off = d[d[sign]], d[~d[sign]]
    auc = roc_auc_score(d.bad, d[sign]) if d.bad.nunique() == 2 and d[sign].nunique() == 2 else None
    return {"n_on": int(len(on)), "n_off": int(len(off)),
            "loss_on": round(float(on.loss.mean()), 3) if len(on) else None,
            "loss_off": round(float(off.loss.mean()), 3) if len(off) else None,
            "bad_rate_on": round(float(on.bad.mean()), 3) if len(on) else None,
            "bad_rate_off": round(float(off.bad.mean()), 3) if len(off) else None,
            "auc_bad": round(float(auc), 3) if auc is not None else None}


def auc_or_none(y, x):
    return roc_auc_score(y, x) if len(set(y)) == 2 and len(set(x)) == 2 else None


def dataset_bootstrap(d, sign, n_draw=None, rng=None):
    """Resample whole datasets with replacement and recompute the AUC of a sign for a bad pick."""
    by = {ds: (g.bad.to_numpy(), g[sign].to_numpy()) for ds, g in d.groupby("ds")}
    names = sorted(by)
    n_draw = n_draw or len(names)
    out = []
    for _ in range(N_BOOT):
        pick = rng.choice(names, size=n_draw, replace=True)
        y = np.concatenate([by[k][0] for k in pick])
        x = np.concatenate([by[k][1] for k in pick])
        a = auc_or_none(y, x)
        if a is not None:
            out.append(a)
    return np.array(out)


def power_table(d, sign, rng):
    """Bootstrap spread of the AUC at several numbers of datasets, and the approximate chance that a
    95 percent interval clears 0.5 if the true AUC equals the one observed (normal approximation)."""
    from math import erf, sqrt
    auc = auc_or_none(d.bad.to_numpy(), d[sign].to_numpy())
    rows = {}
    for n in SIZES:
        sd = float(dataset_bootstrap(d, sign, n_draw=n, rng=rng).std())
        z = (auc - 0.5) / sd - 1.96
        rows[n] = {"sd": round(sd, 3), "power": round(0.5 * (1 + erf(z / sqrt(2))), 2)}
    return rows


def leave_one_out(d, sign):
    """Gap in mean loss (sign on minus sign off), pooled and with each dataset left out in turn."""
    def gap(g):
        on, off = g[g[sign]], g[~g[sign]]
        return float(on.loss.mean() - off.loss.mean()) if len(on) and len(off) else None
    out = {"all": round(gap(d), 3)}
    for ds in sorted(d.ds.unique()):
        v = gap(d[d.ds != ds])
        out[f"without_{ds}"] = round(v, 3) if v is not None else None
    vals = [v for k, v in out.items() if k != "all" and v is not None]
    out["min"], out["max"] = min(vals), max(vals)
    return out


def ranking_circularity(R):
    """Pairs of methods within one dataset and seed: does the winner differ between the two readings,
    for pairs that include a method whose readings disagree, against the rest?"""
    rows = []
    for (ds, seed), g in R.groupby(["ds", "seed"]):
        g = g.set_index("method")
        ms = sorted(g.index)
        for i in range(len(ms)):
            for j in range(i + 1, len(ms)):
                a, b = g.loc[ms[i]], g.loc[ms[j]]
                win_F = np.sign(a.ari_F - b.ari_F)
                win_M = np.sign(a.ari_M - b.ari_M)
                rows.append({"flag": bool(a.k_gap >= GAP or b.k_gap >= GAP), "flip": bool(win_F != win_M)})
    P = pd.DataFrame(rows)
    on, off = P[P.flag], P[~P.flag]
    return {"pairs": int(len(P)), "flagged": int(len(on)), "flagged_flip": int(on.flip.sum()),
            "other": int(len(off)), "other_flip": int(off.flip.sum()),
            "flip_rate_flagged": round(float(on.flip.mean()), 3), "flip_rate_other": round(float(off.flip.mean()), 3)}


def main():
    p, c = load("picks"), load("curves")
    ref = label_free_signals(p, c, SEEDS)
    R = runs(p, c)
    dis = R[R.k_gap >= GAP]
    check = {"n_runs": (int(len(R)), ref["n_runs"]), "n_disagree": (int(len(dis)), ref["disagree"]["n"]),
             "ari_gap_disagree": (round(float(dis.ari_gap.mean()), 3), ref["disagree"]["mean_ari_gap"]),
             "ari_gap_agree": (round(float(R[R.k_gap < GAP].ari_gap.mean()), 3), ref["agree"]["mean_ari_gap"])}
    bad = {k: v for k, v in check.items() if v[0] != v[1]}
    if bad:
        sys.exit(f"does not reproduce the course paper's label-free signals: {bad}")

    d = long_form(R)
    res = {"reproduces_course_paper": {k: v[0] for k, v in check.items()},
           "settings": {"design": DESIGN, "b": B, "seeds": SEEDS, "gap": GAP, "flat_share": FLAT,
                        "bad_loss": BAD, "scorer": "S0"},
           "disagreements": {"n": int(len(dis)), "by_method": dis.method.value_counts().to_dict(),
                             "by_dataset": dis.ds.value_counts().to_dict()},
           "by_reading": {}}
    for reading, g in d.groupby("reading"):
        res["by_reading"][reading] = {
            "n_picks": int(len(g)), "mean_loss": round(float(g.loss.mean()), 3),
            "bad_rate": round(float(g.bad.mean()), 3),
            "signs": {s: compare(g, s) for s in ("flat", "disagree", "floor", "any")},
            "by_method": {m: {s: compare(h, s) for s in ("disagree", "floor", "any")}
                          for m, h in g.groupby("method")}}
    rng = np.random.default_rng(BOOT_SEED)
    res["dataset_bootstrap"] = {}
    for reading, g in list(d.groupby("reading")) + [("both_readings", d)]:
        res["dataset_bootstrap"][reading] = {}
        for s in ("flat", "disagree", "floor", "any"):
            b = dataset_bootstrap(g, s, rng=rng)
            res["dataset_bootstrap"][reading][s] = {
                "auc": round(float(auc_or_none(g.bad.to_numpy(), g[s].to_numpy())), 3),
                "ci95": [round(float(np.quantile(b, 0.025)), 3), round(float(np.quantile(b, 0.975)), 3)]}
        res["dataset_bootstrap"][reading]["power_any"] = power_table(g, "any", rng)
    res["leave_one_dataset_out"] = {reading: {s: leave_one_out(g, s) for s in ("flat", "disagree", "floor", "any")}
                                    for reading, g in d.groupby("reading")}
    res["ranking_circularity"] = ranking_circularity(R)
    OUT.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUT / "warning_signs_v1.csv", index=False)
    (OUT / "warning_signs_v1.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res["reproduces_course_paper"]), json.dumps(res["disagreements"]))
    for reading, r in res["by_reading"].items():
        print(f"\n{reading}: {r['n_picks']} picks, mean loss {r['mean_loss']}, bad rate {r['bad_rate']}")
        for s, v in r["signs"].items():
            print(f"  {s:9s} on {v['n_on']:3d} loss {v['loss_on']}  off {v['n_off']:3d} loss {v['loss_off']}"
                  f"  bad {v['bad_rate_on']} vs {v['bad_rate_off']}  AUC {v['auc_bad']}")
    print("\ndataset bootstrap (AUC, 95% interval), and power of 'any' by number of datasets:")
    for reading, r in res["dataset_bootstrap"].items():
        print(f"  {reading}: " + ", ".join(f"{s} {v['auc']} {v['ci95']}" for s, v in r.items() if s != "power_any"))
        print(f"    power_any: {r['power_any']}")
    print("leave one dataset out (gap in loss, sign on minus off):")
    for reading, r in res["leave_one_dataset_out"].items():
        for s_, v in r.items():
            print(f"  {reading} {s_}: all {v['all']}, range {v['min']} to {v['max']}")
    print("ranking circularity:", res["ranking_circularity"])


if __name__ == "__main__":
    main()
