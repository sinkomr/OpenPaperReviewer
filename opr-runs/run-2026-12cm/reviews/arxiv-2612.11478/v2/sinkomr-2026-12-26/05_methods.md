# Methods deep-dive

Data and curve values below that are not printed in the paper were read from the vector paths of Figs. 3, 5 and 6 (marker centres, error bars, curve vertices), calibrated on the gridlines. Position accuracy is far below the plotted error bars.

## Topic 1: Ramsey and spin-echo readout

**What the paper does.** Fits M = |S| cos(phi_set - phi) with more than 40 shots per point, subtracts an interleaved bare-Cs phase, uses fast Raman pulses and a weakly interacting reference state (App. A).

**What standard practice requires.** A phase reference, a coherence measurement without bath and a concentration check, as in Cetina et al. [C-001].

**Assessment.** Sound for phase referencing, reference state and coherence envelope. Gaps: definition of t with 0.66 us pulses, how S0 = 0.93 was measured, echo contrast normalisation.

**Claims affected.** A-03, D-02, D-03, E-05.

**What would close it.** State the time origin and S0 for both sequences.

## Topic 2: Fourier comparison with injection spectra

**What the paper does.** Interpolates |S| and phi linearly, sets S to zero beyond the data, propagates point errors by sampling, and compares with injection data taken with a 372 us Blackman pulse and a 0.05 EF moving window (Sec. I B).

**What standard practice requires.** The same interaction settings and matched or forward-modelled resolution; the sampling procedure for errors follows Cetina et al. [C-001].

**Assessment.** The transform is reproducible: an independent transform of the digitised points returns the plotted curves (peaks within 0.02 EF, heights within 0.1 /EF). Gaps: three of four interaction settings differ; the Ramsey resolution is about 0.18 EF, not 0.023 EF; EF systematics are excluded from the bands.

**Claims affected.** C-01, C-02, C-03, C-04, C-06.

**What would close it.** Matched settings, and theory passed through both pipelines.

## Topic 3: Comparison with FDA

**What the paper does.** Evaluates FDA at measured kF, T, a, multiplies by S0 exp(-t/tau_ref), shows a band for parameter uncertainties (Sec. I A, Figs. 3, 6).

**What standard practice requires.** Residuals or a goodness-of-fit statement alongside visual agreement.

**Assessment.** Including temperature and measured coherence in the theory, and showing a parameter band, are sound. No residuals are given. Late-time Ramsey amplitudes at -0.20 and -0.01 and, as plotted, echo amplitudes at -1.08 and -0.62 are systematically below theory; no echo contrast normalisation is stated.

**Claims affected.** B-04, B-05, E-05, E-08, E-09.

**What would close it.** Residual plots, and a fit with an extra decay rate or free EF.

## Topic 4: Extraction of dephasing rates

**What the paper does.** Exponential fits for t > 7 tauF with |Se| > 0.03 (Sec. II, Fig. 5); theory rates from Ramsey long-time fits.

**What standard practice requires.** Window dependence shown and a stated window for data and theory; spin-echo rates against theory as in [C-006]. Theory rates from Ramsey curves are justified asymptotically [C-010].

**Assessment.** Gap. Rates at -1.08 and -0.62 are stable to the start time; at -0.20 and +0.39 they change by up to a factor 2.7 and 2.0 between start times of 5 and 12 tauF; at +0.01 and +0.20 the lever arm is about 4 and 2 tauF.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** State the theory fit window, and include window variation in the uncertainty.

## Topic 5: Uncertainties and interaction calibration

**What the paper does.** Quotes EF, T, kF and 1/(kF a) with errors; footnote [34] calls the 1/a error negligible.

**What standard practice requires.** One consistent error budget; paper I gives it [C-003].

**Assessment.** Sample values are consistent; the footnote conflicts with the quoted errors.

**Claims affected.** A-02, A-08.

**What would close it.** State the absolute and kF-related parts.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or a reason for not sharing.

**Assessment.** Gap. The vector figures carry the plotted points, but not raw magnetization fits.

**Claims affected.** A-06 in particular.

**What would close it.** Deposit S(t) values and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties propagated | not enough detail to tell | Topics 2, 5; A-08 |
| P-3 | Time origin and calibrations | departs | Topic 1; A-03, D-02 |
| P-4 | Controls shown | departs | A-06; Topic 1 |
| P-5 | Alternatives tested | departs | B-07, E-08 |
| P-6 | Processing described | complies | Topic 2 |
| P-7 | Conclusions match results | departs | B-04, E-05, E-09 |
| P-8 | Independent lines of evidence | complies | Figs. 3-6; A-07, E-07 |
| P-9 | Internal consistency of values | departs | A-08, E-04 |
| P-10 | Figures show what text says | departs | B-02, C-04, D-01, D-03 |
| P-11 | Shots and scatter | not enough detail to tell | Topic 1 (echo repetitions not stated) |
| P-12 | Fit windows and cuts | departs | Topic 4 |
| P-13 | Matched spectra comparison | departs | Topic 2 |
| P-14 | Concentration effect bounded | departs | B-07 |
| P-15 | Quantitative theory comparison | departs | Topic 3 |
| P-16 | Echo rate robustness | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
