# Work plan

Project: clustering single-cell data with scMINER, extending it, and writing it up as a paper.
Course: Clustering Algorithms, Missouri S&T, Fall 2026. Team: Utshab (lead), Laraib, Rhea.
Final deliverable: **early December 2026**. Weekly meeting: **Wednesday 2pm**.
Key dates from the instructor's Nov 11 feedback: Assignment 4, the revised Assignment 3, due Mon Nov 16 and **submitted Fri Nov 13** because Utshab is at a conference from Nov 14 to 19. Review Nov 17, class discussion Nov 18, **full research paper draft Nov 30**, final presentations **Dec 2 and Dec 9**. From the Nov 17 feedback: the Dec 2 talk is 30 minutes plus about 10 for questions with all three presenting, and the **final report is due Dec 2**, with the talk (corrected Nov 27: Dec 11 is not a deadline).

## How to use this file

Each task has a status marker. Change the marker, commit, done.

- `[ ]` not started
- `[~]` in progress
- `[x]` finished
- `[!]` blocked, with a note saying why

We update this file in the Wednesday meeting. [PROGRESS.md](PROGRESS.md) is the other half of the picture: this file says what we plan to do, the progress file records what actually happened and how far along we are.

If a task is unclear, say so in the meeting instead of guessing. Every task below names the file it produces, so "finished" means that file exists and the person who asked for it has seen it.

## What we are trying to answer

We picked scMINER (Pan et al., Nature Communications 2025), which clusters cells using mutual information instead of ordinary distances. Our proposal raised three questions.

**RQ1. Does the method still win when nobody tells it how many clusters to find, and what is the similarity actually measuring?**
Answered by: a table of clustering scores with the number of clusters picked two ways, once using the true labels as the paper did and once without them, plus a measurement of how much of the similarity comes from which genes are detected rather than how much they are expressed.

**RQ2. Can it handle millions of cells on one machine, and what does the shortcut cost?**
Answered by: a run on the 2.3 million cell brain atlas with timing and memory, the fraction of true nearest neighbors our faster method finds, and how many small cell populations survive.

**RQ3. Does the regulatory information scMINER produces help explain the clusters?**
Answered by: cluster names proposed from retrieved literature using marker genes alone, drivers alone, and both, scored against the known labels.

## Who does what

Utshab writes all the code and runs every experiment, since nobody else has access to the workstation. Laraib and Rhea own work that needs no coding: documenting data, building comparison tables, checking biological claims, writing, and keeping the plan and results organized.

The first task for each of you (L-1, L-7, R-1) is set so we can get moving. Everything after that is a proposal: Rhea gets first pick at the Oct 7 meeting, and any task can be swapped between Laraib and Rhea. It should come to about 3 to 4 hours a week each.

## Milestones

There are 71 tasks: 50 for Utshab, 10 for Laraib and 11 for Rhea. Three of them (L-7, R-3, R-8) repeat every week, and each of the other 68 belongs to the milestone in its row. U-25 and U-26 were added on Oct 2 to firm up the first finding, U-27 to U-30 came out of the Oct 2 review, and U-31 to U-38 come from the Assignment 2 feedback and our revised plan, and U-39 was added on Oct 22 because the PBMC14K result could not otherwise be attributed to size or to mode. U-40 and L-9 were added on Oct 28, when Assignment 3 moved to Nov 4: U-40 runs the matched grids the report promised, and L-9 is the independent check the feedback asked for. U-41 to U-46 were added on Nov 11 and 12 for protocol v1, Assignment 4 and the large-scale dataset, and R-9 and R-10 on Nov 11, all from the instructor's Assignment 3 feedback. U-47 to U-49 were added on Nov 19 from the Assignment 4 feedback. P-1 to P-13 were added on Dec 4 for the publication work after the course (M10), and P-14 on Dec 9. Their owners are in their own table below and are not counted in the totals above. U-50, L-10 and R-11 were added on Dec 9 for the final submission (M11).

| ID | By | What is true when it is done |
|----|----|------------------------------|
| M1 | Oct 7 | Software works, the two small datasets are downloaded and cleaned, the repo structure is in place |
| M2 | Oct 14 | We reproduce the paper's numbers on those two datasets, the baselines and scoring code run, and the Assignment 2 report is submitted |
| M3 | Oct 21 | RQ1 part one: scores with and without using the labels to choose the number of clusters. The stability and significance rules run on the two anchor datasets |
| M4 | Oct 28 | RQ1 part two: what the similarity measures, plus the brain atlas downloaded and a timing pilot done. Every dataset run under the new rules, both gene settings, with repeats |
| M5 | Nov 4 | **Main experiments complete.** The new label-free rules have run on every dataset with repeats, and the final label-free comparison table is built |
| M6 | Nov 11 | Gated extras done or dropped: the GPU neighbor search, and the annotation comparison. Dropped for the course project: the instructor's Nov 11 letter says not to return to the extensions set aside |
| M7 | Nov 16, moved to Nov 13 | **Assignment 4 submitted** (the revised Assignment 3): the matched results confirmed at new seeds under protocol v1, tagged before those runs, PCA plus k-means under the same rule, chooseR's own code, and the post hoc origin of the matched design stated in the text |
| M8 | Nov 30 | **Full research paper draft and slides**, with all figures and tables, the large-scale dataset, and the instructor's Nov 17 recommendations: the checks split into label-free ones and ones that need labels, the Allen run, and the paper organized around the reliability of comparisons |
| M9 | Dec 2 and Dec 9 | Final presentations |
| M10 | 2027 | **Toward a publication with Dr. Liu** (voluntary, after the course): one strong paper first. When a label-free rule picks each clustering method's setting, can signals computed without labels tell in advance which picks are poor, and so which comparisons of methods not to trust? Along the way, how often the ranking changes. Single-cell, synthetic, image and text data. Plan of record: the NeurIPS 2027 Evaluations and Datasets track (about May). KDD 2027 second cycle (about Feb 8) only if the Jan 8 check passes. The reuse question waits. Proposed Dec 4, see `docs/publication_plan.md` |
| M11 | Dec 13 | **Final course submission** on Canvas: the final paper PDF, its LaTeX source, and the code, data links, configurations, seeds and reproduction steps (README "Reproduce the main results", tag `final-submitted`). Added Dec 9 from the instructor's post on the final submission |

