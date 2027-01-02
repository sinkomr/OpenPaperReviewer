# Group D: Mott-relation analysis

### D-01: Printed Mott-relation scaling forms

**Claim (verbatim).** "In terms of these parameters, SAxy can be written as [17, 28, 29]" (Sec. II.B, p.4, Eqs. (6), (7))

**Internal evidence.** Take ρA = λρ^γ, so σA ≈ λρ^(γ−2). Mott gives α = C ∂σA/∂E with C = π²kB²T/3e, and Sxx = (C/σ)∂σ/∂E = −(C/ρ)∂ρ/∂E. Then α = C[λ' ρ^(γ−2) + λ(γ−2)ρ^(γ−3)∂ρ/∂E] = ρ^(γ−2)[Cλ' − (γ−2)λSxx]. With Eq. (5), SA = ρ(α − σA Sxx) = ρ^(γ−1)[Cλ' − (γ−1)λSxx]. The paper prints ρ^(γ−1) and ρ^γ.

**Literature.** The works the paper cites give exponents n−2 and n−1 [C-002, C-003].

**Alternatives.** A typesetting slip with correct fits. My refit of αxy supports this: the corrected form reproduces the data near the quoted γ, the printed form does not (D-04).

**Standard practice.** P-11.

**Strongest reading.** The standard relations, with exponents γ−2 and γ−1.

**Would settle it.** The fitting code.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (5)–(7); C-002; C-003
- **Summary:** Both printed equations carry one power of ρxx too many.

### D-02: Unified AHE–ANE relation

**Claim (verbatim).** "We establish a unified relationship between the AHE and ANE using Mott’s relation." (Abstract; Conclusion)

**Internal evidence.** Eqs. (6) and (7) as printed are wrong by one power of ρxx (D-01). With the correct exponents, and Sxx from [19] or inferred through Eq. (5), a fit of αxy over 60–220 K follows the data for γ between about 0.9 and 2.2. The six-point Sxy fit accepts any γ from 1 to 2 about equally (D-03). Eq. (5) is used to compute α from Sxy, so the α and Sxy fits are not independent tests, and the relative sign in Eq. (5) is in doubt (E-04).

**Literature.** This Mott-relation treatment is established and used in the cited works [C-002, C-003, C-012]; the paper applies it, it does not newly establish it.

**Alternatives.** A smooth three-parameter curve would fit these few points under other mechanisms as well.

**Standard practice.** P-7, P-11: correct equations, parameter uncertainties and correlations.

**Strongest reading.** The anomalous Nernst data are compatible with the standard Mott-relation scaling form used for other materials.

**Would settle it.** Corrected equations and a fit showing the confidence region of γ, λ and λ′.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (5)–(7), Fig. 3(b,c); C-002
- **Summary:** The relation is the known one, misprinted; the data are compatible with it but do not test it sharply.

### D-03: γ from Nernst signal fit

**Claim (verbatim).** "The fitted curve, represented by the solid blue line in Fig. 3(b), yields a value of γ = 1.6 ± 0.023." (Sec. II.B, p.4)

**Internal evidence.** I refitted the six plotted points (60–160 K), solving linearly for λ′ and λ at each γ. With Sxx from Eq. (5), the rms residual is 0.47–0.50 nV/K for γ = 1.6–2.0 and changes little down to γ = 1, in both the printed and the corrected form, on data running from 1.8 to 10.6 nV/K. Reading Sxx from [19] gives the same conclusion. The minimum moves to either end of the 0–4 grid depending on details.

**Literature.** Not applicable.

**Alternatives.** The quoted error is probably the formal covariance of one converged solution (assumption).

**Standard practice.** P-7.

**Strongest reading.** Eq. (6) can be made to follow the points; γ is undetermined.

**Would settle it.** A χ² profile against γ with measurement errors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Eq. (6)
- **Summary:** Six points with three parameters do not constrain γ; ±0.023 is not supported.

### D-04: γ from Nernst conductivity fit

**Claim (verbatim).** "the best fit was obtained for γ = 1.71 ± 0.039, which closely matches the value obtained from the SAxy (T) fit." (Sec. II.B, p.4)

**Internal evidence.** Refit of the plotted αxy (60–220 K) with the corrected exponent γ−2: best γ = 1.6 (Sxx from Eq. 5) or 1.35 (Sxx read from [19]); γ = 1.71 leaves rms 0.36×10⁻⁴ A/mK, a good description. Residuals stay within 1.5 times the minimum for γ ≈ 0.9–2.2 (Eq. 5 Sxx). With the printed exponent γ−1, γ = 1.71 gives rms 0.9–1.2×10⁻⁴ and does not fit. The text gives 60–220 K but the drawn curve runs to 250 K.

**Literature.** [C-002] gives the corrected form.

**Alternatives.** The narrow error is a formal fit error that excludes correlation with λ and λ′. The fitted αxy is also the Fig. 3(c) version; if Figs. 3(d,e) are right instead (E-04), this fit was made to wrong data.

**Standard practice.** P-7.

**Strongest reading.** The data are compatible with γ ≈ 1.7 but also with values near 1.

**Would settle it.** The confidence region of γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Eq. (7)
- **Summary:** Reproducible only with the corrected exponent, and with a much wider range than ±0.039.

### D-05: Ratio of fit parameters

**Check.** No units or uncertainties are given. With the corrected form at γ = 1.71 I obtain λ′/λ ≈ 4×10¹⁸ J⁻¹, three times below the quoted 1.33×10¹⁹ if that is in J⁻¹; the value depends strongly on γ and on the Sxx data, so this is not a finding against it. Identical values from the two fits are expected if Eq. (5) was used to derive αxy.

**Would settle it.** Units, errors and the input tables.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. II.B
- **Summary:** Units, uncertainties and fit details are not given.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
