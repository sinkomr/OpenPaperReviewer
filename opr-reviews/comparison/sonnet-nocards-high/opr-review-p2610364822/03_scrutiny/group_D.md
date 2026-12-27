# Group D: Length scales: coherence lengths, penetration depth, kappa

### D-01: Coherence length 122 nm from Tc

**Claim (verbatim).** "ξ Cuxwt %Nb × 8.2 K ≈ 1 μm → ξ Cuxwt %Nb ≈ 0.122 μm=122 nm" (Sec. II.II, p. 17, Eqs. 6-8)

**Internal evidence.** Eq. 6 is printed with Planck's h, not hbar. With hbar, vF = 1e8 cm/s and 2 Delta = 3.5 kB Tc, xi x Tc = hbar vF/(pi x 1.76 kB) = 1.38 um K, so xi(8.2 K) = 168 nm, not 122 nm; the rounding of 1.38 to 1 um K is a 38 % step. The same sample gets xi(2 K) = 18.75 nm from Hc2 in Eq. 13 (D-02), 6.5 times smaller, with no reconciliation. Eqs. 9-10 apply the T = 0 formula with TcJ = 7.01 K as if it were a critical temperature, and call the result 21 A larger than the 'bulk pure Nb' value that is never given (143 nm - 122 nm is 210 A).

**Literature.** C-001 (full text) gives xi0 = 45 nm for pure Nb. Ref. [36] could not be opened (C-015).

**Alternatives.** Not applicable.

**Standard practice.** Constants stated, formula and units checked (P-4, P-16).

**Strongest reading.** A BCS estimate with the paper's vF gives xi0 of order 100-200 nm; the paper's own field-based value is 18.75 nm and the literature value for pure Nb is 45 nm.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6-8 vs Eq. 13 (recomputation); C-001
- **Would settle it:** One coherence length per sample with the inputs and method stated.

### D-02: Coherence length 187.5 A from Hc2

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we haveξ 2(T)=187.5Å" (Sec. II.II, p. 18, Eqs. 12-13)

**Internal evidence.** Eq. 12 as printed is xi^2 = Phi0/(2 pi Hc2) x (1 - T/Tc). With Phi0 = 2.0678e-7 G cm², Hc2 = 15 kOe and T/Tc = 2/8.2 this gives xi = 129 A; without the factor 148 A. Neither is 187.5 A (which corresponds to Hc2 = 9.4 kOe). The result is written as xi^2(T) = 187.5 A, a quantity labelled squared and given the unit of a length. The Ginzburg-Landau relation is xi^2 = Phi0/(2 pi Hc2), with the temperature dependence already inside Hc2(T), so the extra factor (1 - T/Tc) is not part of it.

**Literature.** C-001 gives xi0 = 45 nm for pure Nb.

**Alternatives.** Not applicable.

**Standard practice.** Recompute derived numbers (P-16).

**Strongest reading.** Hc2 = 15 kOe gives xi of about 13-15 nm by the printed relation.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-06
- **Basis:** paper: Eq. 12 (recomputation)
- **Would settle it:** Show the substitution of Eq. 13 with the numbers used.

### D-03: Josephson coherence length 1248 A

**Claim (verbatim).** "Thus, in the region H C 2 ( T =2 K ) we haveξ J ( T =2 K ) =1248 Å" (Sec. II.II, p. 18, Eq. 14)

**Internal evidence.** With Hc2J = 199.25 Oe, Eq. 12 as printed gives xi_J = 1118 A (1285 A without the (1 - T/Tc) factor); 1248 A is neither. The conceptual step is also unexplained: Hc2J is the field where the intergranular response vanishes, and the paper treats it as an upper critical field of a coherence length of the coupled network. Eq. 11 uses the Hc2-type expression Phi0/(2 pi xi^2) for Hc1J.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** Recompute derived numbers (P-16).

**Strongest reading.** An order-of-magnitude length of about 100 nm follows from Hc2J by the printed relation; the stated 1248 A is not reproduced.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Eq. 14 (recomputation)
- **Would settle it:** Show the substitution of Eq. 14 and justify treating Hc2J as a coherence-length field.

### D-04: Ginzburg-Landau parameter 2.858

**Claim (verbatim).** "≈ 2.858" (Sec. II.II, p. 19, Eq. 18)

