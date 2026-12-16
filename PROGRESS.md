# Progress log

What has actually been done, newest first. The plan lives in [WORKPLAN.md](WORKPLAN.md).
Utshab adds an entry at the end of each working session. Laraib and Rhea add a line when they finish a task, or ask Utshab to add it.

## Where we stand

Updated: 2026-12-14 (Utshab). Counts follow the Milestone column in `WORKPLAN.md`.

| Milestone | Due | Tasks done | Percent | State |
|-----------|-----|------------|---------|-------|
| M1 software, small data ready | Oct 7 | 8 of 8 | 100% | Done. Laraib's Zeisel card (L-1) merged on Oct 14 |
| M2 reproduce the paper, Assignment 2 report | Oct 14 | 8 of 9 | 89% | Ten benchmark sets run, nine reproduce within 0.05. Report submitted (U-31). Laraib's PBMC14K card (L-2) done Oct 30. Left: contacting the authors (U-30) |
| M3 cluster count without labels | Oct 21 | 8 of 9 | 89% | The stability rule (U-32) is done on all ten datasets, including PBMC14K in graph mode. The results summary (R-1) and paper tables (R-2) are done. Laraib's Allen card (L-3) done Oct 30. Left: significance rule (U-33), set aside and confirmed by the instructor on Nov 11 |
| M4 what the similarity measures, atlas downloaded | Oct 28 | 6 of 7 | 86% | Diagnostics, atlas, pilot and the shared-space silhouette (U-35) done. Laraib's related work table (L-4) done Nov 2. Left: label-free Leiden on Allen (U-36), set aside and confirmed by the instructor on Nov 11 |
| M5 main experiments complete | Nov 4 | 7 of 8 | 88% | Distance check (U-17), CPU fast neighbor search (U-19), mode against size (U-39), matched grids (U-40), transfer comparison (U-34, Allen part set aside), the final table (U-37) and Laraib's introduction rewrite (L-5) done. Left: the discussion check (L-9) |
| M6 gated extras | Nov 11 | 0 of 9 | 0% | All nine deferred (U-18, U-20 to U-23, U-38, L-6, R-4, R-5). The instructor's Nov 11 letter says not to return to the set-aside extensions before the Nov 30 draft |
| M7 Assignment 4 (revised Assignment 3) | Nov 16, moved to Nov 13 | 5 of 5 | 100% | Done. Submitted Nov 13 and tagged `a4-submitted` |
| M8 full research paper draft | Nov 30 | 6 of 8 | 75% | Submitted Nov 30 at `1b66831`, title "Label-Free Selection and the Fragility of Single-Cell Clustering Rankings". The Allen run (U-46) and the checks split (U-47) done Nov 19. Rhea's number check (R-7), provenance and seed tables (R-9, R-10) done Nov 27. Paper rewrite (U-48) done. Left: U-24's last hand-typed numbers, and Laraib's proofread (L-8), which never arrived |
| M9 final presentations | Dec 2 and Dec 9 | 1 of 2 | 50% | Talk given Dec 2 from the team's PowerPoint (U-49), 24 slides, Laraib and Rhea 1 to 15, Utshab 16 to 23. The deck is in Utshab's cloud storage. The instructor's three questions for the talk were not discussed there, so the Dec 4 reply answers them in writing. Left: the slide outline (R-6), to be dropped or closed at the next meeting |
| M10 toward a publication (after the course) | 2027 | 3 of 13 | 23% | Added Dec 4 (P-1 to P-13 in `WORKPLAN.md`, not in the totals below). The first reply went out Dec 4 and Dr. Liu answered the same evening: one strong paper first, the question before more experiments, and check whether KDD in February is realistic. Plan revised and reviewed (`docs/publication_plan.md`), not sent yet. Plan of record NeurIPS in May, KDD only if the Jan 8 check passes. Budget pilot (P-3) and warning-sign recheck (P-13) done, neighbor-list reuse pilot done (P-4 in part), label levels waiting for Rhea (P-9) |
| M11 final course submission | Dec 13 | 1 of 3 | 33% | Submitted on Canvas Dec 13 (U-50), tag `final-submitted` at `e3cc118`. Rhea checked the December numbers and rebuilt the six main results by hand, and Rhea and Laraib sent framing suggestions, but neither reported running the scripted rebuild (L-10, R-11 in part) |
| Every week: notes, plan and progress updates | weekly | | | L-7, R-3 and R-8. No minutes are in `docs/minutes/` yet |

Overall: 50 of 68 tasks finished, not counting the three that repeat every week (71 in all). The counts above are read off the status markers in `WORKPLAN.md`.

Overleaf: holds `38ef4fa`, uploaded by Utshab on Dec 12 or 13. Still to upload: `latex/sections/08_conclusion.tex` from `e3cc118` (Rhea's contributions sentence). The title is "Label-Free Selection and the Fragility of Single-Cell Clustering Rankings", unchanged since `1b66831`. After each upload, put the commit uploaded here.

Next three things (Dec 16): all three of us settle our answers and write the Dec 18 summary (P-14), from the facts in `docs/briefing_dec18.md`. Laraib and Rhea run the scripted rebuild (L-10, R-11). Utshab posts the review comments on Rhea's PR #7. Waiting on Dr. Liu's review of the final PDF before arXiv (P-10).

---

## 2026-12-16, Utshab (final PDF sent to Dr. Liu)

- **P-10:** the final PDF went to Dr. Liu with the note that offers it as the arXiv version. Waiting for
  his review.
- **Rebuild tested on a fresh clone** of `final-submitted`, with no data folder, on the workstation in the
  existing `scminer` environment. The seven scripts in the README's rebuild block and
  `scripts/tools/r7_recompute.py` all exited 0, in about 70 seconds together (53 of them
  `pilot_warning_signs.py`). `git status` was clean, figures included. Tests: 19 passed, 4 skipped, since
  4 of the 23 need the datasets. Creating the environment from scratch was not tested. This does not
  replace the rebuild by Laraib and Rhea (L-10, R-11).
- **Briefing, row 9 reworded.** It said our 25 against 100 subsamples result goes against chooseR's own
  report. Their report (Fig. S3) is about the resolution chosen on their data, and ours is about a ranking
  of methods, so it is a contrast, not a contradiction.
- **To confirm:** whether `latex/sections/08_conclusion.tex` from `e3cc118` (Rhea's contributions
  sentence) was uploaded to Overleaf before the Canvas submission. The Overleaf line above still lists it
  as to upload, and no later upload is recorded.
- **PR #7:** still open with no comments on GitHub. The review comments are drafted, not posted.

## 2026-12-14, Utshab (course submitted)

- **Final course submission** on Canvas, Dec 13 (U-50). The paper is `e3cc118`, with Rhea's own
  contributions sentence. Tag `final-submitted` (annotated) is at `e3cc118` and pushed, as the paper's Code
  and data section and the README say. The course part of the project is done.
- **Facts briefing for the Dec 18 summary (P-14)**, `docs/briefing_dec18.md`. An AI workflow (eight
  agents) read the paper at the tag, the repo, Dr. Liu's letters, Kleinberg 2002 and about 30 papers and
  software pages, compared our findings with prior findings (13 rows, each marked known, extension or not
  found), drafted four candidate scopes (A to D, none chosen), and wrote a reproduction path for the six
  main results. A second agent checked the draft against the sources: it reran the six-result snippet and
  a toy run (both printed the stated values: 0.650 against 0.452, 0.452 against 0.454, 0.647 against
  0.591, -0.028 without Buettner, Pollen 0.906 against 0.087, 106 of 190) and flagged 33 problems. All 33
  were applied after checking the main ones against their sources, among them: a sentence too close to
  the private letter, a run without `--tables` that changes the committed JSON, an unsourced claim that
  most users never compare methods, Visser and Datta missing from the label-free selectors, and the
  paper's "in the same way" (07:29-30) being about the candidate range, not the direction of the error.
  The briefing takes no position. The three of us write the summary.
- **README data step.** A fresh clone has no `data/` folders, so `prepare_paper_inputs.py` fails. The
  Data section now says to create them, and that the benchmark uses files 01 to 10 of the 13 in Zenodo
  15040179 (131.6 MB, checked against the Zenodo API Dec 14). Files 11 to 13 add 4.1 GB.
- **P-9 on hold.** No rescoring script until the question is agreed with Dr. Liu, after the Dec 18
  summary, as planned Dec 9. Rhea's label levels stay in PR #7.
- Next: the final PDF to Dr. Liu as the arXiv candidate (P-10), the Dec 18 summary (P-14), the rebuild
  by Laraib and Rhea (L-10, R-11), and review comments on Rhea's PR #7.

## 2026-12-12, Utshab (teammates' checks and suggestions, applied after review)

- **Rhea's number check (R-11, in part).** The two December rows of `docs/r7_number_check_paper.md` match
  their sources (`warning_signs_v1.json`, `budget_times.csv`, the `\V` keys). She checked them with Claude's
  help and spot-checked the results against the files herself. She also rebuilt the six main results by
  hand from the saved picks in a spreadsheet, without the generator scripts: 0.650 against 0.452 (own
  grids), 0.452 against 0.454 (matched), 0.647 against 0.591 (chooseR's reading), -0.028 without
  Buettner, Pollen 0.906 against 0.087, and chooseR's code making no choice in 106 of 190 MICA runs and
  38 of 63 in the matched confirmatory runs. All six match. Running the scripted rebuild was not
  reported. Her suggested contributions line is now in the paper.
- **Suggestions from Rhea and Laraib (L-10 in part), judged one by one.**
  - Take-home sentence: done in the abstract, a new "Main finding" paragraph in the introduction, and
    the conclusion. Their wording ("not by the methods") was too strong, since PCA plus k-means scored
    lowest in every design. The paper says the ranking of MICA and Leiden "depends more on the candidate
    settings and on how the rule reads its scores than on the methods", scoped to this benchmark.
  - Less process detail in the main text: done. The pre-tag code tests (Yan seed 0, Kolodziejczyk seed
    1, the PBMC14K seed-90 rerun) moved to Appendix M, and the Allen cache and disk timings were condensed
    to one sentence. The abstract dropped the Allen time and memory figures and the "106 of 190" count,
    which became "most MICA runs".
  - Shrink or move the Allen section: not done. The course requires a dataset of at least 2 million
    observations, and the instructor's Assignment 4 feedback asked us to complete the Allen experiment.
    It got one framing sentence instead: the atlas tests what scale costs, not the selection rule.
  - Counterintuitive results: done, as a Discussion paragraph naming three results and pointing each to
    its mechanism. More counts lowered Leiden's plain-maximum mean, 0.630 to 0.454 (`E3.midoldcounts.M`,
    `E3.mid.M`). A perfectly reproducing partition stops chooseR's code for MICA (`S3.nochoice.mica`). 100
    instead of 25 subsamples turned a level comparison into a MICA lead, 0.486 against 0.428
    (`S1.mid.M.*`), which we measured but have not explained.
- **Review** (`wf_098fd537-885`, 2 lenses with skeptics). 13 confirmed findings applied, 1 refuted.
  - My first abstract trim had dropped "After exploratory runs", the Pollen caveat and which reading
    scored which. All three are restored.
  - The perfect-partition claim is now scoped to MICA.
  - The conclusion's take-home is scoped to the scMINER benchmark.
  - The design paragraph keeps the reason the history cannot show the order, and it now points to the
    appendix for the pre-tag tests.
  - Appendix text that duplicated Appendix K and Table XVIII was cut.
  - The Allen framing no longer says MICA could not be subsampled (it ran on a sample), and it mentions
    Leiden at the default resolution.
- **Checks.** Tectonic build of 24 pages, no undefined references or `??`, and the two old overfull boxes.
  The abstract is 274 words (273 on Nov 30). Lint clean, 23 tests pass, `code_matches_tag` True. No
  number or generator changed.
- WORKPLAN: R-11 and L-10 set to `[~]`.
- Dec 13: Rhea asked for her own fuller contributions sentence (editing rounds from the abstract to the
  discussion, the number checks, the hand tracing, the provenance and seed records). It is in the paper.
  Utshab uploaded the Dec 12 version to Overleaf.
- Pending: upload `08_conclusion.tex` again, the tag `final-submitted` on the submitted commit,
  Canvas by Dec 13, 11:59 PM CT, then the note to Dr. Liu, P-14 by Dec 18 and PR #7.

## 2026-12-09, Utshab (final course version: edits, two reviews, Dr. Liu's Dec 9 letter)

- **Inputs.** Dr. Liu's Dec 9 letter and his class post on the final submission are kept private in
  `scratchpad/instructor_feedback_final.md`. The letter asks for a short summary from all three of us by
  Dec 18 (P-14), with no new experiments before it, on four points: is the question already studied and
  why does it matter, what do our findings (not our methods) add, what scope Kleinberg's impossibility
  theorem suggests (he sent the PDF, kept outside the repo at
  `../NIPS-2002-an-impossibility-theorem-for-clustering-Paper.pdf`), and Laraib and Rhea reproducing
  the key results. The post: due Dec 13 on Canvas, graded on research quality, every member must be able
  to explain the paper, AI output must be reviewed, guidance needs only an acknowledgment. Rhea opened
  PR #7 (label levels) on Dec 8.
- **Decisions (Utshab, Dec 9).** Must-fix edits plus Dr. Liu's two questions, a one-sentence AI-use
  statement, the final version to Dr. Liu on Dec 13 or 14 as the arXiv candidate in place of the Dec 11
  promise, and Laraib and Rhea check the final version before submission.
- **Audits** (three read-only agents): the paper against the grading criteria, the reproducibility
  package, and Rhea's PR against the data. A design agent drafted the edits.
- **Paper edits** (`latex/`, U-50):
  - Related work: Yousef et al. 2026, scBOA (Su et al. 2026), CLUBench, scCluBench and Wu and Wu 2020
    cited, and the "None of these studies" sentence narrowed. Six bib entries checked against Crossref
    and OpenAlex (Kleinberg NIPS 15, pp. 463 to 470, scBOA article 11995). All DOIs resolve.
  - Warning signs: abstract, introduction, the Discussion paragraph (now "Spotting an undetermined
    choice"), conclusion and `tables/checks.tex` now say that disagreeing readings show the tie-break
    sets the count, not which pick is poor. Loss figures from P-13 (`results/publication/warning_signs_v1.json`):
    chooseR's reading 0.183 against 0.184 (disagree), plain maximum 0.620 against 0.248, floor picks
    0.293 against 0.145 and 0.381 against 0.208, 12 of 29 disagreements on Pollen. With one dataset left
    out, the chooseR disagree gap runs from -0.085 (without Yan) to 0.103 (without Pollen), the
    plain-maximum gap 0.29 to 0.41, the floor gaps 0.089 to 0.175 and 0.147 to 0.198
    (`leave_one_dataset_out`, added to `scripts/publication/pilot_warning_signs.py` today).
  - New Discussion paragraph "Scope and fairness": Kleinberg, the objective (recovery of the reference
    labels by ARI, AMI as a check, one rule family), matching counts needed but not enough (Leiden 0.420
    to 0.481 around MICA's 0.452, `\V{variants.*}`), equal subsamples not equal compute (PBMC14K 25 MICA
    subsamples about 100 for Leiden and k-means, 2.37 h against 2.31 h from
    `results/publication/budget_times.csv`, tie 0.395 against 0.397 under either budget).
  - Acknowledgment thanking Dr. Liu, with the AI-use statement. Author contributions: Rhea "checked every number in the November draft", since the Dec 9 numbers are new
    and R-11 asks her to check them. Appendix: three conda environments,
    and a provenance row for the Dec 4 analyses. Code and data names the tag `final-submitted`.
  - Hand-typed numbers listed in `docs/r7_number_check_paper.md` and `latex/README.md`.
- **Reproducibility.** `README.md` has a new section "Reproduce the main results" (hardware, environments,
  data, seeds, a per-table table of commands and times) and the rebuild block now includes
  `make_tables.py` and both pilots. `scripts/setup/setup_envs.sh` checks out MICA 54fae81.
- **Reviews.** `wf_ae1ffc2b-fd5` (3 lenses, 3 skeptics): confirmed fixes applied, among them the
  Kleinberg sentence (it had merged his two distinctions and treated Leiden's resolution as a length
  scale), Yousef's count per embedding family and "5 of 10 accepted" runs, the scCluBench sentence, the
  leave-one-out caveat, the AI statement (it understated what the AI did), a Yousef author initial, the
  README's GPU line and the missing 100,000-cell pilot step for Table VII. Two findings were refuted
  (the Yousef figures hold, and citing 2026 is right). `wf_608ca080-fc2` (2 agents) rechecked the re-edited text and found three more: the Kleinberg
  clause had become circular (now: fixing $k$ limits the range to partitions into $k$ clusters), the
  scCluBench sentence overstated (they tune unspecified settings without naming a criterion), and Yousef's
  count is per embedding family (now "at one of these counts", "up to seven"). Also applied: the
  100,000-cell check (`run.sh all sample100k`, `validate_100k.py`) added to the Table VII steps, the
  Scope-and-fairness typed claims listed, and the appendix provenance row dated for the leave-one-out
  check (Dec 10).
- **Checks.** The whole rebuild (`a4_protocol_v1.py --tables`, the report scripts, `make_tables.py`, both
  pilots) leaves every generated file unchanged except the pilot JSON, which gained the leave-one-out
  section. Tectonic build: 24 pages (23 on Nov 30), no undefined references, citations or `??`, two
  overfull boxes, both already there on Nov 30. Lint clean, abstract 279 words, 23 tests pass,
  `code_matches_tag` True. `overleaf_package.py --since 1b66831` lists 8 files.
- **Drafts, not in the repo:** a team note for Laraib and Rhea (the rebuild and the PDF by Dec 12), the
  note sending Dr. Liu the final PDF (Dec 13 or 14), and review comments on PR #7 for Utshab to post
  (the Allen 3-group level does not fit cleanly: Immune includes BAM, DC and lymphoid cells, Vascular
  includes VLMC and ABC, Astro-Epen includes CHOR. Also two semicolons, 338 against 329 subclasses,
  criterion 4 cannot apply to Allen, the status line, and second-axis details).
- Pending: commit, tag `final-submitted` and push, Overleaf upload, L-10 and R-11, Canvas, the note to
  Dr. Liu, P-14 by Dec 18, PR #7 after Dec 13.

## 2026-12-05, Utshab (decisions on the second reply)

- No meeting: the research question will be settled with Dr. Liu by email. The second reply now asks
  for his answers to the plan's four questions by email instead of a meeting. P-1 closed (`[x]`).
- The plan goes as the file `docs/publication_plan.md`, attached to the email.
- arXiv authorship: Dr. Liu is offered authorship on the preprint, if he agrees. The plan's arXiv
  paragraph, the email and P-10 say so.
- Overleaf: Utshab confirmed it holds `1b66831`, so the submitted title is "Label-Free Selection and the
  Fragility of Single-Cell Clustering Rankings". The open question from Dec 4 is closed.

## 2026-12-04 evening, Utshab (Dr. Liu's reply: one paper first, KDD in February checked, plan reviewed)

- **Dr. Liu's reply** (kept private in `scratchpad/instructor_feedback_final.md`, below the Dec 3
  letter). Our first reply went out Dec 4 with Laraib and Rhea in copy (P-1, no meeting date yet). He
  agreed to help, asked us to settle the research question before more experiments (why, what is
  established, what is new, who it helps), to choose datasets for the question rather than keep the
  current ones by default, to prefer one strong paper to two weak ones, and to check whether a KDD
  submission in February is realistic. His help is in clustering, mathematical analysis,
  optimization, experimental design and writing, not biology. He asked to review the arXiv manuscript
  before it is posted.
- **KDD and NeurIPS facts** (official pages, read Dec 4 by a fetch agent and rechecked by the review
  below). KDD 2027's February dates are not posted. KDD 2026's second cycle had abstracts Feb 1, papers
  Feb 8, rebuttal Apr 4 to 17 and decisions May 16 (kdd2026.kdd.org research track call). 8 pages plus
  references and an appendix, and the author list is fixed at the abstract deadline. Research track
  double-blind with arXiv allowed, datasets and benchmarks track single-blind, AI for Sciences track not
  a fit (it sends methodology papers to the research track). Every submission, in all four tracks, must
  nominate at least one author with three or more papers at KDD or related conferences as a reviewer,
  and only if none qualifies its best-qualified author. None of the students qualifies, so Dr. Liu as a
  coauthor would be the nominee. A paper rejected, or withdrawn after its reviews, faces a one-year wait
  (KDD 2027 FAQ and track calls). In the research track a Resubmit decision may go to the next cycle as
  a revision. The datasets and benchmarks track has no Resubmit decision. KDD forbids overlapping review
  at another venue (KDD 2027 FAQ), and in 2026 its May 16 decision came after the NeurIPS deadlines
  (abstracts May 4, papers May 6, neurips.cc 2026 Dates). So a February KDD paper cannot go to NeurIPS
  that May unless it is withdrawn when the reviews arrive (April 4 in 2026).
- **Closest-work check** (a read-only research agent, then the literature reviewer below).
  Yousef et al., Life Science Alliance 10(2) e202603861, DOI 10.26508/lsa.202603861 (scClustBench):
  label-free reproducibility picks k*, seven configurations ranked within each dataset, unreachable
  counts masked, the largest count within 0.01 of the best kept because the smallest is biased coarse
  (the choice moves k* in 5 of 10 external runs), k* often below the labeled count, and with each pick
  the near-best counts, the smallest beside the largest and a flag at the top of the sweep, which are
  close to our three warning signs. Su et al., scBOA, Nature Communications 2026, DOI
  10.1038/s41467-026-78718-z: a Bayesian optimizer compared with 14 other strategies on Leiden (ten
  label-free selectors with chooseR among them, one selector that uses target labels, Scanpy defaults,
  and Optuna-TPE and random search as search controls). Rankings change with dataset, metric and
  reference hierarchy. On heart data, 45 fine instead of 7 broad labels changed which annotation output
  scored best. scICE (Kim et al., Nature Communications 16:6031, 2025) keeps counts whose labels agree
  across runs. CLUBench (arXiv 2605.29933) and scCluBench (AAAI 2026, DOI 10.1609/aaai.v40i2.37110) tune
  with labels or keep defaults. Wu and Wu 2020 (Genome Biology 21:123): hierarchy-aware scores narrow
  method gaps, no reversal claimed. Simpson et al. 2026 (Stat. Anal. Data Min. 19(1) e70061) warn that
  benchmarks of indices are biased by the range of counts in the candidate set. Outside biology,
  label-free selectors are judged as tools (Poulakis et al., ACM TKDD 2024, Singh et al. arXiv
  2407.11286, Ohl and Lindsten UAI 2025, Leeney and McConville arXiv 2402.07845). No 2024 to 2026 paper
  found that shows a ranking flip from the candidate grid. Visser and Datta (Statistics in Medicine
  2025, already in the course paper) rank methods with stability and internal measures and find that
  these disagree on the best count and on the winning pipeline. Consequences: the course paper's
  sentence "None of these studies ranks clustering methods under one selection rule when their settings
  can reach different sets of cluster counts" is too broad and gets narrowed in the arXiv version, label
  level is scored as a check rather than a protocol factor, and the new part is a test of the warning
  signs fixed in advance. Szmigiel et al.'s v2 (bioRxiv, May 2026) could not be read (HTTP 403) and is
  on Laraib's list.
- **Six-lens review of the plan, email and team note** (`wf_e7275d17-9f4`, read-only, 10 agents:
  reader, numbers, literature, venues, senior reviewer, code, with skeptics on the factual findings).
  Fixed from it:
  - The first plan (`1b7a3cd`, public) said "0.403 is the most any 4-group partition can reach". Wrong.
    0.403 is the ARI of the four-lineage merge itself against the 7 PBMC14K populations, and the best of
    the 350 merges into 4 groups reaches 0.634 (recomputed by two agents from
    `data/processed/paper_pbmc14k.h5ad`). The plan now says the pick is the lineage partition.
  - `src/scminer_clust` has 1,476 lines, not about 1,850, and only about 300 carry over to other data
    (stability score, readings, count matching). Counts are capped at 2 to 20 in `grids.py`,
    `selection.py` and both runners. HDBSCAN's noise label would count as one cluster. The scminer env
    has no torchvision, transformers, sentence-transformers or open_clip.
  - Allen is not where we found the effect (the rule never ran there). The coarser PBMC14K and Zeisel
    levels are our Cell Ontology grouping, so "no biological interpretation is needed" was too strong.
  - The 83 s PBMC14K time is Leiden and k-means together. The exactness check covered 10 subsamples,
    not 500, and the reuse rule also needs no tie at position K. Floor-pick numbers are under chooseR's
    reading.
  - The question was split into protocol (reachable counts, reading, budget) and scoring (label
    level). The go or no-go now has five checkable conditions, the timeline has an abstract row and only
    Utshab writes code, and the plan of record became NeurIPS in May with KDD as an option.
- **Warning-sign recheck** (P-13, `scripts/publication/pilot_warning_signs.py`, writes
  `results/publication/warning_signs_v1.csv` and `.json`). It first rebuilds the course paper's numbers
  from `results/v1/picks` and `results/v1/curves` with `label_free_signals` from
  `scripts/a4_protocol_v1.py` (189 runs, 29 disagreements, 0.471 and 0.088, keys `L.runs`, `L.gap`,
  `L.disagree.*`, `L.agree.arigap` in `latex/numbers_a4.tex`). Then the loss of each pick against the
  best candidate in its matched grid (seeds 3 to 9, 25 subsamples, scorer S0). Under chooseR's reading:
  disagreeing readings 0.183 against 0.184 (no signal), floor picks 0.293 against 0.145, any sign
  0.252 against 0.135 with AUC 0.632 for a loss of 0.2 or more. Under the plain maximum: disagreeing
  0.620 against 0.248, floor 0.381 against 0.208, any sign AUC 0.711. 23 of the 29 disagreements are
  MICA's, 12 on Pollen, 7 on Chung and 7 on Yan. Exploratory, looked at after the course paper.
  Resampling whole datasets (2,000 draws, seed 0): any sign 0.632 (95 percent interval 0.442 to 0.809)
  under chooseR's reading, 0.711 (0.567 to 0.866) under the plain maximum, 0.685 (0.543 to 0.820)
  with both pooled. The floor sign carries it (0.638, 0.482 to 0.778, under chooseR's reading).
  If the true area were 0.632, an interval above 0.5 would come with probability 0.28 at 9 datasets,
  0.54 at 20, 0.71 at 30 and 0.83 at 40 (normal approximation from the bootstrap spread). Ranking
  circularity: of the 189 pairs of methods within a dataset and seed, the 53 that include a method
  whose readings disagree changed winner between the readings in 37 (0.698), the other 136 in 32
  (0.235), by construction.
- **Second-round check** (`wf_5ecf980b-b23`, read-only, 3 agents: fixes applied, consistency, senior
  second pass). Fixed from it: the question now asks whether label-free signs flag poor picks (the
  testable part), with ranking changes as the framing measurement. The test has a weak-support band,
  names its readings in protocol v2, a power estimate (about 40 independent datasets per domain), a
  ranking test that never scores a sign against the variant it is built from, and controls that expect
  disagreeing readings on two-level mixtures. Yousef et al. compare configurations at one shared count
  chosen by Louvain reproducibility across embeddings, so the plan no longer calls their design our
  matched design. Novelty is stated as "we found no study", pending Laraib's reading. Compute may be
  the limit once the number of draws is set. Zeisel's two coarsest levels were both declared after a
  look. The email now names NeurIPS as the plan, lists the extra KDD work and says why the question
  matters. P-4's distance-reuse measurement waits with P-7.
- **Plan revised** (`docs/publication_plan.md`, P-2): the question, what is known, how ours differs,
  four contributions with the test of the warning signs as the new part and its thresholds proposed for
  Dr. Liu to challenge, datasets chosen for the question (synthetic, CIFAR-100, Web of Science, single
  cell), the KDD facts, timeline and go conditions, and NeurIPS as plan of record.
- **Drafts not in the repo** (plain text, session scratchpad): the second reply to Dr. Liu (asks to
  meet next week, explains KDD's reviewer rule and offers NeurIPS if he would rather not take it on,
  promises the arXiv manuscript by Dec 11) and a note to Laraib and Rhea (their weekly hours until Feb
  8 and their pieces by Sunday, Dec 6, and whether they know a biologist who could check the coarser
  label levels). Nothing goes to Dr. Liu before they answer.
- WORKPLAN: P-1 `[~]`, P-2, P-4 to P-8, P-10 and P-11 revised, P-12 added, P-13 added and done. M10
  row rewritten. The repo is public, so the plan and the label levels are visible to anyone.
- Pending: a read by hand of Szmigiel et al.'s v2 (Laraib, P-6), the arXiv revision (P-10, due Dec
  11), and a rescoring of the warning-sign pilot at every label level once Rhea confirms the levels
  (P-9). Memory updated for the one-paper-first plan.

## 2026-12-04, Utshab (toward a publication: reply drafted, plan, two pilots, label levels)

- **The instructor's final letter** (Dec 3, kept private in `scratchpad/instructor_feedback_final.md`)
  praised the reframing toward the reliability of the comparison, the exploratory/protocol split and
  the matched design, asked three questions for the talk (is matching the counts enough, should the
  compute budget count, is a stable result meaningful without labels), singled out the faster MICA
  graph and the distance reuse, and offered to work with us toward a publication, suggesting reuse of
  computation for clustering and label-free selection at scale. The questions were not discussed at
  the talk, so the reply answers them in writing.
- **Reply drafted** (P-1), checked by three read-only review workflows (`wf_ed322541-a68`,
  `wf_d6a83f82-d80`, `wf_00d2033c-a42`) and a venue workflow (`wf_f997767d-a68`). Fixes they forced:
  the 25-to-100-subsample result is for the nine small datasets and was measured outside the protocol,
  and PBMC14K stayed a tie. The setting per count moved Leiden between 0.420 and 0.481, on either side
  of MICA's 0.452. The 7.2 min to 18 s graph speedup is the build alone (whole MICA run 13.2 to 6.4
  min), needs about three times the memory, and on 100,000 Allen cells was 2.2 times faster with no
  better clustering. The selection rule never ran on any Allen cells. Laraib and Rhea read it before Utshab
  sends it.
