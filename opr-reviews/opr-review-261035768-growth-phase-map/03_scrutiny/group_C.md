# Group C: Texture-coefficient method and uncertainty

Passages re-read: II.B.2 (pp. 6–7), Eq. (1), III.B–III.C (pp. 9–11), III.E (p. 11), Fig. 4 (viewed at 250 dpi; bar lengths read against the 0–153 axis, ±2 units).

### C-01: Absorption-corrected texture coefficients on a common α/β scale

**Claim (verbatim).** "Phase and preferred orientation are quantified using texture coefficients referenced to a calculated combined α-Ta and β-Ta powder pattern and corrected for thin-film absorption, placing reflections from both phases on a common intensity scale." (I, p. 4)

**Internal evidence.** Eq. (1) is the Harris-type texture coefficient normalized over N = 153 reflections. The reference is a calculated 50:50-by-mass α/β powder pattern, so each reflection's I₀ carries its structure factor, multiplicity and Lorentz–polarization factor; the thin-film factor G = 1 − exp(−2μt/sinθ) is correct for symmetric geometry. Recomputed: μ = 161 × 16.65 = 2681 cm⁻¹, 1/μ = 3.73 µm, as stated. With t = 100 nm, G ranges from ≈ 0.17 (β(002)) to ≈ 0.065 (α(222)), so the correction matters (factor ≈ 2.6 across the range). The procedure is described well enough to repeat, except that peak-fit constraints and background models are not given (P-12).

**Literature.** Texture-coefficient methods [52]–[57] were not opened; the method is standard and is judged on its stated form.

**Alternatives.** Not applicable to a method statement. The limits of what the common scale means are addressed in C-04.

**Standard practice.** For a quantity used to compare phases, a reader would expect the I₀ values and the G factors to be tabulated (P-2). Good to have, not required for the method claim.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Cα220/Cα110 = 1.03 ± 0.25, hence ±25% per coefficient

**Claim (verbatim).** "Across the measured films, Cα220/Cα110 = 1.03 ± 0.25. We therefore assigned a relative uncertainty of ±25% to each texture coefficient." (II.B.2, p. 7)

**Internal evidence.** Fig. 4 is said to show the coefficients from Eq. (1) (III.B, p. 9). In it, the α(110) and α(220) segments can be read for 11 films with both present. The ratios Cα220/Cα110 read from the bars are about 0.29 (300 °C, no added O₂), 0.78 (500 °C, none), 0.37 (500 °C, 0.087), 0.20 (500 °C, 0.019), 0.50 (700 °C, none), 0.27 (700 °C, 19), 0.47 (700 °C, 3.5 × 10⁻³), 0.66 (900 °C, none), 1.2 (900 °C, 19), 1.2 (900 °C, 0.087) and 1.6 (900 °C, 0.019). Their mean is about 0.7 and their spread about ±0.4. That is not consistent with 1.03 ± 0.25. At 500 °C and ratio 19, Fig. 4(b) shows an α(220) segment (≈ 33) with no visible α(110) segment. The fitted integrated areas themselves are not given, so the stated ratio cannot be recomputed directly (P-1, P-18).

**Literature.** Not needed.

**Alternatives.** Fig. 4 may show a different quantity from the one the text describes, for example coefficients before the absorption correction. The ratio G(110)/G(220) ≈ 1.9 would move the mean ratio towards ≈ 1.3, but would still not reduce the scatter to ±25%. The paper does not say this.

**Standard practice.** The internal check should be shown film by film, with fitted-area uncertainties (P-18, P-19).

**Strongest reading.** A consistency check was made, but the coefficients the paper plots give a mean ratio well below 1 and a spread well above 25%. If Fig. 4 is correct, the ±25% (±0.35 in each log ratio) understates the scatter between equivalent reflections.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a–d) α(110)/α(220) segment lengths; II.B.2 p. 7
- **Would settle it:** a table of the integrated areas, I₀ and G for every reflection of every film, with Cα220/Cα110 per film

### C-03: Ratios and ternary fractions independent of N

**Check.** From Eq. (1), every Cᵢ of a film shares the denominator (1/N)ΣIⱼ/I₀,ⱼ. Undetected reflections contribute zero, so N cancels in any ratio and in normalized weights. The mathematics is correct. Changing the α:β reference weighting likewise multiplies β/α ratios by a constant (III.E). That is correct and temperature-independent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Weights are pole-density contributions, not volume fractions

**Check.** The caveat is correct and it matters. For a fibre-textured component, the texture coefficient of family {hkl} scales roughly as (volume fraction)/(multiplicity × angular spread), because the random reference shares intensity among all m equivalent planes. The multiplicities differ: 12 for α{110}, 8 for α{111}, 2 for β{001}. So, at equal mosaic, a given volume of β(001) gets about six times the weight of the same volume of α(110). The paper does not draw this out, and elsewhere it states weights as dominance (D-07). The caveat as written is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-02, D-03, D-06), C-02 (E-01), C-04 (D-07)
- Registry changes made in this phase: none
