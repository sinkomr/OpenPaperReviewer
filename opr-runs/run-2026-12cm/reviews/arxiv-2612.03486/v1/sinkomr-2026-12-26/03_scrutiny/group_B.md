# Phase 3: Group B: Specimens and reference toughness

### B-01: PDMS gauge height

**Claim (verbatim).** "The initial gauge height 𝐻, defined as the clear distance between the grips before loading, was 4 𝑚𝑚 for Ecoflex 00-30 and Mold Star 16 Fast and 5 𝑚𝑚 for Sylgard 184 PDMS." (p. 7)

**Internal evidence.** In Fig. S1 the PDMS critical point is at δ = 1.40 ± 0.03 mm and λ = 1.35 ± 0.01, so H = δ/(λ - 1) = 4.0 ± 0.15 mm. The pristine curve end (δ = 2.0 mm, λ = 1.50) gives 4.0 mm and the notched ends (δ ≈ 4.2 mm, λ ≈ 2.05) give 4.0 mm. The same reading gives 4.0 mm for Ecoflex (10.67 mm, 3.67) and Mold Star (8.8 mm, 3.22), matching the text there. With H = 5 mm, δc = 1.40 mm would mean λc = 1.28.

**Literature.** Not applicable.

**Alternatives.** (a) H was 4 mm and the text is wrong. (b) H was 5 mm and the PDMS displacement axis of Fig. S1 is compressed by 4/5. (c) The stretch axis was computed with a different H from the one in the text. The paper does not allow a choice.

**Standard practice.** Dimensions in text and plots should agree (P-9).

**Strongest reading.** H for Ecoflex and Mold Star is consistent with the plots; for PDMS the text and figure cannot both be right. The paper's conclusions are relative deviations (Fig. 3, p. 8), which a common factor in H leaves unchanged, so a correction leaves them standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1 (PDMS row); paper: p. 7
- **Would settle it:** The raw PDMS force-displacement files and the measured grip separation.
- **Summary:** The PDMS panels of Fig. S1 imply H = 4.0 mm, not 5 mm.

### B-02: Reference toughness of Ecoflex and Mold Star

**Claim (verbatim).** "The reference means are 0.680, 3.275" (Fig. 3 caption, p. 8)

**Internal evidence.** Method (0) is ∫ S dδ up to δc. Digitised pristine curves give 0.73 kJ/m² (Ecoflex, δc = 10.67 mm, a = 10) against 0.720 implied by Fig. 3 (0.68 × 1.06), and 3.24 kJ/m² (Mold Star, 8.8 mm) against 3.24 (3.275 × 0.99). Digitisation uncertainty about ±3 %.

**Literature.** Not applicable.

**Alternatives.** Peak-picking and specimen scatter would move both values.

**Standard practice.** Specimen numbers and the meaning of the error bars are not given (P-11); the quoted SD is over three notch lengths, not over replicates.

**Strongest reading.** The values follow from the plotted curves; their uncertainty is not established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; paper: Fig. S1
- **Summary:** Integrating the plotted pristine curves reproduces both values.

### B-03: Reference toughness of PDMS

**Claim (verbatim).** "and 0.265 kJ/m², respectively." (Fig. 3 caption, p. 8)

**Internal evidence.** Method (0) is ∫ S dδ, which does not depend on H or λ. Over the PDMS pristine curve of Fig. S1 to δc = 1.40 mm it gives 0.21 ± 0.01 kJ/m²; the rectangle 1.40 mm × 250 kPa = 0.35 is an upper bound and the triangle 0.175 a lower bound for this concave-then-rising curve. Fig. 3 puts the a = 10 reference at 0.265 × 0.99 = 0.262, higher by 1.25 ± 0.06. The notched curve gives 0.20 against 0.245 implied for method (1). Eq. (18) with μ = 284.5 kPa and λc = 1.35 gives 0.205 kJ/m² for H = 4 mm and 0.256 for H = 5 mm, so the reported values follow H = 5 mm and the plotted curve follows H = 4 mm. The same integration reproduces the Ecoflex and Mold Star values (B-02).

**Literature.** Not applicable.

**Alternatives.** If the displacement axis of Fig. S1 is wrong and H = 5 mm, 0.265 stands and the figure must change. If H = 4 mm, all PDMS toughness values are 25 % high. The relative deviations in Fig. 3 and the 11.9 % in Table S1 are ratios in which a common factor H cancels.

**Standard practice.** Reported values should follow from the shown data (P-10).

**Strongest reading.** The PDMS relative comparisons survive: Eq. (19) with H = 4 mm, S'c = 224 kPa and λc = 1.35 gives 0.18 kJ/m², about 14 % below 0.21, as Fig. 3 plots. The absolute PDMS toughness is uncertain by a factor 1.25. No conclusion rests on the absolute value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1 (PDMS row); paper: Fig. 3
- **Would settle it:** Recompute all PDMS toughness values from the raw files with a verified H, and correct the text or Fig. S1.
- **Summary:** The plotted PDMS pristine curve integrates to about 0.21 kJ/m², not 0.265.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