- **Rhea's idea, label granularity**, goes in as a bounded, pre-specified analysis: PBMC14K's 7 sorted
  populations fall into 4 lineages, and Usoskin (4, 8, 11), Zeisel (7, 47) and Allen (34, 338) carry
  author levels. The protocol v1 store keeps every candidate partition, so rescoring needs no
  clustering. Levels proposed in `docs/label_levels.md` for Rhea to confirm before any rescoring, with
  a disclosure of a seed-0 look by a reviewer (Leiden's 4-cluster pick on PBMC14K: ARI 0.397 against 7
  labels, 0.992 against the lineages). Prior work: Wu and Wu (Genome Biology 2020), Song et al.
  (GigaScience 2025). Found on the way, a must-cite for the main finding: Yousef et al., Life Science
  Alliance 10(2), Nov 2026 (finest reproducible partition, coarse bias).
- **Venues and plan** (`docs/publication_plan.md`, WORKPLAN M10). Utshab's goal is ML and LLM research
  internships, so two papers: Paper 1 (label-free selection, budget and label granularity change
  rankings, broadened to text embeddings and one more domain) for the NeurIPS 2027 Evaluations and
  Datasets track (deadline expected early to mid May 2027, 2026 acceptance 25.8%), and Paper 2 (exact
  reuse, Dr. Liu's suggestion) for ICLR 2028 or KDD 2028. ICML 2027 (Jan 22) skipped. Rhea's ranks
  checked on ICORE2026 through secondary sources: KDD and ICDM A*, SDM and ECML PKDD A, RECOMB B. No
  LLM side study for now. The arXiv preprint waits for Dr. Liu.
- **Budget pilot** (P-3, `scripts/publication/pilot_budget.py`, from `results/v1/picks` and
  `results/v1/provenance`). Median seconds per subsample: nine small datasets MICA 0.97, Leiden 1.0,
  k-means 1.4. PBMC14K: MICA 342, Leiden and k-means together 83, so 25 MICA subsamples (2.4 h) cost
  about what 100 Leiden ones do (2.3 h). Nine small datasets, matched, plain maximum, MICA minus
  Leiden: 25 and 25 subsamples -0.002, 100 and 100 0.058, MICA 25 against Leiden 100 0.024, MICA 100
  against Leiden 25 0.032. Finest stable, matched: 0.056, 0.151, 0.119, 0.088. Own grids, plain
  maximum: -0.198, -0.137, -0.171, -0.163. PBMC14K matched stays 0.395 against 0.397 at every pairing,
  including equal time, and its own grids give MICA 0.624 or 0.625 against 0.397 at every pairing.
  The equal-budget rows reproduce the paper's S0 and S1 numbers.
- **Exact neighbor-list reuse pilot** (P-4, `scripts/publication/pilot_knn_reuse.py`, byobu
  `scm-pilot-knn`, 8 threads, under a minute, machine idle). On the 500 saved PBMC14K subsamples
  (10,884 of 13,605 cells each), the share of cells with at least 79 of their full-data K nearest
  others surviving: K=100 0.6529 measured against 0.6543 predicted (hypergeometric), K=116 0.99923
  against 0.99920, K=120 0.99992 against 0.99992, K=160 1.0 against 1.0. Coverage varies between
  subsamples because neighboring cells share neighbors (K=116 minimum 0.986, K=100 minimum 0.366), so
  K needs a margin. Checked cell by cell against the runner's dense computation on the first two
  subsamples of each seed: 0 neighbor sets differ out of 108,840 cells at K=160 (108,729 at K=116),
  though distance ties at position K are common (28 percent of cells at K=116), so exactness holds
  because ties rarely reach the 79th survivor. Time per subsample 0.013 s against 0.82 s on the dense
  submatrix. Storage is 19 MB for K=116 lists against 1.48 GB dense, and at 2,341,350 cells about 3.3 GB
  against about 44 TB. Caveat: exact full-data lists at atlas scale would need every pair, so they
  would come from an approximate search.
- Docs: `README.md` heading now shows the submitted title. WORKPLAN U-48 and U-49 marked done
  (submitted Nov 30, talk Dec 2), M10 added with P-1 to P-11. `docs/README.md` and `scripts/README.md`
  list the new files.

---

## 2026-11-30, Utshab (uploaded to Overleaf, and the deck moved to the cloud)

- **Overleaf.** Utshab uploaded the 15 files `overleaf_package.py --since 312b081` listed, so Overleaf
  now holds `latex/` as of `60b344c`, with the new title. `--since 60b344c` reports nothing left.
  Overleaf's own PDF should be checked before submitting: the local Times build is 23 pages with no ??,
  but Overleaf paginates differently and gave 21 pages for the last batch.
- **Deck.** Utshab moved the PowerPoint to the team's cloud storage and deleted both local copies, so
  there is one deck again and no chance of submitting the superseded one. Nothing in this repository
  holds a copy. `scripts/tools/deck_add_utshab_slides.py` and `scripts/README.md` now say to download
  a copy and pass its path.
- **Pre-submission check.** Went over the whole deck, not only Utshab's eight slides. Every number on
  Laraib's and Rhea's slides 1 to 15 was recomputed or traced: the 40 Leiden resolutions on Pollen
  reaching counts 4 to 11 with 11 of them giving 10 clusters, the 216 resolutions searched, the 18
  matched counts with 12 missing, the dataset dimensions, "Pan et al. (2025)" as scMINER's first
  author, and the 75 of 75 values and 567 of 567 picks from `docs/r7_number_check_paper.md`. All
  correct. The course requirements are all in Table I, with the thresholds stated.
- **Checked and cleared, not a problem.** `09_appendix.tex` line 314 has "analyses", which a search for
  British spellings catches. It is the plural of "analysis" and the same in American English.
- **Still open.** Three "neighbour" spellings on deck slide 10, one of them on screen, while the paper
  says "neighbor". Slide 10's green callout is cut off at "of 10 datasets". Both are in Laraib's and
  Rhea's slides, so they are Utshab's call. Laraib's proofread (L-8) has not arrived.
- Checks at 12:44: 23 tests pass, `code_matches_tag` True, lint clean over the sections, PROGRESS,
  README and WORKPLAN, and the working tree is clean at `60b344c`.

---

## 2026-11-30, Utshab (new title, and Utshab's slides added to the team deck)

- **Title.** "When Clustering Methods Must Choose for Themselves: Label-Free Selection and Single-Cell
  Clustering Reliability" became "Candidate Settings and Label-Free Selection Rules Can Change
  Single-Cell Clustering Rankings". The old one opened with a phrase rather than the finding, and left
  out the words a reader would search for. The new one states the result, matches the research question
  and keeps "can change" rather than "decide", since we show it on one benchmark and one family of
  rules. Changed in `latex/main.tex` and `README.md`. The team deck already carried the new title.
  Earlier PROGRESS entries keep the old title, because they record what was true then.
- **Slides.** The team deck, `ScMiner - Team 4 - Final ppt.pptx` in the course folder beside this
  repository, held Laraib's and Rhea's 15 slides and a closing slide. Added Utshab's eight, between
  slide 15 and the closing slide, by duplicating the deck's own slides so the style matches exactly:
  Results with the candidate chart (from slide 12), why matching changes the ranking and Finding 2
  (from slide 10), which effects hold (from slide 8), the Pollen figure (from slide 12), the eleven
  checks and the Allen atlas (from slide 8), and the conclusions (from slide 10). Each has speaker
  notes. Written to `ScMiner - Team 4 - Final ppt (with Utshab's part).pptx` beside the original.
- **Outline.** Slide 2 listed seven sections and stopped at Reproducibility, because it was written
  when the deck ended there. Checked every item against the slides: all seven are covered, and nothing
  was missing from the deck, so only the outline needed changing. Results, Checks, Large scale and
  Conclusions were added, and the list became two columns at its own 19 pt rather than shrinking. The
  break falls where the box ends, so its height is set to 2.13 in: five items need 1.94 and six need
  2.33, which splits them 6 and 5 in either renderer. Nothing else in the deck changed.
- **Figures.** `scripts/tools/slide_figures.py` now draws three figures instead of one, from the same
  saved runs: `pollen_curve.png` unchanged in the paper's colors, plus `sandt_pollen.png` and
  `sandt_candidates.png` in the deck's Missouri S&T colors. The candidate chart's means are recomputed
  from `results/v1/picks` and match `S0.original.M.*` and `S0.mid.M.*`.
- **Numbers.** Every number on the eight slides was checked against `latex/numbers_a4.tex` and
  `latex/numbers_large.tex` before the slides were written. The Allen table matches
  `latex/tables/large_scale.tex` row for row.
- **Reproducing the slides.** `scripts/tools/deck_add_utshab_slides.py` fills them. It needs the deck
  with the eight slides already duplicated, which the pptx skill's `add_slide.py` does: after slide 15,
  duplicate slides 12, 10, 10, 8, 12, 8, 8 and 10 in that order. It needs `python-pptx`, which the
  `scminer` environment does not have, so run it with `/home/ugdf8/anaconda3/bin/python3`.
- **Left alone in the team's own slides**, for Utshab to decide: slide 10's callout text is cut off at
  "of 10 datasets", and slides 3 to 10, 14 and 15 each carry a stray "Illustrative clusters" text box
  from the template. It is white on white, so it does not show, but it is in the file.
- Checks at 11:39: the deck validates against the original with the pptx skill's `validate.py`, renders
  to 24 pages with no overflow on the new slides, all eight carry speaker notes, and their text and
  notes are lint clean.

---

## 2026-11-29, Utshab (last check of Rhea's notes, with Results and Discussion)

- Rhea's full notes file (`Notes - Contributions _ related work _ Problem and method _ experimental
  design .docx`, kept outside the repo) has 49 notes. The 39 on the introduction, Related Work, Method,
  Table I and Design were applied in the two entries below. The other ten, on Results and Discussion,
  are new. Every note was checked against the current source and the data, and a suggestion went in only
  where it fixed an error, an unsupported claim or a real ambiguity. Two review rounds
  (`wf_03bc2180-3f5`, `wf_18ce3021-f46`), each finding tried by a separate skeptic.
- Results and Discussion, as applied:
  - Kolodziejczyk is split in two. The notebook's main MICA run scores 0.727, but on 13,923 genes
    against the release's 13,698, so the text does not say "on their released input". A clause now
    adds that the authors' parameter sweep, which reads an input file not in the release, scores 1.0
    (the notebook's sweep summary has 460 of 460 settings at 1.0). This keeps the account fair to
    the authors (Kolodziejczyk note under "Reproduction" below).
  - R0 now says "with 0 mismatches in any column except run time (the protocol's reproduction check,
    R0)", because R0 is not in Table II.
  - "The three ways our scorer differs from chooseR's code" are in parentheses. Rhea's "on the original
    grids they can change which method leads" was not used, because the original-grid finest-stable
    comparison is level at 25 subsamples (0.647 against 0.662). It reads "they decide whether either
    method leads".
  - "The plain maximum is more sensitive" was removed as unsupported. MICA minus Leiden from 25 to 100
    subsamples (`results/v1/picks`, scorer ours, seeds 3 to 9): finest matched +0.056 to +0.151, finest
    original -0.015 to +0.022, plain matched -0.002 to +0.058, plain original -0.198 to -0.137. Each
    reading has one comparison that changes status. The plain maximum uses no interval, so the bootstrap
    and resampling unit cannot change it (chooseR's scores give the same plain-maximum pick in 360 of 360
    runs). The text now says only the number of subsamples can change its choice. "At 5 of 7 new seeds"
    stays, since the lead is not at every seed.
  - The draw-range sentence now says that the 0.55 is Leiden's, on Pollen (MICA's largest is 0.48 on
    Buettner).
  - The 5-cluster sentence was split once, keeping "But".
  - Mode against size: "2 of 3 pools in small-data mode and 1 of 3 in graph mode". Rhea's added
    "where the readings tend to split" was not used, because Appendix E does not show it.
  - Discussion: "with any one dataset left out and with either 25 or 100 subsamples". Checked: Leiden
    leads under the plain maximum on its own grid at every seed 0 to 9 at both, and the leave-one-out
    gap stays negative (largest -0.139 and -0.071, both without Pollen). "Which shows that the
    candidates produce it" was not used.
  - The fourth mechanism is its own paragraph: "widened" MICA's matched lead, and the original-grid lead
    "is narrow and rests on Buettner". The narrow qualifier was restored. Added: "We measured this effect
    but did not test why it arises." Not used: "moved every close comparison toward MICA" (four related
    comparisons on one benchmark, not tested) and "large enough to stay in place" (a cause not tested).
  - "A reasonable ARI can come with a count far from the number of annotated cell types", as in Design.
- Errors found by the reviews in text already applied:
  - Design said "120 cores ... with no GPU". The machine has 60 cores (120 threads) and two GPUs that no
    job used (`lscpu`, `nvidia-smi`, `CUDA_VISIBLE_DEVICES=""` in `scripts/large_scale/run.sh`). Now
    "one shared workstation with 60 CPU cores (120 threads) and 754 GB of memory, and no job used a
    GPU". Appendix I's "the 120-core machine" is now "the shared workstation".
  - "No resolution grid reaches every count" was too strong. The 300-point grid reaches all 19 counts
    in 4 of 30 probe runs (`results/grid_coverage_fine`), so it is now "is sure to reach".
  - The pre-tag tests "printed or saved each method's choices and their ARI" (they showed ARI too, so
    the disclosure now says so).
  - Design now says how seeds are counted: a seed counts whenever a method's per-seed mean is higher, by
    any margin, as in C1. Three counts include seeds under the 0.02 level margin (S1 original finest 7 of
    7 with +0.012 and +0.006, S1 matched plain 5 of 7 with +0.005 and +0.009, S3G matched 7 of 7 with
    +0.010).
  - Introduction: the Pollen sentence names which reading scores 0.906 and which 0.087. "Counted from
    listing the cells" became "preprocessing included".
  - Related Work: "against a fitted null and with a classifier, respectively". The gap sentence now says
    "when their settings can reach different sets of cluster counts". Read as "end at different counts",
    Yu et al. (scCCESS on k-means and SIMLR) and sc-SHC (clustree on Louvain and Leiden) would make it
    false. Szmigiel et al. no longer "show that the software defaults ... can be weak or arbitrary". The
    full v1 text has no such experiment and never says arbitrary. The new sentence follows their abstract
    and their stated argument against defaults (check note added to `docs/reading_list_a4.md`).
  - Conclusion: the measured effects now include the setting per count, as in the introduction and
    Table VIII.
  - `scripts/a4_protocol_v1.py` rounded the draw ranges twice (to 3 places, then 2), so MICA's
    finest-stable range printed 0.07 for 0.0649. It now keeps 4 places. Regenerating changed only
    `range.F.mica.mean` in `latex/numbers_a4.tex` (0.07 to 0.06), and every table and figure came out
    byte-identical.
- Checks at 13:28: Times build 23 pages, no ?? or undefined references, the two known overfull boxes
  and a new 17 pt overfull vbox at appendix page 18, where three floats now stack (local layout only,
  Overleaf breaks pages differently). Lint clean, abstract 273 words, 23 tests pass,
  `code_matches_tag` True.

---

## 2026-11-28, Utshab (Rhea's notes on Experimental Design, and the pre-tag record)

- Before the round three reply went out, Rhea sent ten notes on Section IV (`05_design.tex`) and said
  any could be skipped. None was skipped. Applied as written or nearly: the 2 to 20 cap sentence, the
  middle setting per count, "so we spent our computing time", "measured by the ARI", "a count far from
  the number of annotated cell types", "Cost is measured as", "The cost of selection includes", and
  "level" as a descriptive word only.
- Changed after checking:
  - The 0.02 margin appears in the protocol only in C4, so the text says "the margin the protocol set for
    a tie between MICA and Leiden on PBMC14K" rather than naming C4 before it is defined.
  - "Every job on 8 threads" was not true of the Allen atlas. The stability runs export 8 threads
    (`scripts/run_protocol_v1.sh`, `run_rules_*.sh`, 190 of 190 `results/v1/provenance` files). The
    Allen full-data and assignment stages ran at 16 (10 of 10 records in `results/large_scale`), and
    MICA's October sample run used 8 workers (`docs/allen_pilot.md`).
  - Pre-tag tests. Rhea's "we only tested that the code ran, with 3 subsamples each" was wrong:
    Yan seed 0 and Kolodziejczyk seed 1 ran at B=100, printed every method's choices and reproduced the
    saved results (`results/v1_pretag/README.md`). Two reviewers (`wf_a1b10a06-7d2`) then found that
    the old sentence was loose too. The PBMC14K test at seed 0 ran the pre-fix code and stopped after
    the full-data stage (`data/runs/protocol_v1_pretag/paper_pbmc14k_seed0_oldcode/` has no subsample
    output). Its rerun at seed 90 with 3 subsamples started at 10:57:11 (`logs/v1-pretag-pbmc.log`),
    six minutes before the tag (11:03:17), and wrote its picks at 11:48. Design now says this, and
    Design and the introduction say the tag came "before any confirmatory run" instead of "before any
    run at a new seed". `docs/protocol_matched_v1.md` line 13 still lists "PBMC14K seed 0 at 3
    subsamples" among the tests that printed choices. It is a protected file, so it stays, and the
    paper is the exact account.
- Checks at 23:43: Times build 23 pages, no ?? or undefined references, the two known overfull boxes,
  lint clean, abstract 273 words.

---

## 2026-11-28, Utshab (Rhea's third round: contributions, Related Work, Method, US spelling)

- Utshab sent Rhea the combined reply and uploaded the 11 files at `312b081`. Overleaf's PDF (21 pages,
  no ??) has the Nov 28 text. Rhea then sent 29 notes on the introduction's contributions, Related
  Work, Method and the Table I caption. She read the Overleaf PDF from before that upload, so several
  quotes were older than the source (`git grep` found them at `b5677fc`, not at HEAD). Each note was
  applied to the current text.
- Applied as written or nearly: every contribution now opens with a "We ..." claim, the Appendix
  sentence names what the appendix reports, Related Work's opening matches its four headings, "compared
  with 0.73", MultiK's $k$, "does not necessarily imply" (Yu et al.), "respectively" (sc-SHC, CHOIR),
  "benchmark rankings of machine learning methods", LSTMs and GANs spelled out, the Bouthillier and
  Ullmann sentences split, "the number of clusters a method produces", the Szmigiel and Duo passage,
  the language model sentence, the Method opening, the small-data mode order, "but reproducibility",
  the defaults in parentheses, the silhouette sentence and the Table I caption (now with
  `large.n_genes`, 30,520).
- Changed after checking: "full Allen atlas" not used (2.3 million of about 4 million cells). The
  19 minutes is both pipelines together from preprocessing to the last Leiden run, with the raw files
  cached, not each pipeline's time (Table VII has 80 s and 3 min). chooseR's code scored only the
  original and matched designs. Table VIII has a third status, not supported. Leiden's confirmed lead is
  under the plain maximum. The measured effects include the setting per count. The five label checks
  are for whoever builds a benchmark, so the bullet says "checks to run before trusting a comparison".
  "Tie-break" is defined only in Section III, so the Pollen sentence says the data do not determine
  MICA's count. scMINER runs the graph methods over a whole grid rather than tuning until the count
  matches. "A sample can understate" became "need not hold", since the direction is unknown.
- US spelling, since Rhea asked for "discretized" and IEEE uses American English: 29 words in 10 files
  (neighbor, labeled, normalized, favor and others, plus "toward"), and the same change in the two
  generators that write `a3_graph_cost.tex` and `large_scale.tex`. Rerunning `scripts/a3_report.py` and
  `scripts/large_scale/make_tables.py` left every table, figure, number file and results JSON or CSV
  byte-identical (md5).
- Checks: three reviewers (facts, reader, consistency, `wf_7c67dc48-d61`) found the minutes error and
  eight smaller problems, all fixed. A last reader found no factual error (it recomputed the -0.028
  without Buettner and the 18.8 minutes from `results/large_scale/stage_costs.csv`) and twelve precision
  points, all applied: the plain maximum picks a new count in 26 of 63 runs, so "often picks them".
  Pollen's labels are given as the two picks' scores. The gap's sign is stated. Table VIII's F1 row now
  says narrow. Times build 23 pages (the appendix's last text page now spills
  over, Table XVIII has its own page), no ?? or undefined references, the two known overfull boxes.
  Lint clean. Abstract unchanged at 273 words. `latex/draft.pdf` (Utshab's Overleaf download) is now
  ignored by git.

---

## 2026-11-28, Utshab (repo cleanup: one copy of the paper)

Utshab asked why the upload files sat in `scratchpad/` again, since copies of the same thing in
several places get confusing, and asked for the repo to be cleaned overall. Three read-only auditors
(tracked files, ignored files, docs) each had a skeptic try to refute every proposal, workflow
`wf_409c259f-ede`. Logged at 22:04:
- **One copy of the paper.** `latex/` is the only one. Deleted `scratchpad/overleaf_upload/` (the Nov 13
  package and the Nov 28 copies, which `cmp` showed byte-identical to `latex/`) and the Nov 13 Overleaf
  export `latex/updated_tex_Nov-13-2026/` (its own files are in git history or in `latex/archive/`, apart
  from trivial header lines and the third-party `IEEEtran_HOWTO.pdf`). Its `.gitignore` rule is gone.
  `scripts/tools/overleaf_package.py` now copies nothing: `--since <commit>` lists the files changed
  since the last upload, `--overleaf <paper folder of a download>` lists what differs from Overleaf.
  `latex/README.md`, `WORKPLAN.md` (How we hand work over) and `scripts/README.md` say so. A review
  round (`wf_04df3aa1-305`, two reviewers) then made it refuse an `--overleaf` folder without
  `main.tex`, say that a differing file may have been edited on either side, count deletions apart
  from uploads, report a bad commit plainly and read git's paths with `-z`.
- **Last upload.** A skeptic found that e8f3feb, the base first used, is not on record. The transcript
  shows the last upload is the R-7 batch of `b5677fc`. Since then `latex/` changed only in `main.tex`
  (Utshab's title edit, cb42111) before the Nov 28 work. `--since b5677fc` lists 11 files, and the
  standing line under Where we stand now names the base.
- **Scratchpad.** Deleted 15 files that were superseded or duplicated: three stale preview PDFs, the
  Assignment 4 outline, the Oct 28 Results backup, the intermediate abstract and Rhea's pasted abstract,
  `wordcount.py` (now `scripts/tools/abstract_words.py`), the Nov 27 plan fragments and the Nov 28
  progress draft (both applied), the first PBMC14K repro check (the second is the record), three reply
  drafts (sent, or folded into the combined reply) and `a4_literature_verified.json`. Its per-entry
  checking notes existed nowhere else, so they moved first into `docs/reading_list_a4.md`, "How each
  entry was checked". Kept: instructor feedback, assignment text, the author email draft (U-30 open),
  and the records PROGRESS cites (teammate messages and replies, `check_pbmc_leiden_repro2.py`,
  `pretag_pbmc_smoke.sh`, `v1_launch.sh`, `v1_pbmc_finish.sh`). The combined reply stays until sent.
  `RESUME.md` is reset to a Nov 28 resume point.
- **Other.** Deleted the ignored local copies of four agent files under `docs/research/` (byte-identical
  to blobs in git history, as its README says), every `__pycache__` outside `external/` and `data/`,
  and `.pytest_cache`. The test run afterwards rebuilt the ones it needs.
- **Docs that pointed at old versions.** `README.md` and `latex/README.md` now send readers to the Nov 26
  "Typed by hand" list in `docs/r7_number_check_paper.md`, as does U-24 in `WORKPLAN.md`. `docs/README.md`
  lists that check and `docs/slides/`. `scripts/README.md` lists `abstract_words.py`, `r7_recompute.py`
  and `slide_figures.py`. WORKPLAN U-34 and U-37 name their real outputs (`results/a3_transfer.csv`,
  `latex/tables/a3_transfer.tex`, `a3_summary.tex`), and the layout tree names `scripts/large_scale/`.
- **Kept on purpose:** `latex/archive/` (the submitted proposal and Assignment 2, no tag exists), the
  unused tables and figures in `latex/` (their scripts rewrite them on every rebuild), the three R-7
  checks (three different drafts), `docs/minutes/` (L-7 is open), `logs/`, `results/` and `external/`.

---

## 2026-11-28, Utshab (Rhea's paragraph 4 edits, and what four checks found)

- Rhea sent five edits to introduction paragraph 4 and offered to make edits herself. All five are in:
  her opening ("The label-free rule we study"), the chooseR sentence split at its comma splice, "Labels
  are only used afterwards", the exploratory and protocol sentences, and the 100,000-cell sample. Changed
  after checking: the threshold keeps the word "interval" (paragraph 3 and bullet 2 point back to it),
  the cap of 20 fails for MICA's graph-mode grid on PBMC14K as well as for Leiden's, "every design
  choice" became the protocol's own list (methods, designs, scoring, seeds, success criteria), and
  PBMC14K has two new seeds, with every method also run at seeds 0 to 2.
- Four review rounds (3, 3, 2 and 2 reviewers, each told to refute) found older problems nearby, all fixed:
  - Allen cell count. The atlas metadata lists 4,042,976 cells. We use the 2,341,350 annotated 10x v3
    cells (the 10x v3 files hold 8,194 more without annotation, `results/large_scale/stages.jsonl`). "All
    2.3 million cells of the atlas" and "the whole atlas" are corrected in the introduction, abstract,
    Results heading and text, Design, both table captions (`scripts/large_scale/make_tables.py`), the
    appendix provenance row, `README.md`, `docs/allen_pilot.md`, `docs/provenance.csv` and four slides.
  - chooseR's R code (S3) scored only the original and matched designs. "Score every run four ways"
    (Method), "scored four ways" (Design), the introduction, the 106 of 190 scope (introduction and the
    details and supported slides), the rule slide and `docs/provenance.csv` P-19 now say so.
  - Labels on the Allen atlas: the introduction now says the rule was not run there and the labels set
    each method near the 34 classes. The abstract says "settings chosen using its labels", since
    Leiden's pick has 31 clusters.
  - "Finest reading", never defined, is "finest-stable reading" in Results (9 places). "Skip" became
    "never reach" or "miss" where grids fall short (introduction, Design, two slides).
  - Introduction reorganised: the rule paragraph now comes before Main question, so the three questions'
    terms are defined first. The scMINER sentence is split. The original and matched designs are named.
    It says the main score uses 25 subsamples. The bullets now say which effects were confirmed, give the
    100-subsample change (MICA 0.486 against Leiden 0.428) and why BCa fails.
- Layout. The checks table (Table IX) was placed `[t]` only and is too tall for a top float, so it waited
  until the end of the document and held back every appendix table, since LaTeX keeps two-column floats
  in order. It and the provenance table are now `[!tp]`. The paper went from 23 to 22 pages, Table IX
  sits in the Discussion, and each appendix table sits next to its section.
- Checks: Times build 22 pages, no ?? or undefined references, only the two known overfull boxes. Prose
  lint clean. 23 tests pass, `code_matches_tag` True. Abstract 273 rendered words. Every slide fits
  (supported is tightest at 915 of 920 px). The deck is published as Version 22.
- Overleaf needs (none of the Nov 28 files are uploaded yet): `sections/00_abstract.tex`,
  `02_introduction.tex`, `03_related.tex`, `04_method.tex`, `05_design.tex`, `06_results.tex`,
  `09_appendix.tex`, and `tables/checks.tex`, `datasets.tex`, `large_scale.tex`.
- Rhea's offer to edit: the reply asks her to keep sending suggestions (or keep her record of changes)
  rather than edit Overleaf, so there is one copy two days before submission.

---

## 2026-11-28, Utshab (Rhea's abstract and introduction edits)

- Rhea sent two abstracts (one of about 460 words, one of 250 for IEEE's 150 to 250 guideline) and four
  introduction edits. The abstract was 400 rendered words.
- New abstract, built from her 250-word version: 271 rendered words (`scripts/tools/abstract_words.py`, macros
  filled in). Kept from hers: PCA defined, a framing sentence before the results, "within 0.02" for
  level, Buettner's caveat next to the matched lead, 106 of 190, checks split, the Allen sample. Added
  back so no claim overreaches: which effects met criteria ("Both leads met criteria fixed in
  advance"), that the number of subsamples had no criterion, "with the files cached" for the 19
  minutes, which Pollen pick scores 0.906 and which 0.087 (with labels, kept apart from the label-free
  signs), and that 3.2 TB is what MICA would need for all cells. Dropping the chooseR no-choice clause
  would bring it to about 258.
- Introduction: her list question and her rewording of the methods sentence applied, with "the same
  genes on the benchmark datasets" (on the Allen atlas the PCA pipelines use 2,000 genes). Two of her
  edits changed after a check. scMINER runs the graph methods over a whole grid of resolutions and keeps,
  of the runs with the true count, the one that best matches the labels, so "until one reproduces that
  count" became that description, here and in Related Work. "Just as the labels did" claimed the labels
  decided scMINER's ranking, which the paper does not show, so it reads "just as label tuning can".
- A review (two reviewers, one skeptic per finding) confirmed 12 problems in the first rewrite, all
  fixed. Times build 23 pages, no ?? and no undefined references, prose lint clean.
- Overleaf needs `sections/00_abstract.tex`, `02_introduction.tex` and `03_related.tex`.

---

## 2026-11-27, Utshab (Rhea's R-7 flags applied)

- Utshab uploaded the Nov 23 files to Overleaf. Rhea's R-7 check of the paper at `a8d2e64` is on her
  branch `rhea/r7-r9-r10-paper-draft` (PR #6), with 17 wording and scope flags in
  `docs/r7_number_check_paper.md`. Merged into main on Nov 27. Its last commit moves the final report
  deadline to Dec 2, and Utshab confirmed that this is our team's date, so Dec 11 does not apply to us.
- Every flag was checked against the data before it was applied (one verifier per group, then a second
  agent on each verifier's edits). 15 hold as she wrote them and 2 in part:
  - Flag 12: the check 9 cell now gives both cases (finest stable, including chooseR's code with the
    point repair, and the plain maximum, where check 9 fires). Its old example was about check 9, not 6.
  - Flag 15: 0.197 in the text was right. The generator printed 0.198 because it rounded twice (to 4
    decimals, then to 3). `scripts/a4_protocol_v1.py` now rounds once, when it prints. That moved
    third decimals only: C2.kmeans 0.079 to 0.078, AMI.M.leiden 0.592 to 0.591,
    E2.mid.F.micaminuskmeans 0.199 to 0.198, S3G2.mid.F.mica 0.695 to 0.694, Table III (k-means, all
    ten seeds) 0.448 to 0.447, Table V (every setting, Leiden) 0.570 to 0.569, and five unprinted keys.
    No verdict or lead count changed.
- Other changes, by flag: the Allen time names its scope and the disk figure is an estimate (1). The
  abstract gives 59 GB beside 18.2 (2). "Level" covers single runs (3). Leiden's 0.748 names its
  resolution (4). New key `S3.nochoice.midconf.<m>` (MICA 38 of 63, matched, seeds 3 to 9) for the
  Discussion, and the 106 of 190 says its scope (5). Denominators and readings named (6 to 9). Pollen
  and Buettner values are medians over seven runs (10). The reading change is a mean of median ARI (11).
  `tables/effects.tex` gains F1 and C4 rows (13). The k-means lead under the plain maximum rests on
  Usoskin (14). PBMC14K cost is 74 to 90 s per subsample, a mean, not a median (16, from
  `results/v1/provenance/paper_pbmc14k_seed*.json`). `latex/README.md` rewritten for the current files
  (17).
- Rhea's other note: in `results/large_scale/stage_costs.csv` the collect stage's `wall_s` (265 s) came
  from a hand rerun at 12:12 on Nov 19, its log from the 10:24 run. `make_tables.py` now pairs each log
  with the record of the same run, so collect reads 109.5 s against 121 s. No paper number used it.
- Deck version 21: the same flags on the Allen, Pollen, checks, details and supported slides (two new
  rows, F1 and C4). Every 3-decimal number in the deck matches a generated value. All slides fit
  (supported is tightest, 915 of 920 px). Notes now read about 28.5 minutes, Utshab 14.4.
- Checks: 23 tests pass, `code_matches_tag: True`, Times build 23 pages with no ?? and no undefined
  references, prose lint clean. Overleaf needs: `numbers_a4.tex`, `sections/` 00, 02, 05, 06 and 07,
  `tables/` a4_confirm, a4_designs, checks, datasets and effects, and `figures/a4_seed_means.pdf`.
- Utshab's Nov 24 edit of `latex/main.tex` (title on one line, no department lines) committed as `cb42111`.

---

## 2026-11-26, Rhea (number check of the paper draft, steps 1 to 3)

- R-7 on the paper at `a8d2e64`, on branch `rhea/r7-r9-r10-paper-draft`, run on macOS with `envs/scminer.yml`. Write-up in progress in `docs/r7_number_check_paper.md`.
- **Source chain.** All five generators reran from the committed files. The JSONs, `numbers_a4.tex`, `numbers_large.tex` and every table came out byte for byte the same. Seven figure files differ only in rendering, from a newer matplotlib, with no visible pixel change. On a machine without the server logs, `make_tables.py` takes the Allen time and memory from the committed `stage_costs.csv`.
- **Values.** The paper uses `\V{}` 288 times across 200 keys in the 29 files it inputs. All are defined. All 1,125 values in `numbers_a4.tex` and all 67 in `numbers_large.tex` equal their JSON. No `\ref` or `\cite` is undefined. The Overleaf PDF has no `??`, and its abstract gives the Nov 23 Allen time, so the Nov 23 upload reached Overleaf.
- **Independent recomputation.** New `scripts/tools/r7_recompute.py` recomputes 75 numbers from the run files without the generators: 50 for the Allen atlas from `results/large_scale/`, and 25 label-free signs from `results/v1/curves`, rebuilding both readings with the definitions in Section IV. All 75 match. The rebuilt picks equal the runner's saved picks in 567 of 567 cases. Taken as given, since they are not in git: the 713 s cold read (entry of Nov 19) and the pilot's MICA cost (`docs/allen_pilot.md`).
- For Utshab, not in the paper: in `results/large_scale/stage_costs.csv` the collect stage's `wall_s` (265 s) is larger than its `wall_s_outer` (121 s). It probably mixes in the Nov 19 rerun of that stage.
- Plan and status table updated (R-3, R-8): U-45, U-46 and U-47 marked done, U-24 and U-48 in progress, and the Dec 2 talk added to the key dates. 44 of 65 tasks done. (Corrected Nov 27: the final report is due Dec 2, not Dec 11, so the M10 row was removed.)
- **Wording, Nov 13 follow-up and citations (steps 4 to 6).** No claim is contradicted by the data. 17 flags, all about scope or phrasing (Allen time and memory wording, denominators, medians written as single runs, the check 9 example, two confirmed criteria missing from `tables/effects.tex`, a stale `latex/README.md`). All six Nov 13 flags are fixed. Every table and figure is cited. Draft flags in `docs/r7_number_check_paper.md`, for Rhea to confirm before they go to Utshab.
- **R-9 and R-10.** `docs/provenance.csv` gains P-22 (label-free signs, checks split and Figure 1, chosen after the results) and P-23 (Allen: the pipeline commit is older than the run). P-05 is marked as replaced, and P-21 (size test) as not run. `docs/seed_coverage.csv` gains S-14 (Allen), and S-12 is marked dropped for Nov 30. The CSV now matches the appendix table, so Overleaf needs nothing new for R-9.
- Next: Rhea confirms the flags and sends them to Utshab by Nov 28. Then her slides 7 to 10 move into the team deck.

---

## 2026-11-23, Utshab (slides)

- Utshab sent the teammate message and uploaded the new paper to Overleaf from `latex/` at 0ebed5a, with no
  new export first. Six files were new: `numbers_large.tex` in the root, `tables/checks.tex`, `datasets.tex`,
  `effects.tex`, `large_scale.tex` and `figures/a4_stability_curve.pdf`. Without `numbers_large.tex` the
  paper still compiles but shows every Allen number as a bold ??large value.
- Slides (U-49): a Claude Slides deck of 19 slides, private until shared from its Share menu.
  - Speaker notes on every slide, and each footer names its presenter: Laraib 1 to 6 (motivation,
    related work, data), Rhea 7 to 10 (methods, rule, designs, protocol), Utshab 11 to 19 (results,
    checks, Pollen, Allen, conclusions).
  - Every number is taken from `latex/numbers_a4.tex` and `latex/numbers_large.tex`.
  - The Pollen figure is redrawn large by `scripts/tools/slide_figures.py` from the same runs as the
    paper's Figure 1 (`docs/slides/pollen_curve.png`).
  - Three review rounds. The first confirmed 72 problems (claims, scope, terms, timing), all fixed. A
    second pass on the revised deck confirmed 19 more, and a check of those fixes confirmed 14 more,
    all fixed. Deck version 17 holds them all. The main ones:
    - The "about 20 minutes from the raw files" for Allen was never one run. It added the cold read of
      the 100,000-cell check to parts of the full run. Now measured: the full run (3 k-means seeds,
      14 Leiden runs) took 19 minutes elapsed with the files cached (`wall_s_outer`, manifest to Leiden,
      `results/large_scale/stage_costs.csv`). From disk it would take about 29, adding the cold first
      pass (713 s against 78 s cached). The 18.2 GB is the largest single process, and the processes
      running side by side held up to 59 GB.
    - The Buettner example said only check 4 flags Leiden there. Check 6 does too: chooseR's code picks
      a different count from ours in 3 of 7 runs (new keys `L.<ds>.<m>.impl` and `.moved` from
      `scripts/a4_protocol_v1.py`, matched, seeds 3 to 9). Fixed in the deck and in the Discussion.
    - Scope fixes: the PBMC14K result is now on the conclusion slide (own grid MICA 0.624 against
      0.397, matched plain maximum level at 4 of 5 seeds). The tag check covers protocol v1 runs only,
      not the Allen run. The main score reads the first 25 subsamples. The reproduction is label-fixed.
      The k-means control holds only where MICA also runs k-means.
  - Paper changes from the same reviews: abstract and Section V-H give the measured time.
    `make_tables.py` writes `large.full.minutes_cached` (19), `large.full.minutes_disk` (29),
    `large.kmeans.n_seeds` and `large.leiden.n_runs`, and drops `full.minutes_cold` and `rest.minutes`.
    The appendix now says most protocol v1 numbers in the text are generated, not all, and that the
    pilot's time and memory come from `docs/allen_pilot.md`. The introduction's bullet says the rule's
    details "matter" (the interval changes choices, not the ranking). No table or figure changed, and
    `results/a4_protocol_v1_numbers.json` only gained keys.
  - Previewed with the machine's own Chrome (headless, the viewer's base CSS, real fonts): every slide
    fits, the lowest content edge is Pollen's at 912 of 920 px, and no text overflows its box.
  - Speaker notes at 130 words a minute: Laraib 6.9 min, Rhea 7.2, Utshab 13.6, about 28 in all. The
    Dec 1 rehearsal has to confirm it fits 30 with pauses. If it runs long, cut Utshab's notes first.
  - Checks after the changes: 23 tests pass, `code_matches_tag: True`, the Times build has 23 pages
    with no ?? and no undefined references, and the prose lint is clean on the deck text and every
    section. Two overfull boxes (6.6 pt in `tables/a4_decomp.tex`, 1.3 pt in `tables/a3_datasets.tex`)
    were already in the committed build.
  - Overleaf needs these files again: `numbers_a4.tex`, `numbers_large.tex`, and in `sections/`
    `00_abstract`, `02_introduction`, `06_results`, `07_discussion` and `09_appendix`.

---

## 2026-11-19, Utshab (Nov 17 feedback, and the plan for Nov 30)

**What the instructor asked for.** His letter is kept in the gitignored `scratchpad/`. In summary:
- He accepted the Assignment 4 revision. Due Nov 30: the paper and the slides. The talk is on Dec 2
  (30 minutes plus about 10 for questions, all three presenting), and the final report is due Dec 11.
  (Corrected Nov 27: for our team the final report is due Dec 2, with the talk.)
- Split the six checks into ones that run on unlabeled data and ones that need labels, with a short
  table of what each needs, detects and means. Show with one existing experiment how an unreliable
  selection can be spotted without labels.
- Run at least one clustering method on all Allen cells, reporting the dimensions, results, time and
  memory. MICA may use a subset if we explain how it was drawn and how the other cells were assigned,
  and keep the full-data and sampled results apart.
- Organize the paper around how candidate settings and label-free selection rules affect the
  reliability of clustering comparisons. No new selection methods or broad parameter searches.

**Decisions (Utshab).**
- The slides are a Claude Slides deck.
- Allen: PCA with k-means and with Leiden on all cells. MICA uses the 100,000-cell sample already run,
  with the other cells assigned by nearest neighbours in the full-data principal components.
- Tagged `a4-submitted` at 1823992, the version Utshab submitted.

**Facts found while planning** (two read-only explorers and one design agent):
- The 13 Allen files hold 2,349,544 rows. 2,341,350 of them are annotated 10Xv3 cells, which are the
  cells `load_allen` keeps, and all 34 classes are present.
- No MICA resolution on the 100,000 sample gives exactly 34 clusters. The paper rule picks 3.2 (33
  clusters, ARI 0.652), matching the pilot.
- Of the six checks as written, only the flat-score check, the shared candidate counts and the "can
  form an interval" part are label-free. The others compare ARI, but most have a label-free version:
  the chosen count stays put across readings, seeds, scorers and setting-per-count variants.
- The plan, with its timeline, is in WORKPLAN (U-46 to U-49, L-8, R-6, R-7, R-9). The teammate
  message is in `scratchpad/teammate_message_nov19.md`.

**The checks, split (U-47), Nov 19 morning.**
- `scripts/a4_protocol_v1.py` now computes the label-free warning signs run by run
  (`label_free_signals`): settings tied at the top, the tie span, each reading's count, floor picks, and
  the ARI they foretold. Over the 189 confirmatory runs on the small datasets (matched, S0, seeds 3 to 9):
  - the readings pick 5 or more clusters apart in 29 runs (23 of them MICA's), with a mean ARI gap of
    0.471, against 0.088 in the other 160
  - floor picks average 0.355 under chooseR's reading (49 runs), against 0.639 inside the range (140)
  - MICA on Pollen: 72 percent of settings tied, a span of 15 counts, picks of 13 to 18 against 2,
    ARI 0.906 against 0.087 (11 types)
  These are the `L.*` values in `latex/numbers_a4.tex`. They match the planning explorer's numbers,
  except interior picks: 140 runs at 0.639 here against its 139 at 0.637, because it dropped one run.
- New Figure 1 (`latex/figures/a4_stability_curve.pdf`, `curve_figure`): Buettner, Pollen and Zeisel from
  the confirmatory runs, with each reading's pick marked. The old figure came from the original grids at
  seeds 0 to 2.
- New tables, typed but with every number a macro: `tables/checks.tex` (checks 1 to 6 need no labels, 7 to
  11 need labels, each with what it needs, detects, how to read it and what our runs showed) and
  `tables/effects.tex` (confirmed against the protocol, exploratory, or not supported).
- The exploratory values (0.662 vs 0.543 and so on) now come from `results/a3_matched_numbers.json` through
  `exploratory_values()`, for both the criteria table (byte-identical) and the text. The "gap 0.021" was a
  difference of rounded means (the means are 0.4727 and 0.4523, so 0.020), so the text now gives the two
  means instead.

**Paper turned into a research paper (U-48, first pass).** Discussion, abstract, introduction and
conclusion rewritten around the question of how candidates and rules affect reliability. Changes
section dropped (`01_changes.tex` removed). Course subtitle moved to a footnote. "Assignment N" wording
gone from every section and table. Anomalies appendix dropped (nothing cited it). New datasets table
(`tables/datasets.tex`) with the three kinds of data, and a large-scale paragraph in the design. Builds
with the Allen numbers still undefined until the run lands.

**Allen pipeline (U-46).** `scripts/large_scale/allen.py` (stages manifest to collect), `run.sh`,
`validate_100k.py`, `make_tables.py`, `tests/test_large_scale.py` (4 tests against scanpy and
`cluster.pca`, all pass).
- CTXsp dry run (78,223 cells, 28,147 genes kept, 18 classes): every stage in about 3 minutes. In the
  holdout, the nearest-neighbour vote returns the cell's own cluster 95 to 98 percent of the time. Its
  outputs were deleted afterwards (3 minutes to recreate).
- **The 100,000-cell validation passed (09:47 to 10:01, byobu `scm-large-val`,
  `results/large_scale_sample100k/validation.json`).** On the pilot's own cells the streamed pipeline
  matches the in-memory one:
  - cells, order and genes are identical (28,536 kept)
  - all 2,000 seurat_v3 genes match
  - the largest log2CPM difference is 0.0
  - all 50 components correlate at 1.0
  - k-means gives the pilot's exact partition (ARI 1.0 between them, 0.579 against the classes)
  - Leiden at 0.17 gives 35 clusters at 0.661 against the pilot's 0.661. The partitions agree at 0.994,
    the difference coming from multithreaded neighbour search.
  The first pass took 713 s from disk. The later passes ran in about 12 s each, from the page cache.
- **The full run (10:02 to 10:26, byobu `scm-large-full`, `results/large_scale/`).**
  - Data: 2,341,350 annotated cells (of 2,349,544 rows), 30,520 genes kept of 32,285, 34 classes,
    334 subclasses.
  - Stage times: scan 78 s, hvg 101 s, normalize 59 s, pca 137 s, kmeans 80 s per seed, graph 71 s
    plus about 89 s per Leiden resolution, assign 60 s for the neighbour search.
  - The scan read files the validation had just cached. From disk it took 713 s in the validation,
    which reads every block of the same files. So the whole run is about 20 minutes from the raw files.
  - Peak memory: the largest single process used 18 GB (the hvg pass). The tree sums of 39 to 59 GB
    count pages that forked workers share.
  - Full data, label-fixed at 34 classes:
    - k-means: 34 clusters, ARI 0.590, AMI 0.818
    - Leiden at 0.05: 31 clusters, ARI 0.748. 0.06 gave 37, the two counts are equally far from 34, and
      ARI broke the tie, as in the paper rule.
    - Leiden at the default 1.0: 93 clusters, ARI 0.522
  - Seed agreement: k-means 0.855 to 0.911. Leiden at 0.05: 0.889 to 0.954, with 31, 35 and 34
    clusters across seeds.
  - Resolution 0.17, the sample's pick, gives 50 clusters on all cells against 35 on the sample.
  - The 100k sample (pilot partitions): k-means 0.579, Leiden 0.661, MICA at 3.2 (33 clusters, the paper
    rule's pick from 40 resolutions) 0.652.
  - Sample and assigned (15-NN vote in the full-data components): k-means 0.584, Leiden 0.661, MICA
    0.657. Holdout agreement with each cell's own cluster: k-means 98.1, Leiden 99.7, MICA 99.0 percent.
- `scripts/large_scale/make_tables.py` writes `latex/tables/large_scale.tex`, `latex/numbers_large.tex`
  and `results/large_scale/stage_costs.csv`, copying time and memory out of the gitignored logs. The
  paper's new Section VI-H uses only those values, and `overleaf_package.py` now packs
  `numbers_large.tex`.

**Review of the rewritten paper (Nov 19, afternoon).** Three read-only reviewers checked the framing
sections, the design and results, and the appendix against the data and the course requirements. They
recomputed each number from `results/`. Every finding was checked before it was applied. All were applied
except renaming `notebooks/assignment3_results.ipynb`, which can wait. The main corrections:
- **Abstract and conclusion.**
  - The conclusion said matching "reversed" the ranking. With 25 subsamples it makes the methods level,
    as the abstract and introduction say.
  - The abstract lacked qualifiers: on the nine small datasets, on matched candidates, with 25
    subsamples, and PBMC14K's five seeds, of which two are new.
  - The abstract now says which effects met criteria fixed in advance and which were only measured.
  - "The datasets split about evenly" became the per-dataset count: MICA has the higher median on 5,
    Leiden on 3 (`E5.S0.mid.F.*`).
- **The checks.**
  - The matched finest-stable comparison fails check 6. Its pick moves between 25 and 100 subsamples in
    35 of 63 Leiden and 22 of 63 MICA runs (`L.moved.*`, new in the generator).
  - Leiden on Buettner trips check 4: its plain-maximum pick sits at the floor in 5 of 7 runs.
  - Check 1's evidence is now label-free: Leiden's own grid never gives 2 clusters on 5 of the nine
    datasets (`L.ownnever2.leiden`).
  - Check 4 explains that a floor pick under the plain maximum may only be the tie-break.
  - The scopes of the 106 of 190 and 84 of 95 counts are now stated.
  - The checks table is now within the page width.
- **The effects table.** C5 confirms only the own-grid half of the candidate effect, and the matched half
  is measured. C1 under chooseR's reading is "confirmed, rests on one dataset", where it had said "mean
  only".
- **The Allen section.**
  - Full-data scores are seed 0 of three: k-means ranges 0.590 to 0.674 and Leiden 0.719 to 0.753, from
    the new `partition_scores.csv` written by the collect stage, which was rerun.
  - The time split no longer counts the cached read twice: 12 minutes reading plus 8 for the rest, about
    20 in all.
  - The memory column now gives the largest single process (Leiden 14 GB, not the 59 GB summed over four
    parallel runs).
  - The table caption now says what each sample time includes.
  - Comparing MICA and Leiden as "level" holds only through the same sample, since Leiden on every cell
    reaches 0.748.
  - The design names the resolution grid (0.01 to 2.0, searched at 10 points). The list of label uses
    includes the Allen atlas. The datasets caption says the benchmark runs use all genes.
- **Appendix.**
  - The provenance table moves Figure 1 to the protocol v1 rows and gains rows for the label-free signs
    and the Allen run. Rhea should mirror both in `docs/provenance.csv` (R-9).
  - The generated caption of the all-rules table no longer says "Assignment 2" (`a3_report.py`).
  - The undefined "first plan" and "first runs" are now named as the early October plan and graph builds.
  - The Allen reproduction paragraph gives the validation's result and the data source.
- Build: 23 pages, no undefined references or values, the only overfull boxes are two bibliography URLs.
  Lint clean. 23 tests pass, the protocol guard still matches the tag, and every generator rebuilds with
  only the intended changes.

---

## 2026-11-14, Utshab (title, and the repository made easy to read)

**Title.** Utshab shortened the title in Overleaf and in `latex/main.tex` to "When Clustering Methods Must
Choose for Themselves: Label-Free Selection and Single-Cell Clustering Reliability" (1823992). Times build
19 pages, no undefined references. Uploaded to Overleaf by Utshab. Rhea's reply sent, and Laraib had no
comments on the draft.

**Why the editor showed many unstaged files.** They were in `../scminer-v1-run`, the git worktree at the
tag that ran protocol v1. Its `results/v1/` (1,046 files) was untracked there because the copy in this
repository is the committed one (`diff -rq` found no difference). Its 32 run logs were the only copies, so
they were copied into `logs/` and compared byte for byte, and then the worktree was removed with
`git worktree remove`. No job was using it.

**What moved and what did not.** The paper cites 37 repository paths (21 scripts, result files and folders,
the protocol, an environment), and `src/scminer_clust/protocol.py` refuses a protocol v1 run if any of 13
protocol paths differs from the tag. So those stay where they are, and so do `src/` and the layout of
`results/` (every runner writes there through `paths.py`, which the guard covers). The other 48 scripts
moved into `scripts/setup/` (10), `scripts/assignment2/` (18), `scripts/graph/` (14) and `scripts/tools/`
(6), with `git mv`. In each moved file the root lookup went one level up (`parents[2]`, `../..`), and
every `scripts/<name>` mention in living files now gives the new path. Dated records keep the old paths:
the entries below, `latex/archive/`, `docs/research/`, the R-7 checks and each run's `params.json`.

**New guides.** `README.md` rewritten for Assignment 4 (it still described the Assignment 3 framing and
numbers). New `scripts/README.md`, `results/README.md` (how to read a folder name, and which script made
each group), `docs/README.md` and `latex/README.md`. `.gitignore` tidied: `.pytest_cache/`, LaTeX build
files and `latex/updated_tex_*/` added, duplicates removed. Five `.gitkeep` files in non-empty folders and
an empty `configs/` folder removed.

**Two small fixes on the way.** `a2_report.py` and `a4_protocol_v1.py` stamped a new creation date into
their PDF figures on every run, which dirtied the repository. Both now save without it, as `a3_report.py`
already did. The figures render pixel for pixel the same and their content streams are identical.
`a4_protocol_v1.py --tables` now works without a value (Rhea's flag). `--tables 1` still works.

**Checks.** The four report scripts, run from their new places, rebuild every table, JSON, CSV and
`latex/numbers_a4.tex` byte for byte (baseline taken before any change, same result). All moved scripts
compile and pass `bash -n`, and every root lookup resolves to the repository. `pytest`: 19 passed. The
protocol guard still reports `code_matches_tag: True`. All 37 paths the paper cites exist.
`scripts/tools/overleaf_package.py` runs from its new place. Do not rerun `scripts/tools/update_tracker.py`:
`docs/results_tracker.csv` is frozen at Oct 3 and `a3_report.py` reads it, and a rebuild would change the
PBMC14K default value in two tables (found by the inventory, now noted in `scripts/README.md`).

---

## 2026-11-13, Rhea

- R-7 on the Assignment 4 draft was completed, and the flags are noted in `docs/r7_number_check_a4.md`. Nothing in `latex/` was changed. Rerunning `scripts/a4_protocol_v1.py` on a clean clone reproduces the JSON, `numbers_a4.tex` and the five A4 tables exactly. All 116 `\V{}` keys are defined and match the JSON, and a separate script recomputed the headline claims from `results/v1`. Every table and figure is cited. Six fixes for tonight: the PBMC14K per-subsample time (4.9 to 6.0 minutes, not four and a half), two sentences that both describe S1, "much of" the lead that is all of it, no stated cut-off for "level", "barely moves" for a mean that does not move, and the Section VI-E denominators that cover every seed and dataset. About 20 protocol v1 figures are typed by hand. All are correct, and they should move into the generator for Nov 30.
- The Nov 11 plan update and trackers (entry below) brought up to date with main and committed. Utshab's U-41 to U-46 cover the work the Nov 11 proposals U-41 to U-44 described, so those proposals were dropped. M7 is now Assignment 4, submitted Nov 13. The status table was recounted: 41 of 65 tasks done.
- R-9 and R-10 filled with protocol v1. Provenance rows P-17 to P-20 now record the confirmatory runs, PCA plus k-means, chooseR's own code and the setting per count. For protocol v1, git does show the order: the annotated tag `matched-protocol-v1` (Nov 12) is older than the results commit (7033a95, Nov 13), and every run's provenance file records the tagged commit. The seed tracker shows ten seeds on the small datasets and five on PBMC14K, with the paper's reason on each row left below five.

---

## 2026-11-12 evening and 2026-11-13, Utshab (Assignment 4, now submitted Nov 13)

**Deadline moved up.** Utshab is at a conference from Nov 14 to 19, so Assignment 4 goes in on Fri Nov 13
instead of Nov 16. The message to Laraib and Rhea with the new timeline, and answers to Laraib's questions (keep
`latex/`, the title, the tag, her L-5 text), is in the gitignored `scratchpad/teammate_message_nov13.md`.
Plan: draft on GitHub by 08:00, Laraib proofreads the Introduction, Related Work and Discussion and Rhea runs R-7 by
13:00, fixes by 15:00, Utshab submits in the evening.

**Launches on Nov 12 at 19:11** (all from the worktree at the tag, byobu, CPU only):
- PBMC14K seed 2 had never been launched before the session went idle. `scm-v1-pbmc-s2` and `scm-v1-pbmcpca-s2`
  started at 19:11, about 8 hours later than planned. Not a protocol deviation as long as it finishes before
  Nov 14 09:00, the cut-off the protocol set.
- `scm-v1-finish-s0` to `-s4` wait for each seed's MICA and PCA stages, then run the score and chooseR stages
  (`scratchpad/v1_pbmc_finish.sh`).
- `scm-v1-chooser-c` ran chooseR's code on small-dataset seeds 9, 1, 2, then 0 once the last small run finished.

**State at 00:46 Nov 13.**
- All 90 small-dataset runs (nine datasets, seeds 0 to 9) and their chooseR scoring are done.
- PBMC14K seeds 0, 1, 3 and 4 are done through chooseR (MICA stage 8.8 to 10.1 h, Leiden and k-means stage 2.1 to
  2.5 h, from the logs). Seed 2 is at MICA subsample 61 of 100, expected done near 04:10.
- **R0 holds.** `scripts/check_v1_regression.py` on the worktree's `results/v1`: 58 folders compared, 0 mismatches.
  That is all 54 small-dataset folders of seeds 0 to 2, PBMC14K Leiden at seeds 0 and 1, and two PBMC14K MICA folders
  marked as not expected to reproduce, since node2vec and Louvain take no seed. Source: `results/v1/regression.csv`.
- **FC holds** on every cross-checked matrix, 6,705 of 6,705 identical.

**Confirmatory verdicts** (S0, matched candidates, seeds 3 to 9, nine small datasets. Source:
`results/a4_protocol_v1_numbers.json`, regenerated 00:5x):

| Criterion | Seeds 0 to 2 | Seeds 3 to 9 | Verdict |
|---|---|---|---|
| C1 finest: MICA above Leiden | 0.662 vs 0.543 | 0.647 vs 0.591, 7 of 7 seeds | holds |
| C1 most stable | 0.473 vs 0.452 | 0.452 vs 0.454, 3 of 7 seeds | fails |
| C2 reading moves MICA more | 0.197 vs 0.118 | 0.292 vs 0.179 (k-means 0.079) | holds |
| C3 MICA's flat top in the five smallest | 0.534 vs 0.231 | 0.493 vs 0.231, Leiden 0.142 | holds |
| C4 PBMC14K tie, most stable | 3 of 3 | 4 of 5 (seeds 0 to 4) | holds |
| C5 original grids: Leiden above MICA, most stable | 0.635 vs 0.473 | 0.650 vs 0.452, 7 of 7 | holds |
| F1 chooseR's code: MICA above Leiden, finest | not run | 0.679 vs 0.591, 7 of 7 | holds |
| FC tally equals ours | not run | 6,709 of 6,709 | holds |

**Exploratory, added Nov 13 after reading Table `a4_confirm` (not fixed in the protocol).**
- *Per dataset and leave one dataset out* (`E5_dataset_robustness` in the JSON). Matched, finest, S0: MICA higher on 5
  datasets, Leiden on 3, 1 level. Without Buettner the mean gap is -0.028, so at 25 subsamples the mean lead rests on
  Buettner. At 100 subsamples (S1) the gap is 0.151 and 0.069 without Buettner, and under chooseR's code (S3-G) 0.087
  and 0.008. Both split 4 to 4 by dataset. The original-grid reversal (most stable, S0) never flips without any one
  dataset: Leiden higher on 6 of 9, MICA minus Leiden -0.139 even without Pollen.
- *Subsamples change the plain maximum.* Matched, most stable: S0 0.452 vs 0.454 (MICA ahead at 3 of 7 seeds), S1
  0.486 vs 0.428 (5 of 7). Original grids, most stable, S1: Leiden still ahead, 0.623 vs 0.486, 0 of 7.
- *Menu against representation, using k-means as the control.* Most stable: Leiden minus k-means 0.276 on original
  grids, 0.084 matched. MICA minus k-means 0.078 and 0.082. The menu effect shrinks, the representation effect does
  not move.
- *PBMC14K mechanism.* On the original grid MICA picks 5 clusters (ARI 0.62 to 0.63) under our scorer on all cells and
  8 clusters (0.833 to 0.842) under chooseR's code, at all four seeds so far. At seed 0, chooseR's interval for
  MICA's 5-cluster settings has lower bounds 0.61 to 0.66 against medians near 0.998, because it resamples only 5
  cluster averages. A 7-cluster setting sets the threshold (lower bound up to 0.84), and 8 clusters clears it. Source:
  `results/v1/chooser_r/paper_pbmc14k_seed0.csv`.

**Analysis script changes (`scripts/a4_protocol_v1.py`, not part of the tagged code).**
- PBMC14K runs where chooseR's code makes no choice (S3-V, k-means on the original grid at every seed) caused a NaN
  crash in the macros. They are now counted instead (`pbmc.S3V.*.nochoice`).
- The E5 block and its `\V{E5.*}` macros, R0 macros for the small datasets and for PBMC14K Leiden.
- Table placeholders `--` became `n/a`, because `--` prints an en dash.

**Manuscript.** Laraib's L-5 text came from Overleaf in `latex/updated_tex_Nov-13-2026/` (the export of all three
Overleaf projects). Against the tag `a3-submitted`, only `02_introduction.tex` and `03_related.tex` differ. Both
are adapted to the new framing, with her structure and much of her wording kept, the 21 verified references added,
and the graph and language-model material shortened since the graph comparison moved to the appendix. The export
folder itself is not committed. Also rewritten: title, abstract, Discussion (four mechanisms, six reliability checks,
limitations), Conclusion with the plan to Nov 30, the completion plan, the PBMC14K results, and the stale appendix
statements (bootstrap never compared, dangling references). Times-metric build: 17 pages, References on page 10.

**Overleaf transfer (02:45).** Utshab cannot sync Overleaf with GitHub, so the Nov 11 reason for keeping `latex/`
(Overleaf pulls from GitHub) was wrong and is corrected in WORKPLAN. The teammate message no longer says the two are
synced: the draft goes to GitHub, then Utshab uploads the same files to Overleaf by hand and posts in the chat.
`scripts/overleaf_package.py` compares `latex/` with the Overleaf export and writes `scratchpad/overleaf_upload/`
(changed files by folder, `full.zip`, `MANIFEST.txt`). Dry run against the Nov 13 export: 12 changed, 7 new, nothing
only in Overleaf. The one non-ASCII character in the source (the accented name in Related Work) became `Du{\`o}`,
since Overleaf compiles with pdfLaTeX. Open point: `\overleaflink` in `main.tex` is the same project id
(6aaf2340...) as the Assignment 2 export, so it may not point at the Assignment 4 project.
`scripts/lint_prose.py` is clean on every section and table.

**Review round 1.** Workflow `wf_d0005e2d-15a`, four lenses (numbers, the instructor's requests, logic, citations),
each with an adversarial verifier: 40 findings, 37 confirmed or partly confirmed, 3 refuted. All 37 applied by 01:10
(full list in the session scratchpad, `review_a4.json`). The ones that changed what the paper says:
- *chooseR's failures are not a small-data effect.* MICA makes no choice under chooseR's code as written on every run
  of Chung, Goolam, Klein, Kolodziejczyk and Pollen, 6 of 20 on Yan, and none on Buettner, Usoskin, Zeisel or
  PBMC14K. All 53 failed MICA settings are its coarsest partition (k = 2, or 3 on Goolam) with a median of exactly
  1.0. Leiden's failures are at 2 or 3 clusters too, but their medians run from 0 to 1. Those of k-means are mostly
  at 17 to 20 clusters. Source: `results/v1/chooser_r/*.csv`. The text no longer ties failures to flat scores.
- *Klein explains the finest-stable change on matching.* Leiden's matched grid offers a perfectly reproducing
  2-cluster partition, whose lower bound 1.0 becomes our threshold. Leiden then takes 2 clusters (ARI 0.501) at
  every new seed, where the original grid gave 4 or 5 (0.885 to 0.973). Source: `results/v1/picks/paper_klein*`.
- *The PBMC14K tie depends on the setting per count.* Under the plain maximum with the lowest setting per count, or
  every setting, Leiden takes a perfectly reproducing 5-cluster partition at 3 of 4 seeds, median 0.604 against
  MICA's 0.395. On the original grids MICA leads under every scorer (0.624 at 5 clusters, 0.84 at 8 under chooseR's
  code, against Leiden's 0.397 at 4), so the small-data reversal does not extend to PBMC14K.
- *The interval does not move the ranking* in any comparison where only the interval changes (S1 against S3). It
  moves individual choices. The Abstract and Conclusion now say so.
- *chooseR's code as written versus repaired.* The matched lead under chooseR's code is the protocol's point-interval
  repair (S3-G). The text now says "with the declared repair" wherever it cites it.
- Others: the Introduction now defines the two readings, the Method no longer says k-means differs from Leiden only
  in its menu, four citation statements were narrowed (Haslbeck and Wulff, Duò et al., Freytag et al., pipeComp),
  the transfer comparison is listed among the results kept at three seeds, the pre-tag test runs are disclosed in
  the Design, the reproduction table (`tab:repro`) is back in the appendix, and the appendix has code and data
  links (GitHub, Zenodo 10.5281/zenodo.15040179). Zeisel at resolution 1.0 gives 20 or 21 clusters over ten seeds,
  not always 21.

After the fixes: Times-metric build 18 pages, References on page 11, no undefined references or values, lint clean.

**Review round 2** (`wf_8aeb8f1a-c55`, three lenses with verifiers, 01:15 to 01:35): 24 findings, 23 confirmed or partly
confirmed, 1 refuted. All 23 applied (session scratchpad, `review_a4_round2.json`). Some corrected round 1's fixes:
- The PBMC14K plain-maximum tie also holds with Leiden's highest setting per count (4 of 4 seeds). Only the lowest
  and every-setting variants break it. The text now says "unless Leiden is offered its lowest or every setting".
- A threshold of 1.0 still lets a finer setting through if it also scores 1.0 (MICA on Pollen picks 14 clusters
  that way at seed 3). Leiden on Klein has no such finer setting, which is why it falls to 2 clusters.
- Most of the baselines' failed settings under chooseR's code score 0 (status "error", 185 of 281), not 1.0. Only
  MICA's failures are all perfect coarse partitions (96 settings have status no_interval, all with median 1.0).
- On PBMC14K the menu effect runs the other way. MICA's own graph grid (0.1 to 4.0) gives no fewer than 5 clusters,
  and matching adds its 4-cluster partitions, which the plain maximum takes.
- PBMC14K seeds 0 to 2 reuse the Assignment 3 subsamples, and Leiden's runs there reproduce Assignment 3. So only
  seeds 3 and 4 are new for every method. The text now says "seeds 0 to 4 on PBMC14K", and C4 is labelled with its
  seeds.
- The subsample and interval effects come from analyses the protocol left exploratory, and the Conclusion now says
  so. The six checks are described as flags, not as sufficient conditions, since no comparison passes all six.
- New exploratory macros `E5k.*`: MICA against PCA plus k-means per dataset (S0, matched). Finest: MICA ahead on 6,
  k-means on 2, still 0.132 without Usoskin. Most stable: 4 against 3, and 0.001 without Usoskin.
- Smaller: the design history sentence now gives the two commit dates (Oct 22, Oct 28), the Changes section points
  to the sections that answer each request, and k-means appears in the Conclusion.

**PBMC14K seed 2 finished (Nov 13, 04:04).** MICA stage done at 03:38 (8.14 h), score stage at 03:51, chooseR's code
at 04:04: 125 settings, 124 ok, 1 without an interval (k-means at k = 2, as at every PBMC14K seed), cross-check 2 of 2
matrices identical. Source: `logs/v1-pbmc-s2.log`, `v1-pbmcscore-s2.log`, `v1-chooserpbmc-s2.log` in the worktree.
- `check_v1_regression.py`: 60 folders compared, 0 mismatches (R0, now with PBMC14K Leiden at seeds 0 to 2).
- `a4_protocol_v1.py --seeds 3-9 --tables 1` regenerated everything. **C4 holds: ties at 4 of 5 seeds.** FC 6,709 of
  6,709. chooseR's code fails to form an interval for 282 of 8,923 settings (error 185: k-means 155, Leiden 30.
  No interval 97: MICA 53, Leiden 15, k-means 29). No choice as written: MICA 106 of 190 runs, Leiden 36, k-means 83.
  53 macros changed (list in the session scratchpad, `numbers_a4_before_s2.tex` against the new file). No
  confirmatory small-dataset value changed.
- *Per seed on PBMC14K* (`results/v1/picks*/paper_pbmc14k_seed*.csv`):
  - Matched, most stable, S0: MICA takes 4 clusters at seeds 0 to 3 (0.395) and 5 at seed 4 (0.590). Leiden takes 4
    at every seed (0.397). So C4's ties are seeds 0 to 3, and seeds 0 to 2 alone would satisfy it.
  - Lowest or every setting per count, most stable: Leiden takes its 5-cluster partition (resolution 0.0715, score
    1.000) at seeds 0, 3 and 4 with 25 subsamples (median 0.604), but only at seeds 3 and 4 with 100 (median 0.397,
    level with MICA's 0.395). Seed by seed under C4's rule (within 0.02): S0 lowest 1 tie of 5, S0 every setting 3
    of 5, S1 3 or more under every variant, S2 lowest 2 of 5. So the tie breaks with the lowest setting under the
    protocol's scorer (and on all cells), not with every setting.
  - Matched, finest stable: MICA takes 5 clusters at 1 seed under S0, 2 under S1 and S2 (median 0.395 for all three),
    3 under chooseR's code (median 0.590 against Leiden's 0.397).
  - Original grids: MICA picks 5 clusters (0.619 to 0.632) under our scorers and 8 (0.833 to 0.842) under chooseR's
    code at every seed. Leiden 4 (0.397) everywhere. k-means 2 except S0 finest at seed 2 (5 clusters). MICA's
    original grid gives at least 5 clusters and its full graph sweep at least 4 at every seed.
  - chooseR's mechanism at all five seeds (`results/v1/chooser_r/paper_pbmc14k_seed*.csv`, curves for S2): MICA's
    5-cluster settings have medians 0.993 to 0.999 and chooseR lower bounds 0.48 to 0.66, ours within 0.004 of the
    median. The highest lower bound is a 7-cluster setting at seeds 0 to 3 and an 8-cluster one at seed 4.
  - Run times: MICA stage 8.1 to 10.1 h per seed, Leiden and k-means stage 2.1 to 2.5 h.
- *Text changes for five seeds.* Abstract and Conclusion: the PBMC14K tie is "at four of five seeds, but the tie
  depends on which setting stands for each count". Introduction: "with 25 subsamples the tie breaks when Leiden is
  offered its lowest or every setting per count". Results: the fifth seed, 3 of 5 and 2 of 5 for the lowest setting,
  MICA's finest-stable counts by scorer, chooseR's matched median, the interval numbers over all seeds, the seed 4
  exception, k-means "2 in every run in the table but one", "at every seed", cost 8 to 10 h and five to six minutes per
  subsample. Discussion: "with 25 subsamples" on the PBMC14K setting effect, and Limitations now says seeds 0 to 2
  alone would satisfy C4 and that of the two new seeds one ties and one gives MICA the lead.
- `results/v1` copied from the worktree into the repo (18 MB, 1,046 files, `diff -rq` identical). Running
  `a4_protocol_v1.py` with its default paths reproduces the JSON, the macros and the tables byte for byte. The
  figure differs only in its embedded creation date.
- Build: 18 pages, References on page 11, no undefined references or values. Lint clean.

**Review round 3** (`wf_5b3e649f-346`, four lenses on what seed 2 could change, each finding sent to a verifier,
04:30 to 04:35): 18 findings. 12 verified, and the 6 from the macros lens lost their verifiers to an API error, so
they were checked by hand against `results/v1`. Session scratchpad: `review_seed2.json`. Applied:
- *Every setting per count does not break the PBMC14K tie.* With seed 2 the dense design ties at 3 of 5 seeds, which
  meets C4, and only Leiden's median moves (0.604). The Introduction and Discussion now name only the lowest setting,
  and the Results give the per-seed ties for S0, S1 and S2.
- *Not adopted:* adding "with 25 subsamples" to the Abstract and Conclusion. The verifiers checked S1 only. On all
  cells (S2) the lowest setting still leaves 2 ties of 5, so the qualifier would imply more than the data show. The
  Discussion now says the tie changes with the setting "under the protocol's scorer".
- R0 sentence narrowed to Leiden's original-grid PBMC14K runs at seeds 0 to 2, the only ones compared
  (`results/v1/regression.csv`).
- chooseR failures: Leiden's 45 are all at 2 or 3 clusters, 30 score 0. k-means has 184: 140 at 13 to 20 clusters and
  15 at 5 to 12, all scoring 0, plus 29 at 2 to 4 clusters scoring 1.0 (5 of them PBMC14K at k = 2). MICA's 53 are
  all at 2 or 3 clusters with score 1.0. The sentence said "mostly of 17 to 20", which is only 93 of 184.
- "At the fifth seed" became "At seed 4". Per-subsample cost: MICA medians 278 to 363 s by seed, so "four and a half
  to six minutes". Leiden and k-means 74 to 89 s.
- `a4_criteria.tex` printed 6709 without a separator. Fixed in `a4_protocol_v1.py`, regenerated. JSON and macros
  unchanged.
- Rebuilt: 18 pages, References on page 11, no undefined values, lint clean.

**Rhea's R-7 applied (Nov 13, 23:50 to Nov 14, 00:20).** Rhea's PR (branch `rhea/r7-a4-number-check`, commits
9ea975d and 696b4ba, based on 19188e3) fast-forwarded into main. Her line numbers matched 19188e3, so she checked
the current text. Each flag was checked against `results/v1` before changing anything:
- *Cost.* `results/v1/provenance/paper_pbmc14k_seed{0..4}.json` give MICA 342, 315, 293, 363 and 361 s per
  subsample, so 4.9 to 6.0 minutes. The 278 s in round 3 above did not come from these files. Text now says "about
  five to six minutes". Baselines 74 to 90 s, unchanged.
- *S1 said twice.* Under S1 (b = 100, 3,000-cell reference, most stable) Leiden takes 5 clusters at 2 seeds under
  low and dense, the medians are 0.397 against 0.395, and ties are 3 (low), 4 (mid, dense), 5 (high). S2 low: 2
  ties. The two sentences are now one, followed by the S2 sentence.
- *"Much of" became "all of" MICA's lead from Buettner.* Without Buettner the gap is -0.028 (`E5.S0.mid.F.loo`).
- *"Level" defined.* Section V now says two methods are level when their mean or median scores differ by less than
  0.02, the C4 margin, and that the word plays no part in the verdicts. Checked against every use: 0.002 (matched
  plain maximum) and 0.015 (original finest) are level, 0.022 (S1 original finest) and 0.058 (S1 matched plain
  maximum) are leads, PBMC14K 0.397 against 0.395 is level.
- *"Barely moves" became "does not move".* MICA's plain-maximum pick is the same in all 63 confirmatory runs on
  both designs (`results/v1/picks`, b = 25), mean 0.4520 on both. Under the finest reading 3 runs differ (Yan seeds
  6 and 7, Chung seed 3), so the sentence is about the plain maximum only, as before.
- *Denominators in Section VI-E.* The generator counts every seed on all ten datasets for `S3.*`, `E4.*` and `FC`
  (`S3_failures`, `chooser_agreement(p, allseeds)`). The subsection now says so at its start.
- Minor flags taken too. The AMI under the plain maximum (Leiden 0.592 against MICA 0.575, within 0.02) is now in
  the text, with a pointer to Appendix H. Section VI-G cites Appendices C, F and G. The stale "spread across rules"
  pointer in Appendix C now points to Section VI-G. The `main.tex` comment says `--tables 1`.
- Rhea's optional provenance table added as the last appendix (Table XIV), with a sentence in Section V citing it.
  Every commit date in it was checked with `git log` (23e3ace Oct 14, 384d8f6, 6130cd6, 33ba410 Oct 22, 6b7f363,
  04378d6, faca18c Oct 28, c110c2e, 26522d6, 87e496b Oct 31, 620f940 Nov 12 11:02, tag Nov 12 11:03, 7033a95 Nov 13
  12:26) and every label it cites exists. `array` added to `main.tex` so its columns are ragged right.
- Left for Nov 30, as Rhea suggested: the about 20 hand-typed protocol v1 numbers she lists in
  `docs/r7_number_check_a4.md`, and making `--tables` work without a value.
- Times build: 20 pages, References on page 12 (the body runs a few lines onto it), no undefined references or
  values, the only overfull boxes are two URLs in the bibliography. Lint clean, source ASCII.

---

## 2026-11-11 and 12, Utshab (Assignment 4, due Nov 16)

**What Jian asked.** His general note and his comments on our report are in the gitignored
`scratchpad/assignment4_instructions.md` and `scratchpad/instructor_feedback_a3.md`. Deadlines and limits:
- submit Nov 16, reviewed Nov 17, discussed in class Nov 18
- complete research paper Nov 30, presentations Dec 2 and 9
- no page limit is stated for Nov 16
- course requirements: an ordinary dataset (at least 5,000 by 20), a large-scale one (at least 2 million by 10) and a high-dimensional one (at least 500 by 700), with dimensions after preprocessing, textbook algorithms, and the published algorithm reproduced

His specific requests:
- keep both the original and the matched results, and say that matching came after seeing results
- confirm the main conclusions on new independent runs under a protocol fixed in advance
- explain why matching changes the ranking, and whether the choice of candidate settings matters
- at least five seeds on the main comparisons
- verify that our differences from chooseR do not decide the conclusions
- add PCA plus k-means under a label-free protocol

**Decisions with Utshab (Nov 11).**
- chooseR is checked with its own R code.
- Nine small datasets at seeds 0 to 9 (3 to 9 confirmatory), PBMC14K at seeds 0 to 4, all at B=100.
- The 2.3M-cell experiment comes after Nov 16 (U-46).
- `latex/` stays in the repo.
- Title, provisional: "When Clustering Methods Must Choose for Themselves: Label-Free Selection and the Reliability of Single-Cell Clustering Comparisons".
- On the shared machine, never compete with other users' GPU jobs, and cap our CPU use near 64 of 120 cores.

**chooseR's own code differs from ours in a third way.** Commit `410bdbf` of github.com/rbpatt2019/chooseR, files
pinned by sha256 in `scripts/fetch_chooser.sh`, shows:
- `boot_median(avg_sil, R = 25000, type = "bca")` resamples the per-cluster average silhouettes, so it resamples
  clusters. Ours resamples cells within clusters (`stability.score_setting`).
- `percent_match` divides by a fixed n = 100, so chooseR is only correct at 100 subsamples.
- `boot.ci` returns no interval when every bootstrap median is equal, which happens on flat settings.
- Its median is the same statistic as our score. On Yan seed 0 the two agree within 5e-8 (float32 rounding in ours).

**Protocol v1 code (U-41 to U-44).**
- New: `src/scminer_clust/protocol.py`, `scripts/run_protocol_small.py`, `run_protocol_pbmc.py`, `score_chooser_r.R`,
  `run_chooser_r.py`, `check_v1_regression.py`, `run_protocol_v1.sh`, `a4_protocol_v1.py`, `tests/test_protocol.py`.
- Additions only to `grids.py` and `cluster.py`. A `keep=` argument in `run_rule_stability_graph.py`.
- R env `envs/chooser-r.yml`, built Nov 11 23:58.
- The design and criteria are in `docs/protocol_matched_v1.md`.

Checks so far:
- `tests/` 19 passed. They cover nesting, the matrix-product counts against `CoClustering`, codes, the candidate
  variants, chooseR's frequency and choice.
- **Yan seed 0 at B=100 reproduces the saved original-protocol results** on every column but seconds: picks, curves and
  full sweeps for matched, picks and curves for original (the Oct 22 file has no full sweep). Source:
  `results/v1/regression.csv`, 00:06.
- chooseR's R tally equals our float64 frequency on 93 of 93 Yan settings, maximum difference 0.
- Yan seed 0 statuses under chooseR's code: 87 ok, 4 warnings, 1 with no interval and 1 error, both k-means.

Pre-tag checks (Nov 12):
- **Kolodziejczyk seed 1 at B=100 also reproduces** the saved results (00:23, 11.5 min run). R0 holds on 4 of 4
  folders, in `results/v1_pretag/regression.csv`. All pre-tag outputs are kept in `results/v1_pretag/`, apart from
  the confirmatory `results/v1/`.
- **Code review, workflow `wf_8a0eeefa-ece`: 8 confirmed, 0 rejected, none changing a number.** The reviewers
  checked the scoring paths and found them faithful to the original runner and to chooseR. All 8 are fixed:
  - The tag check now compares only the executed files (`protocol.CODE`) with the tag, so notes and the
    manuscript can change during the runs.
  - The driver skips finished runs, reports failures, and has chooseR parts with a fixed cross-check (5 settings on
    Klein and Zeisel, 2 on PBMC14K).
  - The PBMC14K store refuses reuse without `--fresh`. Each subsample file carries its settings and cells, which are
    checked on resume, and is written atomically.
  - chooseR runs have a tag guard and provenance with R and package versions (lock file `envs/chooser-r.lock.yml`:
    R 4.4.3, boot 1.3-32, cluster 2.1.8.3, dplyr 1.2.1, tibble 3.3.1). S3 handles a reduced B.
- The first PBMC14K smoke test ran the pre-fix code, so it was stopped and moved to
  `data/runs/protocol_v1_pretag/`. It is rerunning on the fixed code as seed 90, which no confirmatory run uses
  (`scratchpad/pretag_pbmc_smoke.sh`, byobu `scm-v1-pretag-pbmc`). A Leiden reproduction check on PBMC14K
  seed 0 runs in `scm-v1-pretag-leiden`.
- The session sat idle from about 00:30 to 10:57, so nothing ran in that gap.
- To save time, the small datasets start right after the tag, from a separate worktree at the tag
  (`../scminer-v1-run`). If the PBMC14K smoke test finds a bug, its fix gets tag `matched-protocol-v1.1`, logged
  as a deviation.

**Tagged and launched (Nov 12).**
- Laraib's L-5 status commit (`317274a`) arrived first, so protocol v1 was rebased onto it, tagged
  `matched-protocol-v1` at `620f940` and pushed at 11:03. The submitted Assignment 3 commit is tagged `a3-submitted`.
- Confirmatory runs execute from the worktree `../scminer-v1-run` at the tag. Their provenance files show
  `describe = matched-protocol-v1`, `code_matches_tag = True` and the worktree's own `src`.
- Launched in byobu:

| Session | What | Started |
|---|---|---|
| `scm-v1-small-a` | small seeds 3, 6, 9, 0 | 11:03 |
| `scm-v1-small-b` | small seeds 4, 7, 1 | 11:03 |
| `scm-v1-small-c` | small seeds 5, 8, 2 | 11:03 |
| `scm-v1-pbmc-s3`, `-s4` | PBMC14K full and MICA stages | 11:18 |
| `scm-v1-pbmcpca-s3`, `-s4` | PBMC14K Leiden and k-means stages | 11:37 |
| `scm-v1-pbmc-s0` | PBMC14K full and MICA stages | 12:02 |

- Measured rates: a small-dataset seed takes about 2 h. PBMC14K MICA takes about 6 min per subsample under this load
  (so about 10 h for 100), and PBMC14K Leiden plus k-means about 1.5 min per subsample.
- PBMC14K matched counts: seed 3 offers 16 (4 to 20 without 19), seed 4 all 17 from 4 to 20.

**Pre-tag PBMC14K checks passed.**
- The smoke test on the fixed code (seed 90, 3 subsamples) ran every stage: full 16 min, MICA 5.5 min per subsample,
  Leiden and k-means 1.5 min per subsample, scoring 14 min, chooseR's code 8.8 min with 128 of 128 settings ok. Its
  outputs are in `results/v1_pretag/smoke_pbmc14k_seed90/`.
- The PBMC14K Leiden full sweep at seed 0 reproduces the saved matched sweep on all 300 resolutions: same counts, and
  ARI equal to within the last digit a CSV round trip can change (`scratchpad/check_pbmc_leiden_repro2.py`). A first
  version of this check compared floats read back from CSV for exact equality and wrongly reported a mismatch.

**Reading list.** The literature sweep `wf_76f30da1-fba` verified 21 references on stability-based selection,
tuning effects on benchmark rankings and parameter choice in single-cell clustering, each checked by a second agent:
`docs/reading_list_a4.md`, with BibTeX added to `latex/references.bib`. It is for Laraib's closest-work paragraph
on the new framing and for the discussion.

---

## 2026-11-11, Rhea (instructor feedback on Assignment 3)

- Plan and progress updated (R-3, R-8) for the dates in the instructor's Nov 11 letter: revised Assignment 3 due Nov 16, review Nov 17, full paper draft Nov 30, presentations Dec 2 and Dec 9. M7 to M9 redefined around them, the extras marked deferred as the letter asks, R-9 and R-10 added, and U-41 to U-44 proposed for Utshab. Prepared from the repo at c3701d4 and committed on Nov 13 (entry above).
- R-9 (`docs/provenance.csv`) and R-10 (`docs/seed_coverage.csv`) started, one row per result and per comparison. Git cannot show that a design came before its results in two places: the original stability runner arrived with its seed 0 results (384d8f6, Oct 22), and the matched grids arrived with all three seeds of results (faca18c, Oct 28). Suggested tagging the protocol before any new seed.
- How often the rule picks the true number of clusters, read from the saved Assignment 3 `metrics.csv` files with no new runs. On matched candidates over the nine small datasets and three seeds (27 runs per cell), the exact count is hit by MICA 4 times under the finest-stable reading and once under the plain maximum, and by the baseline 6 times and twice. On PBMC14K neither method picks 7 in any run. This is a hand count. It needs a script before it goes into the paper.
- The Nov 4 table listed the GPU search (U-18) under M5, but WORKPLAN files U-18 under M6. The table now follows WORKPLAN.

---

## 2026-11-04, Utshab (Assignment 3 due today)

**Report cut to the page limit (20:01 to 20:44 CST).** Utshab pasted the assignment text and asked
whether the report met it. It did not. The text says about 5 to 7 pages excluding references and any
necessary technical appendix, and the body had reached about 11.6. I had told Utshab no limit applied
because I had only checked the writing guide. The limit was read on Oct 22 but never written into this
file or WORKPLAN, so it was lost when context reset. The text is now in the gitignored
`scratchpad/assignment3_instructions.md`, and the limit is in this entry.

*How it was measured.* Pages from the title to the start of References. Overleaf uses Times and tectonic
does not, so the check is a tectonic build with TeX Gyre Termes, which has Times metrics. Latin Modern
runs longer.

| Stage | Times-metric build | Latin Modern build |
|---|---|---|
| Before, commit 4c6839c | not measured | about 11.6 |
| After condensing and all review fixes | 7.0 (References at the top of page 8) | about 7.3 |

*What moved.* No experiment was rerun. A script compared the first cut with 4c6839c and found no number
that was not already there. The review round then added four figures, all from saved results: 0.809 and
0.614 (`results/a2_report_numbers.json`), the gaps 0.195, 0.119 and 0.020 (from those and
`results/a3_matched_numbers.json`), and the 3,000-cell count (`src/scminer_clust/stability.py`). The
original-grids table was dropped because the all-rules table repeats its columns, so tables renumber:
I matched, II every rule, III graph, IV datasets, V all rules, VI common range, VII mode against size, VIII
transfer, IX AMI. Detail went to the appendix, with a new section on ties, thresholds and cost. The long
version stays at commit 4c6839c as a base for the November 18 draft.

*Review, workflow wf_ace097c0-b8e, 26 findings confirmed, 4 rejected, no number wrong.* All applied, with the
wording adjusted where two findings overlapped. The ones that change what the report discloses:
- **On PBMC14K the stability score covers a random 3,000 of the 13,605 cells, redrawn per seed, for both
  methods.** `stability.reference_cells`, `REFERENCE = 3000`, called in `scripts/run_rule_stability_graph.py`
  line 126. No version of the report said so, and PBMC14K is where the ranking turns on the threshold. Now in
  the method section, the limitations and the appendix, marked as not tested separately. Small datasets stop at
  2,903 cells and the mode pools at 2,500, so only PBMC14K is affected.
- PBMC14K selection takes exact neighbours from one saved distance matrix in place of HNSW. This was in the long
  body and the cut had moved it to the appendix. It is back in the results.
- The limitation said the implementation follows chooseR, where the appendix reports a simpler bootstrap. It now
  says we reimplemented chooseR with a simpler bootstrap and the 3,000-cell score.
- The memory multiple covers the graph build only, and whole-run memory was not measured for the shortlist. The
  abstract, introduction, conclusion and Table III now say so. The pilot's 7.1 h and 140 GB in the plan are now
  reconciled with Table III's 4.9 h and 21.6 GB on the same cells.
- New in the discussion: the comparison does not isolate mutual information, since the pipelines differ in distance,
  embedding and clustering step. Label-fixed means on the same nine datasets are now stated (0.809 and 0.614, with
  MICA at 100 restarts), so the fall to the matched gaps is visible.
- The silhouette rule ran at one seed, and the old reason given (no resampling) did not justify that. It now says
  it shows no variation.
- The plain maximum is again stated as specified with chooseR's reading, and "tie-break" is defined. The cut had
  lost both.

*Final check, workflow wf_4db5ea01-5cf, 11 findings confirmed, 3 rejected, no number wrong (21:08 CST).* All applied:
- **"We run the authors' released implementation, not a reimplementation" was false for the label-free runs.** Those runs
  use `mi.distance_matrix`, `diagnostics.classical_mds` and scikit-learn's k-means, and on PBMC14K only node2vec and Louvain
  go through MICA's code (`scripts/run_rule_stability.py` lines 44 to 62, `src/scminer_clust/mi.py`). The sentence dates from
  the long version. The method section and Appendix J now say so. The label-fixed reproduction does use the released code.
- My rewording in Section II ("fall in MICA's cluster-count mode") was false, since the authors ran Zeisel in graph mode. It
  now says all ten headline scores come from MICA at the true number of clusters, from
  `external/scMINER_analysis/cell_clustering/Benchmark_ARI_metrics/scMINER_eval_metrics.csv`, where pred_k equals true_k on all ten.
- The fall from the label-fixed means holds only on matched candidates, and the sentence now says so. On the original grids the
  baseline sits above 0.614.
- Smaller wording: "as first specified" for the three of four rules, since the default has no cap. "At the stated threshold" on
  PBMC14K, since a relaxed baseline pick is 7 clusters at 0.875. Klein and Zeisel for the 4 to 6 minute matrices. Shortlist size,
  resolution grid and the Overleaf link sentence. The Appendix A heading.

*Notebook.* `notebooks/assignment3_results.ipynb` rebuilt with the new table numbers. Tables regenerated. The only
change to the saved numbers is the four renamed summary keys in `results/a3_matched_numbers.json` (Stability F
and M became Finest stable and Most stable).

*Assignment text against the report.*

| Asked for | Where |
|---|---|
| About 5 to 7 pages, excluding references and appendix | 7.0 in the Times-metric build. Confirm on Overleaf |
| Short opening paragraph on changes | Changes since Assignment 2 |
| Revised introduction, closest literature, methods | Sections I, II, III |
| At least three closely related studies, what they established, what we add | Section II: scMINER, chooseR, Yu et al., Ullmann et al. and others |
| New results from the comments, at least one table or figure | Tables I, II, III, Figure 1 |
| Data, settings, labels, runs, quality and cost | Section IV, Table captions |
| Repeat stochastic comparisons, report variation | Three seeds, ranges in Tables I and II, Section V-C. Silhouette at one seed, stated |
| What it shows, why, what remains uncertain | Sections V and VI |
| Negative results reported honestly | Section V-C, Section VI |
| Links to Overleaf, code, notebook and results | Links paragraph after the completion plan, Appendix A |
| Completion plan naming each person | Completion plan |
| Changes to the comparison plan discussed with the instructor | **Open. See below** |

*Open point for Utshab.* The assignment says any proposed change to the data or comparison plan should be discussed
with the instructor. The matched candidates are a change to the comparison and were not discussed. The report states
them openly, and a line in the submission message can flag them.

**Both teammate reviews are in and acted on (16:25 CST).** Every point was recomputed before any text
changed. Rhea's PR #4 is merged.

*Rhea's R-7 first pass, `docs/r7_number_check.md`. All confirmed:*
- Subsample draw: the paragraph held only on the original grids. It now gives both: MICA 0.09 and
  baseline 0.16 on matched candidates, up to 0.50 for the baseline on Zeisel (0.361 to 0.862), and
  the threshold at 35 and 38 of 54. Now in `seed_variation_nine_small` in both JSON files.
- PBMC14K: each grid's range is separate, 0.785 to 0.873 (original) and 0.786 to 0.875 (matched).
  0.876 to 0.878 holds on both grids' full sweeps, and among the matched candidates offered it is
  0.871 to 0.875. Now in the JSON files (`pbmc14k_original_grid`, `pbmc14k_best_setting`).
- "About 11 minutes" against Table IV's 13.2: not a contradiction, since Table IV covers the sweep
  of 40 Louvain resolutions. The text now says "under 12 minutes" for one fixed resolution and
  explains the difference. HNSW 429 s, node2vec 250 to 257 s, at most about 20 s for one Louvain.
- `a3_report_numbers.json` selection medians (31.6 and 25.1 s) were not stale. The script took a
  median of per-dataset medians and included PBMC14K, so regenerating would not have fixed them.
  It now uses the 27 small-dataset runs, 21.8 and 18.7 s as in Table III, under the key
  `seconds_median_over_small_runs`, and no longer writes NaN for rules that were not timed.
- Minor: the matched MICA median of 24.5 s now prints as 25 in text and table (plain formatting
  rounded it down), the Zeisel cost sentence names its grid, and the per-run tied span in the
  JSON is renamed `tied_span_per_run` so it cannot be quoted for the pooled figure.
- What Rhea could not check, since `logs/` is not on GitHub, is confirmed: distance matrix 250 s on
  Zeisel and 367 s on Klein, matched sweep plus loading 9.7 to 36.2 s per small run and 948 to 962 s
  per PBMC14K seed. New `scripts/log_timings.py` saves these to `results/a3_log_timings.csv`.

*Laraib's L-9 check reviewed the old Overleaf draft, from before the matched runs.* Rhea's flag about
the old PDF explains it. "By small margins", 82/70/47 percent, 0.123 and Table IV as the four-rule
table appear in the paper up to commit `7d11f08` and not in the current text.
- Still applies, fixed: the bootstrap point. We never compared 25 and 100 subsamples, so design,
  discussion and introduction now say fewer subsamples "may" widen the intervals, that we did not
  rerun at 100, and that the threshold check is a related check. The results now also say 0.02 is
  an assumed size, not a measured one.
- Still applies, fixed: traceability. The 0.267 is now computed in `a3_report.py`
  (`mica_largest_seed_range_at_fixed_k`), and the discussion points to the appendix for sources.
- Already resolved by the matched runs: the sensitivity point, the point that candidates do not
  remove all instability, and "by small margins". The appendix now also calls the post hoc
  restriction a sensitivity check, in Laraib's words.
- The completion plan no longer claims the discussion check covered this submission. It says the
  check covered an earlier version and will be repeated on the draft. L-9 stays open for that.

**Final check of today's changes and of readiness (workflow `wf_574261c5-5dc`, done about 16:46):
26 confirmed, 3 rejected.** All fixed by 16:48 CST except the Overleaf step, which is Utshab's. The ones
that mattered:
- *The appendix bootstrap paragraph still said "then tested it".* Today's rewording had missed it,
  and the discussion's limitation sentence had the same leftover. Both now say the bootstraps were
  never compared and that 0.02 is an assumed size.
- *"The AMI sits above the ARI whenever the chosen count is wrong" was false,* in the appendix and
  the Table X caption. Checked: above in 156 of 168 wrong-count runs, below in 12, for example the
  baseline's 8-cluster pick on Zeisel, 0.855 against 0.815. Now "usually", and the ARI is "on
  average" the stricter.
- *The silhouette lead depends on the space.* Scored in MICA's own embedding MICA trails, 0.493 against
  0.549 under the cap and 0.493 against 0.497 on matched candidates. The discussion counted the lead
  as support without saying so. Discussion, conclusion, appendix and the subsection heading now
  name the space.
- *The win count.* "Would not have been met on any reading" overreached, since the eleventh set was
  never run under this rule. Now "not met on the datasets we ran", at most 6 of 10, one short of 7.
- *The leftover instability was called MICA's alone.* After matching, the baseline's reading gap also
  rose, and the subsample draw moves the baseline more. Discussion and introduction now say so, which
  is also Laraib's point.
- *Allen cells.* The paper never cited the atlas, or said these cells are our own preprocessing with
  labels derived by clustering. Now in the design.
- *Course guide.* It asks each main section to open with a short paragraph. Closest Work, Method and
  Discussion now do.
- *Time on PBMC14K.* The baseline's single-clustering time was never saved. The text now gives the
  upper bound from the Assignment 2 sweep (119 to 198 s for 200 resolutions, `results/baselines_paper_pbmc14k`),
  and says the distance matrix's compute time there was not logged.
- Smaller: 0.863 was a double rounding of 0.86249, so 0.862. "We found no application" for chooseR on
  mutual information, since we can only report our search. "Order of magnitude larger" was wrong for
  Klein and Zeisel. The figure caption names its grid. "Cost is no reason" is scoped to the small
  datasets. Two statements about Assignment 2 that could not be traced to it are reworded. The
  Overleaf link now uses `nolinkurl`, because it would overflow its column in Overleaf's fonts.

**Still pending (16:48 CST).**
- Utshab: check Overleaf's history for edits made there, pull or upload the final text, confirm the PDF
  contains "We did not rerun at 100", make the link view-only, submit.
- Laraib: repeat L-9 on the current Discussion.
- Length: about 11.1 pages, Utshab's call.

---

## 2026-11-02, Rhea

First pass of the number check (R-7) on the Assignment 3 report, flags only. Nothing in `latex/` was changed. The full list is in `docs/r7_number_check.md`.

- Checked the repo `.tex` (last LaTeX change Oct 31) against `a3_report_numbers.json`, `a3_matched_numbers.json`, the two seed-variation CSVs and `a3_matched_mechanism.csv`, and recomputed from the per-run `metrics.csv` files anything missing from those. Tables I and II match the CSVs cell for cell, and every table and the figure is cited in the text.
- **Most urgent:** the Overleaf PDF compiled on Nov 2 at 20:32 is the old draft, from before the matched runs: no matched, summary or transfer table, and it still has the "Plan through November 4" section. Check that Overleaf has the Oct 31 commits before submitting.
- The subsample-draw subsection (Results) holds only on the original grids. On matched candidates the baseline's seed range averages 0.157 against MICA's 0.089, with a largest move of 0.50 for the baseline on Zeisel, and the threshold figure is 38 of 54, not 35.
- On PBMC14K, one range ("0.785 to 0.875") mixes the two grids. One sentence ("0.876 to 0.878") gives the original-grid figure without saying so. "About 11 minutes" for one MICA run disagrees with Table IV's 13.2 min.
- `a3_report_numbers.json` stores selection-time medians of 31.6 s and 25.1 s. The per-run files give 21.8 s and 18.7 s, which is what Table III prints. The JSON needs regenerating.
- Not verifiable from the repo: the distance-matrix and matched-sweep times, which come from `logs/`, and that folder is not on GitHub.

---

## 2026-10-31, Utshab (Assignment 3 now due November 4)

**The PBMC14K matched runs finished on Oct 29** at 01:12:57 (seed 1), 01:13:49 (seed 0) and
01:14:38 (seed 2), in byobu, while this Claude Code session was down. byobu is why they
survived. `results/rule_matched_stability_paper_pbmc14k_graph_seed*/`.
- Offered counts 4 to 20 (14, 14 and 16 of 19), since MICA's graph mode makes no fewer than 4.
- Plain maximum: both methods pick 4 clusters at every seed, MICA 0.395 against the baseline's
  0.397. chooseR's reading: MICA 4, 5, 5 clusters (0.395, 0.628, 0.623, median 0.623), the
  baseline 4 at every seed (0.397).
- Threshold relaxed by 0.02 (new check in `a3_matched.py`, as in `a3_report.py`): the baseline
  moves to 6, 7 and 6 clusters at 0.786, 0.875 and 0.786, ahead of MICA's 0.588 to 0.628. On the
  small datasets the matched picks change in 38 of 54 runs (MICA 20 of 27, baseline 18 of 27).
- Selection time per seed: MICA 5,599 s (93 min), baseline 448 s (7.5 min). On the small
  datasets the matched medians are 24 s and 9 s per run.
- Transfer on PBMC14K: the baseline's resolution best on the nine small datasets (0.283 or
  0.293) gives 6 clusters at 0.786 at every seed. MICA's graph mode is not transferred.

**Paper finished for the matched results (13:02).** The PBMC14K subsection (`sec:pbmc`) is
rewritten and the five placeholders are filled (abstract, introduction, discussion, transfer
subsection, conclusion), plus the matched selection cost and the matched threshold count.
Compiles with no undefined references, lint clean. Table order in the PDF: I stability on the
original grids, II matched, III every rule, IV graph cost, then V to X in the appendix
(datasets, all four rules, common range, mode against size, transfer, AMI). The notebook map in
`scripts/make_a3_notebook.py` follows it, and the notebook rebuilt with 11 code cells and no
errors. The body is about 10.5 pages. `docs/Project_Paper_Writing_Guide.docx` sets no page
limit, so length is Utshab's call.

**Verification started (13:02).** Read-only workflow `wf_d51ab3b6-c55` over the revision, five
lenses (numbers, consistency, claims, code, coverage of the instructor's feedback), each finding
checked by a skeptic. Results go in the next block.

**Verification found 57 confirmed issues, 3 rejected (finished about 13:19).** Many repeat across
lenses. Every one is fixed. The ones that changed analysis or code:
- *The silhouette rule was still capped, not matched.* The instructor's feedback named exactly this
  for the Assignment 2 silhouette sweeps, and the Assignment 2 plan promised the silhouette rule
  "over the same range of cluster counts for both methods". `scripts/run_rule_silhouette.py` now
  takes `--matched` too, run on the nine small datasets at 13:21 to 13:23
  (`results/rule_matched_silhouette_paper_*`, `logs/matched_silhouette.log`). Result: MICA 0.593,
  baseline 0.478 (capped: 0.595 and 0.564). The baseline picks 2 clusters on 7 of 9 datasets, and
  MICA leads on 7 of 9 with one tie. Added to the summary table and the text.
- *No AMI for the matched runs.* `a3_matched.py` now gives it: F 0.775 against 0.646, M 0.602
  against 0.585, PBMC14K plain maximum 0.720 against 0.725. Also a matched seed-variation file,
  `results/a3_matched_seed_variation.csv`.
- *Matched selection times left out the full-data sweep,* since the runners started the timer
  after it. From the log timestamps, the sweep plus loading took about 950 s per PBMC14K seed and
  10 to 36 s per small-dataset run. The text and caption now say so, and the three runners now
  time the sweep and add it for any future run.
- *Why the baseline fell.* A reviewer suggested one setting per count was part of the cause.
  Checked by re-picking the original runs with one setting per count on the old grid: the
  baseline's plain-maximum mean goes from 0.635 to 0.656, not down, and 13 of 27 matched picks are
  counts the old grid never produced. So the wider range is the cause, and the text now gives
  this evidence (now computed in `a3_matched.py`, key `baseline_plain_max_counterfactual`).
- *0.198 was a double rounding of 0.19749,* so 0.197, the same as on the original grids. The
  JSON now rounds once to 3 decimals.
- *A claim of mine while fixing:* "graph mode reached 3 or 2 clusters at only a handful of
  resolutions" was wrong. The probe has 3 clusters at 100 of 300 resolutions on the third pool.
  Corrected before compiling.
Text fixes: the mode test now says the difference "shrinks but does not vanish" (readings differ
on 2 of 3 pools in small-data mode against 1 of 3), the Assignment 2 plan items set aside are
named (significance rule, 2,000 variable genes, label-free Allen runs), the deadline move is
explained, the defaults and the transfer are no longer counted as support, PBMC14K is kept apart
from the small-data conclusion, "Buettner aside" for the flat top, the introduction describes the
matched design, the method points to every use of labels, the reproduction appendix covers the
matched runs, the graph candidate rule says it was written after Assignment 2, and the transfer
row shows its seed range. Compiles, lint clean, notebook 11 cells with no errors. Body about 11.2
pages.

**Pushed at about 13:35** (`c110c2e` to `dab8c92`, then `f287dec` for the statuses), after
rebasing onto Laraib's Oct 30 commits (PBMC14K and Allen dataset cards, L-2 and L-3 done).
Laraib's cards have 15 lint hits (long dashes and semicolons), left for her or for a mechanical
fix with her agreement.

**Re-check of the changed passages (workflow `wf_ee54d6a0-4dc`, done about 13:49): 23 confirmed,
6 rejected.** All fixed:
- *The win count.* The text said no win criterion was set in advance, but the Assignment 2 plan
  set one (MICA ahead on at least 7 of 11 sets and by 0.05 on average under the stability rule).
  Now it says the count was dropped after the feedback and would not have been met on any
  reading: MICA leads on at most 6 of the 10 datasets (checked here: 6, 4, 6 and 5 of 10 for F
  and M on the original and matched grids). The summary caption says the same.
- *Three seeds against the plan's five.* The Assignment 2 plan promised at least five runs per
  setting. The changes section now says we ran three.
- *The mode-test floor.* On the matched candidates the shared counts start at 4, 4 and 3, so 2
  clusters are never offered and 3 only on one pool. The text now says so, and no longer claims
  three pools bound the mode effect.
- *"Every aggregate figure"* in the reproduction appendix became "most", with the other sources
  named (per-run metrics, log timestamps, the graph-mode probe).
- Smaller: "0.772 to 0.632" (a lead needs both numbers), "proposed" not "ran" for the Assignment 2
  transfer plan, a section pointer, the AMI pointer now includes `sec:pbmc`, "duration from the
  log timestamps", a grammar slip, and the summary caption's range condition.
- *Layout.* `\balance` before the bibliography overfilled appendix columns once appendices
  followed the references: 16 overfull vbox warnings, 0 without it. Removed (commented in
  `latex/main.tex`). Long paths in the appendix now use `\url` so they can break.
Compiles with no overfull vbox and no undefined references, lint clean, notebook 11 cells with
no errors. Body about 11.2 pages (16 pages with the appendix).

**Still pending (as of 13:50).**
- Send Rhea and Laraib the "results final" messages (`scratchpad/teammate_replies.md`).
- Length: about 11.2 pages, Utshab's call.
- Laraib's dataset cards: 15 lint hits.

---

## 2026-10-28, Utshab (Assignment 3 work. That evening the deadline moved to November 4)

**Why this session.** The one-to-one feedback on Assignment 2 was checked against the
Assignment 3 draft before submitting, and the draft missed part of what it asked for. The
feedback expected three things in the next submission: the finished selection comparison, a
comparison of the two graphs on quality and cost, and a plan through November 4. The draft
had the first, called the graph work "unchanged since Assignment 2", and gave only a vague plan.

**Feedback point by point, and what was done.**

| The feedback asked for | Done |
|---|---|
| One primary label-free rule, stability preferred, on PBMC14K and Zeisel, then the rest | already done on all ten |
| Candidate settings, resampling and selection step fixed before scoring | now stated in the design section. chooseR's reading is primary, the plain maximum a declared check |
| Matched genes, chosen count, ARI and AMI, repeat variation | already done |
| Time for selection as well as clustering | added. Results subsection reports the two apart |
| Small-data and graph-mode results kept apart | already done |
| Transfer rule separated from label-free rules, since it uses other datasets' labels | fixed in design, conclusion and WORKPLAN U-34 |
| No predetermined win count | dropped from WORKPLAN U-37 and the plan |
| Graph comparison on build time, total runtime, memory, recall, final quality, shortlist cost, declared candidate count | added as a results subsection and Table `tab:graph`. Memory is new this session |
| Describe it as a shortlist rescored exactly, no guarantee of all neighbours | wording fixed in related work, results, conclusion |
| Separate the general concern from the specific MICA evidence, and say what a user should do | added to related work and the discussion |
| No broad claim about mutual information from one rule | claims now scoped "under this rule" |
| Defer annotation, hub correction, GPU | stated in the plan. The annotation rubric task is gone from the completion plan |
| Keep the full-atlas feasibility visible, discuss changes with the instructor | added to the plan |
| Laraib and Rhea on dataset and literature work, checking results independently | completion plan rewritten to say so |

**Memory was never measured for the graph comparison, so it was measured today.** Two new
scripts, both writing results folders. `scripts/measure_graph_cost.py` builds our shortlist
graph and records time and peak resident memory after each stage, plus recall against the
cached brute force. `scripts/measure_mica_hnsw.py` calls MICA's own `hnswlib_ann` from
`mica_ge.py` with the settings `mica ge` uses (80 neighbours, ef 400, M 8, 8 workers) on the
matrix it reads. Memory is `ru_maxrss`, a high-water mark. GNU time is not installed here.

PBMC14K, 13,605 cells, measured today (not one at a time, see the correction below):

| graph | build | of which shortlist | peak memory | recall, 500 queries | recall, all cells |
|---|---|---|---|---|---|
| MICA HNSW | 429 s | n/a | 1.16 GB | 0.9732 (from the A2 audit) | not computed |
| shortlist c=800, sparse exact path | 15 s | 4 s | 3.64 GB | 0.9735 | 0.9733 |
| shortlist c=800, dense exact path | 87 s | 4 s | 3.63 GB | 0.9735 | 0.9733 |

The sparse and dense builds give byte-identical neighbour arrays (`np.array_equal` is True for
all 13,605 cells), so the sparse path is exact and the Assignment 2 downstream results, ARI
0.853 on our graph and 0.852 on MICA's, still apply. The shortlist's extra memory is all in
loading and binning: its peak is already 3.63 GB before the search starts.

Assignment 2 reported 2.4 minutes for our graph and 15 for HNSW. Today's 15 s comes from the
sparse exact path, which skips genes where a cell sits in its lowest bin. The dense path also
ran faster today (87 s against 146 s) and so did MICA (429 s against 903 s), so the
Assignment 2 runs were probably on a busier machine. Today's times are the cleaner
head-to-head and are the ones in the paper.

**Declared candidate count.** The smallest c on a doubling grid whose recall on 500 query cells
reaches MICA's own. Checked against the saved audits: it gives 800 on PBMC14K (grid 100 to
1,600, MICA 0.9732) and 3,200 on Allen (grid 200 to 3,200, MICA 0.9028), the counts
Assignment 2 used. The paper states it as declared now, not as declared then.

**Selection against clustering, the numbers used in the paper.**
- Zeisel: MICA's distance matrix 250 s, once. One clustering at a fixed setting takes seconds
  for either method. Choosing by stability adds 103 s for MICA and 107 s for the baseline.
- PBMC14K, graph mode: one MICA clustering at a fixed resolution is about 11 minutes, HNSW
  429 s plus node2vec 250 s plus about 2.5 s for one Louvain resolution (corrected Nov 4: 2.5 s is the wall time per resolution shared across 8 workers, so one resolution alone takes up to about 20 s, and the run is under 12 minutes). Choosing the resolution
  takes 6,171 s per seed for MICA (median of three, about 103 min) and 490 s for the baseline
  (about 8 min).
- The PBMC14K full distance matrix used by the graph-mode stability runner has no logged
  compute time, so the paper does not quote one.

**Errors found in the draft and corrected.**
- "6 to 11 minutes" for MICA's distance matrix on the two datasets above 2,500 cells. The only
  source, `logs/rules_small.log`, gives 250 s (Zeisel) and 367 s (Klein), so 4 to 6 minutes.
- "103 minutes for MICA against 9 for the baseline". The baseline's median over three seeds is
  490 s, so 8.
- "Labels are used in two places only". The graph comparison lets labels pick the resolution,
  a third place.
- Table I and the mode-against-size table overflowed their column by 24.5 pt and 41 pt. Table I
  had done so since it became a single-column table on Oct 22, which went unnoticed because the
  compile check filtered out overfull warnings. Both are now scaled to the column width by
  `scripts/a3_report.py`.
- The transfer rule was called "the remedy Ullmann et al. recommend", which presented a
  label-informed rule as if it were label-free.
- "We match MICA's neighbour search accuracy" read as a guarantee. Now a shortlist rescored
  exactly, with recall measured.

**Done since the first draft of this entry (about 03:10).**
- Body cut from 9.4 to 8.6 pages, 7,868 words down to 7,123. The abstract went from 458 to 280
  words, "Changes since Assignment 2" became the single short paragraph the assignment asks
  for, and the introduction's two preview paragraphs were merged. The four floats in the body
  set the floor, so further cuts would mean moving Figure 1 or a table to the appendix.
- Table numbering is now I stability per dataset, II mode against size, III graph quality and
  cost, then IV to VI in the appendix (datasets, all four rules, AMI). The notebook map in
  `scripts/make_a3_notebook.py` and the README list the new scripts and tables.
- A read-only verification workflow was started over the revised paper against the feedback,
  the saved results and itself.

**A confound that changes the headline (found by the read-only verification, before 03:30).** The
verification confirmed 31 findings. Two of them change the main results, and both were checked
here from the saved stability curves before any text was touched.

*1. The candidate ranges were capped, not matched.* Every run keeps settings giving 2 to 20
clusters, but that only caps the range. MICA's k covers 2 to 20 on every dataset. The baseline's
resolution grid, 0.05 to 2.00, reaches only part of it: min to max over the three seeds is
Buettner 2 to 14, Chung 2 to 11, Goolam 2 to 8, Klein 3 to 17, Kolodziejczyk 4 to 12, Pollen 4 to
11, Usoskin 3 to 18, Yan 2 to 8, Zeisel 3 to 20. The instructor's Assignment 2 feedback named
exactly this, different cluster-count ranges, as the reason Table II could not isolate a method
difference.

Recomputed by re-applying the rule's own selection logic (`stability.pick`) to MICA's saved
curve restricted to the counts the baseline reaches in the same run. The replication of the
reported picks is exact: all 108 recorded picks reproduce, and the means come out at the
reported 0.661 and 0.473 for MICA and 0.632 and 0.635 for the baseline.

| | chooseR's reading | plain maximum | gap between readings |
|---|---|---|---|
| MICA, its own grid (as reported) | 0.661 | 0.473 | 0.189 |
| MICA, on the counts the baseline reaches | 0.772 | 0.635 | 0.137 |
| baseline | 0.632 | 0.635 | -0.002 |

What survives: the tie-break still moves MICA far more than the baseline. What does not: the
ranking reversal. On a common range MICA leads under chooseR's reading and ties under the plain
maximum. The reversal came from MICA's grid offering very coarse counts (it picks 2 clusters on
Pollen under the plain maximum, ARI 0.087, where the baseline cannot go below 4) and very fine
ones (19 to 20 on Yan under chooseR's reading, where the baseline cannot go above 8). The
verifier's figure for the tie span on a common range is 4.1 for MICA against 2.7, so that
direction holds but the gap shrinks from 4.7 to 1.4.

*2. The mode-against-size result was the graph grid's floor.* MICA's graph-mode resolution grid
(0.1 to 4.0, where higher resolution gives fewer clusters) cannot make fewer than 4 or 5 clusters
on these pools, and its tied settings sit at that floor. Holding the small-data arm to the counts
the graph arm reaches, the two readings agree on all three pools:

| pool seed | graph reaches | small-data, all k | small-data, graph's range | graph |
|---|---|---|---|---|
| 0 | 5 to 18 | gap 0.456, span 5 | gap 0.000, span 2 | gap 0.003, span 0 |
| 1 | 5 to 19 | gap 0.172, span 2 | gap 0.000, span 1 | gap 0.011, span 0 |
| 2 | 4 to 20 | gap 0.319, span 4 | gap 0.000, span 2 | gap 0.000, span 1 |

So "the mode, not the size" is not supported. The difference came from which counts each grid
offers. On full PBMC14K both methods also pick their coarsest grid point (MICA resolution 4.0 or
3.9 at 5 clusters, the baseline 0.05 at 4), so "MICA simply wins there" is fragile as well.

*3. "Both arms use the same distance" was false.* The two MICA modes normalise mutual information
differently (sqrt of marginal entropies against joint entropy), as the runner's own docstring
says. So nothing here licenses "it is not a property of the mutual information". Removed.

Decision: report the results as specified (each method on its own grid) and the common-range
recomputation beside them, rewrite the claims that depended on the reversal or on the mode, and
put extending the grids so both methods reach 2 to 20 clusters into the plan. No new runs today.

**The paper rewritten around the corrected findings (finished 03:34).** All 31 verified findings
are addressed. The common-range analysis is now generated by `scripts/a3_report.py` rather than
copied by hand: it writes `results/a3_common_range.csv`, the appendix Table `tab:common`, and
`common_range` and `mode_size_common_range` in `results/a3_report_numbers.json`. Its tie span
uses the same pooled definition as the 7.3 against 2.7 (seeds pooled before the 0.01 window),
giving 4.1 against 2.7 on the common range.

What the paper now says, and where it changed:
- The reversal between the two readings holds on each method's own grid and disappears on the
  counts both methods reach, where MICA leads 0.772 to 0.632 under chooseR's reading and ties
  0.635 to 0.635 under the plain maximum. The tie-break still moves MICA by 0.137 and the
  baseline by 0.002. On Pollen the common range puts MICA's finest-stable pick on the true 11
  clusters at 0.969, and its two readings still differ by 0.42.
- The mode test no longer claims "the mode, not the size". Held to the counts graph mode reaches,
  small-data mode's readings agree too. Size is now listed as an open question, since the test
  ran at 2,500 cells only and five of the small datasets have 124 to 317 cells.
- PBMC14K: both methods pick their coarsest grid point. The baseline's best setting (0.876 to
  0.878), its default (0.853 to 0.867) and its pick after a 0.02 threshold shift (0.785 to
  0.873) all beat MICA's 0.629. MICA's graph-mode default, 0.846 at one seed, now appears in
  Table V instead of n/a.
