# Group B

### B-01: Count-rate check of calibration

**Check.** 10 MHz × (1 − exp(−0.9 × 0.05)) = 440 kHz, within the stated 432 ± 21 kHz of the measured 430 kHz. The check constrains the product of photon number and efficiency to about ±5 %, not each separately; this range is used in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Numbers agree within the stated uncertainty.

### B-02: Training on synthetic data from measured h(t), I(t), noise

**Check.** Figs. 2 and A1 and App. A describe h(t) (average of 1000 one-click traces), I(t) and the AR(7) noise model. Linear superposition is assumed; its validity is taken up in D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Construction is described and shown.

### B-03: ±10 % covers amplitude variation

**Check.** Fig. 2(b) troughs span roughly −5.5 to −8.5 about −7, about ±20 %. That spread includes electronic noise (0.781 mV RMS, about 11 % of the dip), which is modelled separately, but the paper does not separate the two or give the fitted Gaussian width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); App. A 1
- **Would settle it:** Histogram of one-click peak heights with the noise contribution removed.
- **Summary:** No decomposition of the measured spread is shown.

### B-04: Uniform amplitudes improve robustness

**Check.** No width of the measured Gaussian is given and no comparison of training with the two distributions is shown. A bounded uniform distribution has no tails beyond ±10 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. A 1
- **Would settle it:** Accuracy on measured-like amplitude distributions for both training choices.
- **Summary:** No test of the robustness claim.

### B-05: AR(7) noise autocorrelation

**Check.** Fig. A1(c) follows the measured autocorrelation to lag 10, unlike A1(b). Recomputed: the stated coefficients and σ = 0.423 mV imply 0.784 mV RMS, against 0.781 mV stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Figure and recomputation agree.

### B-06: Dark-count probability and neglect

**Check.** 100 counts/s × 10 ns gives 1e-6, but the long-pulse analysis window is 100 ns (Sec. III.C), giving 1e-5. Neglecting dark counts is justified either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. II.A, III.C
- **Would settle it:** State the probability for each window.
- **Summary:** 1e-6 applies to 10 ns; the LP window gives 1e-5.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