## Tasks: Utshab

| ID | Task | Input | Output | Done when | Due | Milestone | Status |
|----|------|-------|--------|-----------|-----|-----------|--------|
| U-1 | Fix the main software environment so the GPUs are visible | `envs/scminer.yml` | `envs/scminer.lock.yml` | PyTorch reports the GPUs | Oct 7 | M1 | `[x]` |
| U-2 | Install the authors' MICA code | their GitHub repo | `envs/mica-legacy.lock.yml` | `mica -h` runs | Oct 7 | M1 | `[x]` |
| U-3 | Repo scaffolding: code package, run scripts, results folders | plan | `src/`, `scripts/`, `results/` | a test run writes a results folder | Oct 7 | M1 | `[x]` |
| U-4 | Add Laraib and Rhea as repo collaborators | their GitHub accounts | GitHub settings | both can open the repo | Oct 7 | M1 | `[x]` |
| U-5 | Download the Zeisel dataset and its labels | public source | `data/raw/zeisel/` | 3,005 cells load with labels attached | Oct 7 | M1 | `[x]` |
| U-6 | Assemble the PBMC14K dataset and labels | the authors' raw count file and label file | `data/raw/pbmc14k/` | about 13,605 cells with 7 labelled types | Oct 7 | M1 | `[x]` |
| U-7 | Preprocessing code: quality filters, normalization, log transform | raw data | `src/scminer_clust/preprocess.py`, processed files | both datasets processed, counts logged | Oct 7 | M1 | `[x]` |
| U-8 | Scoring code: ARI, AMI, NMI, silhouette, runtime, peak memory, repeated seeds | processed data | `src/scminer_clust/metrics.py` | a run writes `metrics.csv` with a seed column | Oct 14 | M2 | `[x]` |
| U-9 | Reproduce MICA on Zeisel and PBMC14K | processed data | `results/reproduction_<dataset>/metrics.csv` | our ARI is within about 0.05 of the published value, or the gap is explained | Oct 14 | M2 | `[x]` |
| U-10 | Baselines: k-means on principal components, Leiden, hierarchical | processed data | `results/baselines_<dataset>/metrics.csv` | all three run on both datasets | Oct 14 | M2 | `[x]` |
| U-11 | Export the first results table and figures for the team | results CSVs | `results/` committed | Rhea can build tables from them | Oct 14 | M2 | `[x]` |
| U-12 | Rule for choosing the number of clusters without labels | processed data | `src/scminer_clust/selection.py` | the rule picks a number on all methods, no labels used | Oct 21 | M3 | `[x]` |
| U-13 | Compare oracle setting against the label-free rule for every method | U-12 | `results/summary_label_free.md` | one table, both settings, both datasets | Oct 21 | M3 | `[x]` |
| U-14 | Measure what the similarity captures: detection versus expression, and the depth test | processed data | `results/rq1_diagnostics_<dataset>/` | shares reported, and cluster changes at 25, 50 and 75 percent of counts | Oct 28 | M4 | `[x]` |
| U-15 | Download the Allen brain atlas | public S3 bucket | `data/raw/allen/`, list in `docs/allen_files.csv` | file list and sizes recorded | Oct 28 | M4 | `[x]` |
| U-16 | Preprocess the atlas and run a 100,000 cell timing pilot | U-15 | `docs/allen_pilot.md` | measured time and memory, extrapolated to 2.3M | Oct 28 | M4 | `[x]` |
| U-17 | Our own mutual information distance, proven to match the authors' | their code | `tests/test_mi_matches_mica.py` | matches on 10,000 random cell pairs | Nov 4 | M5 | `[x]` |
| U-18 | GPU version of the distance | U-17 | `src/scminer_clust/mi.py` | same numbers as the CPU version, with a speedup recorded | Nov 11 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-19 | Fast neighbor graph: propose candidates cheaply, rescore exactly | U-17 (CPU first, U-18 for speed) | `results/rq2_graph_<dataset>/` | neighbor recall measured against brute force | Nov 4 | M5 | `[x]` CPU version done. Matches MICA's recall about 5 times faster on 100,000 cells |
| U-20 | Cluster a sketch of the atlas and assign the rest, full 2.3M run | U-19 | `results/rq2_atlas/` | the run finishes within a day and is scored | Nov 18 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-21 | Rare population analysis | U-20 | `results/rq2_atlas/rare_types.csv` | per-type recall, and which types were lost | Nov 18 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-22 | Driver activity in Python, including hidden drivers | PBMC14K clusters | `results/rq3_drivers/` | driver lists per cluster | Nov 11 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-23 | Retrieval and local language model annotation, three query types | U-22 | `results/rq3_rag/` | names and cited sources for every cluster | Nov 11 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-24 | Final figures, method and results writing, repo cleanup | everything | `latex/sections/`, `results/` | a fresh clone reproduces the main table | Nov 30 | M8 | `[~]` the generators rebuild every table and number from a fresh checkout (checked Nov 26 in R-7). Repo cleanup done Nov 28. Left: the figures, and the hand-typed numbers that the "Typed by hand" part of `docs/r7_number_check_paper.md` lists (Nov 26) |
| U-25 | Run MICA on the same 2,000 genes the baselines got, all three selection methods | processed data | `results/mica_*_hvg2000_*/` | a two by two table of method against gene set on every dataset | Oct 14 | M2 | `[x]` |
| U-26 | Add the rest of the paper's eligible benchmark sets: Usoskin, Kolodziejczyk, Klein | Bioconductor mirror and GEO | `data/raw/`, `results/reproduction_*/`, `results/baselines_*/` | MICA and baselines scored on all five datasets | Oct 14 | M2 | `[x]` |
| U-27 | Add the paper's five small benchmark sets (Yan, Goolam, Buettner, Pollen, Chung) from the authors' Zenodo inputs, MICA and Leiden at all four gene settings | Zenodo 15040179 | `results/` | ten datasets in the gene-set table | Oct 21 | M3 | `[x]` |
| U-28 | Estimate run-to-run spread: paired bootstrap of the ARI and AMI differences, five repeat graph-mode MICA runs on PBMC14K and Zeisel | saved partitions | `results/uncertainty/` | intervals next to every gap in the table | Oct 21 | M3 | `[x]` |
| U-29 | Kolodziejczyk side test: does removing the plate effect, or the authors' gene filter, recover ARI 1.0? Report any use of the labels as leakage | released input | `results/kolod_side_test/` | a short note on what recovers the published score | Oct 28 | M4 | `[x]` |
| U-30 | Decide whether to ask the scMINER authors for their unreleased Kolodziejczyk input before we describe the non-reproduction anywhere outside the team | R5 evidence in PROGRESS.md | email or a recorded decision | decision recorded in the decision log | Oct 14 | M2 | `[ ]` |
| U-31 | Assignment 2 report: revised question, closest work, preliminary results, plan and schedule | the feedback and our results | `latex/` and the submitted PDF | submitted by Oct 14 | Oct 14 | M2 | `[x]` |
| U-32 | Stability rule: pick the setting whose clusters best survive subsampling, for MICA and Leiden alike. Varies $k$ in MICA's small-data mode | processed data | `src/scminer_clust/selection.py`, `results/rule_stability_<dataset>[_seed<n>]/` | the rule picks a setting for both methods on all ten sets, no labels used | Oct 21 | M3 | `[x]` |
| U-33 | Significance rule: merge clusters a test cannot separate, in the style of sc-SHC | U-32 | `results/rule_significance/` | the rule runs on both methods and reports the merged cluster count | Oct 21 | M3 | `[!]` set aside, confirmed in the instructor's Nov 11 letter |
| U-34 | Transfer comparison: give each method the resolution that scored best on the other datasets. It uses their labels, so it is reported apart from the label-free rules. Also score MICA's default on the Allen subset, outside the paper's benchmark | U-32 | `results/a3_transfer.csv` and `latex/tables/a3_transfer.tex`, both written by `scripts/a3_matched.py` | one held-out score per dataset per method | Nov 4 | M5 | `[x]` on the ten benchmark sets. The Allen part is set aside |
| U-35 | Rerun the silhouette rule in one shared embedding, over the same range of cluster counts for both methods | U-32 | `results/rule_silhouette_<dataset>/` | both methods scored in the same space over the same range of k | Oct 28 | M4 | `[x]` |
| U-36 | Label-free Leiden on the Allen 100,000 cell subset, so it becomes a third anchor | U-16 | `results/labelfree_allen_100k/` | Leiden scored under every rule on the Allen subset | Oct 28 | M4 | `[!]` set aside, confirmed in the instructor's Nov 11 letter |
| U-37 | Final comparison table across the ten benchmark sets: every rule with its repeats and costs, and no win-count criterion | U-32 to U-36 | `latex/tables/a3_summary.tex`, written by `scripts/a3_matched.py` and no longer used by the paper | one table, every rule, every dataset, with repeats | Nov 4 | M5 | `[x]` |
| U-38 | Optional checks if time allows: Leiden on the correlation neighbor graph, and a hub correction on the mutual information graph | U-19 | `results/rq2_swap/`, `results/rq2_hubness/` | both run or formally dropped at the Nov 4 meeting | Nov 11 | M6 | `[!]` deferred. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| U-39 | Separate MICA's mode from the dataset size: one fixed pool of 2,500 PBMC14K cells run through both of MICA's modes under the same rule | U-32 | `scripts/run_rule_mode_size.py`, `results/rule_mode_size_pbmc14k_n2500_seed0/` | both arms report a tie span on the same cells, so mode and size are no longer confounded | Nov 4 | M5 | `[x]` |
| U-40 | Matched candidate grids: rerun the stability comparison and the mode test with both methods offered the same cluster counts, one setting per count | U-32, U-39 | `src/scminer_clust/grids.py`, `results/rule_matched_*/` | both methods choose among the same cluster counts on all ten sets, and the mode test is repeated on them | Nov 4 | M5 | `[x]` |
| U-41 | Protocol v1 runner for the nine small datasets: one run at B=100 per seed, MICA, PCA plus Leiden and PCA plus k-means, every subsample partition saved, scored as the original protocol (first 25) and at 100 | U-40 | `scripts/run_protocol_small.py`, `results/v1/`, `docs/protocol_matched_v1.md` | seeds 0 to 9 on all nine, seeds 0 to 2 reproduce the saved results | Nov 13 | M7 | `[x]` tagged `matched-protocol-v1` (620f940), seeds 0 to 9 on all nine done Nov 13, R0 holds on all 54 folders of seeds 0 to 2 |
| U-42 | Protocol v1 on PBMC14K in graph mode, staged (full, mica, pca, score) | U-41 | `scripts/run_protocol_pbmc.py` | seeds 0 to 4 at B=100 | Nov 14 | M7 | `[x]` all five seeds done Nov 13 04:04 |
| U-43 | chooseR's own R code on the saved partitions (scorer S3), with the frequency cross-check | U-41 | `scripts/score_chooser_r.R`, `scripts/run_chooser_r.py`, `envs/chooser-r.yml` | original and matched designs scored for every run | Nov 14 | M7 | `[x]` every run scored, 6,709 of 6,709 cross-checked matrices identical |
| U-44 | Criteria and exploratory comparisons of protocol v1 | U-41 to U-43 | `scripts/a4_protocol_v1.py`, `results/a4_protocol_v1_numbers.json` | every criterion has a verdict | Nov 14 | M7 | `[x]` every criterion has its verdict (C4 holds, 4 of 5 ties). Exploratory comparisons E1 to E5k in the JSON |
| U-45 | Assignment 4 manuscript (Nov 16): reframed around label-free selection and the reliability of comparisons | U-44 | the LaTeX sections | submitted | Nov 16, moved to Nov 13 | M7 | `[x]` submitted Nov 13, tagged `a4-submitted` (1823992). `--tables` runs without a value since Nov 14. The hand-typed numbers in `docs/r7_number_check_a4.md` carry over to U-24 and U-48 |
| U-46 | Large-scale dataset (course requirement, at least 2 million cells): the full Allen atlas with textbook methods, MICA on a sample with assignment of the rest | U-16 | `results/large_scale/` | dimensions after preprocessing reported, one label-free comparison | Nov 30 | M8 | `[x]` Nov 19: PCA with k-means and with Leiden on all 2,341,350 cells (30,520 genes), MICA on the 100,000-cell sample with the rest assigned by nearest neighbours, checked against the pilot first. Code in `scripts/large_scale/`, results in `results/large_scale/`, Section VI-H of the paper |
| U-47 | The checks, split as the instructor asked: which run on unlabeled data and which need labels, a table of what each needs, detects and means, and one existing experiment (MICA on Pollen) showing an unreliable selection spotted without labels | U-44 | `latex/sections/07_discussion.tex`, a new table, numbers from `scripts/a4_protocol_v1.py` | every check states whether it needs labels, and the illustration's numbers are generated | Nov 26 | M8 | `[x]` table, Figure 1 and numbers done Nov 19. Buettner's check 6 added Nov 23. Every `L.*` number recomputed independently in R-7 on Nov 26 |
| U-48 | Turn the draft into a research paper organized around how candidate settings and label-free selection rules affect the reliability of comparisons: drop the course-report parts, add the datasets table and the large-scale section, move the hand-typed numbers into the generator | U-46, U-47 | the LaTeX sections | Laraib's proofread and Rhea's number check pass | Nov 30 | M8 | `[x]` submitted Nov 30 at `1b66831` with the title "Label-Free Selection and the Fragility of Single-Cell Clustering Rankings". First pass Nov 19, reviews applied Nov 19 and Nov 23 (`a8d2e64`), Rhea's R-7 flags Nov 27 (`b5677fc`), all of Rhea's notes Nov 28 to 29 (`02227d9`, `133da2c`, `4dbdfc6`). Laraib's proofread (L-8) never arrived |
| U-49 | Slides for the Dec 2 talk (30 minutes and questions, all three of us present), as the team's PowerPoint deck with speaker notes | U-48, R-6 | a shared deck, exported to PDF | timed read-through fits 30 minutes | Nov 30 | M9 | `[x]` talk given Dec 2 from the team's PowerPoint: 24 slides with speaker notes, Laraib and Rhea 1 to 15, Utshab 16 to 23. Utshab's slides were added Nov 30 by duplicating the deck's own slides (`scripts/tools/deck_add_utshab_slides.py`, figures from `scripts/tools/slide_figures.py`). The deck lives in Utshab's cloud storage, not in this repository. The earlier Claude Slides draft is superseded |
| U-50 | Final version of the paper and the Canvas package: the closest 2026 work cited and the gap sentence narrowed, the warning-sign wording corrected with the loss of each pick (P-13), a "Scope and fairness" paragraph (Kleinberg, the objective and criterion, matching counts not enough, equal subsamples not equal compute), an acknowledgment with an AI-use statement, a README section "Reproduce the main results", MICA pinned to 54fae81 in `setup_envs.sh` | U-48, P-3, P-13 | the LaTeX sections, `README.md`, tag `final-submitted` | Overleaf compiles, the numbers rebuild unchanged, Laraib and Rhea have checked it, submitted on Canvas | Dec 13 | M11 | `[x]` submitted on Canvas Dec 13. Tag `final-submitted` at `e3cc118` |

