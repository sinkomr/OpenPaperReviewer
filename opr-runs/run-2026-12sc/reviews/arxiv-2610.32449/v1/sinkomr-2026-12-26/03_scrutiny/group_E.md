# Phase 3: Group E: Normal-state fit and correlations

### E-01: T² fit

**Claim (verbatim).** "The zero-field low temperature resistivity is well fitted using the Fermi liquid theory" (p.5; Fig. 3a)

**Internal evidence.** AT² with A = 8.1×10⁻⁴ µΩ cm K⁻² is 0.08 µΩ cm at 10 K and 0.33 at 20 K, below the data scatter (about ±1.5 µΩ cm), reaching 1.5 µΩ cm only near 43 K. The fit window and uncertainty of A are not given. The BG curve, with no T² term, follows the same data; with its ΘD = 260 K my numerical estimate of the phonon part is 1.6 µΩ cm at 50 K against 2.0 for AT².

**Literature.** T² from electron–electron scattering is identifiable only where it dominates phonons [C-005].

**Reply considered.** A window reaching about 60–70 K, where AT² exceeds the scatter, would fix A numerically, but there the phonon term is of the same size, so A would not measure electron–electron scattering.

**Alternatives.** Phonon scattering, or interference of electron–phonon and impurity scattering in a disordered metal (the latter also gives T²).

**Standard practice.** State window; plot ρ against T² (P-13).

**Strongest reading.** A T² curve can be drawn through the low-temperature data; it does not isolate A.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3a; p.5; C-005
- **Would settle it:** Low-noise ρ(T) below about 20 K in a field above Hc2.
- **Summary:** The T² term is below the noise where it should be read, and phonons explain the rise.

### E-02: KWR near heavy-fermion regime

**Claim (verbatim).** "the alloy also exhibits an unusually large Kadowaki-Woods ratio, placing it close to the heavy-fermion regime" (Abstract; p.10; Fig. 7a)

**Internal evidence.** A/γ² = 8.1279×10⁻⁴/(4.2264×10⁻³)² = 45.5 µΩ cm mol² K² J⁻², as quoted. That is 4.5 times the heavy-fermion value 10 and above the line in Fig. 7a, not near it from below. The heavy-fermion regime is defined by large γ; γ = 4.2 mJ mol⁻¹ K⁻² (γ² ≈ 18) is far below every heavy-fermion point in the paper's own Fig. 7a (γ² ≳ 10⁴).

**Literature.** a_TM = 0.4 and a_HF = 10 are confirmed [C-005], which also shows the raw ratio varies with carrier density and dimensionality, so a large value alone does not rank correlation strength.

**Alternatives.** A is not an electron–electron coefficient (E-01).

**Standard practice.** Valid A (P-13).

**Strongest reading.** A ratio of the fitted coefficient to γ² is large; the material is not near heavy-fermion behaviour.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p.10; Fig. 7a; C-005
- **Would settle it:** A valid A from low-temperature data.
- **Summary:** γ is small; a large A/γ² does not place the alloy near heavy fermions.

### E-03: enhanced correlations

**Claim (verbatim).** "indicating enhanced electronic correlations beyond conventional alloy superconductors." (Abstract; p.10)

**Internal evidence.** The only evidence is A/γ². γ is small, and the paper itself attributes the KWR likely to disorder and electron–phonon scattering (E-04), which contradicts an electron-correlation reading. Fig. 7a shows a conventional-alloy point and HEA points with comparable or larger A at similar γ, so "beyond conventional alloy superconductors" is not shown. The computed DOS, the natural test of mass enhancement beyond λ, is never compared with γ.

**Literature.** KWR analysis requires Fermi-liquid electron–electron scattering to dominate [C-005].

**Alternatives.** Phonons; disorder-induced T²; fit-window artefact.

**Standard practice.** γ/γ(DFT) against 1+λ, and a valid A (P-5, P-6).

**Strongest reading.** No evidence of enhanced electron–electron correlations is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p.10; Fig. 7a; C-005
- **Would settle it:** γ compared with band γ and A from clean low-temperature data.
- **Summary:** A KWR from an unisolated A cannot establish correlations.

### E-04: KWR origin

**Check.** Offered as likely. It is consistent with E-01, where phonon scattering accounts for much of the fitted T² term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The hedged alternative is consistent with the data.

### E-05: VEC trend

**Check.** Nominal VEC 4.70 and Tc ≈ 7.7 K sit among the BCC HEA points in Fig. 7b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted trend.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
