# Phase 5: Methods deep-dive

## Topic 1: Flank-method noise spectroscopy and the noise floor

**What the paper does.** Records current on Coulomb-resonance flanks, converts to energy and fits S1/f^γ (p. 2, Fig. 1).
**What standard practice requires.** Comparison with the current noise where dI/dV is small, so that setup noise is not counted as charge noise [C-012].
**Assessment.** Gap. Fig. 1(c) shows traces at flank, peak and background, but no spectra of the last two and no subtraction are described in the main text; S1 (supplement) was not available.
**Claims affected.** A-02, A-03, B-11.
**What would close it.** PSDs at peak top and blockade, with the floor subtracted.

## Topic 2: Fitting, integrated noise and cut-offs

**What the paper does.** Fits S1/f^γ and integrates the PSD from 1/Tm to fs (Eq. (1)).
**What standard practice requires.** Stated record length, sampling rate, filter bandwidth and fit range.
**Assessment.** Gap: these are not given, and the plotted σµ values (median 6.5 µeV) are larger than the median power law implies (about 4 µeV for 1/60 s to 1 kHz).
**Claims affected.** A-02.
**What would close it.** State the parameters and show raw PSDs.

## Topic 3: Tuning sweeps

**What the paper does.** Four sweeps with many operating points and flank ranges (Fig. 3); one repeat in the confinement sweep.
**What standard practice requires.** Randomised or interleaved order to separate drift from tuning; uncertainties per point.
**Assessment.** Sound in breadth and in showing all points; gap in order, repetition and uncertainty. Sweep medians differ by up to about 9 times in power, and the sensor sweep shows a trend.
**Claims affected.** B-01 to B-10.
**What would close it.** Interleaved repeats at a fixed reference setting.

## Topic 4: Cross-device and cross-method comparisons

**What the paper does.** One DQD spectrum, one resonator spectrum on a second device, one TMD device at 16 charge states.
**What standard practice requires.** Enough devices or spectra to resolve the size of difference being excluded.
**Assessment.** Sound as an order-of-magnitude cross-check with an independent readout; gap for claims of equality at better than a factor of about 2.
**Claims affected.** C-01 to C-06.
**What would close it.** More spectra and devices, with uncertainties.

## Topic 5: Qubit-time estimates

**What the paper does.** Extrapolates the 1 Hz fit to GHz and integrates to 5 GHz (p. 6).
**What standard practice requires.** A stated rate formula and spectral convention [C-001], and the sensitivity to γ, since exponents in Si range from about 0.7 to 1 [C-007, C-008].
**Assessment.** Gap: T1 does not follow from the stated inputs under the golden rule; comparisons mix operating points and bounds.
**Claims affected.** D-01 to D-09.
**What would close it.** Formula, γ sweep, and like-for-like comparison.

## Topic 6: Statistics, uncertainty and availability

**What the paper does.** Median and 10-90 percentiles of the ensemble.
**What standard practice requires.** n, uncertainties on fitted and derived values, a data statement.
**Assessment.** The spread is reported, which is sound; uncertainties, n in the main text and a data or code statement are missing.
**Claims affected.** A-03, B-06, C-03, C-05.
**What would close it.** Deposit traces and analysis code; give uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | code or analysis detail | departs | Topics 2, 6 |
| P-3 | uncertainties stated | departs | B-06, C-03 |
| P-4 | uncertainty propagation | departs | Topic 5 |
| P-5 | calibration described | not enough detail to tell | C-02; S1, S4 unavailable |
| P-6 | floor control | not enough detail to tell | Topic 1 |
| P-7 | order protected | not enough detail to tell | Topic 3 |
| P-8 | alternatives tested | departs | B-07, B-11 |
| P-9 | processing described | not enough detail to tell | Topic 2 |
| P-10 | unprocessed data shown | complies | Fig. 1(c) example traces; Topic 1 |
| P-11 | robustness to cut-offs | departs | A-02 |
| P-12 | evidence proportion | departs | B-11, D-08, D-09 |
| P-13 | independent evidence | complies | C-02 |
| P-14 | values against limits | departs | D-01, D-07 |
| P-15 | same values everywhere | departs | C-03 |
| P-16 | numbers recomputable | departs | D-01, D-03 |
| P-17 | figures match text | departs | B-07; Fig. 2 "mean", Fig. 3(a) units |
| P-18 | separate data | complies | no duplicated panels seen |
| P-19 | n and replication unit | departs | A-03, C-05 |
| P-20 | effect sizes | departs | C-05 |
| P-21 | exclusions disclosed | not enough detail to tell | S3 unavailable |
| P-22 | scatter plausible | complies | Fig. 3 |
| P-23 | flank-method floor | not enough detail to tell | Topic 1 |
| P-24 | exponent before extrapolation | departs | D-04, D-01 |
| P-25 | T1 formula and convention | departs | D-01 |
| P-26 | like-for-like coherence | departs | D-05, D-07 |

## Effect on verdicts

No verdict changed.
