# Phase 5: Methods

## Topic 1: Specimen and tomography

**What the paper does.** One terraced silica specimen imaged by HR nano-CT, LFOV nano-CT and 360° ET (Secs. 4.1–4.4).

**What standard practice requires.** Complete angular coverage and stated resolution (P-4).

**Assessment.** Sound for geometry and coverage; the deposited angle files confirm it [C-009]. Gap: the FSC half-data construction is not stated. Ga contamination (2–5 at.%) is measured and disclosed.

**Claims affected.** A-01 to A-03.

**What would close it.** A sentence on how the FSC halves were formed.

## Topic 2: Segmentation and pore sizes

**What the paper does.** Separate random forests for ET, uninformed and informed nano-CT, each with hand-fixed sigma and threshold (Table 3); local-thickness size distributions (Fig. S6).

**What standard practice requires.** Scoring against a reference, a baseline tuned by the same rule, and like measures when comparing with porosimetry [C-004].

**Assessment.** Gap. No score for informed versus uninformed; labels and parameters change together; no ET outline in the comparison figure; Hg and image distributions are on different axes.

**Claims affected.** B-01, B-02, B-05.

**What would close it.** Scores on unlabelled registered sub-volumes and volume-weighted distributions on a common volume.

## Topic 3: Super-resolution evaluation (re-analysis of the deposit)

**What the paper does.** Compares SuperRes with the bilinearly upsampled input using four metrics on 799 test pairs.

**What standard practice requires.** Independent evaluation data [C-003] and a simple baseline.

**Assessment.** The deposit is a strength: the reported percentages and mean IoUs were reproduced exactly. Gaps: background-dominated metrics with no baseline; overlap between training and held-out content; a stated score filter the data do not obey.

Procedure used here [C-009], so that it can be repeated:

- Data: `03_Super-Resolution.zip` of doi:10.5281/zenodo.22751124: patches, masks, epoch-75 outputs and `comparison.csv`.
- IoU: ET mask > 0; input mask enlarged by pixel doubling; SuperRes > 21. Dilation: `scipy.ndimage.binary_dilation` with a disk of radius r, r = 0…4; r = 1 maximises validation IoU.
- Baseline images: input resized bilinearly to 128 × 128, multiplied by the r = 1 mask. SSIM and ESSIM as in Sec. 4.8 (scikit-image 0.26, SciPy 1.18); SRC as the Pearson correlation of ranks. Input-image values agree with the deposited ones to within 0.002.
- Within silica: pixels in ET mask, SuperRes > 21 and input mask, eroded 4 pixels, patches with at least 500 such pixels; high-pass means the image minus a Gaussian of sigma 3 pixels, applied alike to SuperRes, upsampled input and ET.
- Threshold baseline: upsampled input set to zero at or below a grey value of 80, chosen on validation IoU over 60 to 170 in steps of 5.
- Overlap: ET patches area-averaged to 64 × 64; central 32 × 32 of each held-out patch with 20–80 % of pixels above 30 matched (`cv2.TM_CCOEFF_NORMED`) against every training patch; null control with the template mirrored or transposed and mirrored.

**Claims affected.** C-01, C-02, D-02, D-05.

**What would close it.** Retraining with a buffer zone, the stated filter applied, and baselines reported.

## Topic 4: Uncertainty and replication

**What the paper does.** One specimen, one training run; percentages and medians without intervals; Fig. S8 resamples spatial blocks of training patches.

**What standard practice requires.** Spread across independent units; patches from one volume are not independent.

**Assessment.** Gap. The validation and test results (+0.010 and +0.027 IoU) show how much the held-out region matters.

**Claims affected.** D-02, E-03.

**What would close it.** Several held-out regions or specimens and repeated training seeds.

## Topic 5: Availability

**What the paper does.** Raw tilt series, reconstructions, patches, outputs and metrics on Zenodo under CC BY.

**What standard practice requires.** Data and code.

**Assessment.** Data: sound and unusually complete. Gap: no training, registration or proxigram code; no segmentation volumes; Supplementary Videos not found.

**Claims affected.** none.

**What would close it.** Code and the three segmented volumes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data deposited | complies | Topic 5 |
| P-2 | code and detail | departs | Topic 5 |
| P-3 | uncertainties | departs | B-03, D-06, Topic 4 |
| P-4 | calibration and resolution | not enough detail to tell | A-02, A-03 |
| P-5 | baseline or null | departs | B-01, D-05 |
| P-6 | protection against expectation | departs | B-01, D-06 |
| P-7 | alternatives tested | departs | D-05 |
| P-8 | processing described | not enough detail to tell | Topic 1 |
| P-9 | robustness to choices | departs | B-01, C-01 |
| P-10 | conclusions matched | departs | E-01, E-03 |
| P-11 | independent lines | departs | B-02 |
| P-12 | consistency | departs | C-01, C-03 |
| P-13 | recomputable numbers | departs | C-01, D-08 |
| P-14 | figures match text | departs | B-05 |
| P-15 | unit of replication | departs | Topic 4 |
| P-16 | effect sizes | departs | D-02 |
| P-17 | train and test independence | departs | C-02 |
| P-18 | selection avoids test set | departs | C-03 |
| P-19 | simple baseline | departs | D-05 |
| P-20 | segmentation scored | departs | B-01 |
| P-21 | porosimetry bias treated | departs | B-05 |

## Effect on verdicts

No verdict changed. Phase 7 lowered C-01 and B-05 to Minor.
