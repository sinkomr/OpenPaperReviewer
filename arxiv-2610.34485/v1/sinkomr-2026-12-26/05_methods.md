# Phase 5: Methods deep-dive

## Topic 1: Interleaved protocol and sampling

**What the paper does.** Shot-level interleaving, active reset, recalibration every 30 min, shotgun order for datasets 7-9 (App. A, B).

**What standard practice requires.** Co-timed measurement when rates are correlated [C-002].

**Assessment.** Sound. It removes the main artefact in a T1 against T2E correlation, and the authors separate simultaneity from time resolution.

**Claims affected.** A-01, B-01, E-03.

**What would close it.** Nothing needed.

## Topic 2: CPMG noise spectroscopy

**What the paper does.** Delta-function filter approximation, pulse-error rate from a variance criterion, cuts at tau < 0.24 T2 and tau > 2 T2 (App. E).

**What standard practice requires.** The narrow-filter approximation as in Bylander et al. [C-009], and a check of the Gaussian, stationary assumption.

**Assessment.** Mostly sound, and the authors report where the assumption fails (Figs. S10, S11). Gaps: the delta-function weight ignores filter harmonics, which for white noise overestimates S by about pi^2/8 = 1.23 (a common offset, not affecting inside/outside ratios much); no kappa or chi per qubit; spectra from excursions that violate the assumption are still used to argue about mechanism.

**Claims affected.** C-02, C-03, C-04, C-06.

**What would close it.** Per-qubit kappa, chi and a thermal-photon fit.

## Topic 3: Stark spectroscopy and peak-fit decomposition

**What the paper does.** Population at 100 us against Stark detuning, backgrounds from percentiles, two-stage Lorentzian fits (App. G, H).

**What standard practice requires.** Stark-shift T1 spectroscopy [C-003] with resonances tracked in time [C-006].

**Assessment.** The maps are of good quality and the fitting is described in detail. Gaps: background and peak choices are not varied; fitted g and linewidths are not reported; only one dataset of three is shown; no linecut during the excursion.

**Claims affected.** D-02, D-04, D-05.

**What would close it.** Robustness tests and the maps for datasets 8 and 9.

## Topic 4: Fitting and statistics of rate correlations

**What the paper does.** Density-based outlier removal, piecewise-linear fits selected by BIC, Spearman coefficient (App. D).

**What standard practice requires.** A model family that can express the null and alternative shapes; uncertainties that allow for autocorrelation.

**Assessment.** Outlier removal is shown in full and is not biased towards the claim. Gaps: the one-ReLU family forces a flat side; uncertainties appear to assume independent points; the selected k is not tabulated per dataset.

**Claims affected.** B-02, B-03.

**What would close it.** Two-slope hinge fit and block bootstrap.

## Topic 5: Consistency, reporting and availability

**What the paper does.** Nine datasets listed in Table I with all time series in Fig. S3.

**What standard practice requires.** Device parameter table; data and code statement.

**Assessment.** Showing every dataset is a strength. Gaps: no qubit frequencies, anharmonicities, kappa, chi or temperatures; no data or code statement; Fig. 2 caption gives the two regimes of the fit reversed relative to the text; dataset durations differ between text and Table I (72 h against 74 h; 54 h against 53 h); App. H6 calls the broadband term "frequency-dependent but time-independent", the reverse of its definition; Fig. 3 caption refers to panels (e) where (c) is meant; Fig. S9 caption says green where the plot is grey.

**Claims affected.** C-05, C-06.

**What would close it.** A parameter table, a data statement and the corrections.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, supplements | departs | Topic 5 |
| P-2 | Uncertainties and their origin | departs | B-02, C-02 |
| P-3 | Discriminating controls | departs | C-05, D-03 |
| P-4 | Processing choices tested | departs | B-03, D-05; Topic 4 |
| P-5 | Evidence proportional to claim | departs | D-02, D-05 |
| P-6 | Text and figures agree | departs | Topic 5 |
| P-7 | Autocorrelated statistics | departs | A-03, B-02 |
| P-8 | CPMG assumptions | complies | Topic 2; assumption failures are reported |
| P-9 | Thermal-photon comparison | departs | C-06, C-05 |
| P-10 | Resonance tracked with parameters | departs | D-02 |
| P-11 | Dephasing mechanism and size | departs | D-03, C-04 |
| P-12 | Position measurement | departs | E-01, E-02 |

## Effect on verdicts

No verdict changed.
