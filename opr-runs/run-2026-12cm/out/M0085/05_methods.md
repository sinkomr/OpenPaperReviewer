# Phase 5: Methods

## Topic 1: Edge-response resolution measurement

**What the paper does.** Fits error functions to single edges: USAF target (Figs. 2c, S4) and domain walls (Figs. 4, S6).

**What standard practice requires.** An edge or periodic-target measure with its direction, spread between edges, and the fit that produced each number (general metrology practice; the review's judgement, not taken from a source).

**Assessment.** Gap. The method is sound and the SIL values recompute. In Fig. 2c the conventional width runs from 350 to 410 nm with the fit window, and the drawn line (505 nm) is not the fit that gives the printed 360 nm; one edge and one direction per case; no statement of how lines were chosen. A linearly polarized spot at NA 1.66 is elongated along the polarization, and the edge direction relative to it is not given.

**Claims affected.** B-01, B-02, B-03, B-04, C-01, D-06.

**What would close it.** Release profiles and fit code; edges in two directions; distributions over many walls.

## Topic 2: Lateral calibration and sampling

**What the paper does.** USAF-derived 61.2 and 30.5 µm/deg, 3 mdeg step (Note 5).

**What standard practice requires.** Scale bars and pixel numbers that follow from the calibration (core card C-UNCERTAINTY).

**Assessment.** Gap. The scan of Fig. 2b agrees with the 10.96 µm bar length of element 7-6 to a few per cent. Figs. 3 and S3 imply 108-243 nm pixels against stated 92-184 nm, and one image has two scales. Profile point spacings (Fig. 2c: 61 nm for both; Fig. 4c: 45.5 and 30.7 nm; Fig. S4c: 66 and 29 nm) do not show the factor of two in all cases, possibly from interpolation along lines.

**Claims affected.** A-06, C-03, C-05.

**What would close it.** A table of objective, calibration, pixel number and field of view per panel.

## Topic 3: Kerr-signal calibration and sensitivity

**What the paper does.** Quotes ±1.5 mrad and ∼10⁻⁶ rad; images shown on relative grey scales.

**What standard practice requires.** A stated calibration and noise measurement (core card C-UNCERTAINTY).

**Assessment.** Gap. Neither number has data; the paper's transfer-matrix value is about 18 times below ±1.5 mrad.

**Claims affected.** C-06, C-07, C-10.

**What would close it.** Calibration against a known half-wave-plate rotation; noise spectrum.

## Topic 4: Optical model

**What the paper does.** Scalar Gaussian-pupil formula with M² = 1.2 and NA × n.

**What standard practice requires.** For NA above 1, coupling through the interface and vector focusing (optics), with the gap bounded [C-004].

**Assessment.** Gap for quantitative agreement; sound as an estimate. The integral and the Jones algebra recompute. The gap is unmeasured; the transfer-matrix results are for single rays and Fig. S9 shows a dip the text passes over.

**Claims affected.** A-02, A-05, B-04, E-01.

**What would close it.** Pupil-integrated vector calculation and a gap measurement.

## Topic 5: Image processing and comparison design

**What the paper does.** Gaussian-filtered background subtraction (scanning); frame averaging and saturated-state subtraction (wide-field); ×2 decimation for Fig. 3b.

**What standard practice requires.** Parameters of each step, and raw data for key images (core card C-PROCESSING).

**Assessment.** Gap. The filter width is not given. Saturated-state subtraction is a sound way to remove non-magnetic structure. Decimation matches pixel spacing but discards data; binning would preserve signal-to-noise. Comparisons with and without the SIL are not shown to be on the same area.

**Claims affected.** C-03, C-04, D-03.

**What would close it.** Filter width, raw images, same-area comparison.

## Topic 6: Cryogenic protocol

**What the paper does.** Grease-retained SIL, 210 K, demagnetization from 100 mT.

**What standard practice requires.** Demagnetization from saturation at the measurement temperature and a same-area reference temperature (logic).

**Assessment.** Gap. Saturation is near 120 mT at 210 K; no 300 K cryostat image is shown. Showing both SIL and no-SIL series at 210 K is a sound control.

**Claims affected.** D-02, D-04, D-05.

**What would close it.** 300 K and 210 K series after demagnetizing from above saturation.

## Topic 7: Statistics and availability

**What the paper does.** Mean of five with SEM (Fig. 2d), SD (Fig. S5); data on request.

**What standard practice requires.** Stated number of independent edges and deposited data (core cards C-STATISTICS, C-AVAILABILITY).

**Assessment.** Gap. "359 ± 6" and "185 ± 1" have no definition; SEM of repeated scans of one edge is not the uncertainty of the resolution. Fig. S5 gives a useful spread.

**Claims affected.** B-01, C-01, D-06.

**What would close it.** Data deposit with analysis code and counts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 5; B-03 |
| P-3 | Uncertainties stated | departs | B-01, C-01, C-06 |
| P-4 | Calibration uncertainty carried | departs | B-04 |
| P-5 | Calibrations described | departs | Topics 2, 3 |
| P-6 | No-SIL controls | complies | B-02, B-06, D-01 |
| P-7 | Profile selection rule | departs | C-01 |
| P-8 | Alternatives tested | departs | C-03, D-04 |
| P-9 | Processing described | departs | Topic 5 |
| P-10 | Raw data shown | departs | Topic 5 |
| P-11 | Robust to processing | not enough detail to tell | C-03 |
| P-12 | Exceptional claim evidence | departs | F-02 |
| P-13 | Independent support | complies | B-01, B-06 |
| P-14 | Conclusions matched | departs | C-02, C-11, D-05 |
| P-15 | Values past limits | complies | no value beats the optical limit of NA 1.66 by more than scatter |
| P-16 | Same values everywhere | departs | B-01, C-02 |
| P-17 | Numbers recompute | departs | B-05; B-03 depends on fit window |
| P-18 | Figures match text | departs | B-05, C-03, E-01 |
| P-19 | Separate data | departs | C-05 (one image, two scales); Fig. 3b and S3b are declared the same |
| P-20 | Number of profiles | departs | C-01, B-07 |
| P-21 | Effect sizes with uncertainty | departs | D-06 |
| P-22 | Choice of examples disclosed | departs | C-01, C-03 |
| P-23 | Scatter fits measurement | complies | Figs. 2c, 4c, S4c scatter is plausible |
| P-24 | Two directions or periodic test | departs | Topic 1 |
| P-25 | Gap bounded | departs | A-05 |
| P-26 | Compared with immersion Kerr | departs | F-02 |

## Effect on verdicts

No verdict changed.
