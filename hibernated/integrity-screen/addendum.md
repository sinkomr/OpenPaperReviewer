# Addendum: integrity screen

> Hibernated: this addendum is not part of the skill. See `README.md` in this folder.

An optional check, run when the person asking for the review wants it, or when Phase 3 finds something that looks like a duplicated figure or data that are too clean. It is not part of the standard review, and a review without it is complete.

Purpose: look for patterns in the paper's figures and plotted data that independent measurements do not produce. The screen finds candidates mechanically; the reviewer decides whether the paper explains each one.

## What the screen looks for

| Check | What it means if the paper does not explain it |
|---|---|
| An image appears twice, possibly rotated, flipped or rescaled | One measurement presented as two |
| A region of an image appears twice, within one image or in two | Part of one image presented as part of another, or as a second feature |
| A figure's images appear twice | A whole figure shown again, often in the supplement; usually explained, but check that the captions agree |
| A curve or set of plotted points appears twice, possibly rescaled or offset | One data set presented as two |
| A plotted figure appears twice | Several curves of one figure reappear in another figure at one scale: the same data plotted twice |
| Curves share their point-to-point noise | Curves presented as separate measurements carry the same noise, which separate measurements do not |
| A stretch of noise repeats inside one curve | Part of a data set repeats, which a measurement does not do |

Independent measurements do not share noise or fine detail, even on the same sample, and they scatter as much as the instrument makes them. The same logic sits behind the core checklist items on separate data and on scatter that fits the measurement. The screen makes those checks exact where the figures allow it.

## How to run it

The script is `integrity_screen.py` in this folder; it needs numpy, Pillow, pdfplumber and poppler's `pdfimages`. It reads the paper's PDF and writes `integrity_screen.md`, with a crop of every flagged image region, into a working folder. Look at the crops beside the figures. The crops reproduce parts of the paper, so like the paper they stay out of the review's output folder; only the report goes into it.

What it can see:

- Plotted data only where the figure is in vector form in the PDF, which is common for plots made in plotting software. A plot embedded as an image is checked only as an image.
- Images at the resolution embedded in the PDF. It sorts each image into a photograph (a micrograph, a map, a camera image), a periodic pattern (a lattice image, fringes, moiré) or a rendered graphic (a drawing, a mask, a simulation map with few gray levels). Only photographs are checked for repeated regions, and only their textured panels, so text, axes, line art and the repeats that a lattice or a rendered graphic has by design are ignored. Periodic patterns and graphics are still checked for whole-image copies.
- Curves only when their scatter looks like measurement noise. Smooth or calculated curves, curves drawn on a coarse grid (whose rounding steps repeat exactly) and curves whose residual is an oscillation a few points long are left out of the noise checks, because they repeat by construction.

What it cannot see:

- Problems that leave no repeated pattern, such as data that were invented point by point, or images that were retouched rather than copied.
- Repeated regions inside an image laid out as a regular grid, such as a row of sample photographs or a panel of small plots embedded as one image. Such an image reads as periodic, so it is checked only for whole-image copies; look at it by eye.
- Copies between this paper and other papers.
- Tables. Digit tests on tables have a high false-positive rate in physics papers and are not part of the screen.

## How to judge each flag

Go through the flags one at a time, and for each one, look at the figure and read its caption and the text that discusses it.

1. **Ordinary explanations come first.** Many flags have one:
   - an inset that replots part of the main panel;
   - the same image shown again with a statement that it is the same;
   - a reference curve or a calculated curve drawn in two panels;
   - two quantities derived from one measurement, such as a resistance and its derivative;
   - two channels recorded at the same time, which can share real fluctuations, such as of temperature or field;
   - symbols, scale bars or a uniform background;
   - the main-text figure reproduced in the supplement.

   If the paper says so, or the figure makes it plain, the flag is explained. Note it as such and go on.
2. **A flag that the paper does not explain** goes to the claims that rest on that figure. In those claims' blocks, describe what is seen, where, and what it does to the claim: two panels presented as separate samples that show the same data mean the claim has one data set behind it, not two. Judge the verdict on that basis.
3. **Describe, never attribute.** Say what the figure shows, not how it came to show it. Do not use words such as fabricated, manipulated, falsified or misconduct, and do not speculate about intent. An unexplained duplication can come from an error in assembling a figure as easily as from anything else, and the review cannot tell which. The authors and the journal can find out; the review cannot.
4. **Confidence follows the evidence.** An exact copy of a textured region is strong evidence that two panels are not independent. A shared-noise correlation near the threshold, a short repeated stretch or a match in a low-texture image is weak: give Medium or Low confidence and say what would settle it, which is usually the raw data.

## Where it goes in the review

Copy `integrity_screen.md` into the review's output folder as `integrity/integrity_screen.md`, and add a section to `05_methods.md` headed "Integrity screen". In that section, list each flag, say whether the paper explains it and how, and name the claims that any unexplained flag affects. The synthesis mentions the screen only through those claims' verdicts, and in its limits says that the screen was run and what it cannot see.

A review that did not run the screen says nothing about it.
