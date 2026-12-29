### E-01: System jitter

**Check.** Fig. 4a shows a 1.53-million-count histogram with FWHM 82.1 ps; the 0.2 ps comes from Poisson resampling and is statistical only.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Shown directly.

### E-02: Upper bound on detector jitter

**Check.** Nothing is subtracted, and independent contributions convolved with the detector response broaden it for peaked distributions of this kind. At 1.0% detection probability first-photon narrowing is negligible (recomputed under 0.1 ps).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Follows from the measurement.

### E-03: Laser pulse as largest contribution

**Check.** Using the manufacturer's 72 ps, the pulse carries 72²/82.1² = 77% of the variance under a Gaussian model. The width was not measured in this setup and no uncertainty or drive setting is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Holds if the quoted pulse width applies.

### E-04: Jitter against bias

**Check.** Fig. 4b shows the fall from 121.4 to 75.7 ps with rising pulse height. The stated causes are standard, and intrinsic jitter does fall with bias [C-010].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-010
- **Summary:** Trend shown.

### E-05: No first-photon narrowing at 73.7% detection probability

**Claim (verbatim).** "Even at p = 73.675%, which for Poisson light corresponds to a mean of −ln(1 − p) = 1.33 photons per pulse that could each trigger a detection, first-photon timing does not narrow the histogram."

**Internal evidence.** The text reports FWHM (82.2 ± 0.6) ps over 24 probabilities from 0.27% to 73.675%; the data are in Fig. S10, not supplied.

**Literature.** No outside source needed; this is Poisson first-event statistics.

**Alternatives.** Derivation: for pulse shape g(t), its integral G(t) and mean detected photons µ, the first-detection density is µ g(t) exp[−µ G(t)]/(1 − e^(−µ)). Convolving a 72 ps Gaussian g with a Gaussian of 39.5 ps FWHM (which gives 82.1 ps at µ ≈ 0) yields FWHM 81.8 ps at p = 30%, 81.0 ps at 50% and 78.6 ps at µ = 1.33, with the mean 11 ps earlier. The predicted 3.5 ps narrowing is about six times the quoted scatter. So either the pulse is not the assumed Gaussian of 72 ps, something broadens the histogram at high rate and offsets the narrowing, or the high-probability points were not as described.

**Standard practice.** Compare the histogram centroid and shape across the series with this prediction (P-5, P-16).

**Strongest reading.** The reported widths do not change with p. The expected first-photon effect for the stated model is not zero, and its absence is unexplained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Fig. S10 data with histogram centroids, and a measured laser pulse shape.
- **Summary:** Stated pulse model predicts 3.5 ps narrowing that is reported absent.

### E-06: Single-photon regime shown by constant width

**Claim (verbatim).** "Because the FWHM does not depend on the detection probability, the measurement is in the single-photon regime"

**Internal evidence.** At 11.0 µA the detection probability was 1.0% per pulse.

**Literature.** No outside source needed.

**Alternatives.** A width that stays constant up to µ = 1.33, where several photons per pulse are common, cannot by itself show that few arrive. The low probability does: for Poisson light with µ = 0.01, about 0.5% of detections involve more than one photon.

**Standard practice.** State the regime from p (P-11).

**Strongest reading.** The jitter data at p = 1% are in the single-photon regime, for that reason and not because of the constant width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Rest the statement on the 1% detection probability.
- **Summary:** Conclusion holds; the reason given does not establish it.

### E-07: About 40 ps after removing the pulse

**Claim (verbatim).** "assuming Gaussian profiles, removing the pulse width in quadrature leaves about 40 ps"

**Internal evidence.** Derivation: √(82.1² − 72²) = 39.5 ps; the sensitivity is −72/39.5 = −1.8 ps per ps of pulse width, as the paper says. A ±5 ps error in the pulse width gives about 28–47 ps. Fig. 4a has a visible right-hand tail beyond the Gaussian core.

**Literature.** Intrinsic SNSPD jitter is measured with much shorter pulses [C-010].

**Alternatives.** Pulse width at the actual drive setting, non-Gaussian shapes and the E-05 discrepancy all affect the value.

**Standard practice.** Measure the instrument response (P-16). The paper states the Gaussian assumption and the missing pulse-width uncertainty.

**Strongest reading.** About 40 ps under the stated assumptions, including photodiode and time tagger, with an unquantified uncertainty of likely several ps or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; paper: Fig. 4a
- **Would settle it:** Jitter measured with a sub-10 ps pulse.
- **Summary:** Conditional estimate resting on an unmeasured pulse shape.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
