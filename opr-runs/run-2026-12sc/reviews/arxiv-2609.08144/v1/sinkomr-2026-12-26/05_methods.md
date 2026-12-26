# Phase 5: Methods

## Topic 1: Q measurement and the copper baseline

**What the paper does.** Q0, Q_L and β in situ over 3.700–3.833 GHz (Fig. 2b); no copper reference.

**What standard practice requires.** A same-geometry copper comparison when a ratio to copper is claimed, as in [18] [C-002] and [19] [C-001].

**Assessment.** The HTS measurement is sound (Q0 and Q_L(1+β) consistent, scatter a few percent). Gap: the ratio's denominator.

**Claims affected.** C-01, C-02, B-07, F-07.

**What would close it.** A copper-walled cavity of the same dimensions, measured or simulated with a stated surface resistance.

## Topic 2: seam-leakage simulation

**What the paper does.** Fig. 1: one gap, perfect conductor, rod at about 16 mm offset.

**What standard practice requires.** Stated geometry, gap width and depth, rod end gaps [C-007, C-008], mesh convergence.

**Assessment.** Gap. In a z-invariant model the TM010 mode has no E_φ or K_φ (derivation at the head of group B), so the source of the simulated leakage cannot be identified.

**Claims affected.** B-01, B-02, B-03, B-05, B-06, B-07.

**What would close it.** Publish the model; run it with and without end gaps and with the copper backing, at the search-band rod positions.

## Topic 3: noise calibration

**What the paper does.** Y-factor for T_rx; spectrum-comparison T_sys with JPA (Eq. 3); η_c not defined numerically.

**What standard practice requires.** T_sys with its uncertainty across the band [C-004].

**Assessment.** The method is standard and T_sys is shown per frequency, including the bad region at 3.77 GHz. Gap: no uncertainty on T_sys; the 2.2% Y-factor term is smaller than the 6% of an earlier search.

**Claims affected.** D-01, D-02, E-06, F-01.

**What would close it.** An error budget for T_sys, including line losses and η_c.

## Topic 4: spectrum processing, exclusions and candidates

**What the paper does.** 4th-order SG baseline, efficiency 76.04%, 19 masked windows, grand spectrum, 3.718σ threshold, rescans.

**What standard practice requires.** Window length, injection results, masking rule, rescan outcomes.

**Assessment.** The pipeline has the standard stages and the threshold matches the 5σ target at 90%. Masking is visible in the limit plot. Gap: window, masking rule, and rescan results. No hardware or software signal injection is mentioned (not required for the claim as written).

**Claims affected.** E-02, E-03, E-04, E-05, F-01.

**What would close it.** A parameter table and a candidate table.

## Topic 5: conversion to coupling limits

**What the paper does.** Normalizes to KSVZ with ρ_a = 0.45 GeV/cm³; Frequentist and Bayesian curves (Fig. 4c).

**What standard practice requires.** V, C, field average, β, Q_L and line shape stated.

**Assessment.** The review's radiometer estimate (calc_sensitivity.txt, assumed C, field average and line width) gives 1.4–1.75 × KSVZ, in line with the reported median 1.7. Gap: C and the field average are not given. The abstract's Bayesian wording is stronger than the plotted curve.

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Tabulated C(ν), B², and both limit curves.

## Topic 6: tuning range and mechanics

**What the paper does.** Piezo-rotated rod; field cycling to 7.4–7.7 T to move it; mode map (Fig. 2a).

**What standard practice requires.** Mode map and Q over the claimed range.

**Assessment.** The review's 2D mode calculation (calc_modes.txt, calc_modes_run.txt) reproduces the design range, 3.20–4.03 GHz, and gives C ≈ 0.52–0.58 in band. The measured map covers only about 3.6–3.9 GHz of TM010. The need to cycle the field is a practical limitation the paper states.

**Claims affected.** C-03, C-04, D-05.

**What would close it.** A cold mode map over the full range.

## Topic 7: availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited limit curves and parameters.

**Assessment.** Gap, minor.

**Claims affected.** F-01, F-03.

**What would close it.** Deposit the limit arrays.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topic 4 |
| P-3 | Uncertainties on headline values | departs | C-01, F-01; Topics 3, 5 |
| P-4 | Propagation into limit | complies | E-06 (partial budget) |
| P-5 | Calibrations described | complies | D-04; Topic 3 |
| P-6 | Control comparison | departs | C-01, B-05 |
| P-7 | Protection against expectation | not enough detail to tell | E-05 |
| P-8 | Alternatives tested | departs | B-01, B-05, D-03 |
| P-9 | Processing parameters | departs | E-02; Topic 4 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 4 |
| P-11 | Conclusions match results | departs | F-03, B-06 |
| P-12 | Values against limits and priors | complies | D-01, F-04 |
| P-13 | Consistency | departs | C-08, D-02, D-06, F-05 |
| P-14 | Recomputable numbers | complies | E-01, E-06, B-04 |
| P-15 | Exclusions and stopping | departs | E-03, E-05 |
| P-16 | Grand-spectrum scatter | complies | E-04 |
| P-17 | Copper reference | departs | C-01 |
| P-18 | Q over claimed range | departs | C-02, C-03 |
| P-19 | T_sys uncertainty | departs | Topic 3 |
| P-20 | Bayesian definition | complies | F-03, F-08 |
| P-21 | Simulation geometry | departs | B-01, B-02 |

## Effect on verdicts

No verdict changed.