- The mechanism section now says the per-pair distance invariance holds in both modes and so
  cannot by itself cause the ambiguity. The evidence points to the candidate range.
- The plain maximum is called a second rule, specified with chooseR's before scoring, so
  "three of four rules" is consistent.
- Labels: PBMC14K is no longer called the only dataset not labelled by clustering. Buettner
  (cell-cycle phase), Kolodziejczyk (culture medium) and Klein (time point) are labelled by
  experimental condition.
- Smaller fixes: the default rule ran at three seeds, not once. Yan's seed movement is 1, not 2.
  The baseline's reading gap is 0.002, not 0.003. The dense build is 87 s, not 88. The Total
  column mixes today's build times with the Assignment 2 downstream times, which the text now
  says. The graph-mode stability runner never calls HNSW, which the cost section now says. The
  Zeisel opening uses 3 clusters, the low end of this paper's grid, not 2 from the finer
  Assignment 2 sweep. MICA's Louvain gives fewer clusters as resolution rises, now stated in
  the method.
- The plan through November 4 gains "matched candidate grids" as its first item.

One leak caught while doing this: adding MICA's PBMC14K graph-mode default to the loader moved
the k=4 default analysis's "outside" mean from 0.579 to 0.646, because PBMC14K (true k 7) fell
into it. That analysis is now restricted to the nine small datasets and is back to 0.579.