## Tasks: Laraib

| ID | Task | What to do | Output | Done when | Due | Milestone | Status |
|----|------|-----------|--------|-----------|-----|-----------|--------|
| L-1 | Dataset card: Zeisel | Fill the template: where the data comes from, how many cells and genes, what the labels mean, who made them, the license, and what preprocessing we applied | `docs/dataset_cards/zeisel.md` | every field filled, with links | Oct 7 | M1 | `[x]` |
| L-2 | Dataset card: PBMC14K | Same template. Note that labels come from sorting cells with antibodies, not from clustering | `docs/dataset_cards/PBMC14K.md` | every field filled | Oct 14 | M2 | `[x]` |
| L-3 | Dataset card: Allen brain atlas | Same template, plus the label levels (34 classes, 338 subclasses) and the license restriction | `docs/dataset_cards/allen_100k.md` | every field filled | Oct 21 | M3 | `[x]` |
| L-4 | Related work comparison table | Using the saved reviews in `docs/research/`, build a table of about 15 papers with columns: paper, year, venue, what it does, biggest data it handled, does it use mutual information, does it choose cluster count without labels, does it use a language model, how ours differs | `docs/related_work_table.md` | 15 rows, each with a link | Oct 28 | M4 | `[x]` Nov 2 |
| L-5 | Rewrite the introduction and closest work | Use L-4 so the paper's story matches the table | `latex/sections/02_introduction.tex`, `latex/sections/03_related.tex` | sections updated and compiling | Nov 11 | M5 | `[x]` |
| L-6 | Marker check | For each cluster name our system proposes, look the markers up in CellMarker 2.0 and PanglaoDB on their websites, and record whether they agree, with the link you used | `results/rq3_rag/marker_check.csv` | every proposed name checked | Nov 18 | M6 | `[!]` on hold, the annotation work is deferred |
| L-7 | Meeting minutes | Short notes after each Wednesday meeting: decisions, who owns what next | `docs/minutes/YYYY-MM-DD.md` | one file per meeting | weekly | every week | `[ ]` |
| L-8 | Proofread the paper | Check the writing rules we agreed on: no long dashes, no semicolons, plain words, consistent terms | the LaTeX sections | full read-through with fixes | Nov 28 | M8 | `[ ]` Also present motivation, related work and the datasets on Dec 2 |
| L-9 | Independent check of the discussion | For each claim in the Discussion section of the Assignment 3 report, check that it follows from the results and tables. Mark anything that overstates them or cannot be traced | the paper | every claim checked, problems listed | Nov 3 | M5 | `[~]` done on the old Overleaf draft, from before the matched runs. Repeat on the current text, cut to 7 pages on Nov 4 |
| L-10 | Check the final version | Clone or pull the repo, run the rebuild and the tests from the README, confirm `git status` stays clean, read the final PDF and list anything you could not explain | a short message to Utshab | the rebuild runs and every question is answered | Dec 12 | M11 | `[~]` Dec 12: feedback on the paper's framing sent with Rhea (a take-home sentence, less process detail in the main text, the Allen section, the counterintuitive results). Running the rebuild not reported |

