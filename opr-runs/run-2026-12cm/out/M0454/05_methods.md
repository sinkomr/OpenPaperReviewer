# Phase 5: Methods deep-dive

## Topic 1: Probe preparation, rate model and density
**What the paper does.** Coupled-channel cross sections, thermal average, density from N_b and trap geometry; initial populations measured per dataset (Sec. II A, V A, V B).
**What standard practice requires.** Stated trap frequencies and density formula; sizes consistent with expansion images [C-006].
**Assessment.** Sound in structure (no fitted rates); gap in the density: the range scales as about T^-1, not T^-3/2, and the Fig. 9 wide axis implies 57 um if it is the trap axis.
**Claims affected.** A-02, A-06.
**What would close it.** Trap frequencies, <n_b> formula, per-dataset N_b.

## Topic 2: TOF reference
**What the paper does.** Single-time Gaussian fit along z, Eq. 36, neglecting initial size; N_b from the same image.
**What standard practice requires.** A negligible or corrected initial size, or several expansion times [C-006].
**Assessment.** Sound for the z (narrow) axis, since neglecting the initial size can only raise T; the magnitude of systematic error on TOF is not given, only fit covariance. [C-001] reported 10-15 % shot-to-shot TOF fluctuations for the earlier set-up.
**Claims affected.** D-01, D-02.
**What would close it.** A multi-time expansion and a reproducibility figure.

## Topic 3: Likelihood and loss
**What the paper does.** Poisson(mu q), mu measured without bath; three-body loss rescaled in plots.
**What standard practice requires.** Loss inside the likelihood and a test of count dispersion.
**Assessment.** Gap: neither shown.
**Claims affected.** A-07, D-01, E-01, E-03.
**What would close it.** Raw counts, dispersion test, loss term.

## Topic 4: Protocol design and comparison
**What the paper does.** Uniform 0-1200 ms scan, fixed argmax, greedy adaptive tau at mF = +3 (Sec. II C).
**What standard practice requires.** A reasonable baseline and matched conditions [C-005].
**Assessment.** Implementation shown and laboratory time reported (sound). Gaps: |-3> has higher computed gain than the chosen |+3>; tau = 0 in the baseline; datasets not matched or interleaved.
**Claims affected.** B-01, C-02, C-03.
**What would close it.** Interleaved runs; K with the settings used.

## Topic 5: Accuracy, boundaries and dataset selection
**What the paper does.** Estimates against TOF (Fig. 5); Figs. 5-8 use different dataset counts (9/8/11, 9/10/11, 8/9/9, 9/9/9).
**What standard practice requires.** Disclosed inclusion rules; boundary-limited posteriors flagged.
**Assessment.** Gap: two adaptive posteriors are at the prior edge; no rule for omitted datasets.
**Claims affected.** C-03, C-04, D-01, D-02, D-03.
**What would close it.** A dataset table with inclusion reasons; wider prior.

## Topic 6: Asymptotic diagnostics
**What the paper does.** Posterior variance against model Fisher information (Figs. 7, 8).
**What standard practice requires.** Coverage against repeated independent runs, since misspecification leaves the posterior normal but miscalibrated [C-007].
**Assessment.** Sound as a numerical check; not a test of accuracy. The gain and error definitions follow [C-002].
**Claims affected.** E-01, E-02, E-03.
**What would close it.** Repeated runs at one temperature.

## Topic 7: Data and code
**What the paper does.** Figure-level spreadsheets on Zenodo [C-008].
**What standard practice requires.** Data for main results and an analysis recipe.
**Assessment.** Sound for figure data, which made this review's recomputations possible; gap: no per-shot counts or code.
**Claims affected.** A-07.
**What would close it.** Per-shot records and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | complies | Topic 7 |
| P-2 | code or recipe | departs | Topic 7 |
| P-3 | uncertainties stated | complies | Figs. 5-8 |
| P-4 | uncertainty propagation | departs | Topic 2 |
| P-5 | error recipes | departs | A-03 |
| P-6 | null comparison | not enough detail to tell | Topic 4 |
| P-7 | randomisation or blinding | departs | unoptimised order fixed random; no blinding |
| P-8 | alternatives measured | departs | D-03 |
| P-9 | processing and fits | departs | D-02, E-02 |
| P-10 | raw data and robustness | departs | Topic 7 |
| P-11 | independent evidence | departs | D-01, F-01 |
| P-12 | conclusions match results | departs | B-01, D-01, F-02 |
| P-13 | same datasets throughout | departs | Topic 5 |
| P-14 | values at limits | departs | D-01, C-04 |
| P-15 | prior sensitivity | departs | B-04 |
| P-16 | calibration of posterior | departs | Topic 6 |
| P-17 | numbers recompute | departs | A-04, C-04, C-05 |
| P-18 | units and rules | departs | Topic 5 |
| P-19 | noise model | not enough detail to tell | Topic 3 |
| P-20 | cost accounted | complies | lab time reported (C-07); destruction not (F-02) |
| P-21 | TOF initial size | complies | Topic 2 |
| P-22 | density consistency | departs | A-06 |
| P-23 | agreement quantified | departs | A-02 |
| P-24 | fair baseline | not enough detail to tell | Topic 4 |
| P-25 | speed-up uncertainty | departs | C-03 |
| P-26 | choices disclosed | departs | Topic 5 |

## Effect on verdicts
No verdict changed in this phase (Phase 7 changes are logged in 07_verification.md).
