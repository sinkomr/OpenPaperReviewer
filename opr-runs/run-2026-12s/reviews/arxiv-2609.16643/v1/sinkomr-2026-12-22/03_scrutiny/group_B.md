# Phase 3: Group B, Simulation tests of the method

### B-01: Error from ignoring the distribution

**Claim (verbatim).** "at a thickness of 7 nm the uninformed application of Eqn. 1 consistently underestimates S′ ∝ ω−0.8" (p. 3)

**Internal evidence.** Fig. 2e and S2a: the uninformed fit gives exponent accuracy near 0.81 at width 7 nm for a rectangle centred on 10 nm and true exponent 1; the bias grows with width. 'S' proportional to omega^-0.8' is the fitted slope, read within about 0.02.

**Literature.** Not needed.

**Alternatives.** The size of the bias depends on the N values, tau range, amplitude and distribution chosen.

**Standard practice.** A simulation study would state the frequency window used for the uninformed fit; it is not given (P-6).

**Strongest reading.** Supported for the simulated case.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. S2
- **Summary:** Simulation shows the stated bias for the stated model.

### B-02: Accurate parameter extraction

**Claim (verbatim).** "demonstrate how incorporation of the coupling distribution allows accurate parameter extraction of the noise" (abstract)

**Internal evidence.** In noise-free simulation with the true P(d), depth law and spectral form, the parameters are recovered (Fig. S2b, top). With 2 % noise the exponent median falls to about 0.8-0.9 at widths 1-5 nm (B-03). Amplitude accuracy appears to be scored on C in S' = 10^C omega^-alpha, not on the amplitude: in Fig. S1 the fitted amplitude changes by a factor of 8 while the 'amplitude accuracy' colour stays at or above 0.9, and 1 - log10(8)/11 = 0.92. On that reading 98 % accuracy at C = 11 allows 10^0.22, a factor of 1.66. The definition is not stated. No experiment with a known source spectrum tests the method.

**Literature.** Eq. 1 drops harmonics [C-005].

**Alternatives.** Recovery in simulation can reflect that data and fit share every assumption (depth law, processing, form).

**Standard practice.** A method paper would validate against a known injected noise or a sensor set of known depth (P-4), and quote errors on the physical amplitude (P-14).

**Strongest reading.** With the true distribution, depth law and spectral family known, and low noise, the exponent is recovered from simulated data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. S2, Fig. S1, Fig. S11
- **Would settle it:** Fits to data with a known injected spectrum, with errors quoted as fractional errors of exponent and linear amplitude.
- **Summary:** Established in simulation for exact model and low noise; amplitude accuracy overstated; not validated experimentally.

### B-03: Robust up to 2 % noise

**Claim (verbatim).** "the true noise profile is able to be extracted with high confidence. This remains true even in the presence of readout noise up to 2%" (p. 3)

**Internal evidence.** Fig. S2a, b: at 2 % noise the reconstructed exponent accuracy has median about 0.82-0.87 at widths 1-5 nm, an interquartile range reaching about 0.69 and whiskers near 0.5. At those widths it is worse than the uninformed fit (about 0.9-1.0). At 7 nm and above it is high and clearly better than the uninformed fit.

**Literature.** Not needed.

**Alternatives.** The loss at narrow width may come from the fit design; it is not discussed.

**Standard practice.** The claim needs a stated condition on distribution width (P-8).

**Alternative reading.** The sentence follows the 7 nm example (p. 3), where the 2 % median is about 0.95, with outliers down to about 0.55.

**Strongest reading.** With perfect knowledge of P(d), the reconstruction stays accurate at 2 % noise for widths of about 7 nm or more, and at 0 % noise at all widths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e, Fig. S2a, b
- **Would settle it:** State the width range for which the 2 % result holds, or report medians and intervals there.
- **Summary:** Holds at 2 % noise for widths of about 7 nm or more; exponent errors are large for narrower distributions.

### B-04: Residual as selector

**Claim (verbatim).** "indicate that a lower fit residual corresponds to more accurate S′ reconstruction" (p. 4)

**Internal evidence.** Fig. 3b (0.1 % noise) shows low residuals going with high total accuracy, although accuracies of 0.92-0.94 also occur at the lowest residuals. Fig. S4d (2 % noise): the lowest residuals belong to guesses with width accuracy 0.2-0.5 and lower total accuracy; the most accurate fits sit at width accuracy 0.6-0.8 and intermediate residual. The SI says the trend 'breaks down' at about 2 % (SI II D), so the paper states the limit; the plot shows it inverted. The experimental depth distributions come from NMR, not from this criterion.