## Tasks: Rhea

| ID | Task | What to do | Output | Done when | Due | Milestone | Status |
|----|------|-----------|--------|-----------|-----|-----------|--------|
| R-1 | Results summary | Utshab refreshes `docs/results_for_pivot.csv` after every run. It holds only the main comparison, one row per run (the full `docs/results_tracker.csv` has every kind of row and is not meant for this). Download it from GitHub, open it in Excel or Google Sheets, and build a one-page pivot: rows are dataset and gene_setting, columns are method, values are the average of ari. Keep the two inputs (authors' data and our preprocessing) apart, for example with a filter on the input column. Mark anything that looks odd and bring it to the meeting | `docs/author_data_results_summary.csv` and `docs/our_preprocessing_results_summary.csv` | every run in `docs/results_for_pivot.csv` appears in the summary, with odd results marked | Oct 21 | M3 | `[x]` odd results marked in a new anomaly column of both CSVs |
| R-2 | Turn results into paper tables | Take the result CSVs and format them as LaTeX tables with captions | `latex/tables/r2_*.tex`, made by `scripts/tools/make_paper_tables.py` | tables compile in the draft | Oct 21 | M3 | `[x]` both tables compile with the report preamble. Rerun the script when the summary CSVs change |
| R-3 | Keep this plan current | After each meeting, update statuses, the milestone table and the risk list | `WORKPLAN.md` | statuses match reality each week | weekly | every week | `[ ]` |
| R-4 | Rare population sheets | From the per-cluster counts, work out how many reference cell types survive clustering and which ones vanish, then summarize | `results/rq2_atlas/rare_summary.csv` | summary table with a short written finding | Nov 18 | M6 | `[!]` deferred with the full atlas run. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| R-5 | Annotation audit | For about 50 sampled annotations, use the rubric to mark whether the quoted text really supports the proposed name, yes or no, with a reason | `results/rq3_rag/audit.csv` | 50 rows scored | Nov 25 | M6 | `[!]` deferred with the annotation work. Not resumed before Nov 30, per the instructor's Nov 11 letter |
| R-6 | Slide outline | Draft 10 to 12 slides: problem, limitation, our questions, method, results, what we learned | `docs/slides_outline.md` | outline agreed in the meeting | Nov 25 | M9 | `[ ]` The deck (U-49) was drafted on Nov 23 without an outline. Decide at the next meeting whether R-6 is dropped. Rhea presents slides 7 to 10 (methods, the rule, the designs, the protocol) on Dec 2 |
| R-7 | Number consistency check | Every number in the text matches the tables, and every table is referenced somewhere. A first pass on the Assignment 3 report by Nov 3, the full pass on the final draft | the paper | one pass with corrections listed | Nov 3, Nov 13, then Nov 28 | M8 | `[x]` first pass done Nov 2, see `docs/r7_number_check.md`. Assignment 4 draft checked Nov 13, see `docs/r7_number_check_a4.md`. Full pass on the paper draft started Nov 26 at `a8d2e64`, on branch `rhea/r7-r9-r10-paper-draft`. Steps 1 to 6 done: source chain, values and an independent recomputation of 75 new numbers pass, and 17 wording flags in `docs/r7_number_check_paper.md`. All 17 applied by Utshab on Nov 27 (`b5677fc`) and the branch merged (PR #6) |
| R-8 | Update the progress file | After each meeting, refresh the milestone status table at the top of the progress log | `PROGRESS.md` | percentages match the task statuses | weekly | every week | `[ ]` |
| R-9 | Provenance table | For every result in the paper, record which design produced it (original, post hoc, matched, label-fixed, transfer or confirmatory), when that design was fixed and by which commit, whether git shows it was fixed before its results, and how many seeds it has. Add a row for each new experiment as it lands, and copy the finished table into the Overleaf appendix | `docs/provenance.csv`, then the table in Overleaf | every table and figure in the paper has a row, and the Overleaf table matches the CSV | Nov 28 | M8 | `[x]` first version Nov 11 from the repo at c3701d4, protocol v1 rows filled Nov 13. P-22 (label-free signs and Figure 1) and P-23 (Allen) added Nov 26. The CSV now matches the appendix table |
| R-10 | Seed coverage tracker | One row per comparison: seeds done, seeds wanted, what is still needed and why. Update it when runs land. Every comparison left below five seeds needs a one-line reason, which goes into the paper | `docs/seed_coverage.csv` | every comparison in the paper has a row, and every gap has a reason | Nov 28, then weekly | M8 | `[x]` first version Nov 11, protocol v1 seeds filled Nov 13. S-14 (Allen) added Nov 26, and S-12 (size test) marked dropped for Nov 30. Done Nov 27. Update when runs land |
| R-11 | Check the final version | Clone or pull the repo, run the rebuild and the tests from the README, confirm `git status` stays clean, read the final PDF and list anything you could not explain | a short message to Utshab | the rebuild runs and every question is answered | Dec 12 | M11 | `[~]` Dec 12: checked the December numbers against their sources (with Claude's help, spot-checked by hand) and rebuilt the six main results by hand from the saved picks in a spreadsheet, all matching. Suggested the contributions wording now in the paper. Running the scripted rebuild not reported |

## Tasks: publication (M10, after the course)

Added Dec 4 after the instructor's final letter, which offered to work with us toward a publication and suggested reusing computation to cut the cost of clustering and label-free selection at scale. Voluntary and separate from the course grade. The plan is `docs/publication_plan.md`. Revised the same evening after Dr. Liu's reply (one strong paper first, research question before experiments, datasets chosen for the question, check whether KDD in February is realistic): P-2, P-5 to P-8, P-10 and P-11 changed, P-12 and P-13 added, then revised after a six-lens review of the plan. The revision is a proposal until Utshab sends it and Dr. Liu answers.

| ID | Task | Owner | Output | Done when | Due | Status |
|----|------|-------|--------|-----------|-----|--------|
| P-1 | Confirm with Laraib and Rhea, send the reply to Dr. Liu | Utshab | email | sent | Dec 5 | `[x]` sent Dec 4 with Laraib and Rhea in copy, and Dr. Liu answered the same evening. On Dec 5 Utshab chose to settle the question with him by email, with no meeting |
| P-2 | Research plan for Dr. Liu: the question, what is known, how ours differs, datasets, and whether KDD in February is realistic | Utshab | `docs/publication_plan.md` and a second reply | sent to Dr. Liu with the second reply, after Laraib and Rhea answer the team note (by Dec 6) | Dec 7 | `[~]` revised Dec 4 after his reply and after a six-lens review (`wf_e7275d17-9f4`), not sent |
| P-3 | Budget: compare methods at equal and unequal selection budgets from the saved runs | Utshab | `scripts/publication/pilot_budget.py`, `results/publication/budget_*.csv` | table of rankings at each pairing of budgets, with seconds per subsample | Dec 12 | `[x]` Dec 4 |
| P-4 | Exact neighbor-list reuse on PBMC14K, then measure what distance reuse saves | Utshab | `scripts/publication/pilot_knn_reuse.py`, `results/publication/knn_reuse_pbmc14k.*` | coverage against the hypergeometric prediction, exactness check, time and memory, then the saving of the dense-matrix reuse | after the first paper | `[~]` the neighbor-list pilot done Dec 4. The distance-reuse saving waits with P-7 until the first paper is submitted |
| P-5 | Label-free warning signs for protocol v2: define them exactly (starting from the flags Yousef et al. 2026 already report), then write the test: what the signs must predict, the thresholds, the number of datasets from the power estimate, and what result counts as failure. Then draft the method section and check the confirmatory numbers | Rhea | signs, then the test text in the protocol v2 draft | signs defined Dec 18, test written Jan 8, method section drafted Jan 15, confirmatory numbers checked Jan 22 | Jan 22 | `[ ]` |
| P-6 | Related work for the first paper: Yousef et al. 2026, Su et al. 2026 (scBOA), Visser and Datta 2025, CLUBench, scCluBench, Wu and Wu 2020, Szmigiel et al. v2 (bioRxiv, could not be read online), then label-free model selection for clustering outside biology. Then protocol text with Rhea (Jan 8) and a first draft of the introduction and related work (Jan 15) | Laraib | a reading list in the style of `docs/reading_list_a4.md`, then text | every listed paper read and summarized, differences from ours stated | Dec 18 | `[ ]` |
| P-7 | Second question (reuse): reading on reusing work across subsamples and a cost profile of a MICA selection run. No main experiments until the first paper is submitted | Utshab | a short note | the question stated with what is known and what reuse could save | after the first paper | `[ ]` |
| P-8 | The first paper: NeurIPS 2027 Evaluations and Datasets (plan of record), or KDD 2027 second cycle if P-12 says go. Venue per Dr. Liu | all | the paper | if KDD: full draft to Dr. Liu Jan 29, abstract and final author list Feb 1 (Utshab), paper Feb 8. Otherwise submitted about May 2027 | about May 2027, or Feb 8 | `[ ]` |
| P-9 | Label granularity: fix the levels, then rescore the saved partitions on all seeds | Rhea (levels), Utshab (rescoring) | `docs/label_levels.md`, then `scripts/publication/rescore_levels.py` | levels confirmed by Rhea and committed before the rescoring script, full grid reported | after the question is agreed | `[~]` levels proposed Dec 4, Rhea's amendments in PR #7. On hold (Dec 14): no rescoring script until the question is agreed with Dr. Liu, after the Dec 18 summary (P-14) |
| P-10 | arXiv preprint of the course paper: the final course version (U-50) is the candidate, with the closest recent work cited and Dr. Liu acknowledged. His Dec 9 class post says guidance needs only an acknowledgment, so the Dec 5 offer of authorship is not repeated. He reviews the PDF before anything is posted | Utshab | the final PDF sent to him, then the preprint | PDF sent Dec 13 or 14 in place of the Dec 11 promise, posted only after his review, his agreement recorded in `PROGRESS.md` | Dec 14, then after his review | `[~]` PDF and note sent by Utshab (reported Dec 16). Waiting for his review, nothing is posted before it |
| P-11 | The first paper beyond single-cell: a harness for synthetic data (two-level mixtures, data with no clusters), CIFAR-100 (self-supervised encoder plus a second as a check) and Web of Science text, with random class draws per domain, each domain's count range, and HDBSCAN's `min_samples` and noise rule fixed in protocol v2. CPU only. Label-free pilots, then protocol v2 tagged before confirmatory runs | Utshab (code), Laraib and Rhea (protocol text) | harness, pilots, protocol v2 | pilots by Jan 8, protocol v2 tagged Jan 9, confirmatory runs done Jan 22 if KDD, later for NeurIPS | Jan 22 | `[ ]` |
| P-12 | Go or no-go on KDD in February, with Dr. Liu. Go only if all hold: he agrees to be an author and KDD's nominated reviewer, every method ran end to end on one image, one text and one synthetic dataset with times that fit ten days of runs at the number of draws the power estimate asks for, protocol v2 is complete, in the label-free pilots a pick moves with the grid, reading or budget and each sign fires on 10 to 90 percent of picks, and stated hours cover the work | all | a decision recorded in `PROGRESS.md` | decided | Jan 8 | `[ ]` |
| P-13 | Recheck of the course paper's warning signs: do they foretell a worse pick (loss against the best candidate in the same grid), not only a gap between the two readings? With a dataset bootstrap, a power estimate and a check that a ranking test built on the same variant as a sign is circular | Utshab | `scripts/publication/pilot_warning_signs.py`, `results/publication/warning_signs_v1.*` | reproduces the course paper's 189, 29, 0.471 and 0.088, then reports loss by sign, intervals and power | Dec 4 | `[x]` Dec 4 |
| P-14 | Brief written summary for Dr. Liu on his Dec 9 points: is the question already studied and why it matters, what our findings add to those of the closest work (findings, not methods), the scope in the light of Kleinberg's impossibility theorem, and how Laraib and Rhea take part in the computational work. No new experiments before it. Written by all three | all | a short document, then an email | sent to Dr. Liu, then a meeting to refine the question | Dec 18 | `[ ]` |

## Weekly schedule

| Week | Meeting | Milestone | Utshab | Laraib | Rhea |
|------|---------|-----------|--------|--------|------|
| Oct 1 to 7 | Oct 7 | M1 | U-1 to U-7 | L-1 | R-1 (start) |
| Oct 8 to 14 | Oct 14 | M2 | U-8 to U-11, U-25, U-26 | L-2 | R-1 |
| Oct 15 to 21 | Oct 21 | M3 | U-32, U-33 | L-3 | R-1, R-2 |
| Oct 22 to 28 | Oct 28 | M4 | U-35, U-36 | L-4 | R-2 |
| Oct 29 to Nov 4 | Nov 4 | M5 | U-34, U-37 | L-4 | weekly tasks only |
| Nov 5 to 11 | Nov 11 | M6 | Extras dropped. Instructor feedback received Nov 11 | L-5 | R-3, R-8, R-9 and R-10 started |
| Nov 12 to 13 | (submitted Fri Nov 13) | M7 | U-41 to U-45 | L-5 done, check of the draft | R-7 on the draft |
| Nov 14 to 25 | Nov 18, Nov 25 | M8 | Utshab at a conference Nov 14 to 19. Then the Nov 17 recommendations, U-46, U-24 starts | to agree at the Nov 18 meeting | R-6, R-9 and R-10 kept current |
| Nov 26 to 30 | (draft due Nov 30) | M8 | U-24, U-46 | L-8 by Nov 28 | R-7 full pass by Nov 28, R-9 table into Overleaf |
| Dec 1 to 9 | Dec 2, Dec 9 | M9 | Presentations | Presentations | Slides from R-6 |

Every week, starting Oct 7: Laraib takes the meeting notes (L-7), and after the meeting Rhea updates the statuses in this file (R-3) and the table at the top of `PROGRESS.md` (R-8). Utshab will show how to edit a file on GitHub at the Oct 7 meeting.

Standing meeting agenda: read the progress log, update statuses here, clear anything blocked, agree the next week's three headline tasks.

## How we hand work over

- Utshab pushes results as `results/<experiment>/metrics.csv` plus any figures, and adds a one-line note in `PROGRESS.md` saying what the run was.
- Laraib and Rhea read those files on GitHub. Nobody else needs to run code or log into the workstation.
- For spreadsheet work, download the CSV, work in Excel or Google Sheets, then send the file back and Utshab commits it, or edit directly on GitHub if you are comfortable with that.
- If a file you need is missing or confusing, say so in the meeting or message Utshab. Do not rebuild numbers by hand.
- Writing happens in Overleaf. The LaTeX files in `latex/sections/` are the same ones, one file per section, so two people can edit different sections without clashing.
- Overleaf does not sync with GitHub, and `latex/` is the only copy of the paper in the repo. Utshab uploads the files that `scripts/tools/overleaf_package.py --since <commit>` lists, straight from `latex/`, and notes the commit under Where we stand in `PROGRESS.md`. Edits made on Overleaf come back the other way: download the project outside the repo, run the script with `--overleaf "<download>/3. Project Revision and Further Results"`, merge into `latex/` and delete the download. Edit in one place at a time and say in the chat when a copy has been made.

## Where things live

```
scminer-clustering/
  WORKPLAN.md          this file
  PROGRESS.md          what has actually been done
  latex/               the paper, one file per section under latex/sections/
  src/scminer_clust/   our code
  README.md            start here: what the project found, where things are, how to rebuild
  scripts/             the scripts behind the current paper, with large_scale/ for the Allen run and setup/, assignment2/, graph/ and tools/ for the rest (see scripts/README.md)
  results/<run>/       metrics.csv and params.json for one run (results/README.md explains the names)
  results/v1/          protocol v1, the Assignment 4 runs
  docs/results_for_pivot.csv  the main comparison, one row per run (for R-1)
  docs/results_tracker.csv    every row from every experiment
  docs/provenance.csv  which design each result came from, when it was fixed, its seeds (R-9)
  docs/seed_coverage.csv  seeds done and still needed per comparison (R-10)
  docs/allen_pilot.md  atlas pilot: time, memory, what 2.3 million cells would cost
  docs/dataset_cards/  one page per dataset
  docs/research/       the literature reviews we did before the proposal
  docs/minutes/        meeting notes
  data -> /media/20TB/shared/sides_data/43.scMINER-Clustering  (not in git)
```

Datasets never go into git. They live on the shared 20 TB disk, and the repo only holds code, settings, small result tables and figures.

## Risks and what we do about them

| Risk | Sign it is happening | What we do |
|------|----------------------|------------|
| Both GPUs busy with other projects | No free memory when a run is due | Develop and test on the processor, run GPU jobs overnight, and ask before starting a long one |
| The authors' MICA code will not install | Install errors keep coming back | Call their distance functions straight from the source checkout, which is all we need to prove our version matches |
| PBMC14K matrix is hard to rebuild | Cell barcodes do not line up with the label file | Use the authors' preprocessed copy or a published subset of the same data |
| The brain atlas is too big or too slow to download | Download runs for days, or the disk fills | Use one or two brain regions as a smaller version, or switch to the Cao 2020 atlas, which is one file |
| Network inference is too slow for every cluster | A single cluster takes hours | Restrict it to one branch of the label hierarchy, or group cells first, which is what the authors do |
| The language model will not fit while the GPUs are busy | Out of memory on load | Run it at night, or use a smaller model for the pilot |
| Someone publishes our retrieval idea first | A new preprint appears | Our main contribution stays the scaling and the evaluation, which are separate findings |
| Shared disk fills up | Less than 200 GB free | Delete intermediate files after each conversion and keep only what we need |
| A teammate gets busy | A task slips two weeks | Tasks are weekly sized and independent, so they can be swapped or dropped without blocking the runs |
| The large-scale dataset is not ready for the Nov 30 draft | U-46 has not started by Nov 20, with Utshab away Nov 14 to 19 | Run PCA with k-means and with Leiden on all cells first, then MICA on a sample, as the Assignment 4 plan says |

## Decisions so far

| Date | Decision | Why |
|------|----------|-----|
| Sep 15 | Chose scMINER as the paper to extend | Mutual information clustering plus regulatory drivers suits both the course and our interest in retrieval |
| Sep 16 | Everything in Python, no R | Nobody on the team writes R, and the clustering and network tools are already Python |
| Sep 16 | Datasets: PBMC14K, Allen brain atlas, Zeisel | They match the three size regimes the course requires and all have labels |
| Sep 23 | Proposal reorganized around three research questions | The instructor asked for a problem to limitation to question to method line of reasoning |
| Oct 1 | Work order: reproduce, then RQ1, then RQ2, then RQ3 | The cheap processor-only results come first, so we have findings even if the big runs slip |
| Oct 1 | Data lives on the shared 20 TB disk | Keeps the home disk free |
| Oct 1 | Ask before long GPU runs | The GPUs are shared with other projects |
| Oct 1 | Filtering at 4 deviations on a log scale | Matches the paper's cell counts: 13,646 against 13,605 on PBMC14K |
| Oct 1 | Baselines and MICA both picked with the paper's rule | So the reproduction compares like with like. The label-free rule is added separately for RQ1 |
| Oct 2 | Test MICA on 2,000 genes too, and add three more benchmark sets | Leiden on all genes beat MICA on two datasets, and we need to know whether the genes or the method explain it before claiming anything |
| Oct 2 | Keep every labelled cell for Usoskin, Kolodziejczyk and Klein | The paper's cell counts for these sets equal every labelled cell, so the authors dropped none |
| Oct 2 | Leiden resolution swept in steps of 0.01, as in the authors' code | The paper's text says 0.1, but that grid often cannot produce the true number of clusters |
| Oct 2 | Report MICA as three seeded k-means draws on its own embedding | MICA's default is one unseeded draw, while the baselines report three seeds |
| Oct 2 | Treat Kolodziejczyk as not reproduced from the released files | MICA gets 0.727 on the authors' released input, as does their own notebook. Their 1.0 came from an input they did not release |
| Oct 3 | Read each of the authors' inputs at its own log base | Pollen and Buettner are log10, Chung and Usoskin natural log, the rest log2. Reading all of them as log2 picked the wrong seurat and seurat_v3 genes |
| Oct 3 | Rerun MICA's final k-means with 100 restarts | The published scores match the best k-means fit, and one run often misses it by a lot (Usoskin 0.66 against 0.89) |
| Oct 3 | Call the label-free comparison inconclusive for now | Which method wins flips with the k range and with the embedding used for the silhouette |
| Oct 3 | Drop the landmark proof of exact neighbor lists | Mutual information distances bunch together, so the bounds prove under 10 percent of lists exact |
| Oct 14 | Narrow the project to the label-free question, after the instructor's feedback | Reproduction, scaling, label-free choice and the annotation study were four projects at once. Scaling and annotation now follow the main question |
| Oct 14 | Judge the fast neighbor graph by MICA's own later steps, not by Leiden on the raw graph | Leiden on the raw graph scores 0.64 on PBMC14K against MICA's 0.85, so it is a poor stand-in |
| Oct 14 | Fix a win criterion before the runs | Without one, picking the rule after seeing the scores would repeat the selection bias we are testing for |
| Oct 14 | Move the full 2.3 million cell run to a stretch goal | The pilot projects 7 to 8 days and about 3.2 TB of memory, against our 754 GB |
| Oct 3 | Fast neighbor search proposes candidates by correlation over all genes, then scores them exactly | 50 principal components miss most of MICA's neighbors on PBMC14K (33% found), correlation finds 97% with 800 candidates |
| Oct 3 | Judge a fast graph by MICA's own later steps, not only by neighbor recall | Graphs that miss many exact neighbors can cluster as well or better, because MICA's graph has strong hub cells |
| Oct 28 | Assignment 3 was not submitted on Oct 28. The deadline moved to Nov 4 | Announced on Oct 28. The week goes first to what the report itself says is weakest, before new tasks |
| Nov 4 | Cut the Assignment 3 body to 7 pages and keep the long version at commit 4c6839c for the Nov 18 draft | The assignment asks for about 5 to 7 pages excluding references and appendix. The body had reached about 11.6, and the limit had never been written into this plan or PROGRESS |
| Nov 11 | Confirm the matched results with protocol v1, fixed and tagged (`matched-protocol-v1`) before seeds 3 to 9 | Jian accepted the matched design as exploratory and asked for independent runs under a protocol fixed in advance, at least five seeds, a check against chooseR's own code and a PCA plus k-means baseline. A teammate pointed out that the old design commits hold their results too |
| Nov 11 | Keep `latex/` in the repo | The report scripts write the tables, figures and numbers there, so the paper stays next to the code that produced it. (The first reason given, that Overleaf pulls from GitHub, was wrong: on Nov 13 it turned out Overleaf cannot sync with GitHub for us, so files move by hand with `scripts/tools/overleaf_package.py`) |
| Nov 11 | The significance rule, the 2,000-gene runs and the label-free Allen runs stay set aside, and no deferred extension is resumed before Nov 30 | Instructor's letter of Nov 11. He prefers one question answered thoroughly |
