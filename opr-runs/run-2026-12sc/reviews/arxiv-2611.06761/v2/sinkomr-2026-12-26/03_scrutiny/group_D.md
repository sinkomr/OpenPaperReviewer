# Group D: Uncertainty analysis

### D-01: Noise uncertainty of 0.25–0.33 quanta

**Claim (verbatim).** "The propagated uncertainty in the extracted system noise is 0.25–0.33 quanta derived from the specified uncertainties in VTS thermometry and our estimated uncertainty in measured output power." (Sec. V B, p. 10)

**Internal evidence.** Thermometry (±4 mK and 1 % of resistance in quadrature) and 0.05 dB of power, through orthogonal distance regression. The paper reports reduced χ² ≤ 10⁻³ and says the propagated effects do not express the scatter.

**Literature.** The calibration figures [82], [83] were not opened.

**Alternatives.** The temperature error is largely common to all points of a sweep, so it does not average down and the per-point treatment is only approximate; a direct offset of 4 mK gives 0.21 quanta at 400 MHz, of the quoted size. A gradient between thermometer and attenuator is not bounded. How 1 % of resistance becomes a temperature error (it depends on the sensor's sensitivity) is not stated.

**Standard practice.** P-4, P-16, P-19. The very small χ² is consistent with error bars that are systematic, not random.

**Strongest reading.** The listed calibration terms give an uncertainty of a few tenths of a quantum; it is not a complete budget.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V B
- **Would settle it:** Vary the temperature calibration coherently within its limits and refit; state the sensor sensitivity used; bound the attenuator–thermometer gradient.
- **Summary:** Size is plausible, but correlated thermometry error, VTS gradients and the resistance-to-temperature conversion are not treated or shown.

### D-02: Analyzer amplitude uncertainty taken from gain drift

**Claim (verbatim).** "we can provide a conservative amplitude uncertainty by attributing the variance of the gain drift measurements in III C to the spectrum analyzer (0.05 dB)." (Sec. V B, p. 10)

**Internal evidence.** The 0.05 dB is the band-averaged residual of repeated gain traces. Gain was measured with the E5063A network analyzer (App. A 1); noise power with the SM200C.

**Literature.** None.

**Alternatives.** The residual measures the stability of the pumped amplifier and VNA chain, and says nothing about the linearity of a different instrument. It is also a mean absolute residual in dB, not a variance.

**Standard practice.** P-4, P-5: linearity is normally checked with a step attenuator or a calibrated source.

**Strongest reading.** Short-term gain stability of 0.05 dB is a reasonable measure of drift during a sweep; analyzer linearity remains untested. The high R² values (D-04) limit gross nonlinearity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V B; App. A 1; Sec. IV C
- **Would settle it:** Step a calibrated attenuator ahead of the SM200C over the power range of a sweep.
- **Summary:** A network-analyzer drift figure does not constrain the spectrum analyzer used for noise.

### D-03: Residual photons from warmer stages

**Check.** With Fig. 2 attenuation: about 0.05 quanta from a 1 K still through 30 dB and 0.02 from 4 K through 40 dB at 400 MHz, against 4–15 quanta from the VTS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** About two orders of magnitude, as stated.

### D-04: Quality of the linear fits

**Check.** Fig. 7b shows two fits with points on the line; the fraction over all bins cannot be checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the examples shown.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
