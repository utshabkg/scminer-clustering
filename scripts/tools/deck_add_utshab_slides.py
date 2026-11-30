"""Add Utshab's eight slides to the team's PowerPoint deck, in the template's own style.

Usage:
  python scripts/tools/deck_add_utshab_slides.py IN.pptx OUT.pptx

IN.pptx must already hold the eight duplicated slides, made with the pptx skill's add_slide.py:
after slide 15, duplicate slides 12, 10, 10, 8, 12, 8, 8 and 10 in that order. This script then
fills them: results, the checks with the Pollen illustration, the Allen atlas and the conclusions.
Every number here is also in latex/numbers_a4.tex or latex/numbers_large.tex, and the two figures
come from scripts/tools/slide_figures.py. It also rewrites the outline on slide 2, which listed only
the sections that existed before these slides.

The deck itself is not in this repository. Utshab keeps it in the team's cloud storage, so download a
copy, pass its path as IN.pptx, and upload the result.
"""
# Needs python-pptx, which is not in the scminer environment: run it with the base interpreter.
import copy
import sys
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Emu, Inches, Pt

DECK = Path(sys.argv[1])
OUT = Path(sys.argv[2])
A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
REPO = Path(__file__).resolve().parents[2]
FIG = REPO / "docs" / "slides"

# ---------------------------------------------------------------- helpers


def set_text(shape, text):
    """Replace a shape's text, keeping the first run's formatting."""
    tf = shape.text_frame
    p0 = tf.paragraphs[0]
    if not p0.runs:
        p0.add_run()
    r0 = p0.runs[0]
    r0.text = text
    for r in p0.runs[1:]:
        r._r.getparent().remove(r._r)
    for p in tf.paragraphs[1:]:
        p._p.getparent().remove(p._p)


def drop(slide, *names):
    for sh in list(slide.shapes):
        if sh.name in names:
            sh._element.getparent().remove(sh._element)


def by_name(slide, name, nth=0):
    hits = [sh for sh in slide.shapes if sh.name == name]
    return hits[nth]


def replace_picture(slide, path, left, top, width):
    """Swap the slide's one picture for a new file, keeping its aspect ratio."""
    old = next(sh for sh in slide.shapes if sh._element.tag.endswith("}pic"))
    old._element.getparent().remove(old._element)
    return slide.shapes.add_picture(str(path), left, top, width=width)


def resize_table(gf, nrows, ncols, widths):
    """Grow or shrink a template table, cloning its last row and column."""
    tbl = gf.table._tbl
    grid = tbl.tblGrid
    while len(grid.gridCol_lst) < ncols:
        grid.append(copy.deepcopy(grid.gridCol_lst[-1]))
        for tr in tbl.tr_lst:
            tr.append(copy.deepcopy(tr.tc_lst[-1]))
    while len(grid.gridCol_lst) > ncols:
        grid.remove(grid.gridCol_lst[-1])
        for tr in tbl.tr_lst:
            tr.remove(tr.tc_lst[-1])
    while len(tbl.tr_lst) < nrows:
        tbl.append(copy.deepcopy(tbl.tr_lst[-1]))
    while len(tbl.tr_lst) > nrows:
        tbl.remove(tbl.tr_lst[-1])
    t = gf.table
    for c, w in zip(t.columns, widths):
        c.width = Inches(w)
    gf.width = Inches(sum(widths))
    return t


def fill_table(t, rows, size, header_size=None):
    for ri, row in enumerate(rows):
        t.rows[ri].height = Inches(0.30)
        for ci, val in enumerate(row):
            cell = t.cell(ri, ci)
            cell.margin_top = cell.margin_bottom = Pt(3)
            cell.margin_left = cell.margin_right = Pt(6)
            tf = cell.text_frame
            p0 = tf.paragraphs[0]
            if not p0.runs:
                p0.add_run()
            r0 = p0.runs[0]
            r0.text = val
            r0.font.size = Pt(header_size if (ri == 0 and header_size) else size)
            for r in p0.runs[1:]:
                r._r.getparent().remove(r._r)
            for p in tf.paragraphs[1:]:
                p._p.getparent().remove(p._p)


