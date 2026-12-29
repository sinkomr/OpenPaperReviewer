# Phase 5: Methods

## Topic 1: Position and stiffness calibration
**What the paper does.** Refers to [48, 50]; states a systematic position error at high power and applies no correction (Sec. IV A).
**What standard practice requires.** Calibration valid over the whole stiffness range used, or a stated correction and uncertainty [C-002].
**Assessment.** Gap. The deposit and the tutorial show the initial-state amplification factor is used throughout. Expansion probabilities are low by up to 11 points at r≈12 and the scan-only compression probabilities high by 2–4 points. A per-run work-scale factor removes both. For expansion the trend with r fits the radiation-pressure error; the compression excess does not grow with amplitude, so its origin is open, although Ref. [48] (Appendix A) reports that the amplification factor also matters in compression [C-011]. The error bars do not include it.
**Claims affected.** C-09, C-10, E-02.
**What would close it.** Calibrate the QPD response against laser power and reprocess.

## Topic 2: Stiffness ratio and free-energy threshold
**What the paper does.** Uses r = 1.97, 3.89, 11.96 and scan ratios 3.185–10.911.
**What standard practice requires.** State how r was measured and carry its uncertainty.
**Assessment.** Gap. Per-run calibration files give 2.00, 3.95, 11.24 (means) and 3.03–10.25 for the scan. Disclosed in the deposit README for the main sets, not in the paper. P shifts by −2.0 to +2.1 points between the two choices. The agreement-with-simulation figures depend on the choice; the direction and protocol conclusions do not.
**Claims affected.** B-03, C-09.
**What would close it.** Give the source of the ratios and both results.

## Topic 3: Protocol realization and labelling
**What the paper does.** Forward linear or mean-work optimum, reverse is the time reversal.
**What standard practice requires.** Name the protocol by what it optimizes in the direction applied [C-003].
**Assessment.** Gap in wording only: own simulation shows the reversed optimum and the true expansion optimum differ by ≤0.002 in P. Time reversal is what Crooks requires (sound).
**Claims affected.** D-01.
**What would close it.** Reword.

## Topic 4: Initial equilibration
**What the paper does.** 20 ms waits.
**Assessment.** Sound, with a note: the model's variance relaxation time at λi is τR/2 = 6 ms, so after the fastest expansions a 1–3% variance deficit remains (about +0.5 point in compression P). The tutorial reports the measured variance has settled [C-002]. The simulations assume exact equilibrium.
**Claims affected.** B-02.
**What would close it.** Report the variance at the start of each protocol from the time series.

## Topic 5: Statistics, selection and reproducibility
**What the paper does.** N=10^4 per run; binomial plus threshold errors; bootstrap skewness; one flagged outlier.
**Assessment.** Sound: all 136 runs are deposited and shown, the bootstrap is used in place of the Gaussian formula, probabilities recompute. The outlier (mean work 57% of model) has no stated cause. No repeats of runs, so run-to-run scatter is not quantified.
**Claims affected.** E-03, B-04, B-05.
**What would close it.** Repeat runs and record the cause of the outlier.

## Topic 6: Model and simulation
**Assessment.** Sound: exact OU propagation, common random numbers, cumulant cross-checks in the deposit; an independent implementation written for this review reproduces the curves and quoted numbers. Ideal protocol shapes ignore modulator bandwidth (stated).
**Claims affected.** C-05, D-06, D-07.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | complies | B-05 |
| P-2 | uncertainties and calibration | departs | Topics 1, 2 |
| P-3 | alternatives tested | departs | D-03, D-08 |
| P-4 | processing described | complies | Topic 5; B-01 |
| P-5 | conclusions match results | departs | C-09, D-03 |
| P-6 | internal consistency | departs | B-01, B-03 |
| P-7 | sample size, exclusions, scatter | complies | Topic 5 |
| P-8 | calibration in both directions | departs | Topic 1 |
| P-9 | equilibrium start | complies | Topic 4 |
| P-10 | optimum for direction applied | departs | D-01 |
| P-11 | estimator convergence | complies | C-08 |

## Effect on verdicts
No verdict changed.
