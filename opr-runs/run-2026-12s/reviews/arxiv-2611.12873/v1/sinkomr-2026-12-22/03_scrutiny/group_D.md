# Scrutiny: Group D, Magnetic field and phase II

### D-01: magnetostriction signatures

**Check.** Fig. 3 shows kinks near 2 T and hysteretic steps between about 6 and 9 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Both features are visible in all four panels.

### D-02: distortion present in field

**Claim (verbatim).** "So, we can state that the orthorhombic distortion is present in phase I also in magnetic field." (p. 5)

**Internal evidence.** Fig. 4a: [100] and [010] turn up and [1-10] and [110] turn down below T0. The [110] curve is at 3 T, and T0 ranges from about 0.43 to 0.53 K across the four curves. The field also lies along each measured direction, so the four runs are not the same thermodynamic state.

**Literature.** The T0 spread fits the direction-dependent field effect in ref. 32 [C-004] (T0 falls along [100], rises along [110]); the paper does not say this.

**Alternatives.** Field-direction dependence of the magnetostrictive state contributes to the difference.

**Standard practice.** A rotated-sample or transverse measurement at fixed field direction.

**Strongest reading.** The opposite-sign pattern persists in 2-3 T longitudinal runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-004
- **Would settle it:** Measure both directions at one fixed field direction and value.
- **Summary:** The sign pattern persists at 2 T, but one direction was measured at 3 T and the zero-field caveats carry over.

### D-03: expansion below T1

**Check.** Fig. 4b shows each 10 T curve rising on cooling below its minimum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** All curves rise on cooling below their minima.

### D-04: B2g in phase II open

**Check.** At 10 T [1-10] and [110] differ strongly while [100] and [010] are close (Figs. 4b, S1). The statement only leaves the question open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Stated as an open possibility, consistent with the [110]/[1-10] difference.

### D-05: Ehrenfest dT1/dp

**Claim (verbatim).** "we obtain dT1 /dP = −0.5 ± 0.1 K/GPa" (p. 5; SM II)

**Internal evidence.** SM: βp = α001 + α100 + α010 and βd = α001 + α110 + α1-10, with αx longitudinal and field along x (p. 5, H ∥ ∆L). At fixed field H ∥ [100] the volume coefficient is α100 (H ∥ L) + α010 measured with H perpendicular to L + α001 (H perpendicular). The sum used counts the parallel response twice and omits the transverse one. α001 is taken with field along [110], so βp also mixes field axes. Arithmetic (calculation, molar volume 5.4e-5 m3/mol recalled): Vm T Δβ/ΔC = 5.4e-5 × 0.85 × 4.76e-6 / 0.43 = 5.1e-10 K/Pa for βp, and 5.1e-10 for βd with 0.98 K and 4.15e-6, so the arithmetic reproduces. ΔC at 10 T is interpolated from -0.40 and -0.46, both measured with H along [110] (Fig. S2c) and used for βp ([100] field) as well.

**Literature.** α001 comes from a thesis not available here.

**Alternatives.** The agreement of the two estimates does not test the construction, since both use it. The size of the error depends on the unmeasured transverse coefficients.

**Standard practice.** Measure α along the two in-plane directions perpendicular to the field (P-14), and state how ±0.1 was obtained.

**Strongest reading.** The longitudinal data indicate that T1 falls under pressure only if the unmeasured transverse terms do not reverse the sign of Δβ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM II, Fig. S2a; p. 5
- **Would settle it:** Transverse dilatometry at H ∥ [100] (L ∥ [010]).
- **Summary:** The volume coefficient adds two longitudinal measurements with different field directions, which is not the volume expansion at any one field.

### D-06: measured dT1/dp

**Claim (verbatim).** "We found that T1 is suppressed by hydrostatic pressure at a rate more than twice that calculated, dT1 /dp = −1.25 ± 0.2 K/GPa." (SM II)

**Internal evidence.** Fig. S2d has two points: 1.2±0.1 K at 0 GPa and 0.95±0.1 K at 0.2 GPa. Slope = -0.25 K / 0.2 GPa = -1.25 K/GPa; propagated uncertainty = sqrt(0.1² + 0.1²)/0.2 = 0.7 K/GPa if the bars are independent. The 0.5 GPa point is excluded as too broad. The calculation is at 10 T and the resistivity at 18 T, on crystals of unknown in-plane orientation. The panel label reads -1.2 ± 0.2.

**Literature.** None needed.

**Alternatives.** Orientation differences between pressure loadings.

**Standard practice.** At least three pressures and matched field (P-3).

**Strongest reading.** T1 probably decreases with pressure at 18 T; the rate is poorly constrained and "more than twice" is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2d
- **Would settle it:** Add intermediate pressures, on an oriented crystal.
- **Summary:** The slope rests on two points with ±0.1 K bars, which gives about ±0.7 K/GPa; the figure also labels -1.2.

### D-07: qualitative agreement for phase II

**Claim (verbatim).** "there is a qualitative agreement between the experiment and the calculation" (SM II)

**Internal evidence.** Both numbers are negative, but the calculated sign depends on D-05 and the measurement is at 18 T rather than 10 T.

**Literature.** None needed.

**Alternatives.** Sign agreement by chance.

**Standard practice.** Compare at the same field with a proper volume coefficient.

**Strongest reading.** Both estimates have the same sign.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: SM II
- **Would settle it:** Transverse data at one field, matched by pressure data.
- **Summary:** The compared values are at different fields and one is built from an incomplete volume coefficient.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
