# Integrity screen (hibernated)

Status: hibernated. Not part of the skill, not installed with the plugin, and not mentioned in the method. Kept so the work can be picked up again.

## Why it is hibernated

The screen checks one paper at a time. Done properly, it has to run across many papers at once, for two reasons:

- **The duplications that matter most cross papers.** In the Schön case, curves presented as different measurements in different papers shared the same noise (Beasley et al., Bell Labs investigation report, 2002). Bik, Casadevall and Fang found duplicated images in 3.8% of 20,621 biomedical papers checked one at a time ([mBio 7, e00809-16 (2016)](https://doi.org/10.1128/mBio.00809-16)); reuse between papers is not visible to a check of that kind, and a within-paper screen sees none of it.
- **Thresholds need base rates.** On the 133-paper trial, 33 papers (25%) were flagged, and the 17 flags whose descriptions were read were all consistent with an ordinary explanation. With features from thousands of papers, a flag can be set by how unusual a match is across the corpus rather than by fixed thresholds tuned on one batch.

## What is here

| File | What it is |
|---|---|
| `integrity_screen.py` | The within-paper screen: whole-image and region copies in photographs, rescaled copies of plotted curves, shared noise between curves, repeated stretches inside a curve. Needs numpy, Pillow, pdfplumber and poppler's `pdfimages`. |
| `addendum.md` | The method addendum as written for the skill: what each flag means, how to judge it, where it goes in a review. |
| `../../tests/test_integrity_screen.py`, `../../tests/integrity_cases.py` | Tests on synthetic PDFs with planted problems. They still run, so the code does not rot. |
| `../../opr-reviews/INTEGRITY_SCREEN_TRIAL.md` | The trial on 133 papers: flag rates, every false alarm found and how it was fixed, and the limits. |

## Picking it up again [spec]

A corpus version would split the work in two:

1. **Per paper, in parallel:** extract features once. That means a perceptual hash and local descriptors for each photograph, and for each vector curve its sampled points and noise residual. The extraction and classification code in `integrity_screen.py` (image kinds, monotone runs, the noise test) is the starting point.
2. **Across the corpus:** index the features and look for matches between papers as well as within them. Set each check's threshold from the corpus distribution of match scores, and report a match by how rare it is.

Before trusting it, measure sensitivity by planting known duplications in copies of real papers. The trial measured detection only on synthetic PDFs.
