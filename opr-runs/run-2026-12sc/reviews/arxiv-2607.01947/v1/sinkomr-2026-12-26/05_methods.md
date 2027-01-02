# Phase 5: Methods deep-dive

## Topic 1: High-resolution ARPES and dispersion extraction

**What the paper does.** MDC (and for DH, EDC) peak positions and straight-line fits (Fig. 3).
**What standard practice requires.** Stated resolution and temperature, fit functions and ranges, uncertainties [C-011].
**Assessment.** Gap. The cuts themselves are clear and the contrast between faces is visible without fitting. None of resolution, temperature, fit ranges or the origin of ±0.1 is given; DH MDC and EDC slopes differ by about 1.8.
**Claims affected.** B-06, B-07, B-08, B-09.
**What would close it.** A table of settings and overlaid fits with covariance-based and method-based uncertainties.

## Topic 2: Termination identification and reproducibility

**What the paper does.** Names two terminations and shows one data set per face for each measurement.
**What standard practice requires.** Independent identification (STM or core level) and repeat cleaves (unverified judgement; [C-002] used STM).
**Assessment.** Gap. No count of cleaves and no independent assignment is described.
**Claims affected.** B-10, B-11.
**What would close it.** STM or Bi 5d core-level data on the measured spots; number of cleaves.

## Topic 3: Spin-resolved ARPES

**What the paper does.** Px and Py EDCs at time-reversed momenta on both faces, plus side points on KL (Fig. 4).
**What standard practice requires.** Sherman function, magnetization reversals, error bars, symmetry checks, and tests of final-state effects by photon energy or polarization [C-009], [C-010].
**Assessment.** Partly sound: measuring time-reversed pairs is a strong control and the Px reversal passes it. Gap: Py violates the symmetry requirement and nothing tests final-state effects; no magnitudes.
**Claims affected.** D-02, D-05, E-01, F-02.
**What would close it.** Geometry drawing, photon-energy and polarization dependence, 3D polarization with counting errors.

## Topic 4: Calculations and comparison with experiment

**What the paper does.** Wannier slab spectral functions on the same axes as data.
**What standard practice requires.** Slab details and a quantitative overlay (unverified judgement).
**Assessment.** Partly sound: momenta agree to a few percent. Gap: velocities differ by factors up to about 4; slab details absent.
**Claims affected.** C-01, C-02, C-03, C-05.
**What would close it.** Overlay of fitted and calculated E(k), resolution-convolved.

## Topic 5: Availability

**What the paper does.** No data or code statement; supplement is a placeholder link.
**What standard practice requires.** A repository or a stated reason.
**Assessment.** Gap.
**Claims affected.** C-04, C-06, D-07.
**What would close it.** Post the supplement and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplement | departs | Topic 5 |
| P-2 | Processing described | not enough detail to tell | Topic 1 |
| P-3 | Conclusions match results | departs | E-01, E-02, D-05 |
| P-4 | Internal agreement | departs | B-11, C-01, C-03 |
| P-5 | Uncertainties and calibration | departs | Topics 1, 3 |
| P-6 | Resolution and temperature | departs | Topic 1; B-06 |
| P-7 | Quantitative overlay | departs | Topic 4 |
| P-8 | Momentum calibration | not enough detail to tell | B-03 |
| P-9 | Slab details | departs | A-02 |
| P-10 | Termination and reproducibility | departs | Topic 2 |
| P-11 | Spin symmetry checks | departs | D-05 |
| P-12 | Discriminating topology test | departs | E-01, E-02 |
| P-13 | Final-state spin tests | departs | D-05 |
| P-14 | Energy scale stated | departs | F-04, F-05 |

## Effect on verdicts

No verdict changed.
