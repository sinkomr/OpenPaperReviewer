# Phase 3: Group D, Optical absorption and DFT

### D-01: Absorption coefficient method

**Claim (verbatim).** "The absorption coefficient can be derived by applying the approximation α = − d1 ln[ (1−R 2 ) ], with film thickness d, reflectance R and transmittance T [36]." (III.D)

**Internal evidence.** The printed formula is T/(1−R²). The treatment of the STO substrate is not stated.

**Literature.** Look and Leach give T = (1−R)² exp(−αd)/[1 − R² exp(−2αd)] [C-005]; the usual approximation divides T by (1−R)².

**Alternatives.** If the printed form was used with R≈0.2, α differs from the (1−R)² form by ln(0.96/0.64)/100 nm ≈ 0.004 nm⁻¹, about a quarter of the constant offset in Fig. 9.

The full text of ref 36, which may discuss approximate forms, was not read.

**Standard practice.** P-15 not met.

**Strongest reading.** Spectral shapes are probably usable; absolute α is uncertain at that level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: III.D
- **Would settle it:** Re-evaluate α with the exact expression and state substrate handling.
- **Summary:** The cited work's abstract gives an exact formula with (1−R)² exp(−αd), from which the printed T/(1−R²) form does not evidently follow; the full text was not read.

### D-02: Similar absorption in both

**Claim (verbatim).** "The measurements in Figure 9 show that the absorbance for both materials is strikingly similar." (III.D, Fig. 9, Table V)

**Internal evidence.** α(0.7 eV) ≈0.025 against 0.033 nm⁻¹ and α(2.0 eV) ≈0.016 against 0.021 nm⁻¹; B 1.351/1.353 eV; A 0.785/0.674 eV. Peak C positions (3.22, 3.5 eV) lie beyond the plotted 3.0 eV. No fit uncertainties.

**Literature.** None needed.

**Alternatives.** Thickness or R/T calibration differences.

**Standard practice.** P-2, P-6.

**Strongest reading.** Both show the same three-band structure with coincident B peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9, Table V
- **Would settle it:** Overlay the two spectra with uncertainties.
- **Summary:** Peak B coincides, but α differs by about 30% and peaks A and C are shifted.

### D-03: DFT matches peak B

**Check.** The projected DOS in Fig. 13 gives a w1-w2 separation of about this size for both compounds, as an energy-scale comparison. Checked against Fig. 13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 13
- **Summary:** The projected DOS in Fig. 13 gives a w1-w2 separation of about this size for both compounds, as an energy-scale comparison.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