**Literature.** Not needed.

**Alternatives.** At 2 % the residual may be dominated by noise or by a bias shared among broad or narrow guesses.

**Standard practice.** A selection criterion needs to be tested at the noise level of the experiment, which is not reported (P-7, P-10).

**Strongest reading.** At noise up to about 1 % (Fig. S4b, c) the lowest residuals go with accurate fits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. S4b, d
- **Would settle it:** Repeat Fig. 3b at the measured experimental noise level with many noise realisations.
- **Summary:** The correlation holds at low noise and reverses at 2 % noise.

### B-05: Width is what matters

**Claim (verbatim).** "accurate S′ reconstruction can be achieved by accurately constraining depth distribution width, even when the precise shape of the distribution is not known" (p. 4)

**Internal evidence.** Fig. 3d: guesses with Gaussian or rectangular shape reach above 98 % exponent accuracy, including at width accuracy near 0.7, so the exponent is tolerant. For the amplitude, a pure depth rescaling by 10 % changes the fitted amplitude by 0.73 to 1.33 (Eq. S10), which on the apparent log-scale score reads as 98.9 % accurate (see B-02). Guesses that differ in cut-off and width together can also compensate (Fig. S5).

**Literature.** Not needed.

**Alternatives.** The high-accuracy banding partly reflects the compressed metric.

**Standard practice.** Errors should be given on the linear amplitude (P-14).

**Strongest reading.** The exponent can be recovered with an approximately known shape and width; the amplitude is uncertain by at least three times the fractional depth-scale error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Figs. S1, S3, S5
- **Would settle it:** Quote fractional amplitude errors against width error.
- **Summary:** Exponent tolerates shape errors; amplitude accuracy is scored on a logarithm.

### B-06: 10 % width and 2 % noise

**Claim (verbatim).** "Provided the coupling distribution is known with high confidence (i.e. capturing distribution width within 10%), our results suggest that accurate parameter extraction is possible even in the presence of realistic experimental noise up to 2%" (Sec. III)

**Internal evidence.** The width criterion comes from Fig. 3 at 0.1 % noise; the noise tests in Figs. 2e and S2 use the exact distribution and rectangles. The one joint test, Fig. S4d (2 %), has width-accuracy-1 guesses at total accuracy near 0.92-0.95 on a scale whose amplitude factor is logarithmic. Fig. S2 gives exponent medians of 0.82-0.87 at narrow widths. A 10 % depth-scale error alone gives up to 33 % amplitude error (Eq. S10). The Lorentzian case also needs the cut-off inside the band (Fig. 4).

**Literature.** Not needed.

**Alternatives.** None applies; this is about the scope of simulations.

**Standard practice.** A tolerance statement should come from a joint sweep of width error and noise, with intervals (P-8).

**Strongest reading.** For a known distribution of width about 7 nm or more, the power-law exponent is recovered at up to 2 % noise in simulation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Fig. 3b, Fig. S2, Fig. S4d
- **Would settle it:** A two-dimensional sweep of width error against noise giving fractional errors in exponent and linear amplitude.
- **Summary:** The two tolerances were not tested together and the separate tests do not give accurate extraction.

### B-07: Identifying a Lorentzian cut-off

**Claim (verbatim).** "the residual comparison accurately identifies the true form of the noise spectrum when the cut-off lies well within the measured band. This remains true in the presence of noise up to 2% and with the insertion of an imperfect … depth distribution" (p. 5)

**Internal evidence.** Fig. 4c at point B: factor about 150, 7 and 2.5 for 0.2, 1 and 2 % with the true distribution; 2.6, 2.2 and 1.6 with the close rectangle, the 2-sigma bands staying above 1. Outside the band it goes to 1, or slightly below 1 for the close guess. The claim is confined to the band and says the range is reduced. The close guess is called 85 % width accuracy in the caption; the SI describes it as over 96 % total accuracy.

**Literature.** Not needed.

**Alternatives.** A factor near 1.6 is a weak discriminator; it concerns only Lorentzian truth against a power law.

**Standard practice.** A false-identification rate for power-law truth would be useful (optional).

**Strongest reading.** Supported as written for the simulated case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, d
- **Summary:** Simulated distinction factor exceeds one inside the stated band.

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-05
- Registry changes made in this phase: none