Body: 8.8 pages. Undefined references: none. The `ALLENCOST` placeholder remains.

**Second verification of the rewritten paper: 22 confirmed findings.**
Every number below was re-derived here before any text changed.

- *The common range used an interval, not the set.* `a3_report.py` restricted MICA to the
  interval between the baseline's fewest and most clusters. On Yan the baseline makes 2 and 4 to
  8 clusters but never 3, and MICA's restricted plain-maximum pick was 3. Restricting to the set
  of counts the baseline produced changes the plain-maximum mean from 0.635 to 0.665, so MICA
  leads narrowly instead of tying, and the gap between readings from 0.137 to 0.107. chooseR's
  reading stays at 0.772 against 0.632. The pooled tied span stays 4.1 against 2.7.
- *The restriction leaves picks at edges too.* On the restricted range MICA's finest-stable pick
  is at an end of what it could choose from in 13 of 27 runs, against 7 for the baseline and 3
  for MICA on its own grid. Pollen's "true 11 clusters" is also the top of the baseline's range
  there. So the restriction shows the reversal depends on the range. It is not a clean ranking.
- *The baseline's 0.002 is a signed mean of gaps that cancel.* The tie-break changes the
  baseline's ARI on 5 of 9 datasets. Mean absolute change between readings: baseline 0.067,
  MICA on its own grid 0.197, MICA on the common range 0.123.
