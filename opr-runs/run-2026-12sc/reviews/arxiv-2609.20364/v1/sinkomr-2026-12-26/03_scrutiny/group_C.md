# Phase 3: Group C, Derived lengths and electronic parameters

### C-01: coherence length and penetration depth

**Claim (verbatim).** "The values of ξGL and λGL for the samples lie in the range of 235-280 nm and 1700-5100 nm, respectively" (p. 5; Table I)

**Internal evidence.** Eq. 7: ξ = [Φ0/(2π HC2)]^½. For x = 0.2, HC2 = 0.429 T: [2.068×10⁻¹⁵ Wb/(2π×0.429 T)]^½ = 2.77×10⁻⁸ m = 27.7 nm, tabulated 277.12 'nm'. For x = 0.4, 0.6, 1.8: 25.9, 23.6, 27.2 nm against 258.77, 235.90, 271.78. Solving Eq. 6 with these ξ and the tabulated HC1 gives λ = 171, 379, 447, 509 nm against 1705.72, 3783.99, 4462.6, 5075.39. The factor is 10.0 in all eight cases, as for Å printed as nm. The parent columns have the same error: the cited Pb2Pd study gives λeff = 1011.2 Å and ξ = 1817 Å [C-001], and the Bi2Pd study gives λab = 132 nm and ξab = 23.2 nm [C-002].

**Literature.** No outside source bears on this beyond those in Basis.

**Alternatives.** None: the values follow from the paper's own equations and fields.

**Standard practice.** Nothing further needed for the claim as judged (P-6, P-12).

**Strongest reading.** ξ ≈ 24–28 nm and λ ≈ 170–510 nm for x = 0.2–1.8 (with the x = 1.8 caveat of B-09 and the HC1 caveat of B-07).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 6, 7, Table I; C-001; C-002
- **Would settle it:** Correct the units in the text and Table I.
- **Summary:** Both lengths are ten times too large; the paper's own critical fields give 24–28 nm and 170–510 nm.

### C-02: lengths compared with Bi2Pd

