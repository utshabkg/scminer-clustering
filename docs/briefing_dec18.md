# Briefing for the Dec 18 summary to Dr. Liu

*Drafted with an AI assistant (Claude) on Dec 14, 2026 from the sources listed at the end, then checked
against those sources by a second AI pass, whose fixes are applied. Check every claim against its source
before you use it.*

**What this is.** Facts, sources and options for Utshab, Laraib and Rhea before you write your own
summary for Dr. Liu (P-14 in `WORKPLAN.md`). It takes no position. Paper references are to the tag
`final-submitted`: "06:57-64" means `latex/sections/06_results.tex` lines 57 to 64, and so on for the
other sections. Dr. Liu's letters of Dec 3, Dec 4 and Dec 9 reached all three of you by email. They are
paraphrased here, never quoted.

**His request** (Dec 9 letter). He asks the three of you to discuss four points and send him a brief
summary by Dec 18:
1. the motivation, including whether the question has been studied and why it matters
2. how our findings, not only our methods, differ from earlier ones
3. a narrower scope, with Kleinberg's paper in mind
4. a bigger computing role for Laraib and Rhea, with each of you reproducing and checking the main
   results yourselves

He asks you not to hurry into more datasets or runs before the question is clear.

**Shorthand.** F is chooseR's finest-stable reading: of the settings that clear the threshold, take the
one with the most clusters. M is the plain maximum: take the top score, with ties going to fewer clusters
(`src/scminer_clust/stability.py:93-112`). "Matched" means every method gets the same cluster counts, one
setting per count (05:22-25). Unless stated, a score is the mean over the nine small datasets of each
dataset's median ARI at seeds 3 to 9, with 25 subsamples (S0), as in 06:6-8.

## 1. Motivation

### Has the question been studied?

Parts of it have. Tuning can reorder methods (Raimundo 2020, Ullmann 2023, CLUBench 2026). The cluster
count drives the score (Germain 2020). Stable is not the same as correct (Ben-David 2006). The paper says
no study lets one rule choose each method's setting and then asks how the ranking changes when the
settings reach different counts (03:36-39). The closest studies:
- Yousef 2026 picks a count for each dataset and embedding family without labels, then ranks up to seven
  configurations at one of those counts (03:31-34).
- scBOA (Su 2026) ranks 15 ways of setting Leiden. It compares ways of choosing, not methods (03:66-69).
- Szmigiel 2026 shows that how settings are explored can make a benchmark over- or underestimate Leiden
  and Louvain. It uses maximum, mean and default settings. No label-free rule was found in it.

His Dec 9 letter adds that a gap in the literature is not, by itself, a reason to study something.

### How settings are chosen today

- Defaults: Seurat uses resolution 0.8 with Louvain, and Scanpy's Leiden uses 1 (Seurat docs, Scanpy
  docs).
- Tutorials pick by markers or prior knowledge. Scanpy's tutorial calls the number of clusters "largely
  arbitrary". scMINER's own tutorial picks a resolution "based on the knowledge about PBMC14k dataset".
- Benchmarks fix settings with the labels (scMINER, Duò 2018, Krzak 2019), by default (Freytag 2018, Yu
  2022), at one fixed value (scCluBench runs Leiden at resolution 0.5, where Seurat's default is 0.8) or
  with each method's own estimator of the count (Yu 2022).
- Stated label-free rules that choose among settings appear in scBOA, Yousef 2026, and Visser and Datta
  2025, who rank method and parameter choices with stability and internal measures.
- No survey of analysts was found. Claims about practice are authors' statements (Sant 2025, Grabski
  2023).

### Evidence that it matters

- One setting can change the count a lot: 3 or 4 clusters against 20 or 21 on Zeisel (02:4-6). Changing
  four Seurat parameters gave 6 to 27 clusters on one tumor (Schneider 2021).
- Benchmarks shape advice. Luecken and Theis 2019 recommend Louvain, citing benchmarks that used the true
  k or defaults (Duò 2018, Freytag 2018).
- MICA leads 0.809 to 0.614 when labels fix the setting (06:15-16). Label-free and matched, it leads
  0.647 to 0.591 under F and is level under M, 0.452 against 0.454 (06:28-31).
- chooseR's code as written makes no choice in 106 of 190 MICA runs (06:100-103).

### Evidence against

