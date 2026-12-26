# Phase 5: Methods deep-dive

## Topic 1: The stacking descriptor

**What the paper does.** Eq. 1 (p. 6): intensity-weighted skewness of the 2D band above 70% of its maximum, computed after linear baseline subtraction and 11-point smoothing; spectra screened by intensity, S/N and FWHM 50–75 cm-1.

**What standard practice requires.** A stacking assignment tied to an independent determination, as Lui et al. did with infrared conductivity [C-001].

**Assessment.** Gap: no independent assignment, threshold or classification error in the main text; the cited skewness is a different statistic [C-007]. The S/N and FWHM screen also decides which pixels are evaluated, and the excluded fraction is not given.

**Claims affected.** A-05, B-01, G-02.

**What would close it.** Validation of Eq. 1 on regions of known stacking; the number of excluded pixels per flake.

## Topic 2: Training and validation design

**What the paper does.** Sample-wise LOSO on 97 and 25 flakes, training-only thresholds, background and standardization; separate deployment models tested on 11 measured flakes of each type (p. 7–8).

**What standard practice requires.** Independence of training and test data [C-010].

**Assessment.** Sound as described. Testing on measured short acquisitions, not only on added Gaussian noise, is a real strength. The wording on p. 7 about excluding validation samples should be clarified. Architecture and hyperparameters are in the missing supplement; no code is offered.

**Claims affected.** B-02, B-03.

**What would close it.** Release of code, data and the sample split.

## Topic 3: Baselines and nulls

**What the paper does.** Compares C1 with one Direct recipe (61-point smoothing) and C3 with C1; compares C3 with repeat-measurement MAE.

**What standard practice requires.** A comparison where the claimed effect should be absent, and simple alternatives using the same data (checklist P-5, P-17; reviewer judgement for P-17).

**Assessment.** Gap: no constant predictor and no spatial-average baseline; see Topic 4.

**Claims affected.** E-02, D-04, G-02 (caveat to E-03).

**What would close it.** Those two baselines and a window-length scan, over all 22 flakes.

## Topic 4: Reanalysis of the displayed maps

**What the paper does.** Shows one flake of each type as raster maps (Figs. 3, 4).

**What standard practice requires.** A stated rule for the example and quantitative scores for all samples.

**Assessment.** Gap for stacks. Method of this reanalysis: the map images embedded in the PDF were extracted with `pdfimages`, each cell sampled at its centre, its colour matched to the nearest colour-bar entry, and only cells valid in all compared maps used. Values beyond the colour range are clipped (about 0.5% or less of reference cells), so numbers are approximate. They are for the two displayed flakes only.

| Map (Figs. 4a, 4b) | Bare MAE | Bare r | Stack MAE | Stack r |
|---|---|---|---|---|
| Constant = reference mean | 0.0176 | n/a | 0.0079 | n/a |
| C1, R≈10 | 0.0089 | 0.82 | 0.0085 | 0.46 |
| C3, R≈10 | 0.0078 | 0.86 | 0.0076 | 0.52 |
| C1, R≈75 | 0.0128 | 0.72 | 0.0117 | 0.37 |
| C3, R≈75 | 0.0102 | 0.78 | 0.0078 | 0.44 |

Cells: 316 (bare), 194 (stack). A 3×3 mean of the Direct map at R≈10 (Fig. 3 maps), on pixels shared with the C3 map, gives MAE 0.0101 (bare; C3 0.0079) and 0.0089 (stack; C3 0.0076), with regression slopes 0.51 and 0.25.

Robustness checks added in Phase 7, stack flake: on the 122 pixels whose eight neighbours are all valid, a constant gives MAE 0.0057, C3 0.0065 and C1 0.0078 at R≈10, with correlations 0.21 and 0.11. After 3×3 averaging of reference and prediction, correlation over all pixels is 0.73 (C3, R≈10) and 0.69 (C1, R≈75), so a large-scale trend is retained. So on the bare flake the CNN recovers spatial structure clearly better than a constant and somewhat better than filtering; on the stack flake MAE barely separates C3 from a constant, and pixel-level agreement owes much to the edges.

**Claims affected.** D-04, G-02 (caveat to E-03).

**What would close it.** The same scores, from the unrounded data, for all 22 flakes.

## Topic 5: Statistics and uncertainty

**What the paper does.** Per-flake MAE, mean ± SD over 11; per-flake win counts; repeatability from 3 flakes of each type, 3 maps each (p. 8).

**What standard practice requires.** Stated unit of replication and uncertainties [checklist P-2, P-13].

**Assessment.** Largely sound: the flake is the unit and comparisons are paired. Gaps: no spread on the LOSO points (Fig. 2) or on the repeatability values; percentage changes of an SD from 11 samples are very imprecise and carry little information; no spectrometer calibration is described (skewness is shift-invariant, so this matters little).

**Claims affected.** none beyond those above.

**What would close it.** Spread on Fig. 2 and on repeatability; paired differences.

## Topic 6: Availability

**What the paper does.** Data on request; no code statement (p. 17).

**What standard practice requires.** Deposited data and code (C-AVAILABILITY).

**Assessment.** Gap. The supplement is not on arXiv.

**Claims affected.** B-04, B-05, F-04.

**What would close it.** Supplement with the preprint; data and code in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topic 5; C-01 |
| P-3 | Reference noise carried through | departs | E-03 |
| P-4 | Spectrometer calibration | not enough detail to tell | Topic 5 |
| P-5 | Null or control | departs | Topic 3; E-03, G-02 |
| P-6 | Alternatives tested | departs | C-05, F-01 |
| P-7 | Processing described and robust | not enough detail to tell | B-05 |
| P-8 | Unprocessed data shown | complies | Fig. 3 raw spectra |
| P-9 | Conclusions proportionate | departs | D-04, G-02 |
| P-10 | Samples consistent | complies | 00_extraction, Methods |
| P-11 | Numbers recompute | complies | D-01, D-02, E-02, E-03 |
| P-12 | Figures match text | complies | C-02, E-01, E-04 |
| P-13 | Replication and exclusions | departs | Topics 1, 5 |
| P-14 | Rule for representative examples | departs | D-03, D-04 |
| P-15 | Descriptor validated | departs | Topic 1; B-01 |
| P-16 | Train and test independence | complies | B-02, B-03 |
| P-17 | Simple baselines | departs | Topics 3, 4 |
| P-18 | Measured-noise confirmation | complies | D-01, D-02 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed E-03 and the severity of D-04 (see `07_verification.md`).