**Check.** Both sides of the comparison carry the same unit error. In correct units λ = 170–510 nm exceeds 132 nm and ξ = 24–28 nm slightly exceeds 23.2 nm [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; C-002
- **Summary:** After the common factor of ten is removed, the doped samples still exceed Bi2Pd.

### C-03: type-II from the GL parameter

**Claim (verbatim).** "Although Pb2Pd is a type-I superconductor, Bi doping leads to the emergence of type-II superconductivity." (p. 8, conclusion; p. 5)

**Internal evidence.** κ is a ratio, so the unit error cancels: 6.15, 14.62, 18.92, 18.67. Independently, transitions survive to about 0.2 T in Fig. 4b, well above the 34 mT thermodynamic field of type-I Pb2Pd [C-001]. With HC2(0) = 0.28 T for x = 1.8 (B-09) the conclusion is unchanged.

**Literature.** No outside source bears on this beyond those in Basis.

**Alternatives.** Disorder alone (shorter mean free path) raises κ; this is still a consequence of substitution and does not affect the statement.

**Standard practice.** Nothing further needed for the claim as judged (P-12).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 4b; C-001
- **Summary:** κ is well above 0.707 and HC2 is far above the parent critical field.

### C-04: thermodynamic critical field falls

**Check.** Eq. 8 reproduces 50.8, 24.3, 22.5 and 17.2 mT. The last would change with the x = 1.8 value of HC2, and all inherit the HC1 caveat of B-07; the ordering below Bi2Pd holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Eq. 8
- **Summary:** Tabulated values fall from 50.8 to 17.2 mT and recompute from Eq. 8.

### C-05: parent Pb2Pd values in Table I

**Claim (verbatim).** "Superconducting and normal state specifications extracted from the XRD, magnetization, resistivity, and specific heat measurements for Pb2–xBixPd (0.2 ≤ x ≤ 1.8) series compared with the reported values for the parent compounds" (Table I caption; column x = 0)

**Internal evidence.** The cited study reports HC(0) = 34 mT, the thermodynamic critical field of a type-I superconductor, and λeff = 1011.2 Å, ξ = 1817 Å [C-001]. Table I prints 34 mT under HC1(0) and the two lengths under 'nm'. Pb2Pd has no HC1.

**Literature.** No outside source bears on this beyond those in Basis.

**Alternatives.** None that would change the verdict.

**Standard practice.** Nothing further needed for the claim as judged (P-6).

**Strongest reading.** The other x = 0 entries checked (lattice parameters, κ, RRR, γn, n, m*, vF, Δ/kTc) agree with the source.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Move 34 mT to the HC(0) row and correct the units.
- **Summary:** The x = 0 column lists the type-I critical field as HC1, and lengths in Å as nm.

### C-06: Fermi-surface parameters

**Claim (verbatim).** "The above Eqs. 13-16 were used to calculate the values of n, m∗ , ξ0 /le using the previously calculated values of γn , ρ0 and ξGL (0) for the Pb2–xBixPd single crystals." (p. 7; Table I)

**Internal evidence.** With ρ0 read from Fig. 3a, the tabulated γn, ξGL in correct units (C-01) and λ from Eq. 6, Eqs. 13–15 with ξ0/le set to ξGL/le give n = 3.6, 1.4, 0.40, 2.8 ×10²⁸ m⁻³, m* = 2.89, 3.21, 4.80, 2.33 and ξ0/le = 11.9, 21.4, 4.9, 107 for x = 0.2, 0.4, 0.6, 1.8, matching Table I. Eq. 16, ξ0 = ξGL(2√3/π)(1+ξ0/le)^½, was therefore not applied: at the tabulated n it gives ξ0/le of about 170, 570, 30 and 13000 instead of 11.5, 21.9, 4.9, 103. Nor is there another n that works. With Eqs. 13, 14 and 16 inserted in Eq. 15, λ falls with increasing n towards a floor of about 620, 1900, 1000 and 5800 nm, above the 171–509 nm that follow from HC1 and HC2. A solution would need ρ0 lower by more than factors of about 3.6, 5.0, 2.2 and 11. The paper lists only γn, ρ0 and ξGL as inputs, which without λ leave n undetermined. Eq. 13 as printed also has NA in the numerator; dimensionally it belongs in the denominator with Vf.u. Eq. 16 has the form used in the source the method follows [C-007].

**Literature.** Mayoh et al. solve the four relations simultaneously [C-007].

**Alternatives.** ρ0 may include a geometric or crack contribution in brittle crystals, which would change le strongly; no geometry uncertainty is given.

**Standard practice.** State which relations were solved, with uncertainties on ρ0 (P-12, P-2).

**Strongest reading.** The table was obtained with ξGL used in place of ξ0; m* and vF then follow from γn and that n, but n, ξ0/le, le and TF are not established by the stated equations.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 13–16; Table I; C-007
- **Would settle it:** The solution procedure and code, or an independent carrier density (Hall effect).
- **Summary:** The tabulated values do not satisfy Eq. 16; they are reproduced only with ξGL in place of ξ0, and with Eq. 16 no carrier density fits the inputs.

### C-07: dirty limit

**Check.** le from ρ0 (0.3–5 nm with the tabulated n) is much shorter than ξ ≈ 25 nm, so ξ0/le > 1 for any reasonable solution, although the tabulated ratios are doubtful (C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 3a
- **Summary:** le from ρ0 is a few nm at most, far below ξ.

### C-08: trend of Tc/TF

**Claim (verbatim).** "The value of TC /TF decreased as the doping increased from x = 0.2 to x = 0.6, moving closer to the unconventional range" (p. 7; Table I; Fig. S3)

**Internal evidence.** Tc/TF rises by a factor of about six from x = 0.2 to 0.6. 'Moving closer to the unconventional range' is consistent with an increase, so the verb is inverted. The values themselves rest on C-06.

**Literature.** No outside source bears on this beyond those in Basis.

**Alternatives.** None that would change the verdict.

**Standard practice.** Nothing further needed for the claim as judged (P-6).

**Strongest reading.** Within the tabulated values, Tc/TF increases towards the unconventional band.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. S3
- **Would settle it:** Replace 'decreased' with 'increased'.
- **Summary:** Table I shows Tc/TF increasing, 0.00022, 0.00035, 0.00129.

### C-09: Uemura criterion

**Claim (verbatim).** "conventional superconductors have TC /TF ≥ 0.1." (p. 7)

**Internal evidence.** In Fig. S3 the region labelled conventional lies at Tc/TF well below 10⁻³; the paper's own samples (2×10⁻⁴ to 10⁻³) are placed there. A study cited for Table I likewise places conventional superconductors on the high-TF side of the band [C-003]. A criterion of Tc/TF ≥ 0.1 would be stronger coupling to TF than the unconventional range itself.

**Literature.** No outside source bears on this beyond those in Basis.

**Alternatives.** None that would change the verdict.

**Standard practice.** Nothing further needed for the claim as judged (P-6).

**Strongest reading.** Conventional superconductors have Tc/TF of order 10⁻³ or below.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; C-003
- **Would settle it:** Correct the inequality.
- **Summary:** The paper's own Uemura plot puts conventional superconductors far below the unconventional band, near Tc/TF ≲ 10⁻³.

### C-10: non-monotonic parameters

**Check.** HC1: 10.92, 3.21, 2.52, 1.94 mT; γn: 6.39, 5.22, 5.14, 5.0; λ increases. γn differences of order 4 % between the last three carry no uncertainties. The HC1 and λ trends to x = 1.8 also inherit the missing demagnetization correction (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** The tabulated sequences are monotonic as stated.

## Group C summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 5 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
