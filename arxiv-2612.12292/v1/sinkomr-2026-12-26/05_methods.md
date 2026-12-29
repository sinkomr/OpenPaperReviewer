# 05 Methods

## Topic 1: Image segmentation and the coverage series

**What the paper does.** Threshold mask against a median background, morphology, size and aspect filters on 30 frames (p. 21-22); raw fluctuations clamped before differentiation; first frame chosen to target a rate; logistic guide; Gaussian added to the displayed rate.

**What standard practice requires.** Comparison with a manual mask [C-014]; raw points plotted as raw; thresholds varied.

**Assessment.** Sound: parameters and pixel scale are stated in unusual detail, and the coverage values can be recomputed from Fig. S5. Gap: no validation, precursor particles counted, points labelled real are adjusted, Fig. S4 incomplete.

**Claims affected.** B-01, B-03, B-05, B-06, B-11.

**What would close it.** Released per-frame values, manual masks on a few frames, threshold sweep.

## Topic 2: Hot-stage Raman

**What the paper does.** 532 nm, 10 uW, 5 s, one probed particle, spectra at 100 °C steps plus 750 °C (p. 16, 22).

**What standard practice requires.** Stated processing and calibration; several spots; references at temperature; positions quoted as measured [C-013].

**Assessment.** Sound: the same spot is imaged and measured, and the Si line shows the expected downshift. Gap: no processing description for Figs. 5 and S8 (baseline, normalisation, fit), no replicate, no sulfur-free control, no 750 °C spectrum shown in Fig. 5a, quoted WS2 positions are room-temperature values.

**Claims affected.** D-03, D-05, D-06, D-07, D-08, D-11.

**What would close it.** Raw spectra, repeats, reference compounds, sulfur-free run.

## Topic 3: Embedding and clustering

**What the paper does.** DINOv3 ViT-S/16, PCA(10), k-means, silhouette (p. 14-15).

**What standard practice requires.** A trivial baseline and more than one recording (judgement).

**Assessment.** Sound description, enough to repeat with the video. Gap: one recording, no baseline, pooling comparison not shown.

**Claims affected.** C-04, C-06, C-07.

**What would close it.** Baseline intensity trace, further videos, the label traces.

## Topic 4: Replication, uncertainty and controls

**What the paper does.** One growth for Figs. 3-4, one for Fig. 5; no uncertainties on coverage, rate, velocity or peak positions.

**What standard practice requires.** Stated number of independent runs and uncertainties (core cards).

**Assessment.** Gap. It matters less for a platform demonstration than for the mechanistic and kinetic statements.

**Claims affected.** A-09, B-11, D-06, D-07.

**What would close it.** Repeat runs.

## Topic 5: Consistency and availability

**What the paper does.** Methods, figures, transcript and supplementary figures; data said to be in videos.

**What standard practice requires.** One value per quantity; data deposited.

**Assessment.** Gap: dwell time (2 min against about 65 s), transcript against reported numbers, hot peak positions, Fig. S4; videos and numerical data not in the arXiv record. Sound: coverage, component counts, rate maximum and velocity arithmetic agree with each other.

**Claims affected.** A-07, A-10, A-11, B-02, B-03, D-08.

**What would close it.** Corrections and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | A-10 |
| P-2 | Code and detail | not enough detail to tell | A-02, B-02 |
| P-3 | Uncertainty and calibration | departs | B-09, B-11 |
| P-4 | Null controls | departs | D-07 |
| P-5 | Choices fixed beforehand | departs | B-01, B-05 |
| P-6 | Alternatives measured | departs | D-05 |
| P-7 | Processing described | departs | Topic 1, Topic 2 |
| P-8 | Abstract matches results | departs | A-02, E-04 |
| P-9 | Independent lines | departs | A-07, D-06 |
| P-10 | Internal consistency | departs | A-11, C-04, D-08 |
| P-11 | Panels show captions | departs | B-03 |
| P-12 | Runs stated | departs | Topic 4 |
| P-13 | Plotted points raw | departs | B-05 |
| P-14 | Mask validation | departs | B-01 |
| P-15 | Hot peak positions | departs | D-08 |
| P-16 | Layer assignment | departs | B-08 |
| P-17 | Multi-band phase assignment | departs | D-05 |
| P-18 | Trivial baseline | departs | C-01, C-07 |

## Effect on verdicts

No verdict changed.