- No source says how often analysts compare clustering methods. Most analysis runs in Seurat or Scanpy
  (Rich 2024). Seurat's FindClusters defaults to Louvain, and Scanpy's tutorial uses Leiden (Seurat and
  Scanpy docs).
- Biologists settle clusters with markers, subclustering and, more and more, reference mapping (Luecken
  and Theis 2019, Heumos 2023, Lähnemann 2020). Our study models a one-shot pick without labels.
- Stability may be the wrong target. sc-SHC argues so (Grabski 2023). scBOA's reimplementation of
  chooseR, a one-standard-error rule, chose coarse partitions (Su 2026), while chooseR's authors expect
  their own rule to over-cluster slightly (Patterson-Cross 2021). Significance tests may rank methods
  differently (07:134-136).
- There may be no single right count. MultiK and scICE return several. Hennig 2015 and von Luxburg 2012
  question labels as ground truth.
- Rankings do not always move (Duò 2018 for SC3, Szmigiel 2026 for Leiden against Louvain).
- chooseR has 80 citations and clustree 1,057 (OpenAlex, Dec 14). This only stands in for how often each
  is used.

### Who could act on it

- Readers of scMINER's benchmark, whose headline scores run MICA at the true number of cell types (02:9-13,
  03:12-15). That they would act on our result is an inference.
- People who build or read benchmarks (08:17-19).
- People who run chooseR on unlabeled data (08:19-22).

The paper's label-free checks (1 to 6) assume a rule picked the setting (07:69-72). It says nothing about
a user who picks a resolution by markers without a rule.

## 2. Our findings against prior findings

"Relation" is the judgment of a comparison pass that read the sources listed. "Not found" means not found
in those sources, not proven absent.

| # | Our finding (source) | Closest prior finding | Relation |
|---|---|---|---|
| 1 | Who ranks first depends more on the candidates and the reading than on the methods (00:7-8) | How settings are explored changes benchmarks (Szmigiel 2026). The method explains little variance (Germain 2020). A stage choice flips Yousef's reported pick, ARI 0.96 to 0.60 (Yousef 2026) | Known in general. Ours adds one label-free rule across two method families and nine datasets. "More" was never tested |
| 2 | Own grids under M: Leiden 0.650, MICA 0.452. Matched: 0.454 against 0.452 (06:28-35). Leiden's M pick was a count its grid never reached in 26 of 63 runs (06:57-64) | Instability overestimates k unless the candidates are limited (Haslbeck 2020). Methods reach different counts (Germain 2020, Yousef 2026) | Same dependence on the candidate range, opposite direction. Haslbeck's estimate overshoots, while ours erred toward too few clusters. 07:29-30 says only that both depend on the range |
| 3 | 106 of 189 M picks sit at the smallest count offered (checks table row 4, numbers_a4.tex:263) | Stability favors coarse partitions (Yousef 2026, Hennig 2015) | Known. The mechanism of row 2 |
| 4 | The reading moves MICA most: mean change 0.292, against 0.179 for Leiden and 0.078 for k-means (06:140-141). Pollen: 0.906 under F, 0.087 under M (07:85-94) | A tie rule moved Yousef's count in 5 of 10 runs. Each measure favors high or low counts (Visser and Datta 2025) | Tie effect known. A size that differs by method enough to decide a ranking: not found |
| 5 | Five smallest datasets: 0.493 of MICA's settings sit within 0.01 of the best, Leiden 0.142 (06:137-140), k-means 0.092, a value not printed (numbers_a4.tex:33) | Too small a perturbation gives trivial stability (von Luxburg 2010). Stable is not valid (Ben-David 2006) | Consistent. Points to MICA's representation, since k-means shares its menu and clustering step. Cause untested (07:38-40) |
| 6 | A label-fixed lead near 0.2 falls to 0.056 under F and to nothing under M. The F lead is -0.028 without Buettner (06:42-46), whose labels are cell-cycle phases (docs/dataset_facts.csv:5) | The best of 273 method and setting combinations per dataset scores ARI 48.65. A selector learned from other datasets' scores reaches 28.76 (CLUBench 2026, Table 8) | Drop known. Its dependence on method and reading: not found |
| 7 | Representation alone: MICA minus k-means is 0.198 under F and 0.082 under M, but 0.001 under M without Usoskin (06:73-80) | Normalization and dimensions dominate (Germain 2020) | Extension to a label-free rule |
| 8 | The setting chosen per count moves Leiden's M mean from 0.420 to 0.481, around MICA's 0.452 (07:123-126) | Comparing at the true count makes results comparable (Germain 2020) | Qualifies count matching. Not found |
| 9 | 100 subsamples instead of 25 turn the M tie into a MICA lead, 0.486 against 0.428 (07:62-64) | chooseR uses 100 and reports that 20 or 50 gave the same resolution as 100 on its data (Patterson-Cross 2021, Fig. S3) | New. A contrast with chooseR's report, not a contradiction: theirs is about the resolution chosen on their own data, ours is about a ranking of methods. Unexplained (07:51-54) |
| 10 | chooseR's code as written makes no choice in 106 of 190 MICA runs (06:100-104) | scBOA reimplemented chooseR with a one-standard-error rule (Su 2026) | Not found. chooseR's GitHub tracker has 8 issues (Dec 14), none about a failed interval or no choice |
| 11 | On the original grids MICA's F picks are 19 clusters on Yan (8 types) and 17 on Pollen (11) (09:30-32) | chooseR's authors expect "minor over-clustering" (Patterson-Cross 2021) | Qualifies "minor" on flat curves. Exploratory seeds |
| 12 | Picks where the readings disagree lose 0.620 against 0.248 under M, but 0.183 against 0.184 under F (07:98-105) | Yousef flags a pick at the top of the sweep without testing the flags (03:35-36) | New test, mixed answer, post hoc |
| 13 | PBMC14K ties under M, 0.395 against 0.397 (numbers_a4.tex:866, 869). At seed 0 Leiden's 4-cluster pick scores 0.397 on the 7 labels and 0.992 on 4 lineages (docs/label_levels.md:18-19) | The label level changes rankings (Su 2026). Weighting errors by the cell-type hierarchy shrinks gaps between methods (Wu and Wu 2020) | Possibly a granularity mismatch. One seed |

