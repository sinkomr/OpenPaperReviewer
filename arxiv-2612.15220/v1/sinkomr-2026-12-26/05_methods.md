# 05 Methods

## Reviewer computations used here

The Π matrices of Fig. 4(b)-(d) are embedded in the PDF as images (`pdfimages`). Each cell's centre colour was mapped to a value through the viridis bar of Fig. 5, assuming the same 0 to 1 scale (Fig. 4 has no bar). Only n = 0..15 is shown. Check: the digitised matrices give 95.3, 81.9 and 93.5 % mean fidelity against the paper's 95.1, 81.9 and 93.5 %.

T_eff was refitted by non-negative least squares with columns summing to 1, over n = 0..29. For n = 16..29 the ≥8 outcome was set to 1 for SP and NN, and the n = 15 column repeated for LP threshold (an extrapolation). At η = 0.90 this gives mean diagonals 0.730, 0.535, 0.810 against 0.726, 0.533, 0.806.

| η of reference | 0.85 | 0.875 | 0.90 | 0.925 | 0.95 |
|---|---|---|---|---|---|
| mean T_cc, SP th | 0.868 | 0.796 | 0.730 | 0.668 | 0.616 |
| mean T_cc, LP th | 0.585 | 0.560 | 0.535 | 0.509 | 0.485 |
| mean T_cc, LP NN | 0.680 | 0.754 | 0.810 | 0.844 | 0.848 |
| fidelity, SP th (%) | 98.5 | 97.3 | 95.3 | 92.5 | 88.8 |
| fidelity, LP th (%) | 87.7 | 85.0 | 81.9 | 78.2 | 74.0 |
| fidelity, LP NN (%) | 90.6 | 92.3 | 93.5 | 94.0 | 93.8 |

The range of η follows the paper's count-rate check, which fixes the product of η and photon number to about ±5 %. The sweep holds Π fixed and varies only the reference; a calibration error in photon number would act in a closely related way.

## Topic 1: Photon-number calibration and reference efficiency

**What the paper does.** Calibrated tap, attenuator and loss (−3.44 ± 0.22 dB); count check at μ = 0.05 (Sec. III.A). Uses η = 0.90, manufacturer value, for C_ref.

**What standard practice requires.** A measured efficiency for the unit, or propagation of its uncertainty into model-dependent numbers; click-model comparison as in [C-002].

**Assessment.** Gap. The loss budget and count check are a sound consistency test, but η is not measured and no uncertainty is propagated. The related device paper reports at most 88 % [C-001].

**Claims affected.** D-03, E-01, E-02, E-03.

**What would close it.** Efficiency measurement with uncertainty; repeat of the fidelity and T_eff analysis across it.

## Topic 2: Tomography and factorization

**What the paper does.** Regularized maximum likelihood, 140 intensities, 1e5 shots each, dimension 30; bootstrap intervals on T_cc; fits T_eff by Eq. (28).

**What standard practice requires.** Positivity and completeness [C-008]; stated regularization and goodness of fit.

**Assessment.** Sound in design (large data, same waveforms for two readouts, bootstrap). Gaps: regularizer and fit quality not stated; residual announced and not reported; T_syn C never compared with Π. Reviewer refit residuals are 7-14 % at η = 0.90. The NN F_m for m = 2..5 (0.672, 0.58, 0.48, 0.38) exceeds max over c of C_cm/Σ_n C_cn for η = 0.90 (0.653, 0.525, 0.405, 0.332), the upper limit for any readout applied after that C (F_m is a weighted average of those ratios). At η = 0.95 the limit (0.768, 0.651, 0.530, 0.414) is not exceeded.

**Claims affected.** D-01, E-01, E-05.

**What would close it.** Report residuals and regularizer; overlay Π on T_syn C.

## Topic 3: Synthetic training model

**What the paper does.** Linear sum of one template with ±10 % amplitudes, arrival times from I(t), AR(7) noise; tested on synthetic data only.

**What standard practice requires.** A check of the generator against measured multi-photon traces. Current redistribution is a known effect in parallel nanowires [C-001].

**Assessment.** The noise model is well checked (Fig. A1). The signal model is not: superposition, time-dependent pixel response, re-firing and afterpulsing are untested.

**Claims affected.** B-03, B-04, D-01, E-06.

**What would close it.** Compare measured and synthetic distributions of simple waveform features (peak, area, dip count) at several μ.

## Topic 4: Peak-amplitude baseline

**What the paper does.** Applies peak thresholding to the same 100 ns records; thresholds not described.

**What standard practice requires.** A stated threshold calibration [C-001].

**Assessment.** Gap. The same-data design is sound. Without the rule, the baseline cannot be judged or repeated. A simpler full-waveform baseline (template fit, pulse finding, principal-component projection [C-009]) is absent; the MLP is the only alternative and is tested on synthetic data only.

**Claims affected.** D-03, E-01.

**What would close it.** Threshold rule and values; optimised thresholds; one non-neural waveform method on the same data.

## Topic 5: Consistency, statistics and availability

**What the paper does.** Table I, Fig. A4 and Eq. recomputations agree. Single training run per setting. No data or code statement.

**What standard practice requires.** Repeat-run scatter; available data and code.

**Assessment.** Numbers are largely consistent. Dark-count probability quoted for a 10 ns window only; the MLP accuracy differs between Figs. A3 and A4; no repeat runs; no availability statement; "15 ns" pulse duration undefined.

**Claims affected.** B-06, C-02, C-03, G-01.

**What would close it.** Deposit waveforms, code and weights; state definitions.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on headline numbers | departs | Topic 1; D-03, E-01 |
| P-3 | Calibration described | complies (photon number); departs (efficiency) | Topic 1; B-01 |
| P-4 | Controls and alternatives | departs in part | Topic 4; D-05, E-06 |
| P-5 | Processing and robustness | departs | Topics 1, 4 |
| P-6 | Evidence matched to conclusions | departs for numerical values | E-01 |
| P-7 | Internal consistency | complies, with small exceptions | Topic 5 |
| P-8 | Repeats and intervals | not enough detail to tell | Topic 5; C-02 |
| P-9 | Tomography constraints and fit | departs | Topic 2; E-05 |
| P-10 | Synthetic signal validation | departs | Topic 3; D-01 |
| P-11 | Fair baseline thresholds | not enough detail to tell | Topic 4; D-03 |
| P-12 | Forward model with measured efficiency | departs | Topics 1, 2 |

## Effect on verdicts

No verdict changed.
