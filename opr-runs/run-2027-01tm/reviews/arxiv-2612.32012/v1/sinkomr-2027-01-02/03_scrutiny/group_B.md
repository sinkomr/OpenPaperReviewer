# Scrutiny, group B: resistivity and magnetism

### B-01: stated resistivity values

**Claim (verbatim).** "𝜌𝑥𝑥 is 37.94 𝜇Ω∙cm at 320 K and 37.84 𝜇Ω∙cm at 2 K, respectively" (Sec. III, p. 8)

**Internal evidence.** Fig. 1d at 320 K reads 65 ± 1 (I//ab) and 77.5 ± 1 µΩ cm (I//c); 2 K ≈ 38. The AHC confirms the figure: σ = 2.12e-6 Ω cm / (65e-6 Ω cm)² = 502 Ω⁻¹cm⁻¹, matching 501.56, whereas 37.94 µΩ cm would give 1473.

**Literature.** Not needed.

**Alternatives.** A reading error is excluded: the discrepancy is 27 µΩ cm on an axis readable to 1.

**Standard practice.** Text matches figures (P-6).

**Strongest reading.** About 38 µΩ cm holds at 2 K only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 2e
- **Would settle it:** Correct the sentence.
- **Summary:** Fig. 1d shows about 65 µΩ cm (I//ab) and 78 µΩ cm (I//c) at 320 K, not 37.94.

### B-02: Fermi-liquid scattering

**Claim (verbatim).** "electrons in Fe2Ge at low temperature can be well described by Landau Fermi liquid theory, indicating a sole electron-electron scattering mechanism" (Sec. III, p. 8)

**Internal evidence.** Fig. 1d shows the T² curve following the data at low T; no residuals, fit window test or coefficients are given. ρ0 ≈ 38 µΩ cm is most of the low-temperature resistivity, so 'sole' electron-electron scattering cannot be meant literally.

**Literature.** One-magnon scattering in ferromagnets also gives T² (reviewer's background knowledge, unverified).

**Alternatives.** Electron-magnon scattering; a crossover from residual to phonon scattering that mimics T² in a limited window.

**Standard practice.** Exponent from a log-derivative and comparison with magnon and phonon terms.

**Strongest reading.** ρ(T) is consistent with ρ0 + AT² below about 125 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Fitted exponent with uncertainty; A against magnetic field.
- **Summary:** A T² fit up to 125 K in a ferromagnet does not exclude magnon scattering, and ρ0 shows impurity scattering dominates at low temperature.

### B-03: phonon-dominated regime

**Claim (verbatim).** "Above 125 K, the temperature-dependent 𝜌𝑥𝑥 of Fe2Ge exhibits an approximately linear temperature dependence, indicating that electron-phonon scattering becomes dominant" (Sec. III, p. 8)

**Internal evidence.** Yellow linear fits follow both curves above about 125 K.

**Literature.** None needed.

**Alternatives.** Spin-disorder and magnon scattering also contribute in a ferromagnet.

**Standard practice.** Bloch-Grüneisen analysis.

**Strongest reading.** ρ is approximately linear above 125 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** A Bloch-Grüneisen plus magnon decomposition.
- **Summary:** Linearity is shown; the phonon assignment is plausible but magnon scattering is not excluded.

### B-04: high Curie temperature

**Check.** Fig. S1 is not available, but Figs. 2a and 3a show saturating magnetization at 320 K, and bulk β-phase Fe1.67Ge has Tc = 485 K [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** M(H) at 320 K is ferromagnetic; prior bulk work on the β phase reports 485 K.

### B-05: hysteresis loops

**Claim (verbatim).** "The curves exhibit small magnetic hysteresis loops" (Sec. III, p. 8)

**Internal evidence.** Figs. 2a, 3a, 6a,b show single-valued curves through the origin at the plotted scale; no coercive field is quoted.

**Literature.** Films of Fe2Ge show coercivity near 0.05 T [C-002]; bulk crystals need not.

**Alternatives.** Loops below the plot resolution.

**Standard practice.** Low-field inset with coercive field.

**Strongest reading.** The material is a soft ferromagnet.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 6a
- **Would settle it:** Low-field M(H) with both sweep directions.
- **Summary:** No loop or coercive field is resolvable in any plotted M(H) curve.

### B-06: saturation magnetization

**Claim (verbatim).** "At 2 K and 320 K, the saturation magnetization reaches approximately 1.77 and 1.55 𝜇𝐵 /𝑓. 𝑢." (Sec. III, p. 8)

**Internal evidence.** Saturation at 2 K: Fig. 2a ≈ 1.72, Fig. 4a 1.73 (B//c); Fig. 3a ≈ 1.50 (B//ab); Fig. 6a ≈ 2.11 (B//ab). At 300 K: Fig. 3a ≈ 1.14, Fig. 6b ≈ 1.75-1.80 (B//ab). A saturated ferromagnet's moment should not differ this much between field directions, and the same direction differs by a factor of 1.4-1.6 between figures.

**Literature.** Bulk β-phase Fe1.67Ge has 1.59 µB per Fe at 0 K [C-001, abstract]. 1.77 µB/f.u. is 0.89 µB per Fe, 56% of that. The compositions differ, so this is a flag, not a contradiction.

**Alternatives.** Different specimens or phases; mass or volume normalization error; secondary phase; demagnetization changes saturation field but not saturation moment.

**Standard practice.** One moment per temperature and specimen, with mass and uncertainty (P-2, P-6).

**Strongest reading.** The crystals have a moment of order 1-2 µB/f.u. with a c-axis value near 1.7 at 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3a, Fig. 6a,b; C-001
- **Would settle it:** M(H) for both directions on the same weighed crystal used for transport, with masses stated.
- **Summary:** c-axis curves give about these values, but in-plane curves give 1.50 in Fig. 3a and 2.11 in Fig. 6a at 2 K, and the prior bulk moment per Fe is much larger.

### B-07: easy-plane anisotropy

**Check.** Estimate: V per f.u. = (√3/2)a²c/2 = 35.9 Å³, so µ0·Ms ≈ 0.57 T for 1.77 µB/f.u. Demagnetization can shift saturation fields by at most that; the c-axis needs 3.5 T (2 K), in-plane 0.9 T or less.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The c-axis saturation field of 3.5 T far exceeds any demagnetizing field, so the hard axis is c.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
