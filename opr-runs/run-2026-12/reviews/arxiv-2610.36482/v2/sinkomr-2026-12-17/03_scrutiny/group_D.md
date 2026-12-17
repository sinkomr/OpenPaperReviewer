# Group D: Derived quantities and estimates

### D-01: Defects have "no impact whatsoever" on superconductivity

**Claim (verbatim).** "imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples Cuxwt%Nb studied in this work" (p. 8)

**Internal evidence.** The conclusion is drawn from Eqs. 4-5: the energy to destroy pairs in one coherence volume, U ≈ n(Δ/E_F)ξ³Δ ≈ 1.0 eV (the inputs give about 2 eV, and about 0.1 eV with ξ = 400 Å, see C-001), is much larger than Δ. That bears on the cost of destroying pairing in a volume, not on whether defects weaken coupling between grains. The paper itself says the grain coupling is "an extrinsic property of the samples" and that their properties "are strongly dependent on the conditions of preparation" (p. 8), that the weak links are the Cu barriers and that disorder in the contacts matters (p. 25), and it attributes the Tc reduction to dissolved Cu (A-08).

**Literature.** C-001 gives ξ0 = 39.9 nm for Nb, against the 1000 Å used in Eq. 5.

**Alternatives.** Not applicable.

**Standard practice.** A conclusion of this scope needs measurements on samples with controlled defect content (P-6, P-13).

**Strongest reading.** Pair-breaking in a full coherence volume is energetically costly; this says nothing about grain boundaries as weak links.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 3, 8, 25; C-001
- **Would settle it:** remove the statement.
- **Summary:** The sentence conflicts with the paper's own description of the weak links and does not follow from Eq. 5.

### D-02: ξ ≈ 1220 Å

**Check.** Eq. 7, ξ·Tc ≈ 1 μm·K, is from Eq. 6 with v_F = 10⁸ cm/s and 2Δ = 3.5 k_BTc; those inputs give 1.39 μm·K, so ξ(8.2 K) = 169 nm, 39 % above the 122 nm quoted. Nb has ξ0 = 39.9(25) nm (C-001, full text), three times smaller than 122 nm; a mean free path shortened by alloying could only lower ξ below the clean-limit ξ0. The paper's own GL coherence length from Hc2, 187.5 Å at 2 K (D-04), is 6.5 times smaller than 1220 Å and the difference is not discussed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Eqs. 6-8, 13
- **Would settle it:** v_F and mean free path for these grains.
- **Summary:** 1220 Å is about three times the accepted ξ0 of Nb and 6.5 times the paper's own GL value.

### D-03: ξ(TcJ) and the difference from pure Nb

**Check.** Eq. 10 gives 1430 Å from Eq. 7, a zero-temperature relation, with the "granular coupling temperature" TcJ = 7.01 K used as if it were a Tc of a superconductor. The text says this is 21 Å "greater than the coherence length from bulk pure Nb"; the value for pure Nb is not stated. Against the 1220 Å of Eq. 8 the difference is 1430 - 1220 = 210 Å; against Eq. 7 with Tc = 9.25 K (1081 Å) it is 349 Å; neither is 21 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 17, Eqs. 8-10
- **Would settle it:** stating the reference ξ and removing the use of TcJ in Eq. 7.
- **Summary:** The difference is 210-349 Å by the paper's own numbers, not 21 Å, and Eq. 7 is not meaningful with TcJ.

### D-04: ξ(2 K) = 187.5 Å

**Check.** The GL relation ξ² = Φ0/(2πHc2) with Hc2 = 15 kOe gives ξ = 148 Å. The printed Eq. 12 carries a temperature factor and the printed result 187.5 Å is not reproduced by it (129 Å with the factor (1 - T/Tc), 170 Å with its inverse). The input Hc2 is B-06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 12-13
- **Would settle it:** the formula actually used.
- **Summary:** A GL estimate of 150 Å is reproducible; 187.5 Å is not.

### D-05: ξJ(2 K) = 1248 Å

