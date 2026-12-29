# Phase 5: Methods deep-dive

## Topic 1: Per-pixel response fit and drifting conditions

**What the paper does.** Fits the CTII model per pixel at 100 V, after an HV correction with α = V_applied/V_equivalent (V.A, App. A2), over a run of about two weeks.

**What standard practice requires.** A model of the kind in ref. 38 [C-004], with stable or monitored bias and reported parameter correlations.

**Assessment.** Gap. Bias falls from 100 V toward 40-50 V (Fig. 10); scan order is not stated for the fitted data; no covariance, goodness-of-fit map or robustness to the correction is shown.

**Claims affected.** C-06, C-07, C-08, C-09, C-10.

**What would close it.** Radial profiles from a short randomized scan, and from the first stable period only.

## Topic 2: Radial binning and uncertainty

**What the paper does.** Seven radial bins with error bars whose definition for the middle panel is not stated; no error bars on Figs. 6, 7, 19.

**What standard practice requires.** Stated uncertainties and repeat scans.

**Assessment.** Gap. For a square chip, radius is a poor proxy for edge or clamp distance.

**Claims affected.** C-01, C-02, E-01.

**What would close it.** Maps binned in edge distance and clamp distance; bootstrap bands.

## Topic 3: Selection cuts and exclusions

**What the paper does.** Off-chip, duplicate, baseline, χ² and fit-quality cuts (App. A, V.A.1). "Over 4200" of 4765 pixels pass, so up to about 12% are removed.

**What standard practice requires.** Show what is removed and where.

**Assessment.** The cuts are described. Gap: the spatial distribution of removed pixels is not shown.

**Claims affected.** C-02, C-07.

**What would close it.** A map of rejected pixels.

## Topic 4: Cut evaluation

**What the paper does.** Defines f, R and A and compares analytic and ML cuts (VII, App. C, D).

**What standard practice requires.** The same held-out events for every method.

**Assessment.** Gap. Analytic 100 V curves satisfy f = pA + (1-p)(1-R) with p = f to within about 0.01; ML 100 V curves imply p up to 0.8-0.9 at f = 0.64-0.7. The 0 V analytic curves imply p above f, so p is a property of the sample there, and it should still be equal between methods.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Confusion-matrix counts at selected f for one common test set.

## Topic 5: ML training

**What the paper does.** 64-32 network, inputs include baseline; event-level 70/15/15 split; 90 V held out (App. C).

**What standard practice requires.** Splits that keep pixels or runs apart when inputs can encode time.

**Assessment.** The 90 V hold-out is a sound test. Gap: baseline may carry time, and so position, in ordered scans (hypothesis; falsified if AUC is unchanged without the baseline on a held-out randomized run).

**Claims affected.** D-01, D-04.

**What would close it.** That ablation.

## Topic 6: What the calibration events probe

**What the paper does.** Optical photons at one face, positions on the surface; fiducial squares are lateral.

**What standard practice requires.** Calibration events that match the backgrounds targeted, or a stated limit.

**Assessment.** Gap: no depth or face information; lateral-only scope is not stated as a limitation.

**Claims affected.** E-07, E-08, E-09.

**What would close it.** Scope statement; bulk-event transfer study.

## Topic 7: Consistency with earlier characterisation and availability

**What the paper does.** Quotes ref. 1 values; gives no data or code statement.

**What standard practice requires.** Same facility named with each value; data and code availability stated.

**Assessment.** Gap: see C-05, C-12; no availability statement. The noise spectrum comparison (Fig. 11) and the rotation of the detector are good practice.

**Claims affected.** C-05, C-12.

**What would close it.** Named facilities; archive of per-pixel fit results and event tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data, code, description | departs | Topic 7 |
| P-2 | uncertainties on derived quantities | departs | Topic 2 |
| P-3 | energy and position calibration | complies | App. A; A-02 |
| P-4 | time versus position separated | departs | Topic 1 |
| P-5 | alternatives measured | departs | C-03, C-08 |
| P-6 | processing effect shown | not enough detail to tell | Topic 1, 3 |
| P-7 | conclusions match evidence | departs | E-06, E-10, E-07 |
| P-8 | values beyond limits | complies | none found |
| P-9 | agreement across text and sources | departs | C-04, C-05, C-12 |
| P-10 | numbers recomputable | departs | C-04, E-05 |
| P-11 | unit of replication | complies | one device, event counts in Table III |
| P-12 | exclusion rules | not enough detail to tell | Topic 3 |
| P-13 | earlier values and facility | departs | C-12 |
| P-14 | noise versus fit contributions | complies | App. A3 predicted resolution |
| P-15 | trapping parameters separable | not enough detail to tell | Topic 1 |
| P-16 | train/test leakage | not enough detail to tell | Topic 5 |
| P-17 | cuts on same events | departs | Topic 4 |
| P-18 | calibration matches backgrounds | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 changed C-02; see 07_verification.md.)
