# Phase 3: Group D, Effective-pressure terms

### D-01: Effective pressure from lateral clamping

**Claim (verbatim).** "Its volume is therefore smaller by 2δ − χδ = (2 − χ) δ, which corresponds to an effective pressure Peff = B (2 − χ) δ" (p. 4, Eq. (7))

**Internal evidence.** With χ = 2c12/c11 = 0.95 and B = 186 GPa, c11 = 286 GPa and c12 = 136 GPa. In-plane stress of a film held δ short with a free surface is (c11 + c12 − 2c12²/c11)δ = 293δ GPa; its mean over three axes is 195δ GPa = B(2 − χ)δ. For the isotropic transformation strain of FeRh the Clapeyron work is this mean stress times ∆V.

**Literature.** Consistent with the treatment of laterally clamped films in ref [19] [C-005].

**Alternatives.** None relevant to the algebra.

**Standard practice.** P-17.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Elasticity gives the same mean stress from the biaxial modulus.

### D-02: Added tetragonality

**Check.** c/a − 1 changes by δ + χδ to first order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** c/a − 1 changes by δ + χδ to first order.

### D-03: Pressure coefficient

**Claim (verbatim).** "raises the transition temperature Ttr by ∂Ttr /∂P ≈ 40 K GPa−1 [35]" (p. 1)

**Internal evidence.** Used in Eqs. (6) and (8).

**Literature.** Vinokurova et al. report dTk/dp = 4.4 to 5 K/kbar, that is 44–50 K/GPa (abstract) [C-006].

**Alternatives.** The full text may give 40 K/GPa for a particular composition; it was not accessible.

**Standard practice.** P-27.

**Strongest reading.** About 40–50 K/GPa. With 47 K/GPa the volume terms rise by about 18 % (bare 10 mJ/cm²: 12.8 to 15 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** State the value and composition taken from the source, or use its range with an uncertainty.
- **Summary:** The cited source reports 44–50 K/GPa.

### D-04: Shape coefficient

**Claim (verbatim).** "For FeRh, we use b ≈ 4.9 K %−2 as obtained from electric-field-induced substrate strain [23, 24] after subtracting the volume term." (p. 4)

**Internal evidence.** The paper does not show the arithmetic.

**Literature.** Liu et al. (arXiv read) report onset 352 to 376 K under 2 kV/cm, c/a from 1.0122 to 1.0195 and volume −0.17 % [C-007]. Volume term: 40 K/GPa × 186 GPa × 0.0017 = 12.6 K; remainder 11.4 K; b = 11.4/(1.95² − 1.22²) = 4.9 K/%². Ref [23] could not be opened [C-008].

**Alternatives.** The inputs are one field step from resistivity and diffraction at different temperatures, so b has a large, unstated uncertainty. The shape term is at most 1.9 K.

**Standard practice.** P-17.

**Strongest reading.** As written, as an order-of-magnitude coefficient.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The value follows from the numbers in ref [24] with the paper's B and ∂Ttr/∂P.

### D-06: No free parameter in the fluence-dependent part

**Claim (verbatim).** "its fluence-dependent part follows from the transient strain measured by UXRD and known material constants without any free parameter" (p. 2)

**Internal evidence.** δ ≈ α_MgO ∆T is the in-plane strain the substrate would have had; UXRD measures out-of-plane d, so δ is inferred. ∆T at the transition depends on Qtr (B-04), which was taken from these data. Volume terms recomputed from the low-T steps of Fig. 2 (no latent heat; α_AFM = 9.7e-6, α_MgO ≈ 1.05e-5 /K) are 15–32 % above Table I for the bare film and within about 11 % for the capped film, as expected if the bare ∆T is reduced by latent heat. The paper does not say which ∆T it used. Changing Qtr from 2.3e8 to 6.2e7 J/m³ at mid-transition adds about 20 K (bare) and 6 K (capped) to ∆T, hence only about 2 K and under 1 K to volume plus shape.

**Literature.** The ∂Ttr/∂P value has its own spread (D-03).

**Alternatives.** None.

**Standard practice.** P-3, P-22.

**Strongest reading.** No parameter is adjusted to ∆Ttr: the fluence-dependent terms use constants and a ∆T calibrated by the measured expansion, with one Qtr for all datasets (p. 3; p. 5, "remain free of adjustable parameters"). The dependence on Qtr is too small to change that conclusion; the Qtr value itself is judged under B-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, p. 5; Table I
- **Would settle it:** Table of δ per case with its derivation from the measured d, evaluated with an independently measured latent heat, and uncertainties.
- **Summary:** No parameter is adjusted to ∆Ttr; the inferred strain depends on the fitted latent heat, but only by about 2 K in the terms.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
