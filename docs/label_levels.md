# Label levels for the granularity analysis (P-9), fixed before rescoring

Status: proposed by Utshab on Dec 4, 2026, for Rhea to confirm or amend before any rescoring script is
written. After Rhea confirms, every change is a dated amendment at the end of this file. The git
history has to show this file before `scripts/publication/rescore_levels.py`.

## Why

Reference labels are annotated at uneven depth. A partition that merges related cell types scores
poorly against fine labels but may match a broader level. This analysis measures how much the
perceived reliability of the selection rule moves with the label level. It is post hoc relative to
protocol v1 and will be reported as such. It does not ask which level is "right".

## Disclosure

On Dec 4 a reviewer, checking the idea's feasibility, scored one PBMC14K run (seed 0) and one Zeisel
run (seed 0) against coarser groupings before this file existed:
- PBMC14K: Leiden's 4-cluster pick scored 0.397 against the 7 labels and 0.992 against monocyte, B,
  NK and T.
- Zeisel: MICA's 2- and 3-cluster partitions best matched neuron against non-neuron (0.91) and
  neurons, oligodendrocytes and the rest (0.925).
The PBMC14K levels below were the obvious lineage tree before that look. The Zeisel coarse levels were
not released by the authors, so they are marked as declared after the look.

## Levels per dataset

Sources are the data's own authors or the Cell Ontology (CL), never our clustering.

| Dataset | Levels (number of groups) | Source | Notes |
|---|---|---|---|
| PBMC14K | 7 sorted populations, 5, 4, 2 | Sorted populations (Zheng et al. 2017) and CL lineages | 5 = CD4 T (CD4TN, CD4Treg, CD4TCM), CD8 T (CD8TN), NK, B, monocyte. 4 = T (all CD4 and CD8), NK, B, monocyte. 2 = lymphoid (T, NK, B), myeloid (monocyte). The T+NK grouping is not used |
| Usoskin | 4, 8, 11 | Authors (Usoskin et al. 2015): `TrueLabel_4group` and `TrueLabel_8group` in the Zenodo file, Level 3 in `data/processed/usoskin.h5ad` | Strictly nested. The benchmark uses the 4 groups. Joined by cell ID |
| Zeisel | 7 and 47 (author), 3 and 2 (declared after the look) | Authors (Zeisel et al. 2015): level1class (7, as released) and level2class (47) from `data/raw/zeisel/column_data.h5`, and CL for 3 and 2 | 47: the 184 cells with subclass "(none)" are left out of level-2 scores only. 3 = neurons (interneurons, pyramidal SS, pyramidal CA1), glia (oligodendrocytes, astrocytes-ependymal, microglia), vascular (endothelial-mural). 2 = neurons against the rest |
| Allen | 34 classes, 338 subclasses, 2 | Atlas taxonomy (Yao et al. 2023) | 2 = neuronal (classes 01 to 29) against non-neuronal (30 to 34). Supertype and cluster are left out (most groups under 10 cells in the 100,000-cell sample). No stability-rule runs exist on Allen, so only fixed-setting partitions are rescored. AMI reported beside ARI |
| Yan, Goolam, Buettner, Pollen, Chung, Kolodziejczyk, Klein | flat | | Stages, time points, cell-cycle phases, culture conditions or sample sources, not a cell-type tree. Pollen's codes are anonymized. Chung's patients and Kolodziejczyk's batches are technical or clinical, not finer cell types |

## What is computed

For every saved full-data partition in `data/runs/protocol_v1/<dataset>_seed*/` and every pick in
`results/v1/picks` (all methods, designs, readings and scorers S0 and S1, all seeds), at every level:
- ARI and AMI against that level.
- Homogeneity against that level and completeness against the finest level.
- For PBMC14K, Usoskin and Zeisel, the ARI of the partition against every merge of the finest labels
  into as many groups as the level has, and the rank of the declared merge among them (PBMC14K 7 into
  4 has 350 merges).

Reported as a full grid of method, design, reading, scorer and level. No level is chosen per method
or per dataset, and ARI differences between levels are not used as effect sizes, since ARI's chance
baseline changes with the number of groups.

## Criteria, fixed here

A pick counts as a granularity mismatch at a coarser level only if all of these hold:
1. ARI against that level is at least 0.8.
2. Homogeneity against that level is at least 0.9.
3. Completeness against the finest level is at least 0.9 (each fine type stays within one cluster).
4. The declared merge ranks first among all merges of the fine labels into that many groups.

Otherwise the pick counts as a wrong partition at that level. A pick at the lowest count its grid
reaches (Leiden and MICA on PBMC14K) is flagged as censored, since it could not have gone coarser.

## Amendments

None yet.
