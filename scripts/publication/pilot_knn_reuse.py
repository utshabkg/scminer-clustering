"""Pilot P-4: can each subsample's MICA neighbor lists be read from longer full-data lists, exactly?

Usage: python scripts/publication/pilot_knn_reuse.py

MICA's distance between two cells depends only on those two cells (the gene set is fixed), so the
distance matrix of a subsample is a submatrix of the full one. Then, for a cell in a subsample, its 79
nearest other cells in the subsample are exactly the 79 closest survivors of its full-data list of K
nearest other cells, whenever at least 79 of those K are in the subsample and no distances tie at
position K: any subsample cell outside the full top K is at least as far as every cell inside it.

Given that the cell is in an 80 percent subsample (10,884 of 13,605 cells), the number of its K
nearest others that survive is hypergeometric: K draws, population 13,604, 10,883 drawn. This script
measures the share of cells with at least 79 survivors on the 500 saved protocol v1 subsamples of
PBMC14K (seeds 0 to 4, 100 each) against that prediction, checks the exactness claim cell by cell on
the first two subsamples of each seed against the runner's own computation
(scripts/run_rule_stability_graph.py, mica_graph_partitions), and compares time and memory.

Reads data/runs/rules/paper_pbmc14k_ge_distance.npy and data/runs/protocol_v1/paper_pbmc14k_seed*/cells.npy.
Writes results/publication/knn_reuse_pbmc14k.json and .csv. No clustering is run.
"""
import json
import time

import numpy as np
import pandas as pd
from scipy.stats import hypergeom

from scminer_clust.paths import DATA, RESULTS

K_NEIGHBORS = 79  # as in scripts/run_rule_stability_graph.py
KS = [100, 116, 120, 160]
KMAX = max(KS)
SEEDS = range(5)
N_EXACT = 2  # subsamples per seed checked cell by cell against the dense computation
OUT = RESULTS / "publication"


def full_top(D, kmax, block=1000):
    """Each cell's kmax nearest other cells, sorted by distance, and the next distance (tie check)."""
    n = D.shape[0]
    idx = np.empty((n, kmax), dtype=np.int32)
    dst = np.empty((n, kmax), dtype=np.float64)
    nxt = np.empty(n, dtype=np.float64)
    for i in range(0, n, block):
        j = min(n, i + block)
        b = np.array(D[i:j], dtype=np.float64)
        b[np.arange(j - i), np.arange(i, j)] = np.inf
        part = np.argpartition(b, kmax, axis=1)[:, :kmax + 1]
        pd_ = np.take_along_axis(b, part, axis=1)
        order = np.argsort(pd_, axis=1, kind="stable")
        part, pd_ = np.take_along_axis(part, order, axis=1), np.take_along_axis(pd_, order, axis=1)
        idx[i:j], dst[i:j], nxt[i:j] = part[:, :kmax], pd_[:, :kmax], pd_[:, kmax]
    return idx, dst, nxt


def dense_knn(D, sub):
    """The runner's computation: argpartition on the dense submatrix, self excluded."""
    d = np.asarray(D[np.ix_(sub, sub)])
    np.fill_diagonal(d, np.inf)
    k = min(K_NEIGHBORS, len(sub) - 1)
    return np.argpartition(d, k, axis=1)[:, :k]