Known in kind: the seed spread (06:156-162, Kim 2025), grids that miss counts (05:26-28) and defaults
that fit a benchmark (06:240-242). No prior result was found to set against k-means scoring lowest
(06:39-40).

### What may be new

The comparison pass named three points.
- Reachable counts decided the M ranking through a bias toward too few clusters (rows 2 and 3).
- The weight of the tie-break depends on the method (rows 4 and 5).
- A post hoc test found that disagreement between the readings flagged poor M picks but not poor F
  picks. Picks at the smallest count lost more under both readings (row 12, 07:98-105).

No prior report of rows 8 to 10 was found. Row 9 is unexplained (07:54). Row 10 has a stated mechanism
(04:57-59), and row 8 a partial one (06:89-90).

### The strongest objection

The comparison pass judged rows 1 and 3 known, and row 2 a known effect running in the opposite
direction. Our combination rests on one data source, nine small datasets, one rule family and two main
methods. The confirmed criteria used 25 subsamples where chooseR uses 100, and at 100 two comparisons
change (07:51-54). The mean leads rest on single datasets, Buettner under F and Usoskin for the
representation under M. We never varied the label level (row 13). A reviewer could call this a careful
case study of known effects. The comparison pass judged that this changes only if the flatness in row 5 is
explained and shown beyond these data.

## 3. Scope after Kleinberg

### The theorem in plain words

Kleinberg treats a clustering method as a function from the distances between all pairs of points to one
grouping (Kleinberg 2002, p. 2). He asks for three properties.
- Scale-invariance: multiplying every distance by the same number changes nothing.
- Richness: any grouping can come out, for some set of distances.
- Consistency: shrinking distances within groups and stretching those between groups changes nothing.

No method has all three (Theorem 2.1, p. 4), though any two are possible (p. 5). A method with
scale-invariance and consistency can never return both a grouping and a finer split of it (Theorem 3.1,
p. 5). Fixing the number of clusters in advance meets that condition (p. 6). k-means, in his version with
centroids chosen among the input points, fails consistency (Theorem 4.1, p. 7). He does not call
comparisons meaningless. He suggests telling methods apart by how each resolves the trade-offs among the
properties, not only by how it operates (p. 2). The paper uses this at 07:113-123. Ackerman and Ben-David
2008 add that a score which prefers finer or coarser groupings can only compare clusterings with the same
number of clusters (p. 8).

