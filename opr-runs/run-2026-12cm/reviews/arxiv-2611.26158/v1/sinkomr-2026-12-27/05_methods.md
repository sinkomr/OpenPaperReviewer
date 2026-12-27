# Phase 5: Methods deep-dive

## Topic 1: Field-dependent PL and reflectance

**What the paper does.** Dual-gated sweeps at 5 K, both directions, PL and dRC/dE (Figs. 2, 4).
**What standard practice requires.** Field sweeps with a stated gate-to-field conversion and, for switching, reproduction [C-002] [C-001].
**Assessment.** Sound for the qualitative result: two independent optical probes switch hysteretically, outer branches retrace, and a second spot repeats it. Gap: conversion, hBN thicknesses, sweep rate and cycle count are not stated.
**Claims affected.** A-02, B-01, B-07, B-10.
**What would close it.** The calibration formula and repeated cycles.

## Topic 2: Spatial imaging and the diffusion area

**What the paper does.** CCD images through a 775-900 nm window; area above 1/e of maximum (Fig. 3d,e; Supplementary Note 13).
**What standard practice requires.** The same measure for the excitation spot, the power stated and varied, and profiles or time-resolved data [C-003].
**Assessment.** Gap. No measured spot profile, power, background treatment or profiles in the material available; only a nominal ~1 µm laser focus is stated; the threshold is relative to the image maximum, so a change of profile shape or background accompanying the 40-55 % intensity step could move the area; equivalent states differ between sweeps by as much as the switching step.
**Claims affected.** C-04, C-05, C-06.
**What would close it.** Radial profiles for both states against the laser, at several powers, over repeated sweeps.

## Topic 3: Fits and derivatives of the quadrupolar shift

**What the paper does.** Multi-Gaussian fits, hyperbolic model, derivative after a noise filter (Fig. 4b,c,f,g).
**What standard practice requires.** The full fitted function, covariance, residuals and filter [C-005 for the model].
**Assessment.** The model describes the data. Gap: the printed formula lacks the offsets; d0 and t0 are correlated over the range shown; the filter is unspecified; some field intervals have no points (notably +3P between about 0.02 and 0.125 V/nm) with no selection rule stated.
**Claims affected.** D-04, D-09, D-10, D-11, D-14.
**What would close it.** Supplementary Notes 16-17 plus raw peak positions.

## Topic 4: Multi-state assignment and polarisation values

**What the paper does.** Labels states by the offset of each branch (Fig. 4b,f); values in Supplementary Note 19.
**What standard practice requires.** A stated model linking offset to configuration and comparison with independent values [C-006].
**Assessment.** Sound for fully aligned states (same neutrality field, about 0.10 V/nm, for 3L and 4L; the bilayer crossover is 0.115 V/nm). Gap for intermediate states: -1P offset is about half of ±3P, with no model for non-linear internal potential, and the 0P state is seen only transiently.
**Claims affected.** D-07, D-11, D-12.
**What would close it.** Per-configuration Stark calculations and minor loops.

## Topic 5: Calculations

**What the paper does.** LDA DFT and BSE with a perturbative field (Methods, p. 16-18).
**What standard practice requires.** Statement of spin-orbit coupling and of how finite-momentum excitons are treated (unverified judgement).
**Assessment.** Gap: neither is stated; Eq. (1) is written for zero exciton momentum. The calculations support the picture and are not the only evidence.
**Claims affected.** A-05, A-07, D-02.
**What would close it.** Band structures and a description of the indirect-exciton treatment.

## Topic 6: Sampling, supplement and availability

**What the paper does.** One device; main-text data for one spot per thickness and a second bilayer spot; Zenodo DOI left as "XXXXXX".
**What standard practice requires.** Replication or a statement of its absence, and a working data identifier.
**Assessment.** Gap. Twenty supplementary notes are cited and none is available.
**Claims affected.** A-02, A-03, A-05, B-09, B-13, C-02, C-06, D-15.
**What would close it.** Posting the supplement and the data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data at a real identifier | departs (placeholder DOI) | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 3, 5 |
| P-3 | Uncertainty on headline values | departs for P = 69 mV; present for d, d0, t0 | B-10, D-04 |
| P-4 | Calibration assumptions propagated | departs | B-01, B-10 |
| P-5 | Field and imaging calibration described | not enough detail to tell (supplement) | A-02; Topic 1 |
| P-6 | Effect-absent comparison | not enough detail to tell (2H data in supplement) | D-15 |
| P-7 | Ordinary alternatives tested | departs in part | B-13, C-05 |
| P-8 | Processing described | departs | Topic 3 |
| P-9 | Robustness to processing | not enough detail to tell | C-05, D-14 |
| P-10 | Conclusions match results | departs in part | C-05, C-07, D-07 |
| P-11 | Independent lines of evidence | complies for bilayer switching; departs for transport | B-05, C-05 |
| P-12 | Units and values consistent | departs (mV/nm) | B-10 |
| P-13 | Derived numbers recomputable | complies for d, P, ΔVBM; fit formula incomplete | B-11, D-04 |
| P-14 | Figures show what text says | departs in places | A-09, C-02, D-07 |
| P-15 | Separate panels, separate data | complies (no repeated panels seen) | Figs. 2-4 |
| P-16 | Devices, spots, cycles | departs | Topic 6 |
| P-17 | Scatter fits the measurement | complies | C-04, D-05 |
| P-18 | Selection of spot and points disclosed | departs in part (spot choice stated; excluded points not) | C-05; Topic 3 |
| P-19 | Switching separated from doping | complies for the bilayer | B-05 |
| P-20 | Potential from TMD-referred field | not enough detail to tell | B-10 |
| P-21 | Cloud compared with spot | departs (only a nominal ~1 µm focus given) | C-05 |
| P-22 | Power stated and varied | departs | C-05 |
| P-23 | Area separated from intensity, repeatable | departs | C-05 |

## Effect on verdicts

No verdict changed.
