# Phase 5: Methods deep-dive

## Topic 1: In-situ imaging and atom number

**What the paper does.** Saturated absorption (s ≈ 20, 2 µs) through an NA 0.6 objective; N calibrated from the BEC onset with low-intensity imaging, factor 0.73 (p. 8).

**What standard practice requires.** A measured imaging response and noise for quantitative in-situ work [C-007]; a stated calibration from optical density to density.

**Assessment.** Sound: recoil motion during the pulse is estimated and recomputes. Gap: the resolution, the high-intensity density calibration and the uncertainty of N are not given; optical densities up to 15 are shown.

**Claims affected.** A-04, D-02, C-03.

**What would close it.** Measured point-spread function, saturation calibration, uncertainty of N.

## Topic 2: Walls and trap

**What the paper does.** DMD-projected 370 nm walls, sheet-beam axial trap; flatness measured at ε_dd = 0.6 (p. 7); 2.4 µm cut chosen to avoid sheet inhomogeneity (p. 3).

**What standard practice requires.** Wall shape at the atoms, since edge accumulation depends on it [C-001].

**Assessment.** Sound: the flatness bound and the stated reason for the cut. Gap: wall width at the atoms given only as an in-focus computation, with a 2.8 µm focal offset (pp. 10–11).

**Claims affected.** A-02, C-05, C-06.

**What would close it.** Measured wall profile; all-azimuth edge profiles next to the chosen cut.

## Topic 3: Edge profiles and n0

**What the paper does.** 100-shot means over a cut; bars are the spread across the cut; normalised to n0, whose definition is not given.

**What standard practice requires.** A stated normalisation and shot-to-shot uncertainties.

**Assessment.** Sound: large sample, clear and monotonic trends. Gap: n0 and x = 0 undefined; a flat 0.19 n0 floor at x < 0 is unexplained; GP curves are not convolved with resolution.

**Claims affected.** C-01, C-03, C-05.

**What would close it.** Definition of n0 and x = 0, background treatment, resolution-convolved theory.

## Topic 4: Structure factor and thermometry

**What the paper does.** Shots with atom number off by >10% removed, 6 µm window, offset and gradient removed, divided by the computed MTF²; T from a high-k fit (pp. 8–9).

**What standard practice requires.** Photon-shot-noise subtraction and a measured response, usually from thermal clouds [C-007]; fluctuation spectra in dipolar gases are obtained from in-situ power spectra [C-008].

**Assessment.** Sound: exclusion rule stated with typical count, bootstrap bars, edge region excluded. Gap: no noise subtraction described, computed MTF only, no equilibrium test, fit upper limit unstated, amplitude at weak dipolar strength several times the equilibrium estimate.

**Claims affected.** D-02, D-04, D-05, D-06, D-07, D-09, D-11.

**What would close it.** Thermal-cloud calibration, hold-time series, fit-window variation.

## Topic 5: Contrast and modulation

**What the paper does.** Max–min contrast after removing the first two azimuthal harmonics (p. 10).

**What standard practice requires.** A measure with a known noise floor; a spectrum to support a period.

**Assessment.** Sound: the same definition for both geometries and the average-image check. Gap: floor near 0.3, no spectrum, shot number per point not stated.

**Claims affected.** E-02, E-07.

**What would close it.** Mean azimuthal power spectrum with a noise reference.

## Topic 6: Simulation

**What the paper does.** Extended GP with Lee–Huang–Yang term, imaginary and real time, trap depth calibrated from the loss threshold (pp. 10–11).

**What standard practice requires.** Grid and box stated, sensitivity to uncertain inputs shown.

**Assessment.** Sound: protocol follows the experiment and the ground-state comparison is informative. Gap: no grid details, atom-number and wall sensitivity asserted only, zero temperature.

**Claims affected.** C-05, E-04, E-07.

**What would close it.** Sensitivity curves in N and wall width; finite-temperature runs.

## Topic 7: Availability

**What the paper does.** Data and analysis code on request (p. 11).

**What standard practice requires.** Repository deposit.

**Assessment.** Gap: no deposit; simulation code not mentioned.

**Claims affected.** none.

**What would close it.** Deposit of profiles, spectra, images and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 7 |
| P-2 | Code and analysis detail | departs | Topic 7 |
| P-3 | Uncertainties and their origin | departs | A-04, D-06; Topic 3 |
| P-4 | Uncertainty propagation | departs | C-05, D-07 |
| P-5 | Calibrations described | departs | Topic 1; A-02 |
| P-6 | Null or reference comparison | departs | C-01, D-04 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 |
| P-8 | Alternatives tested | departs | C-06, D-05, D-11 |
| P-9 | Processing steps described | departs | Topics 1, 4 |
| P-10 | Raw data and robustness | departs | Topics 3, 4 |
| P-11 | Evidence proportional to claim | departs | C-06, D-11 |
| P-12 | Conclusions and limits | departs | D-02 |
| P-13 | Consistency and recomputation | departs | C-03, D-07, E-02 |
| P-14 | Figures show what is said | complies | E-01, D-03 |
| P-15 | Sample sizes and exclusions | complies | Topics 3, 4 |
| P-16 | S(k) noise and response | departs | D-02; Topic 4 |
| P-17 | Resolution and density calibration | departs | Topic 1 |
| P-18 | Wall shape at atoms | departs | A-02 |
| P-19 | Rotonic versus mean-field edge | departs | C-06 |
| P-20 | Simulation settings and sensitivity | departs | Topic 6 |

## Effect on verdicts

No verdict changed in this phase.
