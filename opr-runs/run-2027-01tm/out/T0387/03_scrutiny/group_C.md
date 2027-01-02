# Phase 3: Group C, Heat capacity

### C-01: Bulk specific-heat anomaly

**Check.** The jump is far outside the error bars and absent in the 0.1 T inset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A large jump that disappears at 0.1 T.

### C-02: Sommerfeld coefficient

**Claim (verbatim).** "the following values were obtained: γn = 2.76 ± 0.51 mJ/mol K2 , β3 = 0.99 ± 0.15 mJ/mol K4" (Sec. V, p. 4; Table I)

**Internal evidence.** The normal-state line in Fig. 3c passes 4.2 mJ/mol K at 1.23 K and 6.8 at 2.0 K: slope 3.4, through the origin. Integrating Cel/T of the superconducting-state curve to 1.21 K gives Sel = 4.1 mJ/mol K, so entropy balance gives γn = 3.4; 2.76×1.21 = 3.33 is 18% below that entropy. The plotted s-wave curve also peaks where an α-model with Δ0/kBTc = 1.68 normalized to γ ≈ 3.4 would (about 9.5; with 2.76 it would be 7.7). The 0.1 T inset, total C, follows 2.76T + 0.99T³ + 0.006T⁵ closely from 1.2 to 2 K (13.5 at 2 K), and lies between the two values of γ at lower T. Table I gives 2.67(51).

**Literature.** No outside source needed.

**Alternatives.** A different phonon subtraction in the main panel, or a residual addendum, could explain it; the paper states neither. The quoted uncertainty (±0.51) reaches 3.27, so the figure's 3.4 is only about 1.3 standard errors from the quoted value.

**Standard practice.** Entropy balance is the standard check (P-12).

**Strongest reading.** γn is between about 2.8 and 3.4 mJ/mol K²: the inset above 1.2 K supports the lower value, the main panel and entropy balance the upper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 4, Table I
- **Would settle it:** Show C/T vs T² with the fit and the subtraction used for Fig. 3c; report Sel(Tc)/Tc.
- **Summary:** Within its wide error bar, but the main panel and entropy balance need about 3.4 mJ/mol K² while the in-field inset follows 2.76.

### C-03: Debye temperature and coupling

**Check.** θD = (12π⁴RN/5β3)^⅓ = 158 K and the McMillan expression with µ* = 0.13, Tc = 1.2 K give 0.524. Five digits are not meaningful.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes to 0.52; weak coupling holds across plausible inputs.

### C-04: Specific-heat jump

**Claim (verbatim).** "The value of the specific heat jump for the sample around the superconducting transition, ∆Cel /γn TC = 1.12 ± 0.07, is lower than the BCS value of 1.43." (Sec. V, pp. 4-5)

**Internal evidence.** Fig. 3c: fitted curve peak 9.5 and highest datum 9.3 ± 0.5 at 1.21 K; normal line 4.17. ΔC/γTc = 1.22-1.28 against that line. With γn = 2.76 it is 1.57 (keeping the plotted normal value) to 1.8 (using γnTc = 3.34). The plotted fit with Δ0/kBTc = 1.68 implies about 1.28 in the α-model. No combination of the stated inputs gives 1.12.

**Literature.** Text's BCS value 1.43 is standard.

**Alternatives.** Transition broadening and an entropy-conserving construction shift the ratio by far less than these gaps.

**Standard practice.** P-9, P-12.

**Strongest reading.** The jump is modestly below BCS, about 1.25, if γ ≈ 3.4; the statement that it is below 1.43 then stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 4
- **Would settle it:** Tabulate ΔCel, Tc and γn used.
- **Summary:** Fig. 3c gives about 1.25 against its own normal line, and 1.6-1.8 with the quoted γn; the quoted 1.12 does not follow.

### C-05: Gap from specific heat

**Claim (verbatim).** "The solid black curve in Fig. 3 (c) shows a fit of the data to this model, with a superconducting gap value of ∆0 /kB TC = 1.68 ± 0.08, consistent with the BCS value of 1.73." (Sec. V, p. 5; Fig. 3c)

**Internal evidence.** The curve follows the data from about 0.2 K to Tc; Cel is vanishingly small below 0.25 K apart from a small upturn. The BCS weak-coupling value is 1.76 (as Sec. VII says), not 1.73; 1.68 is within one uncertainty of it. Normalization by γn enters the fit, so the value inherits C-02.

**Literature.** No outside source needed.

**Alternatives.** Two gaps or mild anisotropy could fit comparably; not tested.

**Standard practice.** P-2: the normalization used is not stated.

**Strongest reading.** The electronic specific heat is consistent with a fully gapped state with a gap near the weak-coupling value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The single-gap curve follows the data to 0.1 K with exponential suppression.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