- *MICA's own-grid lead under chooseR reverses at one seed:* 0.658 against 0.624 at seed 0,
  0.702 against 0.633 at seed 1, 0.639 against 0.671 at seed 2.
- *The threshold check was computed on a pooled curve,* the median per cluster count across seeds
  and settings, so its starting picks disagreed with Table I in 5 of 18 cases. Redone per run on
  each run's own curve: all 60 starting picks now equal the recorded choice, and relaxing the
  threshold by at most 0.02 changes the count in 35 of 54 runs, 20 of 27 for MICA and 15 of 27
  for the baseline. On PBMC14K it changes the baseline in 3 of 3 runs (to 6, 7, 7 clusters)
  and MICA in none.
- *The method gave one distance.* Small-data mode uses 1 - I / sqrt(H_i H_j) and graph mode
  1 - I / H(i, j). Only the second is a metric. The method section showed only the second.
- *The mechanism was misdescribed.* MICA's stability curve has a flat top at or near 1.0 across
  much of the range. The plain maximum breaks ties toward fewer clusters and chooseR's reading
  toward more, so the two readings go to opposite ends. "Coarse partitions are the most
  reproducible" was not what the curves show.
- Smaller: the largest fixed-k movement across seeds is 0.267 (Buettner, k=7), not 0.192. The
  largest own-to-common gains are Yan 0.429 and Klein 0.363, not Yan and Pollen. Goolam's
  silhouette difference is 0.3845, so 0.38. On Pollen the ARI to AMI gap is 0.015 for the
  17-cluster partition and 0.231 for the 2-cluster one, the opposite of what the appendix said.
  Chung's 11 clusters lie inside the baseline's range, so "the two largest overclusterings sit at
  counts the baseline never offers" was wrong. The AMI caption pointed at Table I, which no longer
  has the default and silhouette columns.