**Internal evidence.** The division is right (535.94/187.5 = 2.858). Its inputs are D-02 (not reproduced) and D-06 (an average of a crude estimate and a table value); no uncertainty is given. With the recomputed xi = 129 A the ratio would be 4.2. The value is also inconsistent with the paper's own Hc1 and Hc2 (see B-06): kappa = 2.86 with Hc2 = 15 kOe implies Hc1 near 960 Oe and Bc near 3.7 kOe, against Hc1 = 400 Oe and Bc about 2 kOe for Nb (C-001).

**Literature.** C-001: pure Nb has kappa = 0.8.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty carried through (P-4).

**Strongest reading.** The ratio of the two printed lengths is 2.86; the lengths are not reliable.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-02, D-06
- **Basis:** paper: Eqs. 12-18; recomputation
- **Would settle it:** Kappa from independent measured Hc1, Hc2 and Tc with uncertainties.

### D-05: Small differences from pure Nb

**Claim (verbatim).** "we will realize that there are very small differences in the values ofλ ( T ) ξ ( T )and κ ( T )" (Sec. II.II, p. 19)

**Internal evidence.** By the paper's numbers kappa = 2.86 and xi(2 K) = 18.75 nm. C-001 (full text) gives for pure Nb kappa = 0.8 and xi0 = 45 nm: kappa is 3.6 times larger and xi 2.4 times smaller. Only lambda (535 A against the 470 A of the paper's Table 2) is close. 'Very small differences' is contradicted by the two quantities that matter.

**Literature.** C-001. Refs. [36] and [38] were not opened (C-015).

**Alternatives.** The authors may intend the dirty-limit values; not stated.

**Standard practice.** Compare with named values for the same quantity (P-14).

**Strongest reading.** The paper's kappa is 3.6 times that of pure Nb.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 18, Table 2; C-001
- **Would settle it:** A table of kappa, xi and lambda for the sample and for pure Nb with sources.

### D-06: Penetration depth lambda0 = 535 A

**Claim (verbatim).** "So wewill use the mean of these two values: λ 0 =535 Å ." (Sec. II.II, p. 19, Eqs. 15-17)

**Internal evidence.** Eq. 15 with n = 1e22 cm⁻³ gives 532 A with the electron mass 9.109e-28 g and 557 A with the printed 1e-27 g, not the 600 A used; the charge is given in coulomb for a Gaussian formula. The mean of that value and the Table 2 value for Nb (470 A) is not a measurement of the sample. lambda(2 K) = 535 A / sqrt(1 - (2/8.2)^4) = 535.9 A is arithmetically right. The printed '53,594 nm' is a typographic slip for 53.594 nm.

**Literature.** Table 2 values are said to come from refs. [38], [39] (not opened, C-015).

**Alternatives.** Not applicable.

**Standard practice.** Measured lambda or a stated model, with an uncertainty (P-4).

**Strongest reading.** lambda0 of order 50 nm follows from a free-electron estimate; 535 A is not measured.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 15-17, Table 2 (recomputation)
- **Would settle it:** A measured lambda(T) of the sample, for example from low-field chi.

### D-07: Imperfections have no impact

**Claim (verbatim).** "imperfections (or singularities) such as defects, grain boundaries, dislocations and defects on atomic scale have no impact whatsoever on the consistency of superconductivity in the samples" (Sec. II.II, p. 8, Eqs. 4-5)

**Internal evidence.** Eq. 5 gives U = n (Delta/EF) xi^3 Delta = 2 eV with the printed inputs (1e22 cm⁻³, 1 meV, 5 eV, 1000 A), not the 1.0 eV printed; 1.0 eV follows if a factor 1/2 is included. The estimate is the energy to destroy pairing in one coherence volume; it does not say that defects, boundaries or Cu barriers leave phase coherence across the sample unaffected. The paper itself says that the intergranular properties 'are extrinsic and depend on the sample conditions' (Sec. I), that the properties of these samples 'are strongly dependent on the conditions of preparation' (p. 8), that Cu barriers weaken the coupling, and attributes the 1 K Tc depression to dissolved Cu.

**Literature.** No outside source bears on this claim beyond the paper itself.

**Alternatives.** Not applicable.

**Standard practice.** Conclusions consistent with the paper's own premises (P-13).

**Strongest reading.** Single pair-breaking in a coherence volume is energetically costly; the effect of extended defects on coherence is not addressed.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I (intergranular properties extrinsic); Sec. II.II p. 8; Eq. 5
- **Would settle it:** Drop the sentence, or show that Jc and TcJ do not depend on grain boundary or barrier quality.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 3 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
