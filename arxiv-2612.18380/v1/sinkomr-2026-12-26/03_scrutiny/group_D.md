# Phase 3: Group D: DFT calculations

### D-01: AFM ground state

**Claim (verbatim).** "For all structures investigated, the AFM conﬁguration (corresponding to a +-+- spin arrangement) was found to have the lowest enthalpy" (p. 9)

**Internal evidence.** Asserted; no energies in text or SI (P-2). Which AFM orderings were tried is not stated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Table of FM, AFM and NM enthalpies.
- **Summary:** No magnetic-configuration energies are given.

### D-02: Cutoff convergence

**Check.** Fig. S1: differences change by about 0.1 meV and 0.01 GPa between 540 and 700 eV. k-point convergence is not shown (a note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Summary:** Energy and pressure differences are flat from 540 eV.

### D-03: β′ and γ near degenerate

**Check.** Interpolating the colour-traced curves between 0.05 and 1 GPa gives a few meV at 0.3–0.4 GPa, growing to about 70 meV at 2 GPa.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Read from Fig. 4 the difference is about 5 meV at 0.3–0.4 GPa.

### D-04: β′ below γ

**Check.** Fig. 4: β′ − γ = −27 meV at 1 GPa and −70 meV at 2 GPa. The crossing itself is within reading error. The β′ curve is the one whose slope disagrees with the β′ volumes (D-05), so the size of this difference is uncertain; the γ volumes needed for a direct test are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The plotted β′ curve lies below γ above a few tenths of a GPa.

### D-05: γ′ overtakes β′ at 4.2 GPa

**Claim (verbatim).** "γ′-Cu2V2O7 becomes energetically more favorable than β′-Cu2V2O7 above 4.2 GPa, supporting the pressure-induced phase transition observed at 3.3 GPa" (p. 20)

**Internal evidence.** At fixed T = 0, d(H_γ′ − H_β′)/dP = V_γ′ − V_β′. Colour-traced Fig. 4: difference +47 meV at 2 GPa, +4 meV at 4 GPa, slope −21 meV/GPa = −3.4 Å³ per formula unit. The calculated lines of Fig. 7 at 3 GPa give 119.0 − 127.3 = −8.3 Å³ (−52 meV/GPa); Table 3 EoS give −0.095 eV from 2 to 4 GPa against −0.043 eV plotted. Reading error is about 5 meV.

**Alternatives.** The enthalpies may come from a different fit or data set than the volumes; the paper does not give E(V) points. Checked the same way against β between 2 and 4 GPa, the plotted γ′ and γ″ slopes (−22.5, −24.6 Å³) are close to the Table 3 EoS volume differences (−20.9, −23.3 Å³), while the β′ slope (−19.1 Å³) is not (−13.3 Å³), so the β′ curve or the β′ EoS is the likely source.

**Strongest reading.** DFT places a β′→γ′ crossover at a few GPa; the value 4.2 GPa is not secured until Fig. 4 and the volumes agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 7; Table 3
- **Would settle it:** Publish E(V), P(V) points and recompute H(P).
- **Summary:** Fig. 4 slopes imply a volume difference about half that of the paper’s own calculated volumes.

### D-06: γ″ at 8 GPa

**Check.** From 2 to 4 GPa the Table 3 EoS give −31 meV for γ″−γ′, Fig. 4 −26 meV. The slope is small, so the crossing pressure is very sensitive (a few meV shift it by about 0.5 GPa).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Table 3
- **Summary:** The plotted crossover is near 8 GPa and the γ″−γ′ slope is roughly consistent with the volumes.

### D-07: Small enthalpy differences

**Claim (verbatim).** "the competing polymorphs have small enthalpy differences, helping to explain the complex pressure-induced polymorphism" (Abstract)

**Internal evidence.** Near 4 and 8 GPa the competing pairs differ by tens of meV per formula unit (about kT at 300 K is 26 meV). γ is far higher at high pressure, but it is not one of the observed phases.

**Alternatives.** Kinetics, not treated by 0 K enthalpies.

**Strongest reading.** As written, as a qualitative statement; the exact crossovers carry the caveat of D-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** β′, γ′ and γ″ lie within tens of meV near their crossovers.

### D-08: EoS agree closely with DFT

**Claim (verbatim).** "Experimental equations of state agree closely with ab initio calculations" (Abstract)

**Internal evidence.** V0 within 2.1 %. B0: β 64.7 vs 53.9 (±50 % real uncertainty); β′ 87.1 vs about 104 from the data; γ′, γ″ compatible only within wide experimental ranges. The near-exact match of B0 and B0′ in Table 3 is not reproduced by the β′ data.

**Strongest reading.** Calculation and experiment agree on volumes to about 2 % and on moduli to about 20 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; Table S2
- **Would settle it:** Refit the experimental data with stated constraints.
- **Summary:** Volumes agree to 2 %, but β and refit β′ moduli differ by about 20 %.

### D-09: β′ mechanically stable

**Check.** Smallest eigenvalues 35.0 GPa (1.8 GPa) and 20.8 GPa (5.4 GPa) (P-17). The SI labels this table S4, the text S5. The Reuss moduli (111, 131 GPa) are about 20 % above the DFT EoS values B(P) (94, 107), a note on DFT internal consistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI elastic constants; C-013
- **Summary:** Both stiffness matrices are positive definite on recomputation.

### D-10: β′ dynamically stable

**Check.** No branch goes below zero in Fig. S3; the plotted axis starts at zero, so negative values would have to extend it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3
- **Summary:** Fig. S3 shows no imaginary branches at 3 and 5.4 GPa.

### D-11: Transition not from instability

**Check.** D-09 and D-10 rule out soft modes in the 0 K harmonic description; the enthalpy preference is qualitatively supported (D-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; SI elastic constants; Fig. 4
- **Summary:** β′ remains stable at 5.4 GPa while γ′ has lower enthalpy.

### D-12: Bond distances reproduced

**Check.** Largest differences: β long Cu–O 0.039 Å, γ″ Cu–O about 0.04 Å.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 2
- **Summary:** Table 2 differences are mostly under 0.04 Å.

## Group D summary

- Verdicts: 9 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
