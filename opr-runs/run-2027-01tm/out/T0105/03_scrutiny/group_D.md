# Group D: Quantitative extraction

### D-01: ZnTe calibration

**Claim (verbatim).** "This calibration yields the response product Tr[𝛽]𝜏, where 𝜏 denotes the relaxation time of the helicity-dependent CPGE photocurrent" (Results, p. 5)

**Internal evidence.** Methods name the ZnTe(110) optical-rectification reference and FTIR optical constants; the procedure, fluence, ZnTe coefficient, penetration depths and uncertainty budget are not in the document. No βτ values are given in physical units, so the reader cannot check the scale.

**Literature.** Reporting βτ is the practice of [C-002].

**Standard practice.** P-3 and P-15 cannot be answered.

**Strongest reading.** A calibrated βτ was obtained by a stated kind of method.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, THz emission spectroscopy
- **Would settle it:** Supplementary Note 2 and a plot of βτ in A V⁻² s against photon energy.
- **Summary:** The calibration against ZnTe and its uncertainty are only in Supplementary Note 2, which was not supplied.

### D-02: τ fixed from the calculation

**Claim (verbatim).** "We therefore fix 𝜏 by requiring the calculated CPGE magnitude to reproduce the measured one (Supplementary Note 3), which places the response on the quantized scale" (Results, p. 5)

**Internal evidence.** The text states that the measurement gives only Tr[β]τ and that τ is chosen so that calculation and measurement agree. The plateau's height in units of β0 is therefore set by the height of the calculated curve. Multiplying the calculation by any factor, for example 2, would change τ by 1/2 and move every data point by 2. The following sentence, that the trace 'can be compared directly with the integer charge', does not follow. Neither τ nor the fitting window is stated, and the equilibrium Drude time from FTIR, which the Methods mention, is not reported or used visibly.

**Literature.** Rees et al. [C-002] report βτ and estimate τ from reflectivity; Ni et al. [C-004] also fit τ as a free parameter and say that their quantization-scale value holds under that assumption.

**Alternatives.** If C_exp ≠ C_Th (2.39 against 2.17), the matching must use a different window or weighting; without Supplementary Note 3 this cannot be checked. It does not make the scale independent.

**Standard practice.** An independent τ (P-13), or an observable independent of τ such as the initial slope of the injection current, is needed.

**Strongest reading.** Only the spectral shape of Tr[β]τ is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Results, 'Quantized CPGE response from a single-monopole'; C-002
- **Would settle it:** An independent measurement of the photocurrent relaxation time at each photon energy, or a pump-pulse-shorter-than-τ measurement of the injection rate.
- **Summary:** Fixing τ from the calculated magnitude makes the absolute scale of Tr[β]/β0 an input from theory, so it cannot test the quantized value.

### D-03: C_exp ≃ 2.39

**Claim (verbatim).** "As shown in Fig. 3, Rh0.95Ni0.05Si exhibits a broad mid-infrared plateau between approximately 2000 nm to 5300 nm, over which the calibrated response … results in an average CPGE trace" (Results, p. 5; Fig. 3 caption)

**Internal evidence.** The 16 points from 2000 to 5300 nm read from Fig. 3 average 2.40, agreeing with 2.39. The inverse-variance mean is 2.33 ± 0.04 from the plotted bars, 8σ above the stated ideal 2 by those bars alone. No uncertainty is quoted for C_exp, the bars are undefined, and the uncertainty of τ and of the calibration is not given. Because τ is set from the calculation (D-02), the number is not a measured charge.

**Literature.** The expected value for the Γ node is 4 β0 [C-002, C-003, C-004]; 2.39 would be 60% of it (E-01).

**Alternatives.** Any overall factor in calibration or τ rescales the value.

**Standard practice.** P-2 and P-13 not met.

**Strongest reading.** The plotted, theory-scaled plateau has mean 2.4. No absolute charge is established in any narrower form.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Results p. 5, Fig. 3; C-002; C-003
- **Would settle it:** As for D-02, plus an uncertainty budget for the absolute scale.
- **Summary:** The average 2.39 rests on a τ chosen to match theory, and carries no calibration uncertainty.

### D-04: Plateau flatness

**Claim (verbatim).** "a photon-energy-independent plateau" (Abstract)

**Internal evidence.** The 16 points give χ² = 13.0 against their weighted mean (15 degrees of freedom), so they are consistent with a constant within the plotted bars, about ±5–14% per point. Only βτ is measured (D-01), and one τ is applied to all wavelengths without test.

**Literature.** Rees et al. [C-002] note that the hot-carrier τ may depend on photon energy. Avdoshkin et al. [C-009] predict interaction corrections that depend on frequency.

**Alternatives.** Compensating frequency dependences of β and τ; processing through wavelength-dependent optical constants. The per-wavelength factors are in the absent Supplementary Note 2.

**Standard practice.** P-2, P-12: scatter fits the bars; the bars are undefined.

**Strongest reading.** Tr[β]τ is flat over 2000–5300 nm within about 10% per point. This is a real and interesting observation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** τ(ħω) measured independently, and the per-wavelength correction factors.
- **Summary:** Calibrated βτ is consistent with a constant from 2000 to 5300 nm; that β itself is constant needs τ independent of photon energy, which is assumed.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