def caption(slide, text, top):
    """A muted note under a table, in the template's caption style."""
    box = slide.shapes.add_textbox(Inches(0.52), top, Inches(8.90), Inches(0.5))
    box.name = "Caption"
    tf = box.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = text
    r.font.size = Pt(12)
    r.font.name = "Aptos"
    r.font.color.rgb = RGBColor(0x53, 0x69, 0x7B)
    return box


def place(shape, left, top, width=None, height=None):
    shape.left, shape.top = Inches(left), Inches(top)
    if width is not None:
        shape.width = Inches(width)
    if height is not None:
        shape.height = Inches(height)


def font_size(shape, pt):
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            r.font.size = Pt(pt)


# Card frame shared by the three card slides: rectangle, accent bar, header, body.
CARDS = [(0.76, 0.58, 0.80), (3.92, 3.72, 3.96), (7.03, 6.84, 7.07)]


def lay_out_cards(slide, heads, bodies):
    rects = [sh for sh in slide.shapes if sh.name.startswith("Rounded Rectangle")]
    bars = [sh for sh in slide.shapes if sh.name in ("Rectangle 11", "Rectangle 7", "Rectangle 8")]
    heads_sh = [by_name(slide, "TextBox 23", i) for i in range(3)]
    bodies_sh = [by_name(slide, "TextBox 5"), by_name(slide, "TextBox 24", 0), by_name(slide, "TextBox 24", 1)]
    for i, (cx, bx, tx) in enumerate(CARDS):
        place(rects[i], cx, 1.05, 2.47, 2.86)
        place(bars[i], bx, 1.18, 0.14, 2.60)
        place(heads_sh[i], tx, 1.14, 2.26, 0.72)
        set_text(heads_sh[i], heads[i])
        font_size(heads_sh[i], 17)
        place(bodies_sh[i], tx, 1.92, 2.26, 1.90)
        set_text(bodies_sh[i], bodies[i])
        font_size(bodies_sh[i], 14)
    callout = next(sh for sh in slide.shapes if sh.name.startswith("Rectangle: Rounded Corners"))
    place(callout, 0.59, 4.02, 8.97, 0.76)
    note = by_name(slide, "TextBox 23", 3)
    place(note, 0.73, 4.12, 8.70, 0.60)
    return note


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- content

prs = Presentation(str(DECK))
S = prs.slides

# ---- 2: the outline, which stopped at Reproducibility before these slides existed
s = S[1]
body = by_name(s, "Content Placeholder 15")
tf = body.text_frame
last = tf.paragraphs[-1]._p
for name in ("Results", "Checks", "Large scale", "Conclusions"):
    new = copy.deepcopy(last)
    last.addnext(new)
    last = new
    for t in new.iter(f"{{{A_NS}}}t"):
        t.text = name
        break
# Two columns at the list's own size. The height sets where the break falls: five items at 19 pt
# need 1.94 in, six need 2.33, so 2.13 splits them five and six in either renderer.
body.height = Inches(2.13)
bodyPr = tf._txBody.bodyPr
bodyPr.set("numCol", "2")
bodyPr.set("spcCol", str(Emu(Inches(0.35))))

# ---- 16: Finding 1, the candidates decide the ranking (image, from slide 12)
s = S[15]
drop(s, "TextBox 9")
set_text(by_name(s, "Title 1"), "Results")
sub = by_name(s, "Subtitle 2")
sub.left, sub.top, sub.width = Inches(3.30), Inches(0.17), Inches(6.30)
set_text(sub, "Finding 1: the candidates decide the ranking")
replace_picture(s, FIG / "sandt_candidates.png", Inches(0.72), Inches(0.92), Inches(8.56))
notes(s, """Utshab (about 1 minute 30). Thanks, Rhea. Our first finding is that the candidates decide the ranking. These are mean adjusted Rand index scores over the nine small datasets, using the plain maximum and 25 subsamples, at the seven new seeds.

On the left, each method chooses from its own grid. Leiden clearly beats MICA, 0.650 against 0.452. A higher mean for Leiden here was one of the criteria in our protocol, and it held. Leiden also leads at every one of the seven seeds and even if we leave out any single dataset.

On the right, both methods are offered the same cluster counts, our matched candidates. Now the two are level, 0.454 against 0.452. We call two methods level when they differ by less than 0.02.

Nothing about the methods themselves changed between the left and the right. Only the candidates they could choose from changed, and that was enough to move Leiden from a clear lead to a tie.""")

