# Phase 3: Group F, Extrapolation and significance

### F-01: Rs relative to copper

**Check.** At low f the model gives Rs ∝ (f ρeff)^½ with ρeff = Φ0 Bχ/η ≈ 7×10⁻¹⁰ Ω m (χ = 0.08, η = 2.4×10⁻⁷) against ρCu ≈ 1.9×10⁻⁹ Ω m from the cyan line: ratio 0.6. It approaches copper in frequency dependence, to within a factor of about two in value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11, Eqs. 3, 6
- **Would settle it:** Quote the ratio.
- **Summary:** In the model Rs stays near 0.5–0.6 of copper down to zero frequency.

### F-02: Neglecting creep misleads

**Check.** Fig. 11: black Rs is about 80 times below copper at 3 GHz and several hundred times or more below 1 GHz. "Two orders" is a lower figure for the low-frequency end. This compares two model outputs, not measurements.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within the model the creep-free curve falls two or more orders below copper at a few GHz and lower.

### F-03: Critical role of thermal activation

**Claim (verbatim).** "emphasizing their critical role in REBCO depending on the temperature range" (Abstract; Sec. VI)

**Internal evidence.** At 74–85 K χ is measured and rises with temperature from about 0.08 to 0.15 (Fig. 10), and Fig. 11 shows that setting χ = 0 changes the low-frequency Rs by orders of magnitude within the model. Below 74 K nothing is measured on these tapes; Sec. VI states the decrease of creep there as an expectation, citing [33].

**Literature.** Pompeo and Silva show that neglecting creep biases vortex parameters [C-001]. The [33] value quoted (χ ≈ 0.01 at 25 K) was not verified [C-012]; the verdict does not rest on it.

**Alternatives.** The size of the low-frequency effect is model-dependent (F-04).

**Standard practice.** P-6, P-12.

**Strongest reading.** Flux creep matters in these tapes where measured, by an amount that depends on temperature. The sentence says no more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured χ(T) at 74–85 K and the creep-free comparison support an important, temperature-dependent role; lower temperatures are stated as expectation.

### F-04: Creep as the ultimate limit

**Claim (verbatim).** "It appears that thermal activation, albeit small (small χ values), is the ultimate limit to RF performances of HTS in external magnetic ﬁelds" (Sec. VI, p.11)

**Internal evidence.** Fig. 11 is computed at 74 K, 1 T from parameters fitted at 16 and 26 GHz. The limit appears below a few GHz, where the paper itself says the model may fail (glassy state) and can only give an upper bound.

**Literature.** [20] and [21] report different scaling at low frequency or glassy behaviour in YBCO films [C-008, C-007].

**Alternatives.** In a vortex glass the low-frequency loss can lie below the creep prediction.

**Standard practice.** P-12: no low-frequency measurement.

**Strongest reading.** In this mean-field model, creep sets the low-frequency loss at 74 K and 1 T.

**Severity.** The sentence is hedged, Sec. VI goes on to say that below 10 GHz mean-field models give only an upper limit, and Sec. VII says only that fluctuations "could" dominate. No conclusion carries the claim further.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-007, C-008
- **Would settle it:** Rs measured near 1 GHz or below on these tapes at the same T and B.
- **Summary:** A model extrapolation at one temperature, below the measured band, cannot establish a limit for HTS in general.

### F-05: Safe extrapolation above 10 GHz

**Claim (verbatim).** "for frequencies above 10 GHz one can safely calculate Zs on the basis of the vortex parameters measured at ﬁxed frequencies" (Sec. VI, p.11)

**Internal evidence.** Only two frequencies were measured and both are used to fit; Fig. 11 extends to 100 GHz. The one redundant curve is 8–17 % below prediction at 82.5 K in a reconstruction (C-03).

**Literature.** The paper relies on [20] for a crossover near 5 GHz; its abstract reports mean-field behaviour above a crossover frequency in YBCO films [C-008] (value not seen, C-04). [21] found losses at 8 and 16 GHz consistent with a glassy-state model in other films [C-007].

**Alternatives.** Agreement of parameters across samples does not test frequency dependence.

**Standard practice.** P-12.

**Strongest reading.** A mean-field model is a reasonable estimate above the glassy crossover, and near the two measured frequencies. "Safely", with no stated accuracy and for these tapes up to 100 GHz, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. III B, VI; C-007, C-008
- **Would settle it:** Predict Rs at an independent frequency (for example 8 or 48 GHz) and measure it.
- **Summary:** Mean-field behaviour above a crossover has literature support, but no frequency outside the fit was tested on these tapes.

### F-06: Potential retained after processing

**Check.** Tc near 90 K and large kp after removal show that the exposed layer is still a good pinning material. Retention relative to the tape before processing is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III A, Figs. 4, 9
- **Would settle it:** Compare with a measurement of the same tape that does not need layer removal, such as DC Jc before and after.
- **Summary:** Processed pieces perform well, but no unprocessed reference shows nothing was lost.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
