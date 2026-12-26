# Group C: Photon-number assignment

### C-01: EMG mixture describes the data

**Claim (verbatim).** "The result is depicted in Figure 4a and we find good agreement between the data and the model." (Sec. III, p. 4; Fig. 4a)

**Internal evidence.** Digitized Fig. 4a: data/model (sum of EMGs refitted to the plotted curves) is 1.4 at 5.5–7.0 ns, 1.5 at 9.2–9.8 ns and about 4 at 11–12 ns; below 0.5 ns it is 1.2.

**Literature.** EMG arrival-time models are used in [20] and [23] [C-012] [C-005].

**Alternatives.** Baseline shift from previous pulses or afterpulse-like events could fill the valleys.

**Standard practice.** P-18, P-26: no residuals or reduced chi-square.

**Strongest reading.** The EMG sum describes the bulk of each peak well.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Residuals per bin and a goodness-of-fit value.
- **Summary:** The cores fit closely; the valleys and far tails hold 1.4 to 4 times more counts than the model.

### C-02: Detected mean photon number

**Claim (verbatim).** "From this we obtain a mean photon number at the detector of µdet = 0.15, which intrinsically accounts for all optical losses along the path" (Sec. III, p. 4; Eq. (1))

**Internal evidence.** Inverting Eq. (1): r_count = 8 MHz × (1 − e^-0.15) = 1.11 MHz.

**Literature.** The zero-click method is standard [C-002].

**Alternatives.** Dark counts and missed events would bias it.

**Standard practice.** P-13.

**Strongest reading.** The estimator is appropriate; its input is missing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1)
- **Would settle it:** Report r_count; μ = 0.15 implies about 1.11 Mcps at 8 MHz.
- **Summary:** The count rate that enters Eq. (1) is not given.

### C-03: Area ratios give μ = 0.12

**Claim (verbatim).** "The mean photon number determined from the area ratios of the model yields a slightly lower value of µ = 0.12." (Sec. III, p. 5)

**Internal evidence.** Areas from the plotted fits: A2/A1 = 0.0356, A3/A2 = 0.0123. Poisson: A2/A1 = μ/2 gives 0.071; A3/A2 = μ/3 gives 0.037. Uniform three-pixel device, p = 1 − e^(−μ/3): A2/A1 = p/(1−p) gives μ = 3 ln 1.0356 = 0.105; A3/A2 = p/(3(1−p)) predicts 0.0119.

**Literature.** None needed.

**Alternatives.** A different weighting or unequal pixel efficiencies could give 0.12; none is described.

**Standard practice.** P-13 fails.

**Strongest reading.** The area-derived μ is below μ_det.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** State the click model and the fitted areas.
- **Summary:** Areas read from Fig. 4a give μ ≈ 0.04–0.07 (Poisson) or 0.105 (uniform three-pixel model), and no model is stated.

### C-04: Non-ideal click distribution explains the gap

**Claim (verbatim).** "Due to the free space illumination scheme, we most likely do not have an ideal click distribution of the three-pixel device, leading to an underestimation of the 2- and 3-photon events" (Sec. III, p. 5)

**Internal evidence.** A2/A1 and A3/A2 from Fig. 4a both agree with a uniform three-pixel binomial model at μ ≈ 0.105 (predicted A3/A2 0.0119, read 0.0123), so the shapes show no internal deficit of 3-click events; only the overall μ differs from 0.15.

**Literature.** None needed.

**Alternatives.** A Poisson formula applied to a three-pixel device, error in r_count, or dead time would also separate the two μ values.

**Standard practice.** P-21.

**Strongest reading.** Unequal illumination is one possible cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Per-pixel illumination or click-class fractions at several attenuations against the pixelated-detector model.
- **Summary:** No pixel illumination is measured; the class ratios match an ideal uniform three-pixel model at one μ.

### C-05: Decision boundaries

**Check.** Refit gives b12 = 6.475 and b23 = 9.529 ns with area weights; Poisson(0.15) weights give 6.44 and 9.46 ns, so the text of Eq. (3) does not say clearly which weights were used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Refitting the plotted EMG curves with area weights gives 6.47 and 9.53 ns.

### C-06: Boundaries insensitive to the prior

**Check.** Refit: Poisson weights at 0.15 and 0.12 give b12 = 6.437 and 6.448 ns, b23 = 9.459 and 9.470 ns.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Changing μ from 0.15 to 0.12 moves the refitted boundaries by 0.01 ns.

### C-07: Leakage below 0.01 % at T = 0.99

**Check.** Fig. 5 reads ≈ 9×10^-5 at T = 0.99; the refit gives 5.4×10^-5 to 6.9×10^-5 depending on weights. This is a posterior under the fitted model, not a measured error rate, and is mostly set by the 1-click class in number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 reads about 9×10^-5; a refit of Fig. 4a gives 5–7×10^-5.

### C-08: 99 % confidence for every event and class

**Claim (verbatim).** "Using this technique, we assign each detection event to n = 1, 2, or 3 photons with 99 % posterior confidence across all three classes." (Abstract)

**Internal evidence.** The paper's own Fig. 5 has a nonzero leakage at T = 0.99, so not each event reaches 99 %. The posterior is computed from EMG fits whose tails under-predict the valley counts by about 1.5 (C-01). Class 3 is about 4×10^-4 of all events (Fig. 4a areas), so the pooled leakage says little about it. In the refit of the plotted curves, 4–7 % of events assigned to class 3 (depending on weights) have a posterior below 0.99, although the mean class-3 posterior is 0.993–0.995. The paper's reply could be that the 99 % is a class average and that it states the 0.01 % leakage (pp. 2, 5); the abstract says each detection event, and neither statement is per class or validated.

**Literature.** A three-pixel device counts fired pixels; photons sharing a pixel or lost before detection are not counted [C-001]. Fit-model choice changes misidentification estimates [C-005].

**Alternatives.** Click number is not incident photon number: μ_det = 0.15 'at the detector' is defined from clicks, and no probability of n incident photons is computed.

**Standard practice.** P-20 and P-21 not met.

**Strongest reading.** For this data set, all but ~10^-4 of detected pulses have a fitted-model posterior of at least 0.99 for a click number of 1, 2 or 3.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5; Sec. III
- **Would settle it:** Per-class confusion fractions validated against click statistics at several μ, or against pixel-resolved ground truth.
- **Summary:** Holds as a fitted-model posterior for click number, for all but about 1 in 10^4 events; per-class figures and independent validation are absent.

### C-09: Confidence rises at lower μ

**Claim (verbatim).** "Consequently, the assignment confidence is expected to increase further for lower mean photon numbers." (Sec. III, p. 5)

**Internal evidence.** No data at other μ.

**Literature.** None needed.

**Alternatives.** Pooled leakage may fall because multi-click events become rarer while the confidence of each 3-click call falls.

**Standard practice.** P-21.

**Strongest reading.** Pooled leakage may change with μ; direction per class differs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (4)
- **Would settle it:** Leakage per class at two or more attenuations.
- **Summary:** By Eq. (4), lowering μ lowers the priors of the rare classes and so their posteriors; only one μ was measured.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-08 (E-02)
- Registry changes made in this phase: splits or merges, or none: none