**Check.** 1248 Å follows from Φ0/(2πHc2J) with Hc2J = 199.25 Oe (1285 Å) times (1 - (T/Tc)²)^½ ≈ 0.97, a different temperature factor from the one that cannot reproduce 187.5 Å. Hc2J is a feature of a magnetization loop (B-06, B-07) and not a pair-breaking field of a network, so a "coherence length" from it has no definition in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 14, Fig. 13
- **Would settle it:** a model that defines ξJ and the formula behind it.
- **Summary:** A GL relation is applied to a loop feature, with a temperature factor inconsistent with Eq. 13.

### D-06: Differences from pure Nb are "very small"

**Claim (verbatim).** "we will realize that there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (p. 19)

**Internal evidence.** Eq. 18 gives κ(2 K) = 2.858 from λ = 535.9 Å and ξ = 187.5 Å.

**Literature.** Direct muon measurements give λ_L = 29.1(10) nm, ξ0 = 39.9(25) nm and κ = 0.70(5) for clean Nb, at the type-I/type-II boundary (C-001, full text); a reported thermodynamic analysis finds clean Nb type I and driven type II by disorder (C-002, full text). κ = 2.86 is four times that. The reported Hc2 of pure Nb is 3-5 kOe (C-002), against 15 kOe here. These differences are what disorder or alloying would produce, but they are not small, and the paper does not draw the conclusion.

**Alternatives.** Dirty-limit Nb grains (reduced mean free path) would have a large κ; this contradicts the use of clean-Nb parameters (v_F, ξ from Eqs. 6-8) elsewhere.

**Standard practice.** Compare with the accepted values and state the sources (P-24).

**Strongest reading.** The grains have a larger κ and Hc2 than clean Nb, as expected for disordered Nb; this does not support the paper's picture of bulk-Nb-like grains.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 18; C-001; C-002
- **Would settle it:** mean free path of the Nb grains from the normal-state resistivity.
- **Summary:** The paper's own κ is about four times that of clean Nb and its Hc2 three to five times larger.

### D-07: Coupling energies E_J ≈ k_B TcJ

**Claim (verbatim).** "7.31 K ≤ T cJ ( H ) ≤ 7.64 K : For dc magnetic fields 15 Oe ≤ H appl ≤ 150 Oe" (p. 27)

**Internal evidence.** The text takes 7.31-7.64 K as TcJ from M(T) at 15-150 Oe and derives E_J = 1.009-1.055 × 10⁻²² J. Figs. 1-2 label TcJ = 7.01, 6.8, 6.6, 6.5 K at those fields; 7.31 and 7.64 K are the Tc(H) labels of the Cu20wt%Nb χ(T) curves at 5 and 1 Oe (Figs. 6, 3). The same step is used for TcJ^χ = 6.36-6.87 K from the same figures. Setting E_J = k_B T (p. 26) is an assumption and not an estimate of a junction energy: with E_J = Φ0 I_J/2π it gives I_J ≈ 0.3 μA per junction at 7 K, and no I_J is measured. Eq. 30's E_J is compared with nothing.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A coupling energy is taken from a measured Ic (Ambegaokar-Baratoff style) or from the temperature dependence of a critical current (P-4, P-16).

**Strongest reading.** E_J is of the order of k_B × 7 K if one defines it so; the values quoted are tied to the wrong transition and to no measurement of I_J.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1-6, p. 27, Eqs. 32-37
- **Would settle it:** E_J from Ic(T) of a junction pair or of the array.
- **Summary:** The temperatures used contradict Figs. 1-2 and E_J is defined as k_B T, not measured.

### D-08: λ0 = 535 Å

**Check.** Eq. 15 with n_s = 10²² cm⁻³ gives 531 Å (the paper writes 600 Å); the mean with the 470 Å of Table 2 is 535 Å, and Eq. 17 gives 535.9 Å at 2 K, so the arithmetic after Eq. 15 holds. A mean of a free-electron estimate and a table value is not a measurement of λ for these grains, and C-001 gives λ_L = 29.1 nm for clean Nb.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 18-19, Table 2; C-001
- **Would settle it:** a measured λ.
- **Summary:** The averaging arithmetic is right, and Eq. 15 gives 531 Å rather than 600 Å; the value is an estimate, not a measurement.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06, D-07
- Registry changes made in this phase: none