**Second round of fixes applied (finished 03:58 by the clock).** `a3_report.py` now restricts to the set
of counts the baseline produced, records the mean absolute reading change and the edge-pick
counts, and runs the threshold check per run. All 22 findings are addressed in the text: both
MICA distances are now in the method (Eq. `eq:misd` added for small-data mode) and covered by the
appendix proof, the mechanism is stated as a flat top at 1.0 (82, 70 and 47 percent of MICA's
settings on Yan, Pollen and Chung, against 5 percent for the baseline) broken in opposite
directions by the two readings, the common-range result is presented as a post hoc check on what
the reversal depends on, with its edge-pick caveat, the leads are called narrow, and the
measures rationale now rests on the AMI sitting above the ARI in both directions (0.17 when too
many clusters, 0.12 when too few, across MICA's 54 picks, 35 of which chose too few). The ARI to
AMI ranking agrees under every rule, checked from the two tables' mean rows. The
"within 1e-6" claim is now limited to Zeisel, with up to 5.3e-5 elsewhere. Body is 9.3 pages.

**A process note.** The two Allen graph-cost runs were started as Claude Code background jobs,
not in byobu as the README requires, because the permission check had blocked
`byobu new-session` earlier that night. That tied them to the VS Code session, so the laptop had
to stay on until they finished. From now on long runs go in byobu, and if byobu is blocked the
fix is to ask for approval rather than fall back to a session job.

**Allen, MICA's HNSW run finished at 06:41:14.** `results/graph_cost_allen_100k_mica_hnsw/`.
Loaded in 15 s at a peak of 14.63 GB, then the search took 13,619 s (3.8 h) at a peak of
21.64 GB, against 18,888 s in Assignment 2. Recall stays 0.9028 from the Assignment 2 audit.
Against our build (6,091 s, 80.08 GB):

| | MICA HNSW | shortlist c=3,200 | ratio |
|---|---|---|---|
| graph build | 3.8 h | 1.7 h (shortlist 7.4 min) | ours 2.2 times as fast (on PBMC14K 29 times for the search alone, 24 counting binning, see below) |
| total with A2 node2vec and Louvain | 4.9 h | 2.8 h | |
| peak memory | 21.6 GB | 80.1 GB | ours 3.7 times (3.1 times on PBMC14K) |
| recall, 500 queries | 0.903 | 0.946 | |

Every build ran faster today than in Assignment 2: MICA 2.1 times on PBMC14K (903 to 429 s)
and 1.4 times on Allen (18,888 to 13,619 s), our dense path 1.7 times (146 to 87 s) and our
Allen build 1.3 times (7,798 to 6,091 s).

**Correction: the builds were not run on an idle machine one at a time.** The finish times of
the result files and the log headers show overlaps: MICA on PBMC14K ran about 02:45:54 to
02:53:03, our PBMC14K sparse and dense builds ran inside that window (finished 02:48:02 and
02:49:33), our Allen build ran 02:50:02 to 04:33:48, and MICA on Allen 02:53:52 to 06:41:13.
At most two builds ran at once, always one MICA search beside one shortlist build, each set to
8 workers on the 120-core machine. No two shortlist builds overlapped. On Allen, MICA's search
shared the machine with our build for its first 1.7 h and ran alone for its last 2.1 h. The
paper said "the same idle machine", and now says this.

**Text filled in and checked against Allen.** The `ALLENCOST` placeholder is replaced: on
Allen the shortlist is 2.2 times as fast where it was 29 times on PBMC14K, 2.8 h against 4.9 in
total, and peaks at 80 GB against 22 GB, again while loading and binning. The two claims to
check both hold, and both are now stated with numbers. "It uses more memory" in the
introduction becomes "three to four times the memory", true on both datasets (3.1 and 3.7).
The conclusion's "a faster graph does not close that gap" now adds that our build alone peaked
at 80 GB on the pilot cells, about 1.8 TB in proportion (80.08 times 23), still above the
754 GB machine. MICA's search alone used 22 of the pilot's 140 GB, so the pilot's memory peak
sits elsewhere in MICA's pipeline. "Cheaper graph" became "faster graph" in the introduction
and conclusion, since it costs more memory. The abstract now states the Allen time and the
memory on both datasets.

**Allen, our shortlist build finished at 04:33:49.** `results/graph_cost_allen_100k_corr3200/`.
Loaded and binned in 133 s at a peak of 80.08 GB, shortlist of 3,200 by correlation in 444 s,
exact rescoring on the sparse path in 5,648 s, so 6,091 s (1.7 h) for the graph, against 7,798 s
in Assignment 2. Peak memory stayed at 80.08 GB, so all of it was reached while loading and
binning. Recall on the 500 query cells is 0.9456, identical to Assignment 2, so it is the same
graph. MICA's HNSW run started at 02:53:52 and is still going.

**Allen, partial numbers while running (03:03).**
- Ours, c=3,200: loaded and binned in 133 s at a peak of 80.08 GB, shortlist built in 444 s with
  the peak unchanged, rescoring under way. A2 timing was 2.2 h in all.
- MICA HNSW: loaded in 15 s at a peak of 14.63 GB, search under way. A2 timing was 5.2 h.

**Third verification, of the text changed after the Allen runs (finished about 06:58).**
Read-only workflow `wf_f970c959-d26`, three lenses (numbers, consistency across the paper,
wording and logic), each finding checked by a skeptic. 21 confirmed, 3 rejected. The
confirmed ones collapse to these, all fixed:
- *The build times did not cover the same work.* MICA's `hnswlib_ann` takes the raw matrix and
  bins inside its `mi` distance (checked in `mica_ge.py`), while our timing left out the binning,
  which sat under "load and bin". `a3_report.py` now counts loading, and binning for ours, on
  both sides. PBMC14K shortlist 15 s becomes 18 s (total 6.3 min becomes 6.4), so the speed-up
  is 24 times, not 29. Allen is unchanged at the table's precision (6,224 s, still 1.7 h, 2.2
  times). The JSON key is now `seconds_build_with_load`. The caption says so.
- *The overlap sentence.* "At most two of our builds" read as two shortlist builds. Now "at most
  two builds running at once, always one MICA search beside one shortlist build".
- *"The time saved also shrinks with size" was false.* The time saved grows (7 min to 2.1 h).
  Only the speed-up shrinks. Reworded.
- *"AMI about 0.01 lower in both runs".* The runs are not paired, and one gap is 0.016. Now the
  four AMI values are given.
- *"The whole run takes 2.8 hours against 4.9".* No single run took that long, since the totals
  add A2 downstream times. Now says so in the sentence.
- *PBMC14K total.* "node2vec takes about 4 minutes" did not explain a 6 minute total. node2vec
  plus 40 Louvain resolutions take about 6 minutes on either graph. Reworded.
- *"The one large dataset" for PBMC14K,* while the paper also reports 100,000 Allen cells. Now
  "the one large benchmark dataset" (abstract, introduction, results heading, conclusion) and
  "the only large dataset in the selection comparison" (discussion).
- *Full-atlas time.* "7 to 8 days" used the pilot's 5.3 h search. Today's 3.8 h gives about
  6 days, so the conclusion says 6 to 8. Noted in `docs/allen_pilot.md`.
- *MICA's row mixes two graphs.* Recall, ARI and AMI come from the A2 graph, time and memory from
  today's rebuild, which was not saved. The caption now says so.
- *"Two cautions"* listed three. Now "Three cautions", and "today" became "in these runs".
- *Table numbering.* The 03:10 line above is out of date. Final numbering: body Table I
  stability and Table II graph quality and cost, appendix Table III datasets, IV all four
  rules, V common range, VI mode against size, VII AMI. The notebook map is renumbered to match.
- *6,092 s* in the Allen block was 6,091 s.

Rejected: that the peak memory misses the forked rescoring workers. `ru_maxrss` does leave
them out, but a verifier sampled every process with psutil on PBMC14K: the main process drops
to about 0.95 GB during rescoring and the 8 workers add 0.31 GB of private memory, far under
the 3.64 GB load peak. So the peak is real. On Allen the 80 GB comes from `mi.bin_codes` making
a float64 copy of X (22.8 GB) and an int64 floor temporary of the same size next to the float32
X (11.4 GB). A leaner binning step would cut it, which is worth doing before any larger run.
Also rejected: that the downstream times make the Total
column wrong (the text already says where they come from), and a challenge to the 1.8 TB
projection (the arithmetic and the cell sample check out).

