# Group C: Quantities and model

### C-01: Saturation field at the high-field La site

**Claim (verbatim).** "The strength of the magnetic saturation field at T ≈ 0 K was determined by the absence of resonance peaks above 16.3 MHz to 1.127(10) T." (Sec. III, p. 3)

**Internal evidence.** The highest line is observed at 16.22 ± 0.07 MHz at 4.2 K (Fig. 3) and is the 3νQ + γB line. With νQ = 3.147 MHz, B = (16.22 − 9.44)/γ. For γ = 6.0146 MHz/T (the value used in [C-001]) this gives 1.127 T; for γ = 6.06 MHz/T (the value in the Fig. 4 caption) it gives 1.119 T. The reading uncertainty is ±0.07 MHz, i.e. ±0.012 T. All three readings agree with 1.127(10) T within the stated uncertainty (my calculation), so the value stands. Two points need a caveat. First, the field follows from the position of an observed line, not from "the absence of resonance peaks above 16.3 MHz", which would give only a bound; the method sentence is worded unclearly. Second, the paper uses 6.06 MHz/T in Fig. 4 while 1.127 T corresponds to 6.0146 MHz/T; the difference of 0.75% (0.008 T) is inside the quoted ±0.010 T but the paper should state which γ was used. The field at 4.2 K compares with Günther's NMR field of 1.04 T at 50 K [C-001] after scaling by the Fe order parameter (1.056 T at 50 K from this model): 1.5% difference.

**Strongest reading.** B ≈ 1.12–1.13 T ± 0.01 T at the high-field La site at 4.2 K, independent of the choice of γ within 0.008 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 3; C-001
- **Summary:** The 4.2 K top line gives 1.12–1.13 T depending on γ; within the stated uncertainty.

### C-02: Two-parameter model for the temperature dependence

**Claim (verbatim).** "Assuming the resonance peak at 3 νQ = 9.44 MHz to be temperature independent, only two free parameters are remaining: the low temperature saturation field at the high field La site and νQ ." (Sec. IV, p. 4)

**Internal evidence.** The temperature dependence of the field is taken as proportional to the Fe hyperfine field of Fig. 5 (assumed, p. 4), so the model has two fitted numbers (B at T → 0 and νQ, the latter fixed by the 9.44 MHz line). I recomputed the model with the fit B(T) = B0 (1 − (T/Tc)^1.6)^0.134, Tc = 89.99 K, and one scale constant fixed at 4.2 K (γB0 = 6.786 MHz). The three shifted lines at the five temperatures of Fig. 3 are predicted within 0.04–0.13 MHz of my readings (+0.04 to +0.06 MHz at 85.7 and 70.0 K, +0.09 to +0.13 MHz at 49.5 and 30.1 K, 0.00 to 0.02 MHz at 4.2 K); the reading uncertainty is about 0.07 MHz. With the Hussain data points of Fig. 3 (my readings, ±0.1 MHz) the deviations are +0.02 to +0.2 MHz at 20–80 K and +0.3 and +0.5 MHz at 85.1 and 88.1 K, where the slope is 0.13 and 0.3 MHz per K, so a temperature offset of 1.7–2.2 K would account for them. All deviations are positive, i.e. the observed lines lie slightly above the model; the paper does not give residuals. The statement is a description of the model construction; its justification is the agreement just described. The comparison of the model with the data rests on proportionality of the La field to the Fe field, which is plausible for a hyperfine coupling to ordered Fe moments but was not independently tested (the Fe data are mostly from another sample, Fig. 5).

**Literature.** Mössbauer field as order parameter: [C-001] (fit above 0.6 TN, β = 0.133).

**Alternatives.** Different temperature dependence of the La field than of the Fe field (e.g. if transferred and dipolar contributions had different order parameters) would show as deviations; none beyond 0.13 MHz appear below 80 K.

**Strongest reading.** A two-parameter model with B_La ∝ B_Fe(T) reproduces the shifted lines within about 0.1 MHz for 4.2–70 K and within 0.3–0.5 MHz (equivalent to about 2 K) near TN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5; C-001
- **Summary:** The model agrees with the five measured spectra to about 0.1 MHz; no residuals given.

### C-03: A second La position

**Claim (verbatim).** "A second La position, that does not observe any magnetic field of comparable strength, is needed to explain the temperature independent resonance peak." (Sec. III, p. 3)

**Internal evidence.** The unshifted 9.45 MHz line exists at all temperatures below TN (Fig. 3). Within the paper's model it requires a La population with no large field. What is needed to call that population a crystallographic or magnetic second site of the same phase is an intensity ratio: the model of [9] has equal weights for the two sites [C-001, "spectral sums of equal weighting"], and Hussain et al. state "the intensity of La1 and La2 peaks is similar" [C-003]. This paper gives no intensity comparison (B-03; P-25). The alternative explanations are a minority secondary phase with the same νQ (unlikely to coincide at 9.44 MHz), or an unordered or differently ordered fraction of the same phase (e.g. stacking faults; [C-002] describe a magnetic correlation length along c of about 45 Å).

**Standard practice.** An intensity ratio against the simulated intensities (Fig. 4) would settle the equal-population point; none is shown (P-8, P-25).

**Strongest reading.** A La population with νQ unchanged and no field larger than about 100 mT exists below TN; its equal weight with the high-field population is not established by this paper's data but is reported in [C-001] and [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 3; C-001; C-003
- **Would settle it:** intensity-corrected line areas of the 9.45 MHz line and of the three shifted lines, compared with Fig. 4 intensities.
- **Summary:** A field-free La population is shown; its equal weighting is taken from [9] and [17].

### C-04: Fit parameters of the Fe order parameter

**Check.** The curve in Fig. 5 passes through the data. Almost all points are Günther's [C-001]; two grey points (4 K, 30 K) are from the sample used here. The values α = 1.6(4), β = 0.134(11), Tc = 89.99(5) K are of the form expected (Günther: TN = 90.1 ± 0.1 K, β = 0.133 for T above 0.6 TN [C-001]). The text layer of the Fig. 5 page contains fit-output text (B0 20.34, Tc 89.99, alpha 1.61, beta 0.133, Reduced Chi-Sqr 4) not visible in the rendered figure; a reduced χ² of 4 would suggest the uncertainties are underestimated by a factor of about 2 unless rescaled. I could not refit because the data points are not tabulated. The ± in β and Tc stand as quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 5; C-001
- **Summary:** The fit values match the plotted curve and the earlier fit; the uncertainties could not be checked.

### C-05: β close to 2D Ising

**Check.** β = 0.134(11) against 1/8 = 0.125 differs by 0.009, which is 0.8 times the stated uncertainty. The same comparison is made in [C-001] and McCabe et al. find 2D-Ising-like behaviour [C-002]. The fit function is phenomenological over the whole temperature range, so β is an effective exponent; the statement "close to" is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** β = 0.134(11) is within 1σ of 1/8.

### C-06: α close to 2

**Check.** α = 1.6(4) differs from 2 by 1σ, and equally from 1.5 (0.25σ). Only three of the plotted points lie below 25 K (Fig. 5), so α is poorly constrained, and for a gapped antiferromagnet (Günther find a gap of about 55 K in the relaxation data [C-001]) the low-temperature deviation of the field is expected to be activated, not a power law. The numerical statement is correct; its use as support for the "Bloch law" or "expectation α = 2 for an antiferromagnet" does not follow from the data. No conclusion of the paper rests on α.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 5; C-001
- **Would settle it:** Mössbauer fields below 25 K and a fit of the low-temperature form.
- **Summary:** α agrees with 2 within 1σ but does not discriminate from 1.5.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