def reuse_knn(top_idx, sub, mask, K):
    """79 nearest survivors from each cell's full top K, as global ids. -1 rows have too few."""
    cand = top_idx[sub, :K]
    keep = mask[cand]
    s = keep.sum(axis=1)
    rank = np.cumsum(keep, axis=1)
    take = keep & (rank <= K_NEIGHBORS)
    out = np.full((len(sub), K_NEIGHBORS), -1, dtype=np.int32)
    ok = s >= K_NEIGHBORS
    out[ok] = cand[ok][take[ok]].reshape(-1, K_NEIGHBORS)
    return out, s


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    D = np.load(DATA / "runs" / "rules" / "paper_pbmc14k_ge_distance.npy", mmap_mode="r")
    n = D.shape[0]
    t0 = time.time()
    top_idx, top_dst, nxt = full_top(D, KMAX)
    t_top = time.time() - t0
    rows, exact = [], []
    t_dense, t_reuse = [], []
    for seed in SEEDS:
        cells = np.load(DATA / "runs" / "protocol_v1" / f"paper_pbmc14k_seed{seed}" / "cells.npy")
        for b, sub in enumerate(cells):
            sub = np.asarray(sub)
            mask = np.zeros(n, dtype=bool)
            mask[sub] = True
            for K in KS:
                s = mask[top_idx[sub, :K]].sum(axis=1)
                rows.append({"seed": seed, "subsample": b, "K": K, "n_cells": len(sub),
                             "share_ge_79": float((s >= K_NEIGHBORS).mean()),
                             "mean_shortfall_rest": float((K_NEIGHBORS - s[s < K_NEIGHBORS]).mean())
                             if (s < K_NEIGHBORS).any() else 0.0})
            if b < N_EXACT:
                t1 = time.time()
                dk = dense_knn(D, sub)
                t_dense.append(time.time() - t1)
                dense_global = sub[dk]
                for K in KS:
                    t2 = time.time()
                    rk, s = reuse_knn(top_idx, sub, mask, K)
                    if K == 116:
                        t_reuse.append(time.time() - t2)
                    ok = s >= K_NEIGHBORS
                    same = np.array([set(a) == set(c) for a, c in zip(rk[ok], dense_global[ok])])
                    # a mismatch can only come from a distance tie at position K; count those
                    ties = np.isclose(top_dst[sub, K - 1], nxt[sub]) if K == KMAX else \
                        np.isclose(top_dst[sub, K - 1], top_dst[sub, K])
                    exact.append({"seed": seed, "subsample": b, "K": K, "cells_checked": int(ok.sum()),
                                  "mismatches": int((~same).sum()),
                                  "cells_with_tie_at_K": int(ties[ok].sum())})
    df = pd.DataFrame(rows)
    pop, drawn = n - 1, len(cells[0]) - 1
    summary = []
    for K, g in df.groupby("K"):
        summary.append({"K": int(K),
                        "predicted_share": float(hypergeom.sf(K_NEIGHBORS - 1, pop, K, drawn)),
                        "measured_share_mean": float(g.share_ge_79.mean()),
                        "measured_share_min": float(g.share_ge_79.min()),
                        "mean_shortfall_of_rest": float(g.mean_shortfall_rest.mean()),
                        "subsamples": int(len(g))})
    ex = pd.DataFrame(exact)
    res = {
        "n_cells": int(n), "subsample_cells": int(len(cells[0])), "k_neighbors": K_NEIGHBORS,
        "by_K": summary,
        "exactness": ex.groupby("K")[["cells_checked", "mismatches", "cells_with_tie_at_K"]].sum()
                       .reset_index().to_dict("records"),
        "seconds_full_topK_once": round(t_top, 1), "kmax": KMAX,
        "seconds_per_subsample_dense_median": round(float(np.median(t_dense)), 2),
        "seconds_per_subsample_reuse_K116_median": round(float(np.median(t_reuse)), 3),
        "gb_dense_matrix_float64": round(n * n * 8 / 1e9, 2),
        "gb_topK_lists_K116_int32_plus_float64": round(n * 116 * (4 + 8) / 1e9, 3),
        "gb_dense_matrix_at_2341350_cells": round(2341350 ** 2 * 8 / 1e9, 0),
        "gb_topK_lists_K116_at_2341350_cells": round(2341350 * 116 * (4 + 8) / 1e9, 2),
    }
    df.to_csv(OUT / "knn_reuse_pbmc14k.csv", index=False)
    (OUT / "knn_reuse_pbmc14k.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