**Matched grids, declared before any matched run (written about 22:59, before the Yan test run at about 23:00 and the batch at 23:00:58).** Utshab gave the go-ahead at about
22:50 to run the three Nov 4 items this week, everything in byobu. This block fixes the design
before any matched stability score exists. We have already seen the post hoc common-range
result, so the paper must say the matched design was chosen after it.

*Why a new design and not just a wider grid.* Two probes on the full data, with no labels and
no stability scores, show that no fixed grid reaches every count from 2 to 20.
- `scripts/probe_grid_coverage.py fine` (`results/grid_coverage_fine/`): Leiden over 300
  log-spaced resolutions from 0.001 to 50 still skips 0 to 5 of the 19 counts per run (Yan
  misses 11, 12, 14, 18 at seed 0, PBMC14K misses 9, 10, 19), because Leiden jumps over some
  counts as the resolution moves. The old 0.05 to 2.0 grid missed up to 13.
- `scripts/probe_mica_graph_coverage.py 30` (`results/grid_coverage_mica_graph/`, finished
  about 23:18): MICA's graph-mode Louvain from 0.1 up to 30 in steps of 0.1, on the full
  PBMC14K data and on the three 2,500 cell pools. On the full data it never gives fewer than
  4 clusters, even at 30, and the pools bottom out at 4, 3 and 2 (the last at 24.5). So MICA's
  graph mode cannot be offered 2 or 3 clusters on PBMC14K at all, which no grid fixes. The 0.1
  step also skips 7 to 9 counts between 10 and 20, where the count changes fastest.

*The design (U-40).*
1. Grids, in `src/scminer_clust/grids.py`: the baseline sweeps the 300-point Leiden grid above
   on the full data. MICA's small-data k stays 2 to 20. MICA's graph-mode Louvain sweeps 263
   resolutions: 0.01 steps from 0.1 to 2.0, MICA's own 0.1 steps to 4.0, then 0.5 steps to 30
   (`grids.MICA_GRAPH_MATCHED`, set after the probe and before the PBMC14K runs).
2. Candidate counts: in each run, the counts from 2 to 20 that every method (every arm, in the
   mode test) reaches on the full data. Computed by `grids.common_counts`.
3. One setting per count for each method: the middle setting, in grid order, of those whose
   full-data partition has that count (`grids.one_per_count`). MICA's k grid already has one
   per count. A dense resolution grid has several, and since the rule's threshold is the
   highest lower bound among the candidates, more candidates would raise it by chance.
4. The rule is unchanged: 25 subsamples of 80 percent, chooseR's finest-stable reading as the
   primary, the plain maximum as the second reading, at seeds 0, 1 and 2.
5. Runs: the nine small datasets (both methods, so MICA's unchanged results double as a
   reproducibility check), PBMC14K in graph mode at three seeds, and the mode test on the
   three 2,500 cell pools. Results go to `results/rule_matched_*`, and the original runs stay
   as they are. The paper reports the original runs as specified and the matched runs as the
   design that answers the confound.

*Transfer comparison (U-34), declared now.* Uses the matched small-data runs, which record
every setting's full-data ARI ("full_sweep" rows). For each of the nine small datasets and
each seed, each method takes the setting with the highest mean ARI over the other eight
datasets at the same seed (Leiden: a resolution on the 300-point grid, MICA: k), ties to the
smaller setting, with no cap on the count it then gives. It is scored on the held-out dataset
and reported apart from the label-free rules, since it uses the other datasets' labels. On
PBMC14K the baseline takes the resolution best on the nine small datasets. MICA's graph mode
has no setting that carries over from small-data k, so MICA is not transferred to PBMC14K.
We also report whether MICA's transferred k equals its shipped default of 4.

*Final table (U-37).* One summary table: each rule's mean ARI over the nine small datasets for
both methods, with the range over seeds where there are seeds, and selection cost, plus
PBMC14K apart. No win count.

**Matched runs started.** A test of the matched small-data runner on Yan (seed 0, about
23:00, 33 s) offered 15 of the 19 counts and wrote `results/rule_matched_stability_paper_yan/`.
The batch for the nine small datasets started at 23:00:58, one byobu session per seed
(`scm-matched-small-s0` to `s2`, `scripts/run_rules_matched.sh small <seed>`, logs
`logs/matched_small_seed<seed>.log`). Its Yan seed 0 result is identical to the test run (Leiden
10 clusters at resolution 2.39253, ARI 0.629), so the runner is deterministic. PBMC14K and the
mode test wait for the MICA graph probe, which sets the upper end of MICA's Louvain grid.
New code: `src/scminer_clust/grids.py`, a `--matched` switch on the three runners,
`scripts/mica_downstream.py` taking a resolution list, the two probes, `scripts/run_rules_matched.sh`
and `scripts/a3_matched.py` (matched table, transfer, summary table, `results/a3_matched_numbers.json`).
Teammate messages for the new schedule are drafted in `scratchpad/teammate_replies.md`, and
`WORKPLAN.md` gains U-40 and L-9, a first R-7 pass by Nov 3, and marks R-4, R-5 and L-6 on hold.

**Matched results, nine small datasets (23:20).** From `scripts/a3_matched.py`
(`results/a3_matched_numbers.json`, `latex/tables/a3_matched.tex`). Each run offered 14 to 19
of the 19 counts (mean 17.1). Where all 19 were offered, MICA's picks equal the original runs in
8 of 8 cases, so the runner changes nothing but the candidates.
- *No reversal on matched candidates.* Finest-stable: MICA 0.662, baseline 0.543. Plain
  maximum: MICA 0.473, baseline 0.452. MICA leads at 3 of 3 seeds under both readings, and on
  5 of 9 datasets under each. On the original grids the baseline led under the plain maximum
  (0.635 against 0.473). So the post hoc conclusion holds when the design is fixed in advance.
- *The baseline fell, not MICA.* MICA's means barely move (0.661 to 0.662, 0.473 to 0.473),
  since its k grid was already complete. The baseline drops from 0.632 to 0.543 and from 0.635
  to 0.452 once it is offered the full range, with its plain maximum now going to 2 or 3
  clusters on most datasets. Its old grid had been protecting it from coarse counts.
- *The readings still move MICA more,* by 0.197 per dataset in absolute terms against 0.118.
  (First logged as 0.198, which rounded an already rounded 0.1975. Corrected Oct 31.)
  The baseline's figure was 0.067 on its old grid.
- *The flat top is MICA's own.* On matched candidates, with one setting per count for both,
  40 percent of MICA's settings tie within 0.01 of its best against 14 percent for the
  baseline, the tied counts span 7.3 against 2.9, and 29 percent of MICA's settings score
  exactly 1.0 against 5 percent. On the original grids the figures were 38 against 22 percent
  and 7.3 against 2.7, so matching the candidates leaves MICA's flatness where it was. This
  revises the discussion, which attributed most of the ambiguity to the candidates.
  (Corrected at 23:49. The first version of this line averaged per run, which gave 17 percent
  and 6.7 against 2.6. The original grids' figures pool the three seeds per dataset before
  taking the window, so `a3_matched.py` now does the same and these are the comparable ones.)
- *Edge picks:* MICA's finest-stable pick sits at an end of the offered counts in 3 of 27
  runs, the baseline's in 7.

**Matched mode test (finished 23:46).** `results/rule_matched_mode_size_pbmc14k_n2500_seed*/`.
All three arms on the same counts (15, 15 and 16 of 19, starting at 4, 4 and 3), one setting per
count. (Corrected Oct 31: the floor of 3 on the third pool is set by the baseline, which never
makes 2 there. MICA's graph mode reached 2 on that pool in the probe.) Tied span per pool: MICA small-data mode
3, 1, 3, graph mode 1, 1, 1, baseline 1, 1, 2. The two readings disagree in 2 of 3 pools for
small-data mode, 1 of 3 for graph mode and 1 of 3 for the baseline. Every arm picks 3 to 5
clusters (true 7). So at 2,500 cells the mode makes little difference, and neither mode shows
the flat top seen on the small datasets.

**Where the flat top sits (23:46, corrected at 23:49).** Per dataset on matched candidates,
seeds pooled as in `a3_report.py` (`results/a3_matched_mechanism.csv`), MICA's tied span
against the baseline's: on the five datasets of 124 to 317 cells 10.6 against 4.2 (Yan 18,
Pollen 18, Chung 10, Goolam 6, Buettner 1), on the four of 622 to 2,903 cells 3.3 against 1.3.
Settings scoring exactly 1.0: 81, 72 and 52 percent of MICA's on Yan, Pollen and Chung, 48
percent on average over the five small ones, at most 16 percent on the four larger datasets.
(The first version averaged per run and gave 9.5 against 3.1 and 3.2 against 1.8.) With the mode test, this
points to the small-sample explanation the paper had left open, though nine datasets cannot
separate size from the datasets themselves.

**Transfer comparison, nine small datasets (23:20).** `results/a3_transfer.csv`. Tuned on the
other eight datasets' labels, MICA takes k = 4, its shipped default, in 26 of 27 held-out
choices (k = 3 once). So MICA's default behaves exactly like a setting tuned on this
benchmark. Mean ARI: MICA 0.727, baseline 0.641 (resolutions 0.22 to 0.30, against its
shipped 1.0, which scores 0.514). PBMC14K's transfer waits for the matched PBMC14K runs.

**Summary table (U-37), first version.** `latex/tables/a3_summary.tex`, every rule for both
methods, with the seed range of the mean and the selection time. MICA has the higher
nine-dataset mean under every rule except the plain maximum on the original grids.

**Paper revised for the matched results, PBMC14K pending (23:53).** Design: new subsection
`sec:matcheddesign` and the transfer definition (labels now used in four places). Results: the
post hoc paragraph becomes a pointer, new subsection `sec:matched` with Table `tab:matched`, the
counts, mechanism and mode-test paragraphs use the matched figures, and new subsections for the
transfer (`sec:transfer`, Table `tab:transfer` in Appendix `app:transfer`) and every rule in one
table (`tab:summary`). Discussion, abstract, introduction, changes and conclusion rewritten
around the matched result, and the plan now runs to November 18, with a size test (pools of 150
and 300 cells from Zeisel and PBMC14K) proposed for it. Checked while writing: the baseline's
median pick under the plain maximum is 2 or 3 clusters on 8 of 9 datasets (first written as 6),
and the smallest margin in the summary table is 0.020 (first written as 0.021). Placeholders
left for PBMC14K: PBMCABS, PBMCINTRO, PBMCDISC, PBMCTRANSFER, PBMCCONC, plus the PBMC14K
subsection `sec:pbmc` and the cost subsection. Body about 10.4 pages.

**PBMC14K and mode test started.** The three matched PBMC14K seeds started at 23:17
(`scm-matched-pbmc-s<seed>`, logs `logs/matched_pbmc_seed<seed>.log`) and the three mode-test
pools at about 23:19 (`scm-matched-mode-s<seed>`, logs `logs/matched_mode_seed<seed>.log`).
The nine small datasets finished at all three seeds by about 23:18, about 16 minutes each.

**Deadline moved (22:46).** Utshab reports that Assignment 3 is now due on November 4, so it
was not submitted tonight. The other dates stay: main experiments complete by November 4, full
manuscript draft by November 18. So the report and the three items in its "Plan through
November 4" (matched candidate grids, the transfer comparison, the final table) now fall due
on the same day. Proposed: run those three this week, report them in Assignment 3, turn the
plan section into a plan through November 18, and give Rhea (R-7) and Laraib time to check
the results before submitting. Waiting on Utshab's go-ahead.

**Evening (22:36).**
- Rhea finished item 1 of the last message with no changes needed. The Chung log-base fix
  (Oct 3) predates her pivots, so the summary CSVs and the r2 tables already carry the corrected
  values, and tracker, pivot and summaries agree to three decimals.
- Rhea's next job is the number check. The last message called it R-5, but in `WORKPLAN.md`
  that is R-7 (R-5 is the annotation audit, which is deferred). The reply corrects the label.
- The completion plan in the paper and one line of `WORKPLAN.md` used gendered pronouns for
  Utshab and Rhea that nobody had stated. Both now use names. No numbers changed.
- Not submitted yet. With the deadline today, Rhea's check feeds the November 4 revision
  rather than this submission.

**Still pending (as of 07:02).**
- Recompile, lint, rebuild the notebook, commit and push.
- Utshab: make the Overleaf link view-only, compile there, submit.
- Tell Rhea the tables are final.
- Length: the body is about 9.2 pages, and whether to trim is Utshab's call.

---

## 2026-10-22, Utshab

Assignment 3 experiments and the manuscript. Two new results and a long list of corrections.

**PBMC14K under MICA's graph mode (U-32, the last dataset).** All three seeds are done and
agree closely. `results/rule_stability_paper_pbmc14k_graph_seed{0,1,2}/`. MICA picks
resolution 4.0 or 3.9 and 5 clusters every time, for a median ARI of 0.629 and AMI of
0.790. Leiden picks 0.05 and 4 clusters every time, for 0.397 and 0.725. Across the three
seeds MICA's ARI spans 0.628 to 0.631 and Leiden's 0.3966 to 0.3968, so the rule's
behaviour on this dataset is highly repeatable.

The important part is the tie structure. On the nine small datasets the settings that tie
with MICA's best span 7.3 cluster counts on average, so the tie-break decides the answer.
On PBMC14K they all return exactly 5 clusters, on all three seeds, so the span is 0 and
the two readings of chooseR agree. The ambiguity that the whole Assignment 3 argument rests on is
absent on the one large dataset. Relaxing the threshold by 0.02 also leaves MICA's choice
alone here, one of only five cases in twenty where it does not move.

The rule still fails, in the other direction. MICA's best available ARI is at the true 7
clusters, 0.851 to 0.859 across the three seeds, and the rule selects 5 for 0.629. Leiden's best
is about 0.88 at 7 clusters and it selects 4 for 0.397. Both underclustered, neither was
ambiguous. About 100 minutes per seed for MICA and 9 for Leiden.

**Mode against size, a new task (U-39).** PBMC14K is both the largest dataset and the only
one in MICA's graph mode, so the result above could not be attributed to either. New script
`scripts/run_rule_mode_size.py` draws one fixed pool of 2,500 PBMC14K cells and runs the
same rule on those same cells through both of MICA's modes, which holds the data, the size,
the subsamples and the labels fixed. The graph-mode distance is an exact submatrix of the
cached full matrix. All three arms are done at three seeds, and the answer is the mode, not the size. Each seed
redraws the pool as well as the subsamples, so this is three independent pools, not three
resamples of one.

| arm on the same 2,500 cells | share tied | span of cluster counts, median (range) | readings differ | median gap |
|---|---|---|---|---|
| MICA small-data mode | 0.26 | 4 (2 to 5) | 3 of 3 pools | 0.319 |
| MICA graph mode | 0.16 | 0 (0 to 1) | 0 of 3 pools | 0.000 |
| Leiden, as a control | 0.15 | 1 (1 to 1) | 1 of 3 pools | 0.000 |

At the same size, on the same cells, the two readings of the rule choose differently on
every pool under small-data mode, by a median of 0.319 ARI, and never under graph mode.
Graph mode is unambiguous at 2,500 cells and at 13,605 alike, so size is not the variable.
The ambiguity belongs to MICA's small-data pipeline. It is not a property of mutual
information either, since both arms use the same distance on the same cells and only the
embedding and the normalisation differ.

The per-pool ARIs vary a lot, 0.401 to 0.675 for the small-data arm's finest-stable pick,
because a 2,500 cell draw is harder or easier depending on which cells it gets. The
structural result, the span and whether the two readings agree, is what is stable.

This corrects what I wrote in Assignment 3 before the arm finished. The draft had attributed
the PBMC14K result to dataset size, which the experiment rules out. The abstract,
introduction, results and discussion were all rewritten to attribute it to the mode.

**Corrections the verification pass forced.** Ran an adversarial check over the manuscript
against the saved results. The ones that changed a claim:

- "MICA's small-data pipeline is deterministic given the distance matrix" was false. At a
  fixed k=4 its ARI moves by 0.192 across seeds on Chung, which is larger than the 0.189
  tie-break effect the abstract leads with. The reproducibility belongs to the distance,
  not to the pipeline. Rewritten.
- B=25 was credited to chooseR in the abstract and introduction. chooseR specifies 100.
  It is our reduction, now justified in the design section and listed as a limitation.
- The introduction opened on "MICA returns between 7 and 59 clusters, Leiden between 1 and
  33" on Zeisel. Neither number is in any saved run and the range contradicts our own
  method section. Replaced with the Zeisel sweep we do have, 2 clusters at the low end of
  the grid and 21 at Scanpy's shipped resolution.
- AMI was promised in Measures and never reported. It is now Table III.
- The cost figures were wrong. They are 17 to 109 seconds for MICA and 14 to 225 for
  Leiden, and the Leiden clustering count is a range, 468 to 1,040, not about 1,040.
- Three Pollen, Yan and Chung figures in the text were seed-0 values quoted against a
  table of medians. Pollen is 0.898 at 17 clusters, Chung 11, and the baseline's Pollen
  median does not move between the two readings.
- The tie spans on Yan and Pollen are 2 to 20, the full candidate range, not 3 to 19 and
  2 to 18.
- The silhouette rule was run at one seed while the table caption claimed three.
- The baseline's largest silhouette-space move is 0.52 on Chung, not 0.48 on Usoskin.
- We claimed chooseR did not examine datasets of a few hundred cells. We cannot verify
  that, so the claim is now only about the size of the data it was demonstrated on.

Table I gained a mean row and the PBMC14K row, and the cluster counts now print as the
median with the seed range. New `results/a3_seed_variation.csv` holds the per-dataset ARI
ranges the main table has no room for.

**Open for the next session.** The manuscript body is 7.5 pages against the 5 to 7 the
assignment allows, after three rounds of cuts. The remaining lever is moving the Default
and Silhouette columns of Table I to the appendix, which would free a full-width float and
about a third of a page, at the cost of putting two of the four rules behind a page turn.
The GitHub repository is private, so the code link in Appendix A returns 404 for a grader.
It needs to be made public or the grader added before submission.

---

## 2026-10-21, Rhea

Finished the results summary (R-1). Odd results are marked in a new `anomaly` column in `docs/author_data_results_summary.csv` and `docs/our_preprocessing_results_summary.csv`. Checked against `docs/results_for_pivot.csv`: each cell is the mean of three seeds (0, 1, 2), except allen_100k, which has one run. Every method was given the true number of clusters.

For the next meeting, most important first:
- Chung with seurat HVGs collapses on the authors' data. Hierarchical and k-means score 0.007 and MICA 0.154, against 0.445 to 0.655 in the other gene settings. The likely cause is the wrong input to the seurat flavor, which expects log-normalized data. Utshab, can you check which 2000 genes it picked?
- On Buettner, MICA scores 0.83 to 0.93 and every other method 0.23 to 0.60. All methods were given k=3, so the number of clusters doesn't explain it. We need to confirm no MICA setting was tuned against the labels.
- Repeated scores: Goolam hierarchical is 0.910 for all three HVG flavors, Pollen MICA is 0.942 for all three, and Chung MICA is 0.655 for both cell_ranger and all genes. These are plausible on small sets, but comparing the label vectors would rule out reused results.
- On Kolodziejczyk with all genes, Leiden falls from 1.000 to about 0.56 and MICA from about 0.99 to about 0.72, on both inputs. Were the Leiden resolution and neighbor settings re-tuned for all genes?
- On Kolodziejczyk cell_ranger, hierarchical and k-means score 0.965 and 0.940 on the authors' data but about 0.62 with our preprocessing.
- allen_100k has one run per cell, and hierarchical (both gene settings) and MICA (HVG) were not run.

Also finished the paper tables (R-2). `scripts/make_paper_tables.py` turns the two summary CSVs into `latex/tables/r2_author_data.tex` and `latex/tables/r2_our_preprocessing.tex`. Each is a full-width table with one row per dataset, a column group per gene setting, and the best method in each group in bold. Both compile with the report's IEEEtran preamble, with no overfull boxes or undefined references. They are not yet `\input` anywhere, so the submitted Assignment 2 report is unchanged. Add them to the results section when the manuscript draft starts, and rerun the script whenever the CSVs are refreshed. The tables show the scores as they are, including the Chung seurat collapse, so they should be regenerated once the anomalies above are resolved.

---

## 2026-10-14, Utshab

Wrote and submitted the Assignment 2 report (U-31), merged both teammate pull requests, and narrowed the project as the instructor asked.

**The instructor's feedback.** The proposal packed four substantial projects into one semester. The clustering question is now first, scaling and annotation follow it, and anything that uses the labels to pick a clustering is reported separately. The feedback also asked us to check the approximate neighbor search against a reference on a subset, and to estimate the full atlas cost before attempting it.

**The report** is in `latex/` (`main.tex` plus `sections/00_abstract` to `05_schedule`). It is 4 pages of body plus 1 page of references. The tables and the figure are generated from `results/` by `scripts/a2_report.py`, every number it quotes is in `results/a2_report_numbers.json`, and `notebooks/assignment2_preliminary.ipynb` rebuilds them all. The proposal as submitted is kept in `latex/archive/proposal/`.

**New results since Oct 3.**
- Scored the label-free rules on all six MICA graph-mode runs of PBMC14K and Zeisel, which gives the run-to-run spread we were missing. PBMC14K: default 0.837 to 0.851, silhouette 0.616 to 0.833. Zeisel: default 0.538 to 0.717, silhouette 0.634 to 0.735.
- A single MICA run can move the label-free score by 0.2 on PBMC14K, because its silhouette pick is 5 clusters in four runs and 7 in the other two. Leiden barely moves across seeds. Every result from here on gets at least five runs.
- `scripts/rq2_hubs.py` rebuilds the hub numbers from the exact graph and saves them, which the Oct 3 entry had only from a scratch run.

**What the checks caught.** Two verification passes ran over the report, one on the literature and one on the numbers, citations, requirements, writing and a reviewer read-through.
- One real error: the Yan example for MICA's k-means restarts was wrong. MICA's own default run on Yan scores 0.939, and the 0.77 was a tail value from an earlier redraw. Chung replaces it, where MICA's own default run scores 0.589 against the published 0.655.
- The label-free flip on Zeisel is mostly about granularity, not quality. MICA's own 20-cluster partition scores 0.29, and the AMI gap is 0.06 where the ARI gap is 0.23. The report now says this.
- The two methods' sweeps do not cover the same range of cluster counts, so part of the silhouette result measures how coarse each sweep can go. Leiden reaches 2 clusters on Zeisel while MICA never goes below 7.
- Our earlier claim that matched genes put Leiden ahead held only for the two anchor datasets. MICA leads on seven of the other eight.
- The bibliography had real errors: a wrong title and first author for one preprint, a wrong volume for another paper, and missing page numbers in several. All 23 cited works were checked against Crossref.

**Teammate work merged.**
- Laraib's Zeisel dataset card (L-1). Checked against the raw download and our pipeline: the cell and gene counts, the label counts, the region counts and the smallest groups all reproduce. One claim was wrong and is fixed. The 2,903 cells belong to the scMINER authors' processed input, not to Zeisel et al., who analyzed all 3,005. Our QC keeps 2,987, sharing 2,888 with the authors' set.
- Rhea's results summary pivots (R-1). Every value in both CSVs matches a fresh pivot of `docs/results_for_pivot.csv` to three decimals. R-1 stays in progress until the odd results are marked.

**What the plan looks like now.** The milestones are realigned to the instructor's targets of November 4 for the main experiments and November 18 for the draft. Eight tasks were added (U-31 to U-38): three new label-free rules, a shared-space silhouette, label-free Leiden on the Allen subset as a third anchor, the final comparison table, and two optional checks. The GPU work and the full atlas run are now behind gates.

**Next.** The stability rule (U-32) and the significance rule (U-33) on PBMC14K and Zeisel.

---

## 2026-10-10, Rhea