# ---- 17: why matching changes the ranking (cards, from slide 10)
s = S[16]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Results")
set_text(by_name(s, "Subtitle 4"), "Why matching changes the ranking")
note = lay_out_cards(s, [
    "Missing counts",
    "Coarse picks",
    "The k-means control",
], [
    "On 5 of the 9 datasets Leiden's own grid never gives 2 clusters. MICA's k reaches every count from 2 to 20.",
    "Offered the matched counts, Leiden's plain maximum picks a count its own grid never produced in 26 of 63 runs.",
    "Leiden minus k-means falls from 0.276 to 0.084 once counts are matched. MICA minus k-means stays put, 0.078 and 0.082.",
])
set_text(note, "Matching removed Leiden's lead. The representation contributed about the same in both designs, though under the plain maximum that rests on one dataset, Usoskin.")
notes(s, """Utshab (about 1 minute 45). Why does matching remove Leiden's lead? It comes down to which cluster counts each method can reach.

Leiden's own resolution grid never produces 2 clusters on five of the nine datasets, while MICA's k covers every count from 2 to 20. Matching gives Leiden the counts its own grid never produced, coarser and finer ones alike.

The plain maximum then takes the coarse ones. In 26 of 63 runs Leiden picks a count its own grid never offered, and its median pick is 2 or 3 clusters on seven of the nine datasets. Such coarse partitions are very stable but score poorly against the labels.

k-means lets us separate two things. It shares Leiden's representation, the principal components, and under the plain maximum the gap between Leiden and k-means shrinks from 0.276 to 0.084 once the counts are matched. That is the effect of the candidates. It shares MICA's choices of k, and the gap between MICA and k-means barely moves, 0.078 and 0.082. That is the effect of the representation, about the same in both designs, though it rests on one dataset, Usoskin.""")

# ---- 18: Finding 2, the rule's details (cards, from slide 10)
s = S[17]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Results")
set_text(by_name(s, "Subtitle 4"), "Finding 2: the rule's details matter too")
note = lay_out_cards(s, [
    "The reading",
    "More subsamples",
    "The interval",
], [
    "Switching between chooseR's reading and the plain maximum moves MICA's median ARI by 0.292 per dataset, Leiden's by 0.179.",
    "Under the plain maximum, matched: level at 25 subsamples, MICA ahead at 100, 0.486 against 0.428.",
    "chooseR's own code cannot form its interval when a coarse setting reproduces perfectly, so it makes no choice in 106 of 190 MICA runs.",
])
set_text(note, "Only the reading's effect met a criterion fixed in advance. We measured the other two on the same runs, without one.")
notes(s, """Utshab (about 1 minute 45). Our second finding is that the details of the rule matter too. The reading and the number of subsamples move the ranking, and the interval changes individual choices.

First, the reading. On matched candidates with 25 subsamples, switching between chooseR's reading and the plain maximum changes MICA's median ARI by 0.292 per dataset on average, against 0.179 for Leiden and 0.078 for k-means. The reason is that MICA's stability scores are often flat at the top. Many settings are almost equally stable, so the reading, not the data, decides which one is picked.

Second, the number of subsamples. On matched candidates under the plain maximum the two methods are level with 25 subsamples, but MICA leads with 100, 0.486 against 0.428. Under chooseR's reading the chosen count itself changes between 25 and 100 subsamples in 35 of 63 Leiden runs and 22 of 63 MICA runs.

Third, the interval. When a coarse partition reproduces perfectly, chooseR's own code cannot form its bootstrap interval, and then it makes no choice at all. Counting every seed and dataset, on own grids and on matched candidates, that happened in 106 of 190 MICA runs.

The effect of the reading was confirmed against our protocol. The other two we measured on the same runs, but had not fixed a criterion for them in advance.""")