An inference, not in Kleinberg's paper: a method plus a rule that picks k from 2 to 20 is itself one
clustering function. It can return a grouping and finer splits of it, so by Theorem 3.1 it gives up
scale-invariance or consistency. This assumes the pipeline acts on pairwise distances and that the
subsample seed is fixed, since his functions are deterministic. Leiden is not analyzed in his paper. So
the unit being compared is the method plus its candidate menu plus the rule.

Dr. Liu's point (Dec 9 letter, paraphrased): a claim that one method wins on every measure is hard to
defend. The team should state the conditions, the clustering goal and the measure under which a
comparison holds.

### Candidate scopes

These come from the comparison pass. They are options, and none has been chosen.

**A. How reliable is a method ranking under one stability rule?**
- Objective and criterion: recover the released labels, scored by ARI with AMI, and test whether the
  ranking survives changes of menu, reading, subsample count, implementation, setting per count and
  dataset.
- Conditions: chooseR-style subsampling over 2 to 20 counts, MICA against PCA plus Leiden or k-means,
  nine small datasets plus PBMC14K.
- In hand: rows 1, 2, 4, 6, 8 to 10 and 12. No new runs needed.
- Not covered: other rule families, label levels and data sources. Several datasets are labeled by
  condition, not cell type (05:8-9).

**B. When does a stability rule leave the count to the tie-break?**
- Objective and criterion: whether the data determine the count, judged by label-free signs (ties at the
  top, gap between readings, floor picks), with loss against labels as a second check.
- Conditions: chooseR's score, comparing representations that share the k-means step and menu. Theory:
  Ben-David 2006, von Luxburg 2010, Ackerman and Ben-David 2008, Hennig 2015.
- In hand: rows 4, 5, 11 and 12.
- Open: whether flatness comes from small samples, from MICA's distance not changing across subsamples,
  or from real structure. Needs at least the pools of 150 and 300 cells already proposed (08:30-31).

**C. The label level as the stated objective.**
- Objective and criterion: recover a stated level of a label hierarchy, with ARI and AMI per level and
  the mismatch rules in `docs/label_levels.md:51-60`.
- Conditions: PBMC14K, Usoskin, Zeisel and Allen, the datasets with nested labels
  (`docs/label_levels.md:31-34`).
- In hand: one disclosed look (`docs/label_levels.md:16-21`). That the label level changes rankings is
  known (Su 2026). Wu and Wu 2020 found that weighting errors by the hierarchy shrinks gaps between
  methods.
