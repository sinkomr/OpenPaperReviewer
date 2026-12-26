# Group D: Bond stiffness and bond Grüneisen parameters

### D-01: DAC against ambient value

**Check.** 201(5) against 195(2) differs by 6 K, 1.1 combined standard errors; σ² = 0.0081 Å² at 2.1 GPa matches θ = 201 K by the Einstein formula.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Within about 1.1 standard errors.

### D-02: α bonds soften above 6 GPa

**Claim (verbatim).** "in α-Zr, the bonds soften above ≈6 GPa" (Abstract; Sec. III D, IV, V)

**Internal evidence.** σ² grows from 0.0079 (5.8 GPa) to 0.0094 and 0.0113 Å². The paper converts each value to an Einstein temperature, which assigns all of σ² to vibration. It also says the distribution is non-Gaussian at these pressures and proposes "nanoscale regions" displaced along the transformation path, which is static or quasi-static disorder. Both readings cannot be applied to the same σ² without separating them.

**Literature.** Fornasini and Grisenti single out the vibrational part of the Debye-Waller factor by its temperature dependence [C-008]; run 2 is at 295 K only. Independent support for some real softening: the α-phase zone-centre transverse optical Raman mode softens with pressure [C-004], which the paper does not cite.

**Alternatives.** (i) Static disorder from the incipient transition, or from non-hydrostatic stress: not separated. (ii) Coexisting ω or gradient: not excluded (A-04). (iii) Real phonon softening: supported by [C-004] for one optical mode.

**Standard practice.** Temperature dependence at pressure, or a decompression point, is the usual test (P-8). Calculation: keeping θ on a Slater γ = 1.3 path from 201 K gives θ = 228 K and σ² = 0.0063 at 13.8 GPa, so the excess to explain is 0.0049 Å², however it is shared. (P-8, P-9)

**Strongest reading.** The first-shell disorder of α-Zr increases above about 6 GPa; how much is dynamic is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III C-D, IV; C-008; C-004
- **Would settle it:** σ²(T) at two or more temperatures at about 10-14 GPa, to separate the static offset from the slope.
- **Summary:** σ² rises, but one temperature cannot tell softening from static disorder, which the paper itself invokes.

### D-03: negative α bond Grüneisen

**Claim (verbatim).** "The resulting bond Grüneisen parameter is negative, γE = −1.9(6) (2.1–13.8 GPa), whereas the thermodynamic (Slater) estimate from the EOS is +1.3." (Sec. III D, p. 3)

**Internal evidence.** Calculation: a weighted fit of ln θE against ln V to the plotted points gives γ = -1.89 ± 0.37 (χ² = 5.8 for 2 degrees of freedom), matching -1.9(6). Without the 13.8 GPa point γ = -1.3 ± 0.5; the 2.1-5.8 GPa pair alone gives +0.45. The paper's own text says θE is constant to 6 GPa and then falls.

**Literature.** The Slater value depends on the EOS of [4], which was not opened beyond its abstract [C-001].

**Alternatives.** Static disorder (D-02).

**Standard practice.** The number is an effective exponent of σ², not a mode Grüneisen parameter (P-8). (P-2, P-8)

**Strongest reading.** The effective θE falls between 6 and 13.8 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** As D-02; quote γ for 6-13.8 GPa separately and only after removing static disorder.
- **Summary:** A single slope over two regimes that leans on the non-Gaussian 13.8 GPa point and includes any static disorder.

### D-04: ω stiffness pressure independent

**Claim (verbatim).** "in ω-Zr, the bond Einstein temperature is nearly pressure independent [γE = -0.6(7)], far below the thermodynamic Grüneisen parameter" (Abstract; Sec. III D)

**Internal evidence.** The plotted values 202 to 194 K give γ = -0.59 ± 0.66, matching. The ratio method agrees in sign (D-07). The flat effective θE is established, and Sec. II defines θE as effective; but Sec. III D and V go on to say the bonds do not stiffen and have a pressure-independent stiffness.

