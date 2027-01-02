# Phase 5: Methods

## Topic 1: Quench and preparation

**What the paper does.** Linear coupling ramp from 2Ωc to 0 after adiabatic preparation (pp.2, 7). Ωc calibrated to 2π×750(50) Hz.

**What standard practice requires.** A calibrated control parameter and its critical value [C-010].

**Assessment.** Sound. The calibration data are not shown.

**Claims affected.** A-03.

**What would close it.** Show the calibration.

## Topic 2: Bias control and post-selection

**What the paper does.** Magnetic field re-tuned about every 10 minutes; DMD flattening; post-selection on per-shot δeff below a threshold (p.7).

**What standard practice requires.** A stated cut, the fraction rejected and the bias that remains, since a Z2 bias affects symmetry breaking.

**Assessment.** Gap: the careful feedback and flattening are sound, but the threshold and rejected fraction are not given. The density varies across the radial section, which the paper states.

**Claims affected.** C-02, C-03.

**What would close it.** Give the cut and show α for two cuts.

## Topic 3: Imaging and magnetization scale

**What the paper does.** In-situ phase-contrast imaging, transverse integration to Z(x) (p.3).

**What standard practice requires.** A stated conversion to Z and values within |Z| ≤ 1.

**Assessment.** Gap: experimental |Z| reaches about 1.35 and Z_rms 1.16.

**Claims affected.** B-02, B-08.

**What would close it.** Calibration and normalization, and replotting.

## Topic 4: Defect counting

**What the paper does.** Thresholded peaks of dZ/dx after tw = 10 ms (p.3).

**What standard practice requires.** Threshold value, robustness to it, resolution limit and time dependence of the count [C-001].

**Assessment.** Gap.

**Claims affected.** B-03, B-04, C-01, C-07.

**What would close it.** Threshold scan; n_d(tw); apply the same pipeline to resolution-blurred simulated profiles.

## Topic 5: Fitting and uncertainty

**What the paper does.** Power-law fits for τq ≳ 2 ms; α with a single uncertainty; standard errors of the mean on points.

**What standard practice requires.** Stated window and weighting, and sensitivity to them.

**Assessment.** Gap: refits of the plotted points reproduce 0.37 (experiment, 2.9-97 ms) and give 0.33-0.38 for starts of 2.4-4.9 ms; truncated windows give 0.27-0.44; the simulation gives 0.26-0.34 (C-03, C-04).

**Claims affected.** C-02, C-03, C-04.

**What would close it.** State the fit and tabulate window dependence.

## Topic 6: Simulation

**What the paper does.** 1D two-component GP, noise-seeded, T=0 (p.7); states its 1D limitation.

**What standard practice requires.** Density, noise amplitude, realizations, counting rule; comparison of absolute values.

**Assessment.** Gap: those inputs are not given and densities differ from experiment by about 2-2.6 times. The shape comparison is sound.

**Claims affected.** C-04, C-06, C-07, D-04.

**What would close it.** Disclosure and an overlay.

## Topic 7: Availability

**What the paper does.** No data or code statement; AI assistance with analysis code is disclosed.

**What standard practice requires.** Data and code, or a description precise enough to repeat.

**Assessment.** Gap.

**Claims affected.** C-03, C-04, B-04.

**What would close it.** Deposit counts per realization and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainty includes analysis choices | departs | C-03, Topic 5 |
| P-3 | Calibrations stated | departs | B-02, Topic 3 |
| P-4 | Controls for other causes | not enough detail to tell | B-03, B-04 |
| P-5 | Processing described, robust | departs | B-04, B-08 |
| P-6 | Conclusions match results | departs | D-04, D-05, E-02 |
| P-7 | Values within limits | departs | B-02 |
| P-8 | Text and figures agree | departs | C-04, A-05 |
| P-9 | Sample sizes, exclusions | departs | Topic 2 |
| P-10 | Exponent stable to window | departs | C-03, C-04 |
| P-11 | Bias small enough | not enough detail to tell | Topic 2 |
| P-12 | Count steady | not enough detail to tell | B-03 |
| P-13 | GP reproduces densities | departs | C-07 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 later changed C-02, C-03 and C-07 (see 07_verification.md).