# ---- 19: which effects hold (table, from slide 8)
s = S[18]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Results")
set_text(by_name(s, "Subtitle 7"), "Which effects the experiments support")
gf = next(sh for sh in s.shapes if sh.has_table)
gf.left, gf.top = Inches(0.52), Inches(1.46)
t = resize_table(gf, 7, 3, [2.95, 4.00, 1.90])
fill_table(t, [
    ["Effect", "Evidence (nine small datasets, seeds 3 to 9)", "Status"],
    ["Candidates decide the ranking", "Own grid: 0.650 against 0.452. Matched: level", "Confirmed"],
    ["The reading moves MICA most", "MICA 0.292, Leiden 0.179, k-means 0.078", "Confirmed"],
    ["MICA's flat scores, smallest data", "Tied at the top: 49% of settings against 23%", "Confirmed"],
    ["MICA ahead, matched, chooseR", "0.647 against 0.591 at 7 of 7 seeds", "Confirmed, narrow"],
    ["PBMC14K tie, matched, plain max", "Within 0.02 at 4 of 5 seeds", "Confirmed"],
    ["MICA ahead, matched, plain max", "0.452 against 0.454", "Not supported"],
], size=12, header_size=12)
caption(s, "Confirmed means the effect met a criterion fixed in protocol v1 before the confirmatory runs. "
           "MICA's lead under chooseR's reading falls to -0.028 without Buettner, and the PBMC14K tie depends "
           "on which setting stands for each count. The number of subsamples, the interval and the setting "
           "per count were measured without a criterion.", Inches(3.92))
notes(s, """Utshab (about 2 minutes). This table sorts what we found by how strong the evidence is. Confirmed means the effect met a criterion we wrote down before the confirmatory runs.

Leiden's lead on its own grid was confirmed, and on matched candidates the two methods are level, which we measured but had not predicted.

The effect of the reading was confirmed, and so was where MICA's flat scores sit. About half of MICA's settings score within 0.01 of its best on the five smallest datasets, against about a quarter on the four larger ones.

MICA's lead on matched candidates under chooseR's reading, 0.647 against 0.591, was confirmed too. But with 25 subsamples, leave out the Buettner dataset and the gap reverses, to minus 0.028. So it rests on one dataset. With chooseR's own code on all 100 subsamples, MICA led by more, 0.679 against 0.591, but by only 0.008 without Buettner.

The PBMC14K tie held at four of five seeds. We had seen three of those seeds before the protocol, though, and the tie depends on which setting stands for each count.

MICA's lead under the plain maximum was not supported. So this benchmark says more about how the evaluation shapes a ranking than about which method clusters better.""")

# ---- 20: Pollen (image, from slide 12)
s = S[19]
drop(s, "TextBox 9")
set_text(by_name(s, "Title 1"), "Checks")
sub = by_name(s, "Subtitle 2")
sub.left, sub.top, sub.width = Inches(3.10), Inches(0.17), Inches(6.50)
set_text(sub, "MICA on Pollen: an unreliable choice, spotted without labels")
replace_picture(s, FIG / "sandt_pollen.png", Inches(1.32), Inches(0.86), Inches(7.36))
notes(s, """Utshab (about 2 minutes). Our instructor asked how a researcher could spot an unreliable choice without labels, and Pollen shows it well. This is MICA and Leiden on Pollen, from the confirmatory runs on matched candidates.

First look only at the solid lines, the stability scores, which need no labels. MICA's solid green line sits at the top across almost the whole range. Over the seven runs, a median of 72 percent of its settings tie within 0.01 of the best, from 2 up to about 17 clusters. And the two readings disagree completely. chooseR's reading, the upward triangle, picks 13 to 18 clusters. The plain maximum, the downward triangle, picks 2. Either sign tells you that the data do not decide the number of clusters, the tie-break does.

Now look at the dashed lines, the ARI against the labels, which a real user would not have. They confirm the warning. chooseR's pick has a median ARI of 0.906 and the plain maximum's pick 0.087, where Pollen has 11 cell types.

This is not a one-off. Across all 189 confirmatory runs on the nine small datasets, when the two readings picked counts five or more apart, which happened in 29 runs, their scores differed by 0.471 on average, against 0.088 otherwise.

We chose these signs after seeing the results, so they are a lead for future work, not a tested rule.""")