**Literature.** Slater γ = 2.1 (K0' = 4.45 gives K'/2 - 1/6 = 2.06) is a volume average of all modes under a model; it is not the expected value for one shell's MSRD. K0' was not checked against [4].

**Alternatives.** (i) Calculation: Slater stiffening would take θ from 202 to 230 K and σ² from 0.0080 to 0.0062 at 31.6 GPa; 0.0087 is measured, so a growth of static disorder of 0.0025 Å² would hide normal stiffening entirely. (ii) The ω first shell holds three or more distances (about 2.7-3.1 Å) fitted with a common σ² and fixed c/a; a pressure-dependent splitting would add to σ². Neither is tested.

**Standard practice.** Temperature dependence in ω at two pressures (P-8). (P-8)

**Strongest reading.** The first-shell σ² of ω-Zr does not decrease from 20.4 to 31.6 GPa.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; C-008
- **Would settle it:** σ²(T) in ω at two pressures, or a fit with c/a and the split distances free.
- **Summary:** The effective θE is flat; that the bonds do not stiffen assumes static disorder does not change.

### D-05: β first shell stiffens

**Claim (verbatim).** "in β-Zr, the bonds stiffen strongly [γE = 1.8(7) for the 8 nearest" (Abstract; Sec. III D)

**Internal evidence.** σ² falls from 0.0076 to 0.0060 Å²; refit gives 1.85 ± 0.69, 2.7 standard errors from zero.

**Literature.** Consistent with the known anharmonic bcc phase [C-005].

**Alternatives.** Annealing of static disorder after the transition would also lower σ²; not tested, and it is a note here because the direction and size agree with a normal solid.

**Standard practice.** P-8 applies; the value is an effective one. (P-8)

**Strongest reading.** The effective first-shell θE rises in β with γ near 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b
- **Summary:** σ² falls steadily; a refit of the plotted points gives γ = 1.85 ± 0.69.

### D-06: β second shell γ ≈ 3.5

**Claim (verbatim).** "and ≈3.5 for the 6 next-nearest neighbors]" (Abstract; Sec. III C-D, V)

**Internal evidence.** Calculation: γ ≈ ½ ln(0.0129/0.0084)/ln(17.35/16.30) = 3.4 in the classical limit. The plotted errors, ±0.0022 and about ±0.0011, give ±1.7. A weighted fit of all four β points (σ² 0.0129, 0.0104, 0.0090, 0.0084 converted to θE; volumes 17.33, 16.99, 16.61, 16.29 Å³) gives γ = 3.3 ± 1.6. The difference from the first shell is 1.6 ± 1.9, under one standard error if independent. The text says it "decreases even faster" and the conclusions that the second shell "stiffens rapidly".

**Literature.** Not applicable.

**Authors' best reply.** σ² of the second shell falls three times as far in absolute terms (0.0045 against 0.0016 Å²) and "≈" marks an approximate value. The difference of the two falls, 0.0029 ± 0.0025 Å², is itself only about one standard error from the plotted errors.

**Alternatives.** Correlation between the two β shells in one fit (8 + 6 neighbours close in R) could move both.

**Standard practice.** P-2: state the uncertainty; correlated errors along pressure could tighten it, which is not shown. (P-2)

**Strongest reading.** The second shell has a larger σ² than the first and it falls with pressure; that it stiffens faster is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** γ with its uncertainty, from the fit covariance or a joint fit of θE(V) to both shells.
- **Summary:** No uncertainty given; the plotted errors make it about 3.4 ± 1.7, not distinguishable from 1.8 ± 0.7.

### D-07: ratio-method ω trend

**Check.** The fitted σ² change in Fig. 4a is about +0.0007 Å², matching. It is the same data analysed a second way, so it checks the fitting, not static disorder.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III D
- **Summary:** Matches the fitted change of +0.7e-3; only two standard errors from zero.

### D-08: fit variants agree

**Check.** Fig. 4a filled and open symbols agree within errors at all other points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Filled and open symbols overlap elsewhere.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-06
- Registry changes made in this phase: none
