# Phase 5: Methods

## Topic 1: cone-beam geometry and magnification

**What the paper does.** Takes M = 340/8.4 and also reads M from a 900 µm fringe spacing divided by the parallel-beam spacing (p2); fits "m and D" (p4).

**What standard practice requires.** Distances from the focus, and the Fresnel scaling theorem with z_eff = D/M [C-001]; calibration of M on a known object, as in [38] [C-003].

**Assessment.** Gap. Both estimates of 41 are flawed (A-06, A-08); the focus position and pixel size are not given; no calibration is shown, although the stripe pitch offers one.

**Claims affected.** A-06, A-08, C-03, C-04, D-01, D-03.

**What would close it.** Report focal length, focus-to-sample distance, pixel size; calibrate M on the pitch; recompute z_eff and Fresnel numbers.

## Topic 2: diffraction model

**What the paper does.** Eq. (1), opaque strip, plane-wave form [C-002].

**What standard practice requires.** Correct reduced variable; object transmission with amplitude and phase; finite coherence and source size; incident illumination.

**Assessment.** Sound for Eq. (1) itself; gap for the variable mapping (C-03), opacity (C-02), blur and illumination.

**Claims affected.** C-02, C-03, C-06, D-04.

**What would close it.** Publish the code; add complex transmission from the Cr height and blur.

## Topic 3: fitting and processing

**What the paper does.** Least squares on 2-3 cuts per stripe; adds random noise to the 2-D calculation (Fig. 3).

**What standard practice requires.** Named parameters, fixed values, ranges, normalisation, residuals and uncertainties [C-001 for the geometry].

**Assessment.** Gap. Normalisation, scale factor 2, ranges and averaging are not stated; Table II does not correspond to the Fig. 2 curves (C-05); uncertainties ignore the 16-46% systematic excess. No flat-field correction; no raw data or code.

**Claims affected.** C-04, C-05, C-06, C-08, C-09, C-10.

**What would close it.** A table of all parameters per curve, residual plots, deposited images.

## Topic 4: samples and controls

**What the paper does.** One crystal, lithographic Cr stripes with SEM widths; magnetic and structural conditions compared.

**What standard practice requires.** Film height; a reference region without stripes; statement of how many images and how cuts were chosen.

**Assessment.** SEM width metrology and the two-contrast comparison are sound design. Gaps: film height, bare-crystal reference, 200 nm data, selection rule.

**Claims affected.** B-01, B-06, C-02.

**What would close it.** Flat-field from bare crystal; AFM or profilometry height.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 3 |
| P-2 | Uncertainty and calibration | departs | A-06, C-10 |
| P-3 | Null or reference measurement | not enough detail to tell | Topic 4 |
| P-4 | Alternatives tested | departs | D-03, D-04 |
| P-5 | Processing described | departs | Topic 3 |
| P-6 | Robustness of fits | departs | C-04 |
| P-7 | Conclusions match results | departs | C-06, D-01, D-03 |
| P-8 | Values consistent and recomputable | departs | C-05, C-10 |
| P-9 | Figures show what text says | departs | B-04, C-06, E-02 |
| P-10 | Separate data shown separately | complies | Figs. 2 and 4 differ; Fig. 5(a, c) reuse the 500 nm image of Fig. 2(b), consistent with their stated subject |
| P-11 | Number of images and selection | not enough detail to tell | B-03, B-06 |
| P-12 | Fresnel scaling theorem | departs | Topic 1 |
| P-13 | Fresnel variable | departs | A-07, C-03 |
| P-14 | Magnification calibration | departs | A-06 |
| P-15 | Object transmission | departs | C-02 |
| P-16 | Illumination and coherence | departs | C-08, C-09 |

## Effect on verdicts

No verdict changed.
