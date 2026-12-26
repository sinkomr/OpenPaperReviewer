# Group C: normal-state transport

### C-01: RRR near unity

**Check.** Table S1 and Fig. 3a, b give RRR 1.03–1.08 for the single-phase films: the resistance is almost temperature independent, so elastic scattering dominates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, b, Table S1
- **Summary:** Standard reading of the data.

### C-02: Mean free paths 0.16–0.26 nm

**Check.** Table S1 values are 0.16, 0.25, 0.26, 0.22 nm; recomputing from µ and n2D/t with t ≈ 15 nm agrees. The single-band caveat is stated; compensation between carrier types would make ℓ an underestimate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S1, Methods D
- **Summary:** Arithmetic agrees and the model limits are stated.

### C-03: Thickness-series mean free path and Table S2

**Claim (verbatim).** see registry (Sec. I.C).

**Internal evidence.** Table S2 lists ℓ = 0.04, 0.17, 0.18, 0.22, 0.38 nm. The 7.3 nm row does not follow from the resistance in Figs. 3f, 3g, 5c (R ≈ 2.5–2.75 kΩ per square at low T). Calculation: σ = 1/(R t) = 1/(2600 Ω × 7.3×10⁻⁷ cm) = 527 Ω⁻¹cm⁻¹ (table: 1025); µ = 1/(R n e) = 1/(2600 × 1.5×10¹⁶ cm⁻² × 1.602×10⁻¹⁹ C) = 0.16 cm²/Vs (table and Fig. S8f: 0.31); ℓ ≈ 0.09 nm (table: 0.17). The other four rows agree with the resistances.

**Literature.** Not needed.

**Alternatives.** A different resistance for the Hall measurement could explain it; none is stated, and Fig. S8b gives the n2D used.

**Standard practice.** Tabulated values should recompute (P-8).

**Strongest reading.** The range 0.04–0.4 nm survives; the 7.3 nm entry is high by about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S2, Figs. 3f, 3g, 5c, S8b, S8f
- **Would settle it:** The raw R and geometry factor for the 7.3 nm film.
- **Summary:** The 7.3 nm conductivity, mobility and mean free path are about twice what the plotted resistance gives.

### C-04: RRR and σ largest mid-window

**Check.** Table S1: σ = 823, 1783, 1690, 625 Ω⁻¹cm⁻¹ and RRR 1.04, 1.08, 1.07, 1.03 at Ag/La 0.20–0.43, so both fall at the window edges. Four films, one each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, c, Table S1
- **Summary:** The trend is in the data.

### C-05: Hall sign

**Check.** Fig. S7 shows positive slopes for LaAgGe and the single-phase films and a negative slope at 0.06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** Visible in the Hall traces.

### C-06: Critical thickness of 5.3 nm

**Claim (verbatim).** see registry (Sec. I.C).

**Internal evidence.** Fig. 3g: 1000/R at 2 K reads ≈ 0.17, 0.36, 0.61, 1.20, 5.03 Ω⁻¹ (±0.05) at 6.4–29 nm. The points do not lie on a line: the three middle films fall below the drawn line, which appears to join the end points. Calculation by least squares: all five points give an intercept of 6.7 nm (above the thickness of a film that conducts); omitting 29 nm gives 4.8 nm; the last three give 8.5 nm.

**Literature.** Not needed.

**Alternatives.** Thickness-dependent conductivity (Table S2: 257–1741 Ω⁻¹cm⁻¹) makes a linear 1/R(t) with a sharp dead layer inapplicable. The paper itself offers progressive localization as equally plausible.

**Standard practice.** State the fit, points used and uncertainty (P-5).

**Strongest reading.** Conduction weakens strongly below about 10 nm; a specific critical thickness is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3g
- **Would settle it:** More thicknesses below 15 nm with replicate films and a stated model.
- **Summary:** The data are not linear; reasonable fits give intercepts from about 4.8 to 8.5 nm.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
