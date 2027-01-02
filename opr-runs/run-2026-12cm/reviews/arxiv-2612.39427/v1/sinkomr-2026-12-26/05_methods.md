# Phase 5: Methods

## Topic 1: Forward model and iteration

**What the paper does.** Defect correction with Anderson mixing around a damped-oscillator model with ideal PLL and amplitude control (pp. 8-9, SI Notes 3-4).

**What standard practice requires.** State the conditions for convergence and uniqueness, and test against data from a different model [C-002].

**Assessment.** Sound construction: the closure residual is a useful, computable check, the correction on the true closest approach d(z) is shown to matter, and SI Note 4.7 states that a wrong model gives closure with a wrong force. Gap: conditions are missing from the headline statements.

**Claims affected.** A-02, E-03, E-06.

**What would close it.** A stated convergence domain.

## Topic 2: Synthetic validation

**What the paper does.** Data at a finer time step from the same oscillator model (SI Note 8); first-order data and first-order loop for the kinked laws (SI Note 16); a separate "exact-orbit simulator" for 136 emulations.

**What standard practice requires.** Independence of generator and reconstructor, and noise at ill-posed settings.

**Assessment.** Sound for numerical accuracy; limited for physical accuracy and ill-posedness. The emulator is not described or supplied.

**Claims affected.** B-01, B-06, C-09, C-12.

**What would close it.** Release the emulator; noisy, amplitude-perturbed tests.

## Topic 3: Convergence on measured and digitized curves

**What the paper does.** 145 curves with default settings; medians quoted.

**What standard practice requires.** Distribution, failure counts and convergence status.

**Assessment.** Gap: the per-curve captions show 22 of 145 SJ residuals above 1.5σ and 11 above 3σ; the text quotes medians. Strength: every curve is drawn with its source, and the excluded 34 are shown with a stated rule.

**Claims affected.** C-03, C-04, E-03, E-05, E-06.

**What would close it.** A per-curve table and a discussion of the failures.

## Topic 4: Amplitude, stiffness and calibration

**What the paper does.** Nominal k = 2,000 N/m, amplitude from a calibrated channel, held constant (p. 10); a thorough analytical treatment of static amplitude error (SI Note 15); measured amplitude used only for the CO-tip ramp.

**What standard practice requires.** Calibration with uncertainty, propagated to forces; variable amplitude modelled.

**Assessment.** Note 15 is a sound and useful result. Gap: no force carries a calibration uncertainty, and the triangulene amplitude, held constant, falls 9-14% at the quoted minima and 33% at the closest point.

**Claims affected.** D-07, C-04.

**What would close it.** Reconstruct with A(d); give a k and A budget.

## Topic 5: Noise, smoothing and intervals

**What the paper does.** Adaptive Savitzky-Golay target (none for triangulene), tail extension, noise-replica intervals; 1,024 RK steps chosen for large-amplitude data after jitter was found.

**What standard practice requires.** Show robustness to choices and calibrated intervals.

**Assessment.** Mostly sound and openly reported (smoothing bias, time-step jitter, coarse grids, truncation). Gap: intervals called 95% cover 78-100%.

**Claims affected.** E-02, D-05.

**What would close it.** Quote measured coverage.

## Topic 6: Availability

**What the paper does.** Placeholders for data and code (p. 11).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: nothing can be re-run.

**Claims affected.** E-01, C-06, C-12.

**What would close it.** Repository, DOI, licence.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | E-01; Topic 6 |
| P-2 | Code available | departs | E-01, C-12 |
| P-3 | Consistent samples and numbers | complies | Phase 0; Topic 3 |
| P-4 | Numbers recomputable | complies | C-02, C-03 |
| P-5 | Figures match text | complies | Figs. 1, 2 |
| P-6 | Separate data differ | complies | SI Figs. 22-26 |
| P-7 | Null comparison | complies | C-10, D-01 |
| P-8 | Protection against expectation | not enough detail to tell | C-01 |
| P-9 | Alternatives measured | departs | C-05, E-06 |
| P-10 | Evidence proportionate | departs | E-05, E-06 |
| P-11 | Independent accuracy check | departs | C-09, E-07 |
| P-12 | Conclusions match results | departs | E-03, C-06 |
| P-13 | Ill-posedness limits accounted | departs | B-06 |
| P-14 | Processing described | complies | Methods, SI Note 4 |
| P-15 | Unprocessed data shown | complies | SI Figs. 22-26 |
| P-16 | Robust to processing | departs | A-04; Topic 5 |
| P-17 | Unit of replication | not enough detail to tell | tips and molecules not counted; D-02 |
| P-18 | Effect sizes with spread | departs | C-03, E-05 |
| P-19 | Exclusions disclosed | complies | C-01 |
| P-20 | Scatter fits noise | departs | D-05 |
| P-21 | Uncertainties given | departs | E-02, D-07 |
| P-22 | Calibration propagated | departs | D-07; Topic 4 |
| P-23 | Calibration described | not enough detail to tell | Topic 4 |
| P-24 | Amplitude variation modelled | departs | D-07 |
| P-25 | Ill-posedness tested with noise | departs | B-06 |
| P-26 | Synthetic tests independent | departs | B-06, C-12; Topic 2 |
| P-27 | Matrix baseline compared | departs | B-05, C-07 |

## Effect on verdicts

No verdict changed.
