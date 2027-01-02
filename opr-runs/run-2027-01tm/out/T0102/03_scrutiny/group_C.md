# Phase 3: Group C, Lifshitz–Kosevich parameters

### C-01: Effective masses

**Claim (verbatim).** "we extract effective cyclotron masses from the LK fitting of m∗α = 0.088(4)mo and m∗β = 0.28(1)mo for H ∥ ab, and m∗α = 0.052(1)mo and m∗β = 0.22(2)mo for H ∥ c" (Sec. III, p. 6)

**Internal evidence.** Curves follow the points in Fig. 7. Calculation: with X = 14.69 (m*/m0) T/B, the β (H∥ab) amplitude ratio read as A(4 K)/A(2 K) ≈ 0.31 implies B ≈ 4.5 T, and α similarly 4–5 T, which is a reasonable inverse-field average. The FFT windows and the field used are not given, so the masses cannot be reproduced exactly; m* scales linearly with that field.

**Literature.** An average inverse field over the FFT window is the usual choice [C-004].

**Alternatives.** Beating or window effects on FFT amplitudes; the β (H∥c) signal is weak.

**Standard practice.** State the windows and B (P-15).

**Strongest reading.** Light masses of the stated size, with an unstated systematic from the field choice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Eq. 1
- **Would settle it:** The FFT window and field value for each fit.
- **Summary:** The temperature fits behave as LK with a plausible field; the windows are not stated.

### C-02: Light carriers

**Check.** GdV6Sn6 reports 0.28 m0 among heavier masses [C-014]; the CsV3Sb5 study reports light masses [C-015]. The abstract of [26] gives no mass [C-022].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-014; C-015
- **Summary:** Masses of order 0.1–0.3 m0 are reported in cited kagome metals.

### C-03: Dingle temperatures

**Claim (verbatim).** "we obtained TD = 8.22(4) K and 2.95(7) K for the α and β orbits for H ∥ ab, respectively, and TD = 4.03(1) K for the α orbit for H ∥ c." (Sec. III, p. 6)

**Internal evidence.** The insets show fits to the oscillatory signal at very small size; no Dingle plot, field range or residual is given. Calculation: α TD is 5.41, 6.16 and 8.22 K for S1–S3, a 50 % spread, against quoted uncertainties of 0.02–0.04 K.

**Literature.** Not a literature point.

**Alternatives.** Beating, the field window and the fixed mass all move TD.

**Standard practice.** A Dingle plot with stated range and an uncertainty that includes the mass uncertainty (P-3, P-15).

**Strongest reading.** TD of a few kelvin, larger for α than β at H∥ab.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 7 insets
- **Would settle it:** Dingle plots with field ranges and propagated mass uncertainty.
- **Summary:** The values are fit outputs; the 0.2–2 % uncertainties understate the systematic scatter.

### C-04: Uncertainty propagation

**Claim (verbatim).** "The uncertainties in all parameters listed in Table I were obtained by standard error propagation assuming F , m∗ , and TD are independent variables." (Sec. III, p. 7)

**Internal evidence.** Calculation: vF = ħkF/m*, so its relative uncertainty is at least that of m*. S3 α: m* = 0.088(4) is 4.5 %, giving vF = 3.22 ± 0.15, printed 3.22(2). S1 α: 5.5 %, giving 3.02 ± 0.17, printed 3.02(2); ℓ = ħkF τ/m* then gives 68 ± 4, printed 68.0(4). S3 β (H∥c): kF = 10.45(9) although F = 360.36(6) implies ± 0.001, and vF = 5.43(6) although m* = 0.22(2) implies about ± 0.5. The central values recompute (kF, vF, τ, ℓ, μ) to rounding.

**Literature.** Standard error propagation, as card C-UNCERTAINTY expects.

**Alternatives.** None.

**Standard practice.** Recompute (P-3, P-9).

**Strongest reading.** Central values are reproducible; several uncertainties are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** A recomputed Table I.
- **Summary:** Several tabulated uncertainties cannot follow from their inputs.

### C-05: Anisotropic quantum transport

**Claim (verbatim).** "yields electronic parameters that indicate anisotropic quantum transport properties." (Abstract; Table I)

**Internal evidence.** S3 α: m* 0.088 against 0.052, TD 8.22 against 4.03 K, μ 2960 against 10200 cm²/Vs. The ratio exceeds the sample-to-sample spread in TD (1.5). It rests on one crystal.

**Literature.** Anisotropic mobility from dHvA is reported in other semimetals [C-018].

**Alternatives.** Different FFT and Dingle windows for the two directions; Zeeman or beating effects.

**Standard practice.** A second crystal at H∥c would be good to have (P-11).

**Strongest reading.** The α orbit parameters are anisotropic in S3.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** In S3 the α mass, TD and mobility differ between the two field directions by factors of 1.7–3.5.

### C-06: Mobility enhanced out of plane

**Claim (verbatim).** "with enhanced carrier mobility along the out-of-plane direction." (Sec. IV, p. 10)

**Internal evidence.** The higher value, 10200 cm²/Vs, is for H∥c. Onsager, as stated on p. 4, probes the cross-section perpendicular to the field: for H∥c the carriers move in the ab plane. The H∥ab orbit is the one with a c-axis velocity component. So Table I indicates higher quantum mobility for in-plane motion, the reverse of the sentence read literally.

**Defence.** The paper names directions by field orientation: the Table I caption reads “magnetic fields applied along the in-plane and out-of-plane directions”, and Sec. III (p. 7) gives the mobility as larger for H∥c. Read that way the numbers are right; only “mobility along” the direction is wrong.

**Literature.** An alloy study reports easier current flow perpendicular to c in this family [C-002].

**Alternatives.** The field-direction reading above.

**Standard practice.** Not a measurement gap.

**Strongest reading.** Quantum mobility is about 3.5 times higher for H out of plane (H∥c), an orbit lying in the ab plane.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I and caption; Sec. III, pp. 5 and 7
- **Would settle it:** Correct the direction; resistivity along a and c would test transport directly.
- **Summary:** Mobility is higher for field out of plane; the carriers concerned move in the ab plane, not along c.

### C-07: Mobility ratio

**Check.** The tabulated values give 3.45 for S3 α.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** 10200/2960 = 3.45.

### C-08: Anisotropic transport in other materials

**Claim (verbatim).** "Such anisotropic transport is characteristic of layered materials and has been reported in kagome systems such as Fe3 Sn [68] and FeGe [69]" (Sec. III, p. 7)

**Internal evidence.** The sentence supports the paper’s reading of its α anisotropy.

**Literature.** Abstracts: Fe3Sn reports resistivity anisotropy with lower resistivity out of plane, tied to magnetism [C-016]; FeGe reports anisotropic resistivity and Hall effect [C-017]; ZrSiS reports anisotropic dHvA mobility [C-018].

**Alternatives.** Anisotropy in the kagome references arises from magnetic mechanisms.

**Standard practice.** Cite like with like.

**Strongest reading.** Anisotropic transport occurs in these materials; only ZrSiS is a comparable quantum-oscillation quantity (abstract level).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-016; C-017; C-018
- **Would settle it:** Restrict the comparison to quantum-oscillation mobilities.
- **Summary:** The kagome references report resistivity and Hall anisotropy of magnets, not orbit mobilities.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