# ---- 21: the eleven checks (table, from slide 8)
s = S[20]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Checks")
set_text(by_name(s, "Subtitle 7"), "Finding 3: eleven checks before trusting a comparison")
gf = next(sh for sh in s.shapes if sh.has_table)
gf.left, gf.top = Inches(0.52), Inches(1.48)
t = resize_table(gf, 7, 2, [4.45, 4.40])
fill_table(t, [
    ["No labels needed: any user, on new data", "Labels needed: does a benchmark's ranking hold?"],
    ["1  The methods reach the same cluster counts", "7  Under both readings"],
    ["2  The stability scores are not flat at the top", "8  Across subsample draws"],
    ["3  The two readings pick similar counts", "9  Across implementations of the rule"],
    ["4  The pick is not the smallest count offered", "10  With another setting for each count"],
    ["5  The count survives other draws and settings", "11  Without each dataset"],
    ["6  Every implementation picks the same count", ""],
], size=13, header_size=13)
caption(s, "Warnings, not guarantees. Leiden on Buettner passes checks 2 and 3, yet its picks score a "
           "median ARI of only 0.204 and 0.134. No comparison we ran passes all eleven.", Inches(4.30))
notes(s, """Utshab (about 2 minutes). Our third finding turns those mechanisms into checks, and this split was the main correction our instructor asked for.

Checks 1 to 6, on the left, need no labels, so any user can run them on new data. Do the methods reach the same cluster counts? Are the stability scores flat at the top? Do the two readings pick similar counts? Is the pick the smallest count offered? Does the count survive another subsample draw and another setting per count? And can the rule choose at all, and does it pick the same count in every implementation? Each one asks whether the data, rather than the rule, decide the choice.

Checks 7 to 11, on the right, need labels. They are for whoever builds or reads a benchmark, and they ask whether a ranking of methods holds: under both readings, across draws, across implementations of the rule, with another setting for each count, and without each dataset.

These checks are warnings, not guarantees. Leiden on Buettner has no flat top and its readings agree, yet its picks score a median ARI of only 0.204 and 0.134. Other checks do hint at trouble there. Its plain-maximum pick sits at the smallest count in five of seven runs, and chooseR's code picks a different count from ours in three of seven.

No comparison in our study passes all eleven checks, so we have not shown that passing them is enough.""")

# ---- 22: Allen atlas (table, from slide 8)
s = S[21]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Large scale")
set_text(by_name(s, "Subtitle 7"), "2.3 million cells from the Allen mouse brain atlas")
gf = next(sh for sh in s.shapes if sh.has_table)
gf.left, gf.top = Inches(0.52), Inches(1.38)
t = resize_table(gf, 7, 6, [1.95, 2.60, 0.95, 0.80, 0.95, 1.60])
fill_table(t, [
    ["Data", "Method", "Clusters", "ARI", "Time", "Peak memory"],
    ["All cells", "PCA + k-means, k = 34", "34", "0.590", "80 s", "2 GB"],
    ["All cells", "PCA + Leiden, res. 0.05", "31", "0.748", "3 min", "14 GB"],
    ["All cells", "PCA + Leiden, default 1.0", "93", "0.522", "3 min", "14 GB"],
    ["100,000 sample", "MICA, res. 3.2", "33", "0.652", "7.1 h", "140 GB"],
    ["100,000 sample", "PCA + Leiden, res. 0.17", "35", "0.661", "17 min", "27 GB"],
    ["Sample, rest assigned", "MICA, res. 3.2", "33", "0.657", "+79 s", "2 GB"],
], size=13, header_size=13)
caption(s, "Settings are fixed with the labels to the atlas's 34 classes, except Leiden's default, the one "
           "label-free row. The selection rule was not run at this size. Peak memory is the largest single "
           "process. MICA would need about 3.2 TB on every cell, against the 754 GB we have.", Inches(4.20))
