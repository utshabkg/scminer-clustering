# Publication plan (draft for the meeting with Dr. Liu)

Drafted Dec 4, 2026 by Utshab, for Laraib, Rhea and Dr. Liu. The course paper, "Label-Free Selection
and the Fragility of Single-Cell Clustering Rankings", was submitted Nov 30 (`1b66831`). Dr. Liu
offered to work with us toward a publication and suggested studying how existing computation can be
reused to cut the cost of clustering and label-free selection at scale. Venues, order and scope are
for him to advise on. Everything below is a proposal.

## Two papers

**Paper 1: label-free selection decides clustering rankings.** When one label-free rule picks the
setting of every method, the ranking depends on the candidates offered, the rule's details, the compute
budget and the granularity of the reference labels. Paper 1 extends the course paper in three ways:
- the budget, by comparing methods at equal and unequal numbers of subsamples and wall-clock time.
- label granularity, by rescoring the saved partitions at every label level the data provide.
- other domains, text-embedding clustering and one more, so the effect is shown to be general and
  single-cell data are the flagship, atlas-scale case.
Target: the NeurIPS 2027 Evaluations and Datasets track (deadline expected in early to mid May 2027),
whose call asks for studies of how evaluation design changes results. Fallback: TMLR.

**Paper 2: exact reuse for affordable stability-based selection.** MICA's distance between two cells
depends only on those two cells once the genes are fixed, so a subsample's distances are a submatrix
of the full ones. Paper 2 makes that reuse scale without the dense matrix, measures what it saves,
and runs the selection rule on the largest Allen samples MICA can afford (the course paper never ran
the rule on Allen). Target: ICLR 2028 (deadline about late September 2027) or KDD 2028 (about late
July 2027).

## What we already know (Dec 4 pilots, no new clustering)

- **Budget** (`scripts/publication/pilot_budget.py`, `results/publication/budget_*.csv`). One
  subsample costs about the same for every method on the small datasets (median MICA 0.97 s, Leiden
  1.0 s, k-means 1.4 s), but on PBMC14K MICA takes 342 s against 83 s for Leiden and k-means together,
  so 25 MICA subsamples cost about what 100 Leiden ones do. On the nine small datasets, matched, plain
  maximum, MICA minus Leiden is -0.002 at 25 subsamples each, 0.058 at 100 each, and 0.024 or 0.032
  with unequal budgets. On PBMC14K it stays a tie (0.395 against 0.397) at every pairing, including the
  equal-time one.
- **Exact neighbor-list reuse** (`scripts/publication/pilot_knn_reuse.py`,
  `results/publication/knn_reuse_pbmc14k.*`). A subsample cell's 79 nearest neighbors are exactly the
  79 closest survivors of its full-data list of K neighbors whenever at least 79 survive. On the 500
  saved PBMC14K subsamples, the share of such cells matches the hypergeometric prediction (0.653
  measured against 0.654 at K = 100, 0.9992 against 0.9992 at K = 116, 1.0 at K = 160), with 0 neighbor
  sets differing from the dense computation over 108,840 cells checked. Per subsample it takes 0.013 s
  against 0.82 s on the dense submatrix, and the lists need 19 MB against 1.48 GB. Because neighboring
  cells share neighbors, coverage varies between subsamples (minimum 0.986 at K = 116), so K needs a
  margin or a fallback search for the few cells left short.
- **Label granularity**: on one PBMC14K run, Leiden's 4-cluster pick scores ARI 0.397 against the 7
  sorted populations (0.403 is the most any 4-group partition can reach) and 0.992 against the four
  lineages (monocytes, B, NK, T). This look came before the levels were fixed in
  `docs/label_levels.md` and is reported as exploratory.

## Planned work

| What | Who | When |
|---|---|---|
| Freeze label levels (`docs/label_levels.md`), then rescore saved partitions at every level, with homogeneity, completeness and a null over all merges | Rhea, Utshab | Dec |
| Meaningful stability without labels: a null with matched depth and gene distributions, perturbation strength, count splitting on raw counts | Rhea | Dec to Jan |
| Related work for both papers | Laraib | Dec to Jan |
| Harness for other domains (text embeddings with label hierarchies, and one more), protocol v2 tagged before confirmatory runs | Utshab, Laraib | Jan to Mar |
| Paper 1 confirmatory runs and writing | all | Mar to May |
| Reuse at atlas scale (approximate full lists, node2vec and Louvain reuse), the rule on Allen samples | Utshab | Mar to Jul |
| Paper 2 writing | all | Jul to Sep |

## Caveats we will state

- Count splitting needs integer counts, so it runs only where raw UMI counts exist (PBMC14K, Zeisel,
  Klein, Allen), with negative binomial splitting.
- A coarser reference always flatters coarser picks. Label levels come from the data's authors or the
  Cell Ontology, are fixed before rescoring, and every level is reported. The stability score's own
  bias toward small k is a competing explanation.
- Exact reuse needs exact full-data lists. At atlas scale those come from an approximate search, whose
  accuracy cost must be measured. Reuse saves the neighbor search and memory, not node2vec or Louvain.
- Closest work to cite and differ from: Yousef et al. (Life Science Alliance 2026), CLUBench (arXiv
  2026), scCluBench (AAAI 2026), Wu and Wu (Genome Biology 2020), Choi et al. (2019), Dodge et al.
  (EMNLP 2019), Luo et al. and McElfresh et al. (NeurIPS Datasets and Benchmarks 2024 and 2023),
  Ben-David, von Luxburg and Pal (COLT 2006).

## Questions for Dr. Liu

1. Two papers or one, and in which order?
2. Are NeurIPS 2027 Evaluations and Datasets (May) and ICLR 2028 or KDD 2028 the right venues?
3. May we post the course paper on arXiv now?
