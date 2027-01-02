# Phase 5: Methods

## Topic 1: Joint and link preparation
**What the paper does.** Wire bond, PCB, silver-filled epoxy, push-on connector, 52.5 cm Al cable (p.2, Fig. 1).
**What standard practice requires.** For a demountable joint, parameters over remount cycles [C-003].
**Assessment.** Gap: no remount and no control joint. The construction is clearly described.
**Claims affected.** A-02, A-03, E-01.
**What would close it.** Remount cycles; a joint-material comparison.

## Topic 2: Calibration and spectroscopy
**What the paper does.** Robust-contrast two-tone maps with fitted crossings, vacuum-Rabi chevrons, a gmon model for sign (SM S1.3-S1.5).
**What standard practice requires.** Stated procedures and fit uncertainties [C-011].
**Assessment.** Sound and unusually fully described. No uncertainty on g.
**Claims affected.** None.
**What would close it.** Uncertainties on g.

## Topic 3: Transfer populations and scatter
**What the paper does.** P_S and P_R from 5120 (Fig. 2l) or 1024 (Fig. 3) averages; maxima taken over 46 delays.
**What standard practice requires.** Readout correction and uncertainties [C-011].
**Assessment.** Gap: no readout correction is described, no error bars, no repeats. Fig. 3b shows points below zero, and the model carries a 0.032 offset. Resonant maxima are 66% and 73.5% in two scans.
**Claims affected.** C-05, C-01, C-02.
**What would close it.** Assignment-matrix correction and interleaved repeats.

## Topic 4: Model and fitted parameters
**What the paper does.** Lindblad model; geff, kappa, gamma1 fixed; gamma_phi fitted per detuning; offset fitted at resonance (SM S3). The nine equations agree with a direct integration of Eq. (2) (reviewer's check).
**What standard practice requires.** Independent parameters, or all fitted values reported [C-002, C-009].
**Assessment.** Equations sound; gap in the fit: a free rate per column, not reported, on which the headline gain also depends. gamma1 = 1/(8.9 us) is taken from the baseline of a P' Lorentzian, which any readout offset shifts.
**Claims affected.** D-02, C-06, B-08; caveat on D-01.
**What would close it.** Measured T1, T2 against frequency; report gamma_phi(Delta).

## Topic 5: Relaxation-only phase diagram
**What the paper does.** Fig. 4 with gamma_phi = 0.
**What standard practice requires.** Inclusion of all significant rates before placing a device on it.
**Assessment.** Calculations reproduced; gap in applicability to this device.
**Claims affected.** D-06, E-02.
**What would close it.** The diagram with measured dephasing.

## Topic 6: Availability
**What the paper does.** Placeholder data statement; detailed SM.
**What standard practice requires.** A repository with identifier [C-010].
**Assessment.** Gap.
**Claims affected.** E-03.
**What would close it.** Deposit the archive described.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | E-03; Topic 6 |
| P-2 | Uncertainties on headline values | departs | C-05; Topic 3 |
| P-3 | Readout calibration | not enough detail to tell | C-01; Topic 3 |
| P-4 | Comparisons isolating causes | departs | A-03 |
| P-5 | Alternatives tested | departs | C-06 |
| P-6 | Processing and fits described | complies | Topic 2; D-01 |
| P-7 | Conclusions match results | departs | D-02, E-01, E-02 |
| P-8 | Internal consistency | departs | B-06, C-03, C-05 |
| P-9 | Replication and scatter | departs | C-05 |
| P-10 | Model parameters independent | departs | D-01, D-06 |
| P-11 | Dephasing against frequency measured | departs | C-06 |
| P-12 | Remount cycles | departs | A-02, E-01 |

## Effect on verdicts

No verdict changed.