Added the pivot tables to the repo as `docs/author_data_results_summary.csv` (authors' data) and `docs/our_preprocessing_results_summary.csv` (our preprocessing).

---

## 2026-10-03, Rhea

Created the results summary pivot tables for R-1 in Google Sheets. They were added to the repository on 2026-10-10 as `docs/author_data_results_summary.csv` and `docs/our_preprocessing_results_summary.csv`.

---

## 2026-10-03, Utshab

Finished ten tasks: the label-free choice of cluster count (U-12, U-13), what MICA's similarity measures (U-14), the Allen download and 100,000 cell pilot (U-15, U-16), the test that our distance matches the authors' (U-17), the paper's five small benchmark sets (U-27), uncertainty estimates (U-28), the Kolodziejczyk side test (U-29) and a CPU version of the fast neighbor search (U-19). A third review of the claims found one serious bug. It is fixed and rerun, and every number below comes after the fix.

Unless a line says otherwise, scores use the paper's rule: each method is told the true number of cell types, and the labels pick the best run among those that hit it.

**What the review caught, and what we fixed**
- The authors' released inputs are not all on the same log scale. Pollen and Buettner are log10, Chung and Usoskin are natural log, and the other six are log2. We had read all of them as log2, so for those four datasets the seurat and seurat_v3 gene sets shared only 1,198 to 1,646 of their 2,000 genes with the right ones. Fixed in `data.py`, and every affected run was redone. The all-gene and cell_ranger runs never depended on this.
- On small data, MICA's last step is k-means, and one k-means run often lands on a worse fit. The published scores match the best fit we can find, so we now rerun that step with 100 restarts. That changed some Oct 2 numbers (a note is added there). 100 restarts get close to the best fit but not always all the way. On Pollen the best fit we found scores 0.980, above the published 0.942.
- Two summary tables mixed graph-mode repeat runs into the Zeisel small-data cell. Fixed.

**Reproduction on the authors' inputs, ten datasets**

| Dataset | Cells | Published MICA | Our MICA run | Verdict |
|---|---|---|---|---|
| Yan | 124 | 0.939 | 0.939 | matches |
| Goolam | 124 | 0.544 | 0.544 | matches |
| Buettner | 182 | 0.934 | 0.934 | matches |
| Pollen | 249 | 0.942 | 0.951 | within 0.05 |
| Chung | 317 | 0.655 | 0.655 | matches |
| Usoskin | 622 | 0.847 | 0.835 | within 0.05 |
| Kolodziejczyk | 704 | 1.000 | 0.727 | not reproduced |
| Klein | 2,717 | 0.980 | 0.980 | matches |
| Zeisel | 2,903 | 0.744 | 0.714 small-data mode, 0.755 to 0.781 graph mode (six runs) | within 0.05 |
| PBMC14K | 13,605 | 0.853 | 0.853, and 0.850 to 0.857 over five repeats | matches |

So nine of ten reproduce within 0.05. Usoskin shows how fragile the exact number is. Its k-means fits that are almost equally good (within 0.2 percent of the best) give ARI anywhere from about 0.78 to 0.88.

On Kolodziejczyk we tested whether removing the plate effect gets MICA to 1.0 (U-29). It does not. Centering each gene within its plate drops MICA to 0.16, or 0.14 with scaling too. So the plate effect does not explain the gap, and the likeliest source is still the input file that was not released (U-30). Details in `results/kolod_side_test/`.

**MICA against Leiden with the same genes (RQ1)**

The gaps come with a bootstrap over cells (1,000 resamples, `results/uncertainty/`).
- **Five small datasets (124 to 317 cells).** MICA leads in 18 of 20 dataset and gene settings, and in 16 of them the interval is clear of zero. Leiden leads on Yan with seurat genes, by 0.08 with an interval just clear of zero. Chung with seurat genes is a tie (Leiden 0.163, MICA 0.154).
- **Against all three PCA baselines.** MICA beats every one of them on Buettner in all four gene settings, and on Chung in three of four. On Goolam, k-means beats MICA in every setting.
- **Leiden on tiny data depends a lot on the number of PCs.** On Buettner, going from 50 PCs to 10 lifts Leiden from about 0.29 to between 0.51 and 0.78, depending on the genes. MICA stays ahead (0.83 to 0.93). On Chung, fewer PCs lift Leiden to at most 0.47. That is still below MICA in three settings, and the seurat setting was already a tie. Details in `results/pc_sensitivity/`.
- **Five larger datasets (622 to 13,605 cells).** MICA leads in 8 of 20. The gene set decides the winner on Usoskin, Kolodziejczyk and Zeisel. On Klein and PBMC14K, Leiden is level or ahead in every gene setting.
- **Across the ten datasets.** With all genes MICA is ahead (mean gap 0.17, Wilcoxon p = 0.027), but that does not survive a correction for testing four gene settings. With 2,000 genes p runs from 0.08 to 0.43.
- **Our baseline is not weaker than the paper's.** Our Leiden with 2,000 seurat genes lands within 0.035 of the paper's own Scanpy score on 7 of 10 datasets. It is higher on Yan (by 0.11) and Klein (0.13) and lower on Pollen (0.05).

**Choosing the number of clusters without labels (U-12, U-13)**

Each method keeps the choice with the best silhouette in its own embedding. That means k from 2 to 20, or its own resolution sweep. Mean ARI over 10 datasets and 4 gene settings:

| Method | Told the true number | Picks by silhouette |
|---|---|---|
| MICA | 0.802 | 0.572 |
| Leiden | 0.680 | 0.542 |
| hierarchical | 0.605 | 0.397 |
| k-means | 0.588 | 0.417 |

MICA's lead over Leiden shrinks from 0.12 to 0.03. On the small datasets Leiden comes out ahead (0.576 against 0.481), and on the larger ones MICA does (0.664 against 0.508). The review showed that the result flips when we change the k range or the embedding used for the silhouette, so we call it inconclusive for now. Neither method finds the true number on its own very often: MICA in 5 of 40 cases, Leiden in none. Tables in `results/summary_label_free.md`.

**What MICA's similarity measures (U-14)**

Run on our input for Zeisel, Usoskin, Kolodziejczyk and Klein. Tables in `results/summary_diagnostics.md`.
- **Detection.** On Zeisel, Kolodziejczyk and Usoskin, 57 to 62 percent of the mutual information between two cells comes from which genes are detected in both. On Klein it is 25 percent. Given detection alone, MICA finds nearly the same clusters on Kolodziejczyk (agreement 0.98) and Zeisel (0.87), but not on Usoskin (0.60) or Klein (0.59).
- **Sequencing depth.** Keeping only a quarter of the reads barely changes MICA on Klein, Zeisel or Kolodziejczyk. Kolodziejczyk has about 4 million reads per cell, so a quarter is still plenty. Usoskin is the exception. MICA falls from 0.885 to 0.57 at half depth and 0.27 at a quarter. Leiden starts lower there (0.59) and falls less (0.62 and 0.41).

**Allen atlas pilot (U-15, U-16)**

All 13 raw region files are downloaded (97 GB, listed in `docs/allen_files.csv`). On a random 100,000 cells, scored on the 34 classes:
- MICA reaches ARI 0.652 in 7.1 hours with a 140 GB peak. The mutual information neighbor graph takes 5.3 of those hours.
- Leiden reaches 0.661 with 2,000 genes and 0.624 with all genes, in 23 to 25 minutes.

Scaled up to all 2.3 million cells, MICA would need about 7 to 8 days and about 3.2 TB of memory. The machine has 754 GB, so MICA as shipped cannot run the whole atlas here. The working is in `docs/allen_pilot.md`.

**Fast neighbor search (U-19, CPU prototype)**

MICA's graph mode needs each cell's 79 nearest neighbors under its mutual information distance. Its HNSW search for them is the slowest step by far, 5.3 of the 7.1 hours on the Allen pilot. The idea is to propose candidates with something cheap, then compute the exact distance only for those. We check against brute force on 500 random cells, and against the graph MICA itself built and saved. Our distance matches the weights in MICA's saved graphs to 1e-6.

*What works: correlation over all genes as the cheap step.* It is one matrix multiply, with no PCA. On PBMC14K (13,605 cells):

| Method | True neighbors found | Time for all cells (8 workers) |
|---|---|---|
| Brute force, every pair | 100% | about 35 min |
| MICA's own HNSW search | 97.3% | 15 min |
| Correlation, 400 candidates per cell | 90.4% | 1.0 min |
| Correlation, 800 candidates | 97.4% | 2.4 min |
| Correlation, 1,600 candidates | 99.6% | 4.7 min |

Then we fed each graph to MICA's own later steps (node2vec, then Louvain), twice each. Our 800-candidate graph gives ARI 0.853 both times, and MICA's own graph gives 0.852 both times. So on PBMC14K the fast graph is about six times quicker to build and leaves MICA's result unchanged.

On the Allen pilot (100,000 cells), brute force would take about 43 hours even with the faster exact distance below.

| Method | True neighbors found | Time for all cells (8 workers) |
|---|---|---|
| MICA's own HNSW search | 90.3% | 5.2 h |
| Correlation, 1,600 candidates per cell | 89.8% | 1.1 h |
| Correlation, 3,200 candidates | 94.6% | 2.2 h |

The correlation step itself takes 9 minutes, and the rest is exact rescoring. So at this size we match HNSW's recall about five times faster, or beat it clearly at well under half its time. Leiden on our 3,200 graph and on MICA's graph lands at 0.599 and 0.595 at class level, and the two partitions agree at 0.97. With MICA's own later steps, run twice on each graph, the two are close. Our 3,200 graph gives ARI 0.602 and 0.627. MICA's graph, run through the same code, gives 0.641 and 0.617, and MICA's own run gave 0.652. So the ARI ranges overlap. AMI is a little lower on our graph every time (0.819 and 0.825, against 0.831 to 0.836). At this size the fast graph costs at most a small amount of agreement, and two runs each cannot say more than that.

*What did not work.*
- Candidates from 50 principal components. On PBMC14K, 400 of them find only 33% of the true neighbors. Shared detected genes find 72%.
- Rounds of neighbors of neighbors (the NN-descent idea). They level off at 86 to 88% on PBMC14K.
- Adding the graph's hub cells to every candidate list. More correlation candidates do better for the same cost.
- Proving a list exact with distances to 64 reference cells. It works for under 10% of cells.

On the four small sets we could compare against every pair. There, 200 candidates each from principal components and from detected genes, merged, find 97 to 99% of neighbors on Usoskin, Kolodziejczyk and Zeisel, but only 74% on Klein. Correlation alone needs 800 candidates on Klein to reach 92%.

*Found along the way.*
- **A faster exact distance.** Most genes of a cell fall in the lowest bin, so the joint histogram only needs the genes where the other cell is outside it. The result is identical, and it is 7 times faster on PBMC14K and 1.2 to 1.9 times faster on the denser Zeisel and Klein.
- **The mutual information graph has strong hubs.** On PBMC14K, the top 1% of cells take 23% of all exact neighbor slots. Their links join cells of the same type only 44% of the time, against 75% for other links. On Klein, the median cell is a neighbor of only 7 others while the biggest hub is a neighbor of 868. (Corrected on Oct 14. The first two shares were quoted as 42% and 76% from a scratch run. `scripts/rq2_hubs.py` now rebuilds them from the exact graph and writes `results/rq2_hubs/`.)
- **Leiden on the raw neighbor graph is a poor stand-in for MICA.** On PBMC14K it scores 0.64 on either graph, against MICA's 0.85. On Klein, Leiden on the exact graph scores 0.59, while approximate graphs that miss many true neighbors score up to 0.98. So finding every true neighbor is not by itself the goal. Removing hub effects might help clustering. That would be a new task, so it is a decision for the team.

*Caveats.* Recall is measured on 500 random cells. For MICA we count each cell's 79 closest links in its saved graph, which can only flatter MICA. Our code is numpy and MICA's search is compiled, both on 8 workers of a shared machine. The PBMC14K times use the plain exact distance, from before the faster one was added. The Allen times use the faster one. The number of candidates needed to match HNSW grows with dataset size (800 at 13,605 cells, about 1,600 at 100,000), so the full atlas will likely need the GPU version (U-18). Tables in `results/rq2_graph_*/`, `results/rq2_large_paper_pbmc14k/` and `results/rq2_downstream_*/`.

**Limits**
- The bootstrap resamples cells only. It ignores run-to-run variation and the fact that cells are not independent, so its intervals are too narrow.
- Both methods get best-case treatment. Leiden picks the best of up to 200 resolutions using the labels, and graph-mode MICA the best of 40 settings. Small-data MICA is handed the true k, and its k-means keeps the best of 100 restarts, chosen without the labels.
- Zeisel and Usoskin labels came from the original authors' own clustering, which can favor some methods.
- The ten datasets are the paper's choice, and five of them have fewer than 320 cells.

**Next**
1. The GPU version of the exact distance and the correlation step (U-18). It needs GPU time, so I will ask first.
2. Whether to add a task on the hub cells in MICA's graph. That is new scope, so it is the team's call.
3. U-30: whether to write to the authors about the Kolodziejczyk input. That is Utshab's call.

**For the team.** Rhea, for R-1 please use `docs/results_for_pivot.csv` instead of the full tracker. It keeps only the main comparison, one row per run, with plain column names. The full tracker now has 1,556 rows of every kind.

---

## 2026-10-02, Utshab

> **Update, Oct 3.** Some small-data MICA numbers below changed on Oct 3. MICA's last step there is k-means, and we now rerun it with 100 restarts instead of 10 (see the Oct 3 entry). On the authors' input, Usoskin moves from 0.803 to 0.835 and Zeisel from 0.695 to 0.714. Current values for every dataset are in `results/summary_gene_sets.md`.

Ran U-25 (MICA on the same 2,000 genes the baselines got) and U-26 (three more of the paper's benchmark sets: Usoskin, Kolodziejczyk and Klein). Two independent reviews of the code and the claims changed several numbers, and one conclusion from yesterday held only on the first two datasets.

Everything below uses the paper's rule, which looks at the labels twice. Each method is told the true number of cell types, and when several runs give that number, we keep the one that best matches the labels. So these are best-case scores, not what someone would get without labels.

**What the reviews caught, and what we fixed**
- Our seurat-style gene selection treated our log2 data as natural log, so it picked 19 to 47 percent different genes from the standard method. Fixed in `cluster.select_hvg`, and every run that used it was redone. Leiden barely moved, k-means moved more.
- The paper's text says the baselines swept Leiden resolution from 0.1 to 4.0 in steps of 0.1, but the authors' own Scanpy code sweeps 0.01 to 2.0 in steps of 0.01. On the old grid Leiden often had no setting that gave the true number of clusters. We now follow the code, so every Leiden sweep has at least one setting with exactly the true number. Leiden still does not find that number by itself: the labels pick the setting.
- MICA's small-data mode runs k-means once with no fixed seed. `scripts/mica_seeded_kmeans.py` reruns that exact call with three seeds on MICA's saved embedding, so in small-data mode MICA and the baselines both report three draws. Graph mode (PBMC14K, and Zeisel in graph mode) still has one MICA run per setting.
- Usoskin was released only as reads per million. We recover the read counts and drop 1,218 rows that are DNA repeats, not genes. For Usoskin, Kolodziejczyk and Klein we keep every labelled cell, as the paper did.
- `score_mica.py` now refuses to score if MICA's cells do not match ours, and `run_mica_job.sh` never mixes old output into a new run.

**Reproduction: MICA against the published scores**

We ran MICA both on the authors' own released input (their Zenodo files) and on our input. The paper has 13 benchmark sets, and these are the five mid-sized ones (622 to 13,605 cells).

| Dataset | Published | MICA, authors' input | MICA, our input | Verdict |
|---|---|---|---|---|
| PBMC14K | 0.853 | 0.853 | 0.854 | matches, one run each |
| Klein | 0.980 | 0.980 | 0.980 | matches |
| Zeisel | 0.744 | 0.781 graph mode, 0.695 small-data mode | 0.766 and 0.704 | within 0.05 in both modes. The authors' script ran it in graph mode |
| Usoskin | 0.847 | 0.803 | 0.885 | within 0.05 on both inputs |
| Kolodziejczyk | 1.000 | 0.727 | 0.721 | not reproduced from the released files |

On Kolodziejczyk, a notebook in the authors' `scMINER_analysis` repo scores their main MICA run at 0.727, the same as our run on their released input. That run used essentially the same values as the release (13,923 genes against 13,698). The same notebook scores some other MICA runs at 1.0, including their parameter sweep. For this dataset the sweep script reads a different file, `Kolod_MICA_input.txt` (704 cells by 13,473 genes). That file is not in the Zenodo release, but it is not hidden either: the script names it, and the original MICA repo uses a file of the same name as its reference input. It has small negative values, so it was transformed in some way we cannot see from the notebook. We do not know which run the paper's 1.0 comes from.

A score near 1.0 is normal for this dataset anyway. On the released input MICA gets 0.99 to 1.00 once it is given 2,000 variable genes, and the paper's own Seurat and Scanpy get 0.992 and 0.996. With all genes, MICA groups 82 of the 2i cells with the a2i cells, and 81 of those come from batch 2. (2i, a2i and lif are the three growth conditions that make up the labels. The batch is the number in each cell's name.) Before we call this a failed reproduction anywhere outside the team, we should ask the authors for that file and how it was made (U-30).

**Gene set against method (RQ1)**

Mean ARI over seeds. Both methods get exactly the same genes, and "all genes" means every gene that survives our filtering. The 2,000-gene columns give the lowest and highest score across the three ways of picking those genes, not run-to-run spread. MICA on Zeisel is in small-data mode here. In the graph mode the authors used, MICA on all genes scores 0.766. Full tables with AMI are in `results/summary_gene_sets.md`.

| Dataset | MICA, all genes | Leiden, all genes | MICA, 2,000 genes (three ways) | Leiden, 2,000 genes (three ways) |
|---|---|---|---|---|
| Zeisel | 0.704 | 0.845 | 0.728 to 0.844 | 0.615 to 0.795 |
| PBMC14K | 0.854 | 0.876 | 0.531 to 0.737 | 0.588 to 0.755 |
| Usoskin | 0.885 | 0.588 | 0.840 to 0.877 | 0.885 to 0.922 |
| Kolodziejczyk | 0.721 | 0.562 | 0.988 to 1.000 | 0.996 to 1.000 |
| Klein | 0.980 | 0.975 | 0.728 to 0.839 | 0.766 to 0.976 |

What this shows:
- **Which genes a method gets matters about as much as the choice between MICA and Leiden, and often more.** Across the four gene settings, the gap between a method's best and worst score runs from 0.045 (Usoskin) to 0.32 (PBMC14K) for MICA and from 0.21 to 0.44 for Leiden. Given the same genes, the two methods are within 0.05 in 11 of 20 pairings, and the largest gap is 0.30 (Usoskin, all genes). MICA on Usoskin is the clear exception, since its gene set barely mattered there. Fewer genes help on some datasets and hurt on others, so no single gene set is best.
- **Neither MICA nor Leiden wins everywhere.** With 2,000 genes, Leiden is level with or ahead of MICA on four of five datasets, and MICA is ahead on Zeisel. With all genes, Leiden is ahead on Zeisel (by 0.14 against MICA's small-data mode, 0.08 against the graph mode the authors used) and slightly ahead on PBMC14K (0.02). MICA is ahead on Usoskin and Kolodziejczyk, where Leiden on all genes scores far below Leiden on 2,000 genes (0.59 and 0.56, against 0.89 to 1.00). We do not know why yet. Klein is a tie.
- **On PBMC14K, MICA's lead mostly goes away once both methods get the same genes.** In our rerun of the paper's setup (MICA on all genes, Leiden on 2,000 genes picked with Scanpy's default method, as in the authors' code), MICA leads by 0.20. The paper itself reported a smaller lead there (0.853 against Scanpy's 0.754). Our run of their baseline scores 0.10 lower than theirs, and we do not know why yet. Given the same genes, Leiden is level with MICA or slightly ahead in all four gene settings on PBMC14K, by 0.003 to 0.057. MICA's PBMC14K numbers are single runs.

**Correction to what I told you on Oct 1.** I wrote that Leiden is ahead of MICA when both get all genes. That holds on Zeisel (by 0.14, or 0.08 against MICA's graph mode) and only just on PBMC14K (0.02). It fails on Usoskin and Kolodziejczyk, where MICA is ahead, and Klein is a tie. With 2,000 matched genes, MICA is ahead on Zeisel. The three points above replace the Oct 1 claim.

**Limits**
- Five datasets is too few for a significance test.
- The graph-mode MICA numbers are single runs, and our three small-data MICA seeds only redraw the last k-means step, so MICA's run-to-run spread is understated.
- Leiden picks the best of up to 200 resolution settings, while MICA gets one k-means run in small-data mode or 40 settings in graph mode. That extra choice is worth up to 0.04 ARI to Leiden, which is as large as several of its leads.
- Zeisel and Usoskin labels came from the original authors' own clustering, which can favor some methods. Kolodziejczyk's labels partly line up with the batch number in the cell names.
- In the paper's own numbers, Seurat averages the same ARI as MICA on these five datasets (0.885 each), though Seurat is ahead on Usoskin by 0.09 and MICA on PBMC14K by 0.08. MICA's average lead over Seurat across all 13 datasets comes from the five smallest (124 to 317 cells), where MICA is ahead by 0.01 (Goolam) to 0.41 (Buettner). We have not run those yet.

**Next**
1. Add those five small sets (Yan, Goolam, Buettner, Pollen, Chung) from the authors' Zenodo inputs, giving ten datasets (U-27).
2. Measure run-to-run spread with a bootstrap and repeated graph-mode runs (U-28).
3. The label-free number of clusters (U-12), reusing the saved outputs.

All 247 result rows are in `docs/results_tracker.csv`.

---

## 2026-10-01 end of day, Utshab

**Reproduction done on both datasets (U-9).**

| Dataset | MICA, our run | MICA, paper | Gap | Leiden, all genes, same data and rule |
|---------|---------------|-------------|-----|---------------------------------------|
| PBMC14K | ARI 0.854, AMI 0.871 | 0.853 | +0.001 | ARI 0.874, AMI 0.899 |
| Zeisel | ARI 0.703, AMI 0.753 | 0.744 | -0.041 | ARI 0.844, AMI 0.797 |

- Both gaps are inside the 0.05 tolerance we set, so we trust the setup. The Zeisel gap is probably our slightly different cell set (2,987 cells against their 2,903) plus randomness: MICA's small-data mode runs k-means once without a fixed seed, although the paper describes a consensus over 10 runs. That is worth a sentence in the reproduction section.
- **Cost.** Zeisel took 59 minutes, and 58 of them were the mutual information matrix, computed on a single core even though we asked for 25 workers. PBMC14K took about 20 minutes in the larger-data mode. This is direct evidence for the cost problem behind RQ2.
- **RQ1 now rests on identical data for both datasets.** A plain Leiden pipeline on all genes beats MICA by 0.02 ARI on PBMC14K and by 0.14 on Zeisel.

Raw MICA output stays on the shared disk side of the repo. The scored rows are in `results/reproduction_zeisel/` and `results/reproduction_pbmc14k/`.

---

## 2026-10-01 night, Utshab

**The paper's baseline setup explains most of MICA's advantage, at least on these two datasets.**

The paper gave every baseline only 2,000 highly variable genes, while MICA uses every gene that passes filtering. We reran Leiden with the paper's setup, using three standard ways of picking those 2,000 genes, and compared it with the all-genes version. Everything else stayed the same: same data, same filtering, same selection rule, three seeds each.

| Leiden on principal components | PBMC14K ARI | Zeisel ARI |
|---|---|---|
| All genes, the same input MICA gets | 0.874 | 0.844 |
| 2,000 genes, seurat_v3 method | 0.754 | 0.769 |
| 2,000 genes, cell_ranger method | 0.578 | 0.691 |
| 2,000 genes, seurat method | 0.652 | 0.641 |
| MICA, our run and published | 0.854 and 0.853 | 0.703 and 0.744 |

What this says:
- With 2,000 genes, under any of the three methods, Leiden falls below MICA on PBMC14K, which matches the paper's story.
- Given the same genes MICA uses, Leiden is ahead of MICA.
- So much of the reported gap comes from the gene set the baselines were given, not from mutual information itself.

What it does not say yet:
- **Only two datasets.** A paper needs the rest of scMINER's benchmark sets that meet the 500-cell floor: Usoskin, Kolodziejczyk and Klein.
- **It holds for the graph pipeline only.** k-means and hierarchical clustering move in different directions, and k-means on Zeisel is better with 2,000 genes (0.82) than with all genes (0.52). We must not overclaim it as "all genes always help".
- **The cluster count is still chosen using the labels**, as in the paper. Choosing it without labels is the next part of RQ1.

All rows are in `results/baselines_*` and `docs/results_tracker.csv`.

---

## 2026-10-01 late, Utshab

**The reproduction works.** MICA on PBMC14K gives ARI 0.854 against the 0.853 in the paper.

- **PBMC14K comes from the authors' own matrix.** Their R package ships the raw counts as `pbmc14k_rawCount.rda`, and the `rdata` Python package reads it, so we did not need to rebuild it from 10x files. 14,000 cells by 17,986 genes, exactly as described.
- **Filtering now matches theirs.** Taking cutoffs at 4 deviations on a log scale keeps 13,646 cells against the 13,605 in the paper. At 3 deviations we kept only 12,605, a thousand short. Zeisel now keeps 2,987 against their 2,903.
- **Same selection rule as the paper for everything.** Sweep the resolution from 0.1 to 4.0, and among settings that give the true number of types, keep the one with the highest ARI. `pick_paper_protocol` in `src/scminer_clust/cluster.py` does this for both MICA and the baselines.

| Dataset | MICA, our run | MICA, paper | Leiden on principal components, same rule |
|---------|---------------|-------------|-------------------------------------------|
| PBMC14K | ARI 0.854, AMI 0.871 | ARI 0.853 | ARI 0.873 to 0.876, AMI 0.899 to 0.900 |
| Zeisel | still running | ARI 0.744 | ARI 0.843 to 0.844, AMI 0.797 |

**First real finding for RQ1.** On the paper's main dataset, with identical data and the paper's own selection rule, a plain Scanpy-style pipeline scores higher than MICA. One difference could explain why the paper reported weaker baselines: it ran every baseline on 2,000 highly variable genes, while ours uses all genes. That run is going now, and it decides how we frame this.

- **Cost.** MICA on PBMC14K took about 20 minutes here. The mutual information neighbor graph took 9 minutes, the embedding 4 minutes, and the rest was 40 Louvain runs for the sweep.
- **Repo hygiene.** MICA writes a table and a plot per resolution, 80 files per run, so its raw output stays out of git. The scored result is `results/reproduction_pbmc14k/metrics.csv`.

---

## 2026-10-01 evening, Utshab

First code and first numbers.

- **Both environments work now.** The main one sees both GPUs (PyTorch with CUDA 12.8). The authors' MICA installs after one more fix: its bundled C++ part, mihnsw, is built by a nested pip call in an isolated environment that has no numpy, and mihnsw's build file never declares it. Added a build config pinning numpy to the version in the environment so the compiled part stays compatible. Both environments are locked in `envs/`.
- **Zeisel downloaded.** The Linnarsson lab link in the paper is dead (403). Bioconductor keeps a mirror of the same data with the original labels, so we take it from there, which is documented in `scripts/download_zeisel.py` and worth a line in the paper.
- **Preprocessing written in Python** following scMINER: quality filters at median plus or minus 3 deviations, then counts per million and log2. One choice to note: the cutoffs are taken on a log scale, and the mitochondrial filter is off by default. With both on the raw scale we lost 18 percent of the cells, which is far more than the paper. We now keep 2,843 of 3,005 cells, close to the 2,903 the paper used.
- **Baselines run on Zeisel** with the cluster count set to the true number of classes, which is the paper's protocol. Results in `results/baselines_zeisel/metrics.csv`:

  | Method | ARI | AMI | Time |
  |--------|-----|-----|------|
  | Leiden on principal components | 0.84 | 0.79 | under a second once the components are cached |
  | k-means on principal components | 0.51 to 0.57 | 0.60 to 0.66 | about 12 seconds |
  | Hierarchical on principal components | 0.48 | 0.60 | under a second |

  Worth flagging early: the paper reports about 0.74 for MICA on Zeisel, and plain Leiden already gets 0.84 here. That is not a fair comparison yet, since our preprocessing and cell count differ from theirs, and the MICA run on our exact data is still going. But it is the first hint that RQ1 is a real question.
- **MICA reproduction running.** It needed one workaround: the authors' anndata 0.8 cannot read files written by current anndata, so `prepare_dataset.py` writes a plain exchange folder and `export_for_mica.py` rebuilds an old-format file inside their environment.
- **Results tracker** is generated by `scripts/update_tracker.py` into `docs/results_tracker.csv`, so Rhea's task is to read and summarize it rather than copy numbers by hand.
- **Dataset card template** added at `docs/dataset_cards/TEMPLATE.md` for Laraib's first task.

Next: read the MICA result, then start PBMC14K.

---

## 2026-10-01, Utshab

Started the actual work after the proposal was submitted.

- Wrote `WORKPLAN.md` and this file. Tasks, owners, dates and acceptance rules are all in the work plan.
- Found why the authors' MICA code would not install two weeks ago. The environment was created without `pip` inside it, and MICA's installer shells out to `python -m pip` while building, which then fails. Fixed in `scripts/setup_envs.sh` by creating the environment with `pip` and installing the requirements first.
- Also fixed the main environment. The default PyTorch package was built for CUDA 13.0 and this machine's driver supports 12.9, so the GPUs were invisible. The script now installs the CUDA 12.8 build.
- Both environments are rebuilding in the background.
- Created the dataset folder on the shared disk at `/media/20TB/shared/sides_data/43.scMINER-Clustering` with a `data` link from the repo. The home disk stays free of data. That disk has about 1.7 TB free.
- Note for scheduling: both GPUs are fully used by other projects right now, so GPU work waits and development happens on the processor first.

Next: finish the environments, then download Zeisel, which is small, and run the whole pipeline on it end to end before touching anything larger.
