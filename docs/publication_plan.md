# Research plan (for discussion with Dr. Liu)

Revised Dec 4, 2026, after Dr. Liu's reply, by Utshab for Laraib, Rhea and Dr. Liu. Everything below
is a proposal for discussion. It follows his advice: settle the research question before more
experiments, choose datasets that fit it, finish one strong paper before a second, and check whether
KDD in February is realistic.

## In short

- **One paper first.** When a label-free rule picks each clustering method's setting, can signals
  computed without labels flag the picks that are poor, and so the comparisons not to trust? Along the
  way we measure how often the ranking of the methods changes.
- **The two papers we mentioned are two different questions.** The second, on reusing computation, is
  much less mature. It waits until the first is submitted.
- **The NeurIPS 2027 Evaluations and Datasets track in May is the plan.** KDD in February is possible
  but unlikely. The work up to January 8 is the same for both, so we keep to KDD's dates until then and
  decide with Dr. Liu, against the conditions below.

## The question

When a label-free rule picks each clustering method's setting, can signals computed without labels
tell in advance which picks are poor at every label level, and so which comparisons of methods not to
trust? To frame it, we first measure how often the ranking of the methods changes under defensible
changes to the selection protocol.

The protocol is three choices: which cluster counts each method's settings can reach, how the rule's
scores are read (the finest stable count or the plain maximum, in the course paper's terms), and how
many subsamples the rule gets. A change is defensible if it is one of the variants we declare in
advance, each a choice an analyst could make without labels. The level of the reference labels is not
part of the protocol, since the rule never sees labels. It enters only the scoring, so that a coarse
pick that fits a coarse level does not count as poor, and we report every level.

**Why it matters.** Clustering is mostly used where there are no labels, so in practice a rule picks the
setting. Benchmarks instead tune with labels or run defaults, and a method paper reports one protocol. A
claim such as "A clusters better than B" may then hold only under that protocol, and a reader cannot
tell.

## What is known

- **Tuning changes rankings** (Melis et al. 2018, Lucic et al. 2018, Dodge et al. 2019, Bouthillier et
  al. 2021). In clustering, the winner depends on how many tuning trials each method gets (Mishra et al.
  2022), and tuning against labels reversed a ranking on a synthetic dataset built to favor one method
  (Ullmann et al. 2023). Large recent benchmarks tune with labels or keep defaults (CLUBench, Xiao et
  al. 2026, and scCluBench, Xu et al. 2026).
- **Label-free selection is mostly judged as a tool.** Studies of validity indices rank the indices
  (Arbelaitz et al. 2013, Simpson et al. 2026). AutoML and meta-learned selectors (Poulakis et al. 2024,
  Singh et al. 2024), consensus ranking (Ohl and Lindsten 2025) and modularity for graph clustering
  (Leeney and McConville 2024) check their picks against labels. None asks how the selection protocol
  changes a comparison of methods across datasets. A partition can be stable without being right
  (Ben-David, von Luxburg and Pal 2006), and instability depends on the number of clusters itself
  (Haslbeck and Wulff 2020).
- **Single-cell studies come closest.** Label-free selection can change which method wins (Raimundo et
  al. 2020, with the true count given, and Visser and Datta 2025). Yousef et al. (Life Science Alliance
  2026) choose one count per dataset by reproducibility across embeddings, with Louvain alone, set aside
  counts a configuration cannot reach, and rank seven configurations at that shared count. Their rule
  never picks each method's own setting. With each pick they report every count within 0.01 of the best,
  the smallest such count beside the largest, and a flag when the pick sits at the top of the sweep. Su
  et al. (scBOA, Nature Communications 2026) compare a Bayesian optimizer with 14 other strategies on
  Leiden, ten of them label-free selectors including chooseR, and find that rankings change with the
  dataset, the metric and the label level. scICE (Kim et al. 2025) keeps only the counts whose labels
  agree across repeated runs. Hierarchy-aware scores narrow the gaps between methods (Wu and Wu 2020).
- **Guidelines.** Van Mechelen et al. (2023) ask for equally fair tuning and a report of every value
  tried.

**How ours differs.** Yousef et al. compare configurations at one shared count and report flags like
ours without testing them. Su et al. compare selection rules. We hold one rule fixed, let it pick each
method's setting from the counts all methods can reach, and test, under a protocol fixed in advance,
whether label-free signs predict a poor pick. We think this is new: we found no study that tests it,
and Laraib's reading by Dec 18 will confirm or correct that. Studies of indices and selectors do score
label-free choices against labels, so what is new is the signs and the test, not the idea of checking
against labels. The measurement of ranking changes on its own extends known results.

## What we hope to add

1. **A measurement**, under a protocol fixed in advance (protocol v2, after the course paper's v1) and
   in three domains, of how often each declared protocol change flips the ranking of methods.
2. **A test of label-free warning signs**, the main new part. The course paper's support is modest and
   was found after the fact (`scripts/publication/pilot_warning_signs.py`). In its 189 matched runs on
   small single-cell datasets, under chooseR's reading, picks at the smallest count offered lost 0.29 in
   ARI against the best candidate in the same grid, against 0.15 for the others. Disagreeing readings
   did not flag a worse chooseR pick (0.18 either way), only a worse plain-maximum pick (0.62 against
   0.25), and 23 of the 29 disagreements were MICA's. The test we would fix in protocol v2:
   - Signs, per pick and without labels: half the candidates within 0.01 of the best score, readings 5
     or more counts apart, or a pick at the smallest or largest count the method can reach.
   - Outcome: the pick's loss, the ARI of the best candidate in its grid minus the pick's. A pick is poor
     if its loss is at least 0.2 at every declared label level.
   - Prediction: in each new domain, flagged picks are poor more often, with an area under the ROC curve
     of at least 0.6 and a 95 percent interval above 0.5 when whole datasets are resampled. Failure: the
     interval reaches 0.5 in any new domain. An area below 0.6 with the interval above 0.5 is weak
     support. Protocol v2 names the readings that enter. We report the result either way.
   - Power: the course data would not pass this bar. Resampling their nine datasets gives any sign an
     area of 0.63 (interval 0.44 to 0.81) under chooseR's reading and 0.71 (0.57 to 0.87) under the plain
     maximum, and the floor sign carries most of it. If the true area were 0.63, an interval above 0.5
     would need about 40 independent datasets per domain for 80 percent power (0.28 with nine). Draws
     from one source share classes and an encoder, so protocol v2 sets the number of draws from this and
     says how the interval allows for shared classes. The pilot was scored at one label level, so we
     rescore it at every level once the levels are confirmed.
   - Controls: on data with no clusters at least 90 percent of picks are flagged, and on well-separated
     mixtures with one level, whose true count every method can reach, at most 10 percent. On two-level
     mixtures both levels can be stable and the readings are expected to disagree, so there we report
     how often each sign fires, with no bar.
   - Rankings, a secondary test: a sign must not be scored against the variant it is built from. In the
     course runs, comparisons that include a method whose readings disagree changed winner between the
     readings in 70 percent of cases, against 24 percent for the rest, by construction. So disagreeing
     readings are scored only against changes of grid and budget, and a pick at the edge only against
     changes of reading and budget. Comparisons with a flagged pick should change winner at least twice
     as often as the rest, with a 95 percent interval for that ratio above 1.
   These thresholds are a first proposal for Dr. Liu to challenge. Nobody scores a pick from the new
   domains against labels until protocol v2 is tagged.
3. **A short formal account**, with Dr. Liu, of when two methods that reach different sets of counts get
   their order reversed by a stability rule. Haslbeck and Wulff already show that instability depends on
   the count, so ours must say something about comparing two methods. If it is not ready, it stays out.
4. **A protocol for comparing clustering methods without labels.** It builds on Van Mechelen et al. and
   on Su et al., who ask that the search space and budget be reported. What we add is matching the
   counts each method can reach, and reporting every reading and every label level.

## Datasets, chosen for the question

A dataset must come from a field where clustering is used without labels, have reference labels at two
or more levels, let the methods reach different sets of counts, and have enough points to subsample.
- **Synthetic data**: Gaussian mixtures with one level and with two, at varied separation, and data
  with no clusters. The truth is known and we set how ambiguous it is.
- **Images**: CIFAR-100 (100 classes in 20 superclasses), embedded by a self-supervised encoder not
  trained with labels, with a second encoder as a check, both fixed before the pilots.
- **Text**: Web of Science abstracts (134 fields in 7 areas, both from the source), with a sentence
  encoder fixed before the pilots. 20 Newsgroups is a fallback, since several groups overlap and its six
  areas are informal.
- In the new domains, random draws of classes (for example 5 superclasses and their 25 classes), fixed
  by seed, give the many datasets the test needs (about 40 per domain, from the power estimate above).
  Protocol v2 also sets each domain's range of counts. The current code stops at 20.
- **Single-cell**: the course paper's ten labeled datasets, where we found that the protocol can change
  which method wins. Usoskin and Zeisel have label levels from their authors. The coarser PBMC14K levels
  and Zeisel's two coarsest (3 and 2 groups, declared after a first look at the data) are our grouping
  of the authors' cell types by the Cell Ontology, so someone who knows the biology should check them
  (`docs/label_levels.md`). The Allen atlas joins only if the rule, which has never run on it, can run
  there in time. The other domains need no biology.
- **Methods**: k-means or a Gaussian mixture (count set directly), Leiden on a nearest-neighbor graph
  (resolution), and HDBSCAN (minimum cluster size, with `min_samples` and noise handling fixed in
  protocol v2). MICA stays on single-cell data.

**Code and compute.** About 300 of the 1,476 lines in `src/scminer_clust` carry over as they are (the
stability score, its readings and the count matching). The new domains need a small harness, a few
hundred lines with tests, and encoder libraries our environment lacks. Compute may be the limit.
Embedding takes under an hour of CPU per source, but selection grows with the number of draws. On
PBMC14K, Leiden and k-means together took 83 s per subsample with 8 threads, so at that size 40 draws
per domain with seven seeds and 100 subsamples could take from about two days to two weeks on 64 cores
for images and text. Everything runs on CPU, since the GPUs are shared, and protocol v2 sets the draws
and seeds from the times measured by January 8.

## What KDD in February would take

**Facts** (official pages, Dec 4). KDD 2027 has not posted its February dates. In 2026 the second cycle
had abstracts Feb 1, papers Feb 8, rebuttal from Apr 4 and decisions May 16, with 8 pages plus
references and an appendix. The KDD 2027 research call fixes the author list at the abstract deadline
(the datasets and benchmarks call at the paper deadline), so we would fix it by the abstract. Each
submission must nominate at least one author with three or more papers at KDD or related conferences as
a reviewer, and only if none qualifies its best-qualified author. None of us students qualifies, so Dr.
Liu, as a coauthor, would be the nominee, with the reviewing load that brings. KDD forbids review
elsewhere at the same time, and in 2026 it decided after the NeurIPS deadline (May 6). So a February KDD
paper could go to NeurIPS that May only if withdrawn when the reviews arrive in early April, and a paper
rejected or withdrawn after its reviews waits a year to return to KDD.

**Work and dates** (KDD dates as in 2026). Utshab writes all the code and runs everything.

| By | What | Who |
|---|---|---|
| Dec 18 | Question and claims agreed with Dr. Liu. Closest work read and differences written down. Label levels confirmed. Warning signs defined. Hours estimated | Laraib (reading), Rhea (levels, signs), all with Dr. Liu |
| Jan 8 | Embeddings computed once on CPU. Harness run end to end on one image, one text and one synthetic dataset, label-free outputs only. Run times measured. Protocol v2 complete | Utshab (code), Rhea and Laraib (protocol text) |
| Jan 8 | Go or no-go | all, with Dr. Liu |
| Jan 9 | Protocol v2 tagged, confirmatory runs start | Utshab |
| Jan 15 | Introduction, related work and method drafted | Laraib, Rhea |
| Jan 22 | Runs, label-level rescoring and the test done, numbers checked | Utshab (runs), Rhea (checks) |
| Jan 29 | Full draft to Dr. Liu | all |
| Feb 1 | Abstract and final author list in | Utshab |
| Feb 8 | Paper submitted | all |

**Go only if all of these hold on January 8.**
1. Dr. Liu has agreed to be an author and KDD's nominated reviewer.
2. Every method has run end to end on one image, one text and one synthetic dataset, and the measured
   times fit all confirmatory runs, at the number of draws the power estimate asks for, into ten days.
3. Protocol v2 is complete: datasets, encoders, methods, grids, readings, budgets, seeds, the signs,
   the outcome they must predict, and what counts as success and failure.
4. In the label-free pilots, the pick of at least one method moves with the grid, the reading or the
   budget on each new kind of data, and each sign fires on 10 to 90 percent of picks. A sign that fires
   almost never or almost always cannot be tested.
5. Each of us has stated weekly hours until February 8, and together they cover the table.

If any one fails, the paper goes to NeurIPS in May.

**Our view.** We plan for NeurIPS in May and keep KDD as an option. After January 8 there would be two
weeks for the runs and about two and a half for writing, as the spring term starts, and the runs the
test needs may take longer than two weeks. That would repeat the course paper's weakness, criteria
written close to the data, and leave no time to rewrite the paper around a negative result.
We think a go is unlikely and would welcome Dr. Liu's view. The extra months would go to the formal
account and a held-out domain.

## Where Dr. Liu's help matters most

The question and the claims, the design of protocol v2 and of the test (thresholds, power, how to
resample draws that share classes), and the formal account.

## Questions for Dr. Liu

1. Is the question sharp enough? Should the test of the warning signs lead the paper?
2. If KDD, we lean toward the datasets and benchmarks track (single-blind, and it asks for evaluation
   methods), since we offer an evaluation method, not a new algorithm. Do you agree?
3. As a coauthor you would be the author KDD expects us to nominate as a reviewer. If you would rather
   not take that on, we would aim for NeurIPS. Is it acceptable to you?
4. Is a go or no-go on January 8, against these conditions, the right way to decide?

## Background

**The second question, on reuse.** Can stability-based selection reuse computation across subsamples,
stay exact and scale to atlas size? That needs an algorithm, a proof that it matches the direct
computation, and scaling experiments. Our pilot below shows exact reuse works for neighbor lists, but in
MICA node2vec and Louvain take most of the time, so we do not know yet whether reuse is a contribution
of its own. Utshab will read the prior work and profile the cost on the side.

**arXiv.** We would post the paper as submitted, with no new results. The revision cites the closest
work we had missed (Yousef et al., Su et al., CLUBench, scCluBench, Wu and Wu) and says how ours
differs. It narrows one related-work sentence that Yousef et al. make too broad: they do rank
configurations under a label-free rule, though only within each dataset. It also rewords the course
note under the title and adds Dr. Liu as an author, if he agrees. He gets the revised PDF first, by Dec
11.

**Pilots so far** (Dec 4, from saved runs, no new clustering).
- *Budget* (`scripts/publication/pilot_budget.py`). On PBMC14K, 25 MICA subsamples (2.4 h) take about
  as long as 100 of Leiden and k-means together (2.3 h, timed jointly). On the nine small datasets,
  matched, plain maximum, MICA minus Leiden is -0.002 at 25 subsamples each, 0.058 at 100 each, and
  0.024 or 0.032 with unequal budgets. On PBMC14K it stays a tie (0.395 against 0.397) at every pairing.
- *Exact neighbor-list reuse* (`scripts/publication/pilot_knn_reuse.py`). A subsample cell's 79 nearest
  neighbors are the 79 closest survivors of its full-data list of K whenever at least 79 survive and no
  distances tie at position K. Across 500 PBMC14K subsamples the share of such cells matches the
  hypergeometric prediction (0.9992 at K = 116, 1.0 at K = 160). On 10 of them no neighbor set differs
  from the dense computation. Per subsample it takes 0.013 s against 0.82 s, and the K = 116 lists need
  19 MB against 1.48 GB for the dense matrix.
- *Label granularity.* On one PBMC14K run, Leiden's 4-cluster pick scores ARI 0.397 against the 7 sorted
  populations and 0.992 against the four lineages (monocytes, B, NK, T). The lineages themselves score
  only 0.403 against the 7 populations, so the pick is almost exactly the lineage partition. This look
  came before the levels were fixed and is exploratory.

**Caveats we will state.** A coarser reference always flatters coarser picks, so levels are fixed in
advance and all are reported, and the stability score's own bias toward small counts is a competing
explanation. The warning signs can only say that a choice is not determined, never that it is right.
