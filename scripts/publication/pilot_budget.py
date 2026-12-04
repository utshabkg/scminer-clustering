"""Pilot P-3: does the selection budget change the MICA against Leiden comparison?

Usage: python scripts/publication/pilot_budget.py

Every protocol v1 run drew 100 subsamples, and the first 25 are the 25 of the original protocol, so
each method was already scored at two budgets: 25 subsamples (scorer S0) and 100 (S1). This pilot
reads the saved picks (results/v1/picks) and the measured seconds per subsample
(results/v1/provenance) and compares the two methods at equal and unequal budgets, including the
pairing that costs about the same wall-clock time on PBMC14K (MICA on 25 subsamples against Leiden on
100). No clustering is run.

Means follow the paper: over the nine small datasets, the mean of per-dataset medians over the
confirmatory seeds 3 to 9; PBMC14K is reported apart, as the median over seeds 0 to 4. On PBMC14K
Leiden and k-means share one PCA per subsample and one recorded time, so their time is joint.

Writes results/publication/budget_pairs.csv and budget_times.csv.
"""
from glob import glob
import json

import pandas as pd

from scminer_clust.paths import RESULTS

V1 = RESULTS / "v1"
OUT = RESULTS / "publication"
SMALL_SEEDS = range(3, 10)
PBMC = "paper_pbmc14k"
PAIRS = [(25, 25), (100, 100), (25, 100), (100, 25)]  # (MICA budget, Leiden budget)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    p = pd.concat(pd.read_csv(f) for f in glob(str(V1 / "picks" / "*.csv")))
    # S0 and S1: scorer "ours" on the small datasets, "ours_ref" (3,000 reference cells) on PBMC14K
    p = p[p.scorer.isin(["ours", "ours_ref"]) & p.method.isin(["mica", "leiden_pca"])]
    times = []
    for f in glob(str(V1 / "provenance" / "*.json")):
        d = json.loads(open(f).read())
        for m, s in (d.get("seconds_per_subsample") or {}).items():
            times.append({"dataset": d["dataset"], "seed": d["seed"], "method": m, "sec_per_subsample": s})
    t = pd.DataFrame(times)
    t["group"] = (t.dataset == PBMC).map({True: "PBMC14K", False: "nine small"})
    tt = t.groupby(["group", "method"]).sec_per_subsample.median().reset_index()
    tt["hours_per_25"] = tt.sec_per_subsample * 25 / 3600
    tt["hours_per_100"] = tt.sec_per_subsample * 100 / 3600
    tt.to_csv(OUT / "budget_times.csv", index=False)

    rows = []
    for group, sub in (("nine small", p[(p.dataset != PBMC) & p.seed.isin(SMALL_SEEDS)]),
                       ("PBMC14K", p[p.dataset == PBMC])):
        for (design, reading), g in sub.groupby(["design", "reading"]):
            if design not in ("original", "mid"):
                continue
            med = g.groupby(["dataset", "method", "b"]).ari.median()
            for bm, bl in PAIRS:
                mica = med.xs(("mica", bm), level=("method", "b"))
                leid = med.xs(("leiden_pca", bl), level=("method", "b"))
                both = pd.concat([mica.rename("mica"), leid.rename("leiden")], axis=1).dropna()
                rows.append({"group": group, "design": design, "reading": reading,
                             "mica_subsamples": bm, "leiden_subsamples": bl,
                             "mica_ari": round(both.mica.mean(), 3), "leiden_ari": round(both.leiden.mean(), 3),
                             "mica_minus_leiden": round(both.mica.mean() - both.leiden.mean(), 3),
                             "datasets": len(both)})
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "budget_pairs.csv", index=False)
    pd.set_option("display.width", 200)
    print(tt.round(3).to_string(index=False))
    print(out.to_string(index=False))


if __name__ == "__main__":
    main()