notes(s, """Utshab (about 2 minutes). The course asks for a dataset of more than two million observations, and we used the 10x v3 cells of the Allen whole mouse brain atlas: 2.34 million cells and about 30,500 genes after preprocessing. Here the two PCA pipelines use only the 2,000 most variable genes, while MICA used the 28,536 genes found in its sample.

Both PCA pipelines ran on every single cell. With the raw files already cached, everything up to the last Leiden run took 19 minutes, with three k-means seeds and 14 Leiden runs. From disk it would take about 29. No single process needed more than 18.2 gigabytes, though the processes running side by side held up to 59 together.

One caution. Here the settings are fixed with the labels, to the atlas's 34 classes, as in the published benchmark. The selection rule itself was not run at this size. The one label-free row is Leiden at its default resolution, which gives 93 clusters and a lower score.

MICA cannot run on every cell. A pilot on a random sample of 100,000 cells took 7.1 hours and 140 gigabytes, which scales to about 3.2 terabytes for all 2.34 million cells, against the 754 gigabytes we have. So MICA ran on that sample, and every other cell took the majority cluster of its 15 nearest sample cells. That step took 79 seconds. In a check within the sample, held-out cells got their own cluster back 99 percent of the time, so the step adds little error. It is still an approximation, since MICA never saw 96 percent of the cells.

Compared through the same sample, MICA and Leiden are level, and k-means trails at 0.579. And one more lesson about settings: the resolution chosen on the sample gives 35 clusters there but 50 on all cells, so a setting tuned on a sample does not carry over.""")

# ---- 23: conclusions (cards, from slide 10)
s = S[22]
drop(s, "TextBox 111")
set_text(by_name(s, "Title 1"), "Conclusions")
set_text(by_name(s, "Subtitle 4"), "What to report, and what to check")
note = lay_out_cards(s, [
    "Report",
    "Check, without labels",
    "Check, with labels",
], [
    "The cluster counts each method can reach, matched. The setting behind each count. The count each method chose.",
    "Flat stability scores, readings that disagree, picks at the smallest count offered, counts that move with the draw.",
    "That the ranking holds under both readings, across draws and implementations, and without each dataset.",
])
set_text(note, "MICA is not generally better than Leiden. With 25 subsamples it leads only under chooseR's reading on matched candidates, and that lead rests on Buettner.")
notes(s, """Utshab (about 1 minute 30). To answer our question: when one label-free rule chooses the setting for every method, the ranking depends on more than the methods. The candidates decided the plain-maximum ranking, and the reading and the number of subsamples moved it further.

So we recommend three things. Report the cluster counts each method can reach, and match them. Report the setting behind each count, and report the count each method chose.

Then check. A user with new data can look for flat stability scores, readings that disagree, picks at the smallest count offered, and counts that move with the subsample draw, the setting or the implementation of the rule. Whoever builds a benchmark should also check, with the labels, that the ranking holds under both readings, across draws and implementations, with another setting per count, and without each dataset.

In our case MICA is not generally better than Leiden. On the nine small datasets, with 25 subsamples, it leads only under chooseR's reading on matched candidates, and that lead rests on Buettner. On PBMC14K MICA leads on its own grid, 0.624 against 0.397, but on matched candidates the plain maximum ties the two at four of five seeds.

Three questions stay open. Rerunning the rule on small random subsets of the larger datasets would show whether MICA's flat scores come from small samples. Other families of label-free rules may rank the methods differently. And the stability rule itself could be run on the Allen atlas, at subsample sizes all three methods can afford.

Thank you.""")

prs.save(str(OUT))
print("wrote", OUT)