- Needs no new clustering, only a rescoring script (P-9). It waits for Rhea to confirm the levels in
  `docs/label_levels.md` (PR #7), and Utshab has put it on hold until the question is agreed with
  Dr. Liu (`WORKPLAN.md`, P-9).

**D. The cost of label-free selection.**
- Objective: as in A, at scale and equal compute, on PBMC14K and Allen.
- In hand: one post hoc budget pairing (07:126-132) and cost figures (06:249-257). The rule was never run
  on Allen (07:145-147).
- It matches the reuse idea and the budget question in his Dec 3 letter. It needs substantial new runs,
  and his Dec 9 letter asks to hold those until the question is clear.

The Dec 4 plan asks whether label-free signs can flag poor picks at every label level
(`docs/publication_plan.md:21-24`). In these terms it joins B and C with the test in row 12.

## 4. Team involvement: the reproduction path

His Dec 9 letter, paraphrased: Laraib and Rhea should take a bigger part in the computational work. Each
of the three of you should be able to read the code, reproduce and check the main results on your own,
and help interpret them. Nothing below runs a new experiment. All six main results rebuild on a laptop in
minutes from committed files, with no data folder, GPU or workstation.

### Setup (README.md:82-104)

```bash
git clone https://github.com/utshabkg/scminer-clustering.git
cd scminer-clustering
git checkout final-submitted
conda env create -f envs/scminer.yml
conda activate scminer
pip install -e .
python scripts/a4_protocol_v1.py --tables     # Tables II to VI, Figures 1 and 2, numbers_a4.tex
python scripts/large_scale/make_tables.py     # Table VII, numbers_large.tex
python scripts/tools/r7_recompute.py          # Rhea's independent check, read only
git status                                    # no changes, apart from figures that render differently
```

- Numbers, JSON files and tables should match byte for byte. Figures may differ in rendering
  (README.md:102-104).
- On Nov 26 Rhea reran the five generators on macOS at an earlier commit, `a8d2e64`. The JSONs, numbers
  and tables matched byte for byte, and seven figures differed only in rendering
  (`docs/r7_number_check_paper.md:5-13`). On Dec 12 she rebuilt the six main results by hand from the
  saved picks (WORKPLAN.md, R-11). Neither she nor Laraib has reported a scripted rebuild of
  `final-submitted` (WORKPLAN.md, L-10 and R-11).
- Anything that imports `scminer_clust` fails on native Windows, because the package imports
  `metrics.py`, which imports `resource`, a Unix-only module (Python docs). That covers the generators
  and the toy run below. The six-result snippet and `r7_recompute.py` need only pandas. For the rest, use
  WSL (`wsl --install`) and follow the Linux steps inside it.
- Do not use `envs/scminer.lock.yml` on a laptop. It is a Linux export with CUDA packages.
- No Python module in the repo imports torch, only a check line in `scripts/setup/setup_envs.sh`. If the
  torch wheel is slow or fails, delete `- torch` from `envs/scminer.yml` before `conda env create`, or
  afterwards run `pip install rdata scikit-misc tabulate`.
- Run from the repo root. Do not run `scripts/tools/update_tracker.py` (`scripts/README.md:115`). Do not
  name a snippet after a library (a file called six.py breaks pandas).

### One snippet for the six main results

Run it from the repo root with any Python that has pandas.

```python
import glob
import pandas as pd

R = "results/v1"
SMALL = ["yan", "goolam", "buettner", "pollen", "chung", "usoskin", "kolodziejczyk", "klein", "zeisel"]
p = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{R}/picks/*.csv"))], ignore_index=True)
p["ds"] = p.dataset.str.replace("paper_", "")
# S0: our scorer, first 25 subsamples, nine small datasets, confirmatory seeds 3 to 9
s0 = p[(p.scorer == "ours") & (p.b == 25) & p.ds.isin(SMALL) & p.seed.isin(range(3, 10))]

def rows(design, reading, method):
    return s0[(s0.design == design) & (s0.reading == reading) & (s0.method == method)]

def mean_ari(design, reading, method):
    # median over seeds per dataset, then mean of the nine medians
    return rows(design, reading, method).groupby("ds").ari.median().mean()

def seeds_ahead(design, reading, a, b):
    x = rows(design, reading, a).groupby("seed").ari.mean()
    y = rows(design, reading, b).groupby("seed").ari.mean()
    return int((x > y).sum())

# 1. Own grids, plain maximum
print(mean_ari("original", "stability_most", "leiden_pca"), mean_ari("original", "stability_most", "mica"),
      seeds_ahead("original", "stability_most", "leiden_pca", "mica"))
# 2. Matched, plain maximum
print(mean_ari("mid", "stability_most", "mica"), mean_ari("mid", "stability_most", "leiden_pca"),
      seeds_ahead("mid", "stability_most", "mica", "leiden_pca"))
# 3. Matched, finest stable
print(mean_ari("mid", "stability_finest", "mica"), mean_ari("mid", "stability_finest", "leiden_pca"),
      seeds_ahead("mid", "stability_finest", "mica", "leiden_pca"))
# 4. The finest-stable gap per dataset, overall and without Buettner
gap = (rows("mid", "stability_finest", "mica").groupby("ds").ari.median()
       - rows("mid", "stability_finest", "leiden_pca").groupby("ds").ari.median())
print(gap.round(3).sort_values(), gap.mean(), gap.drop("buettner").mean())
# 5. Pollen, MICA, matched: median ARI and cluster counts per reading
pol = s0[(s0.ds == "pollen") & (s0.design == "mid") & (s0.method == "mica")]
print(pol.groupby("reading").agg(ari=("ari", "median"), k_min=("n_clusters", "min"), k_max=("n_clusters", "max")))
# 6. chooseR's code as written: runs with no choice
ch = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f"{R}/picks_chooser/*.csv"))], ignore_index=True)
v = ch[ch.scorer == "chooseR_V"]
print(v.groupby("method").chosen_setting.apply(lambda s: f"{s.isna().sum()} of {len(s)}"))
```

| Result | Expected output | Paper value (`latex/numbers_a4.tex`) | Computed in `scripts/a4_protocol_v1.py` |
|---|---|---|---|
| 1. Own grids, M | Leiden 0.650, MICA 0.452, Leiden ahead at 7 of 7 seeds | :647, 650 | summary() and lead(), :62-86, criterion C5 at :704 |
| 2. Matched, M | MICA 0.452, Leiden 0.454, MICA ahead at 3 of 7 | :630, 625, 24 | C1 at :701-703 |
| 3. Matched, F | MICA 0.647, Leiden 0.591, MICA ahead at 7 of 7 | :617, 612, 21 | C1 at :701-703 |
| 4. Gap without Buettner | 0.056 overall, -0.028 without Buettner | :617 minus :612, and :93-94 | E5 block, :752-770 |
| 5. Pollen, MICA, matched | F 0.906 at 13 to 18 clusters, M 0.087 at 2 | :418-424 | label_free_signals(), :144-203 |
| 6. chooseR's code as written | MICA: 106 of 190 | :756 | :816-817 |

`python scripts/a4_protocol_v1.py --tables` prints every verdict and rewrites
`results/a4_protocol_v1_numbers.json`, the tables, both figures and `latex/numbers_a4.tex`
(a4_protocol_v1.py:830-839). `git diff --stat` should then show no change apart from figures that render
differently. Without `--tables` the JSON loses its `latex_values` key and shows as changed. A good first
exercise is for each of you to explain why result 2 differs from result 1, using
`latex/tables/a4_decomp.tex` and a4_protocol_v1.py:267-295.

### A 30-minute code walkthrough

First read the rule as the paper defines it (04_method.tex:40-59).

**Minutes 0 to 5. A toy run that needs no data** (about 4 seconds).

```python
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.metrics import adjusted_rand_score
from scminer_clust import stability

# 300 toy cells: two far-apart groups, each made of two close subgroups (4 true types)
X, y = make_blobs(n_samples=300, centers=[[0, 0], [0, 3], [20, 0], [20, 3]], cluster_std=0.5, random_state=0)
n, ks = len(X), range(2, 9)
full = {k: KMeans(k, n_init=10, random_state=0).fit_predict(X) for k in ks}
ref = stability.reference_cells(n)
co = {k: stability.CoClustering(ref) for k in ks}
for cells in stability.subsamples(n, b=25, seed=0):
    for k in ks:
        co[k].add(cells, KMeans(k, n_init=10, random_state=0).fit_predict(X[cells]))
scores = {k: stability.score_setting(co[k].distance(), full[k][ref]) for k in ks}
for k, s in scores.items():
    print(k, round(s["stability"], 3), round(s["ci_low"], 3))
for reading, info in stability.pick(scores).items():
    k = info["chosen_setting"]
    print(reading, "picks k =", k, "ARI", round(adjusted_rand_score(y, full[k]), 3))
```

Expected: k = 2, 3 and 4 all score 1.0. F picks 4 (ARI 1.0) and M picks 2 (ARI 0.497). This is the Pollen
pattern in miniature: the top scores tie, so the tie-break sets the count.

**Minutes 5 to 10. Subsamples and co-clustering** in `src/scminer_clust/stability.py`: the constants
(:23-26), subsamples() (:36-39), CoClustering.add(), which counts how often two cells were drawn together
and clustered together (:52-63), and distance() (:65-70).

**Minutes 10 to 15. One stability score**, score_setting() (:73-90): a silhouette per cell, an average
per cluster, then the median across clusters, with a 2,000-draw bootstrap interval.

**Minutes 15 to 20. The two readings**, pick() (:93-112). The threshold is the highest lower bound among
the candidates (:106). F takes the passing setting with the most clusters, and M takes the highest score.

**Minutes 20 to 25. The real runs.** MICA's small-data mode and Leiden are at
`scripts/run_rule_stability.py:59-78` and k-means at `scripts/run_protocol_small.py:52-53`. The protocol
runner goes from designs to saved picks at run_protocol_small.py:104-192.

**Minutes 25 to 30. chooseR's code and the summaries.** `scripts/score_chooser_r.R:79-102` records a
failed interval. `scripts/run_chooser_r.py:157-163` builds the three versions.
`src/scminer_clust/protocol.py:124-136` turns a missing bound into no choice. a4_protocol_v1.py:62-86
makes the paper's means.

Skip `selection.py` on a first pass, because protocol v1 does not use it. `docs/primer.md` does not yet
cover the two readings, matched candidates or the scorers S0 to S3.

### What needs the workstation

- **Laptop, minutes:** everything above, all tables, figures and numbers files, and r7_recompute.py.
- **Laptop, untested:** one small dataset at one seed.
  1. Run `mkdir -p data/raw/paper_inputs data/processed`.
  2. From Zenodo record 15040179, download the ten files `01_Yan` to `10_PBMC14K` ending in
     `.Processed_eset.rds` (about 132 MB) into `data/raw/paper_inputs/`. Skip files 11 to 13, which add
     4.1 GB.
  3. Run `python scripts/setup/prepare_paper_inputs.py`, then
     `python scripts/run_protocol_small.py paper_buettner 3 100`. It took 5.2 minutes on the workstation
     (`results/v1/provenance/paper_buettner_seed3.json`).
  4. `git diff results/v1/picks/paper_buettner_seed3.csv` shows whether it reproduced. Then run
     `git restore results/`, because the rerun rewrites that seed's curves, picks, provenance and
     old-layout folders, and the provenance file always differs.

  Windows needs WSL here too.
- **Workstation only:** PBMC14K (MICA graph mode, 8 to 10 hours per seed, README.md:75), chooseR's own R
  code with the 11 GB subsample store (`scripts/run_chooser_r.py:37-39`, README.md:67-68), the Allen atlas
  (95 GB, README.md:67) and the Assignment 2 reproduction.

These runs would only repeat finished work, and they use the shared workstation. WORKPLAN P-14 records no
new experiments before the Dec 18 summary.

## Questions for the three of you

1. Which practical problem will you name, and for whom? How will you answer the objection that no source
   shows how often a typical Seurat or Scanpy user compares methods?
2. Which objective and criterion will you state, and which scope (A to D), or which mix, follows from that?
3. Is a careful case study of known effects an acceptable outcome, or must the cause of MICA's flat scores
   be shown before claiming anything new?
4. Row 2 errs in the opposite direction to Haslbeck and Wulff. Should a later version say so next to
   07:29-30?
5. Should leads that rest on Buettner and Usoskin count as findings, given that Buettner's labels are
   cell-cycle phases? Which datasets fit the scope you choose?
6. Is the label level part of the question, or a check on it?
7. Does the cost and reuse direction wait until the first question is settled?
8. Who reproduces which result by when, and can each of you explain result 2 against result 1 without
   notes?

## Sources

**Repository** (tag `final-submitted`): `latex/sections/*.tex`, `latex/numbers_a4.tex`,
`latex/tables/checks.tex`, `latex/tables/a4_decomp.tex`, `docs/dataset_facts.csv`,
`docs/label_levels.md`, `docs/publication_plan.md`, `docs/r7_number_check_paper.md`, `README.md`,
`WORKPLAN.md`, `src/scminer_clust/`, `scripts/`. Dr. Liu's letters of Dec 3, Dec 4 and Dec 9, by email.

**Literature and web**
- Ackerman and Ben-David 2008. Measures of clustering quality. NeurIPS 21. https://proceedings.nips.cc/paper_files/paper/2008/file/beed13602b9b0e6ecb5b568ff5058f07-Paper.pdf
- Ben-David, von Luxburg and Pál 2006. A sober look at clustering stability. COLT. https://cs.uwaterloo.ca/~shai/sober.pdf
- CLUBench: Xiao et al. 2026. arXiv:2605.29933. https://arxiv.org/abs/2605.29933
- Duò, Robinson and Soneson 2018. F1000Research. https://pmc.ncbi.nlm.nih.gov/articles/PMC6134335/
- Freytag et al. 2018. F1000Research. https://pmc.ncbi.nlm.nih.gov/articles/PMC6124389/
- Germain, Sonrel and Robinson 2020 (pipeComp). Genome Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC7465801/
- Grabski, Street and Irizarry 2023 (sc-SHC). Nature Methods. https://pmc.ncbi.nlm.nih.gov/articles/PMC11282907/
- Haslbeck and Wulff 2020. Computational Statistics. arXiv v4 read: https://arxiv.org/pdf/1608.07494v4
- Hennig 2015. What are the true clusters? Pattern Recognition Letters. arXiv read: https://arxiv.org/pdf/1502.02555
- Heumos et al. 2023. Nature Reviews Genetics. https://pmc.ncbi.nlm.nih.gov/articles/PMC10066026/
- Kim et al. 2025 (scICE). Nature Communications. https://pmc.ncbi.nlm.nih.gov/articles/PMC12222495/
- Kleinberg 2002. An impossibility theorem for clustering. NIPS 15. https://papers.nips.cc/paper/2340-an-impossibility-theorem-for-clustering
- Krzak et al. 2019. Frontiers in Genetics. https://pmc.ncbi.nlm.nih.gov/articles/PMC6918801/
- Lähnemann et al. 2020. Genome Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC7007675/
- Liu et al. 2021 (MultiK). Genome Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC8375188/
- Luecken and Theis 2019. Molecular Systems Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC6582955/
- Patterson-Cross, Levine and Menon 2021 (chooseR). BMC Bioinformatics. https://pmc.ncbi.nlm.nih.gov/articles/PMC7852188/
- Raimundo, Vallot and Vert 2020. Genome Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC7444048/
- Rich et al. 2024. bioRxiv v2. https://www.biorxiv.org/content/10.1101/2024.04.04.588111v2.full
- Sant et al. 2025 (CHOIR). Nature Genetics. https://pmc.ncbi.nlm.nih.gov/articles/PMC12108546/
- Schneider et al. 2021. Journal of Translational Genetics and Genomics. https://www.oaepublish.com/articles/jtgg.2020.48
- Su et al. 2026 (scBOA). Nature Communications. https://pmc.ncbi.nlm.nih.gov/articles/PMC13796323/
- Szmigiel, Costa Filho and Campello. bioRxiv, v1 2025, v2 2026, not peer reviewed. https://www.biorxiv.org/content/10.1101/2025.08.20.671270v2.full
- Ullmann et al. 2023. Advances in Data Analysis and Classification. https://doi.org/10.1007/s11634-022-00496-5
- Visser and Datta 2025. Statistics in Medicine. arXiv v2 read: https://arxiv.org/abs/2407.03467
- von Luxburg 2010. Clustering stability: an overview. https://arxiv.org/abs/1007.1075
- von Luxburg, Williamson and Guyon 2012. Clustering: science or art? https://proceedings.mlr.press/v27/luxburg12a.html
- Wu and Wu 2020. Genome Biology. https://pmc.ncbi.nlm.nih.gov/articles/PMC7249323/
- Xu et al. 2026 (scCluBench). https://arxiv.org/html/2512.02471v1
- Yousef et al. 2026. Life Science Alliance. https://pmc.ncbi.nlm.nih.gov/articles/PMC13773824/
- Yu et al. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC8822786/
- Software pages: Seurat FindClusters https://satijalab.org/seurat/reference/findclusters, Scanpy leiden https://scanpy.scverse.org/en/latest/api/generated/scanpy.tl.leiden.html, Scanpy clustering tutorial https://scanpy.scverse.org/en/stable/tutorials/basics/clustering.html, scMINER MICA tutorial https://jyyulab.github.io/scMINER/bookdown/mi-based-clustering-analysis.html, Python resource module https://docs.python.org/3.11/library/resource.html, WSL https://learn.microsoft.com/en-us/windows/wsl/install, chooseR issues https://github.com/rbpatt2019/chooseR/issues, OpenAlex https://api.openalex.org (queried Dec 14, 2026)

**What was and was not checked**
- A research pass read full texts on Dec 14 for every paper above except those listed below, and
  string-matched its quotes against the downloaded texts.
- A second pass checked the draft against the sources. It ran the six-result snippet and the toy run, and
  both printed the stated output. It matched every `\V` value it looked up, the paper line references,
  Kleinberg's definitions, theorem numbers and pages, and most literature claims. It read PMC papers
  through NCBI E-utilities and Europe PMC, read only the first 100,000 of 143,000 characters of
  Szmigiel v2, and only spot-checked Raimundo, Ullmann, Krzak, Heumos and Lähnemann.
- Read as preprints only: Visser and Datta, Haslbeck and Wulff, and Hennig.
- Rich et al. v2 gives the Seurat and Scanpy defaults the other way round from the official docs. Cite
  the docs for the defaults.
- On Dec 16 the full rebuild block of the README, plus `r7_recompute.py`, ran on a fresh clone of
  `final-submitted` with no data folder, on the workstation in the existing conda environment. Every
  script finished without error, in about 70 seconds together, and `git status` was clean. The tests gave
  19 passed and 4 skipped, because 4 of the 23 need the datasets.
- Not tested: creating the conda environment from scratch, an install on macOS or Windows, and the
  one-dataset rerun.
