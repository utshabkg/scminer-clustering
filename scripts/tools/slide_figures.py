"""Figures for the Dec 2 slides, from the same saved runs as the paper.

Usage: python scripts/tools/slide_figures.py

Writes four files to docs/slides/, two per palette. The "paper" palette matches the paper's figures.
The "sandt" palette matches the team deck's Missouri S&T template, so the figures sit in that deck
without restyling.

  pollen_curve.png, sandt_pollen.png
      MICA and Leiden on Pollen, the confirmatory runs on matched candidates (seeds 3 to 9, 25
      subsamples): the stability curve each reading reads and the ARI the labels give, with each
      reading's pick marked. It is the middle panel of the paper's Figure 1, drawn large for a slide.

  sandt_candidates.png (sandt palette only)
      Mean ARI over the nine small datasets under the plain maximum, 25 subsamples, seeds 3 to 9,
      on each method's own grid and on matched candidates. The same numbers as E3 in the paper.
"""
from glob import glob

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D

from scminer_clust.paths import REPO, RESULTS

V1 = RESULTS / "v1"
OUT = REPO / "docs" / "slides"
SEEDS = range(3, 10)
SMALL = ["paper_yan", "paper_goolam", "paper_buettner", "paper_pollen", "paper_chung",
         "paper_usoskin", "paper_kolodziejczyk", "paper_klein", "paper_zeisel"]

# name -> (MICA, Leiden, k-means, ink, muted, background, grid)
PALETTES = {
    "paper": ("#2A6F97", "#C96A1B", "#53697B", "#14213D", "#6B7280", "#FAF8F3", "#E3E1DA"),
    "sandt": ("#154734", "#E87722", "#53697B", "#14213D", "#6B7280", "#FFFFFF", "#D7E1E8"),
}


def load(kind, dataset):
    return pd.concat(pd.read_csv(f) for f in glob(str(V1 / kind / f"{dataset}_seed*.csv")))


def style(pal):
    _, _, _, ink, muted, _, _ = pal
    plt.rcParams.update({"font.size": 15, "font.family": "sans-serif", "axes.edgecolor": muted,
                         "axes.labelcolor": ink, "xtick.color": ink, "ytick.color": ink})


def pollen(pal, name):
    mica, leiden, _, ink, muted, bg, grid = pal
    c = load("curves", "paper_pollen")
    c = c[(c.scorer == "ours") & (c.b == 25) & c.in_mid & c.seed.isin(SEEDS)]
    p = load("picks", "paper_pollen")
    p = p[(p.scorer == "ours") & (p.b == 25) & (p.design == "mid") & p.seed.isin(SEEDS)]
    style(pal)
    fig, ax = plt.subplots(figsize=(9.6, 5.4), dpi=200)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    for m, col, lab in [("mica", mica, "MICA"), ("leiden_pca", leiden, "Leiden")]:
        s = c[c.method == m].groupby("n_clusters").agg(stab=("stability", "median"), ari=("ari", "median")).reset_index()
        ax.plot(s.n_clusters, s.stab, color=col, lw=3.2, label=f"{lab}: stability (no labels)")
        ax.plot(s.n_clusters, s.ari, color=col, lw=2.4, ls=(0, (3, 2)), label=f"{lab}: ARI (needs labels)")
        for reading, mk in (("stability_finest", "^"), ("stability_most", "v")):
            k = p[(p.method == m) & (p.reading == reading)].n_clusters.median()
            y = float(s.set_index("n_clusters").stab.reindex([k]).interpolate().iloc[0]) if k in set(s.n_clusters) else \
                float(pd.Series(s.stab.values, index=s.n_clusters).sort_index().loc[:k].iloc[-1])
            ax.plot([k], [y], marker=mk, color=col, ms=15, mec=bg, mew=1.5, ls="none", zorder=5)
    ax.axvline(11, color=muted, lw=1.6, ls=":")
    ax.text(11.3, 0.42, "11 true types", color=muted, fontsize=14)
    ax.set_xlabel("number of clusters")
    ax.set_ylabel("score")
    ax.set_ylim(0, 1.06)
    ax.set_xlim(1.5, 20.5)
    ax.set_xticks(range(2, 21, 2))
    ax.grid(axis="y", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    handles, labels = ax.get_legend_handles_labels()
    handles += [Line2D([], [], marker="^", color=ink, ls="none", ms=11), Line2D([], [], marker="v", color=ink, ls="none", ms=11)]
    labels += ["chooseR’s reading picks", "plain maximum picks"]
    ax.legend(handles, labels, fontsize=12.5, frameon=False, loc="lower right", ncol=2, columnspacing=1.2)
    fig.tight_layout(pad=0.4)
    fig.savefig(OUT / name, facecolor=bg, metadata={"Software": None})
    plt.close(fig)
    print("wrote", OUT / name)


def candidates(pal, name):
    """Mean ARI on each method's own grid and on matched candidates, plain maximum, 25 subsamples."""
    mica, leiden, kmeans, ink, muted, bg, grid = pal
    p = pd.concat(load("picks", d) for d in SMALL)
    p = p[(p.scorer == "ours") & (p.b == 25) & (p.reading == "stability_most") & p.seed.isin(SEEDS)]
    means = {(d, m): p[(p.design == d) & (p.method == m)].groupby("dataset").ari.median().mean()
             for d in ("original", "mid") for m in ("leiden_pca", "mica", "kmeans_pca")}
    style(pal)
    fig, ax = plt.subplots(figsize=(9.6, 4.6), dpi=200)
    fig.patch.set_facecolor(bg)
    ax.set_facecolor(bg)
    series = [("PCA + Leiden", "leiden_pca", leiden), ("MICA", "mica", mica), ("PCA + $k$-means", "kmeans_pca", kmeans)]
    width, xs = 0.26, [0, 1]
    for i, (lab, m, col) in enumerate(series):
        vals = [means[(d, m)] for d in ("original", "mid")]
        pos = [x + (i - 1) * width for x in xs]
        ax.bar(pos, vals, width * 0.9, color=col, label=lab, zorder=3)
        for xp, v in zip(pos, vals):
            ax.text(xp, v + 0.012, f"{v:.3f}", ha="center", va="bottom", color=ink, fontsize=14,
                    fontweight="bold" if m != "kmeans_pca" else "normal")
    ax.set_xticks(xs)
    ax.set_xticklabels(["Each method on its own grid", "Matched candidates: the same counts"], fontsize=15)
    ax.set_ylabel("mean ARI")
    ax.set_ylim(0, 0.78)
    ax.grid(axis="y", color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    gap = means[("mid", "leiden_pca")] - means[("mid", "mica")]
    ax.annotate(f"level: {abs(gap):.3f} apart", xy=(1, 0.52), ha="center", color=muted, fontsize=14)
    ax.annotate("Leiden ahead by "
                f"{means[('original', 'leiden_pca')] - means[('original', 'mica')]:.3f}",
                xy=(0, 0.71), ha="center", color=muted, fontsize=14)
    ax.legend(fontsize=13.5, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.13),
              ncol=3, columnspacing=1.6)
    fig.tight_layout(pad=0.4)
    fig.savefig(OUT / name, facecolor=bg, metadata={"Software": None})
    plt.close(fig)
    print("wrote", OUT / name)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pollen(PALETTES["paper"], "pollen_curve.png")
    pollen(PALETTES["sandt"], "sandt_pollen.png")
    candidates(PALETTES["sandt"], "sandt_candidates.png")


if __name__ == "__main__":
    main()
