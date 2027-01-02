# Phase 3: Group E, Microscopic theory and interpretation

### E-01: Agreement with theory

**Claim (verbatim).** "These results are well described by the developed phenomenological and microscopic theories." (Abstract)

**Internal evidence.** Eqs. (3), (4) fit the angle dependences (B-04) and intensity dependence is linear (B-03). For the microscopic theory, no curve, number or parameter is compared with any measurement: Ξ, Λ, D and the side jump are undetermined. The qualitative points offered are sign reversal (not general, E-08), 1/ω² at high frequency (room-temperature data are at ωτ ≤ 1), growth with gate voltage (E-06) and the temperature rise (D-03).

**Literature.** The cited theories give the framework [C-002] [C-004]; they contain no tellurene prediction.

**Alternatives.** Any second-order mechanism, including contact or thermal ones, gives the same angle form.

**Standard practice.** Quantitative comparison (P-6).

**Strongest reading.** The data are described by the symmetry-based formulas; the microscopic theory is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, VI
- **Would settle it:** Eq. (11) and the BCD and side-jump terms evaluated with stated parameters against gate, frequency and temperature data.
- **Summary:** The phenomenological angle and intensity laws fit; no microscopic expression is ever compared quantitatively with data, and the temperature argument fails.

### E-02: Origin in skew, side jump and BCD

**Claim (verbatim).** "We show that the THz radiation-induced electric current originates from microscopic mechanisms such as skew scattering, side jump, and the Berry curvature dipole." (Abstract)

**Internal evidence.** Sec. V lists the mechanisms and writes their formulas. Eq. (22) and the text say all contribute to all three current terms, so the angle dependence cannot tell them apart, and no other test is made. The paper itself says J0 may come from electron heating.

The 0.9–3 mm beam covers the ≈40 µm device, its metal contacts and the substrate. Ni contacts on a semiconductor can give photothermal or rectified currents, whose sign follows the carrier type and gate; antenna effects at metal edges make them polarisation dependent. Photothermoelectric THz detection through contact asymmetry is established in graphene [C-012]. No position scan, second geometry or contact control is shown.

**Literature.** Ref. [23] (same group, partly the same data, C-06) names BCD and side jump as the origin [C-001], whereas this paper favours skew scattering.

**Alternatives.** Contact rectification; photothermoelectric current; edge currents; substrate heating. None tested.

**Standard practice.** Controls at P-3, P-11.

**Strongest reading.** The currents are consistent with second-order response of a low-symmetry device, to which these intrinsic mechanisms may contribute.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, VI; C-012
- **Would settle it:** Beam-position scan, a device with different contact metal or geometry, and quantitative separation by disorder or temperature.
- **Summary:** These mechanisms are allowed, but no measurement separates them from one another or excludes contact, edge and photothermal currents.

### E-03: Dominance of conventional skew scattering

**Claim (verbatim).** "This allows us to assume that the conventional skew-scattering contribution Eq. (11) dominates in the LPGE current." (Sec. V, p. 9)

**Internal evidence.** Eq. (20), j_skew/j_BCD ~ εF/(Nd|U|), has no value for Nd|U|, so εF ≈ 50 meV fixes no ratio. The text also states conventional skew needs non-Gaussian disorder and is absent when single-phonon scattering dominates; no argument shows that impurities dominate at 300 K. εF ≈ 50 meV at the highest gate voltage holds for sample #B (UG = 16 V) for m* ≈ 0.1 m0 [C-008], but not for UG = 37 V in #A (≈110 meV).

**Literature.** Single-phonon processes give no asymmetric scattering [C-003]. Ref. [23] ascribes currents, including the same a-axis points, to BCD and side jump [C-001].

**Alternatives.** BCD, side jump, coherent skew, heating, contacts.

**Standard practice.** A test that separates them (P-4).

**Strongest reading.** Conventional skew scattering is a possible contributor. The paper words the dominance as an assumption, and its Summary lists three mechanisms without ranking them, so a caveat suffices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V, Eq. (20); C-001
- **Would settle it:** A value of Nd|U| or a temperature or disorder dependence that isolates the skew term.
- **Summary:** Eq. (20) needs the disorder strength, which is not given; the paper says conventional skew is absent for single-phonon scattering, and it studies room temperature.

### E-04: Disorder scaling of skew current

**Claim (verbatim).** "The corresponding contribution to the skew scattering probability contains the density of defects Nd , therefore Ξc,s and Λc,s are independent of Nd , and the LPGE current j ∝ 1/τ ∝ Nd at ωτ ≫ 1." (Sec. V, p. 7)

**Internal evidence.** In Eq. (11), σ(ω) ≈ σ0/(ω²τ²) ∝ 1/(ω²τ) at ωτ ≫ 1. Both terms in the braces are linear in τ times Ξ (the bracket ω²τ_tr τ_al/(ω²τ_al²) → constant). So j ∝ (1/τ)·τ·Ξ = Ξ. With Ξ independent of Nd, j is independent of Nd. The next statement, coherent skew j ∝ Nd/τ ∝ Nd², likewise becomes j ∝ Ξ ∝ Nd. Each is off by one power of 1/τ.

**Literature.** The cited work [C-003] treats a valley Hall effect and was not used to re-derive this.

**Alternatives.** A different definition of Ξ would change it; Eq. (13) gives Ξ = τ_tr ΣW^a.

**Standard practice.** Internal consistency (P-7).

**Strongest reading.** Conventional and coherent skew terms scale differently with disorder.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (9), (11), (13)
- **Would settle it:** Correct the scaling statements or Eq. (11).
- **Summary:** From Eq. (11) with Ξ independent of Nd, the high-frequency current is independent of τ, not proportional to 1/τ.

### E-05: Prefactor of Eq. (22)

**Claim (verbatim).** "In particular, the BCD contribution, Eq. (15) in components reads" (Sec. V, Eq. (22))

**Internal evidence.** With E = |E|(cos α, sin α), Eq. (15) gives j_c = K(D_c sin2α + D_a(1 − cos2α)) with K = q³τ|E|²/(1+ω²τ²), and j_a = −K(D_c(1 + cos2α) + D_a sin2α). Eq. (22) has the same brackets with K/2.

**Literature.** Not applicable.

**Alternatives.** A complex-amplitude convention would have to appear in Eq. (15) too.

**Standard practice.** Algebraic consistency.

**Strongest reading.** The angular structure is correct.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eqs. (15), (22)
- **Would settle it:** Correct the prefactor.
- **Summary:** Eq. (15) gives the prefactor q³τ|E|²/(1+ω²τ²); Eq. (22) has half of it.

### E-06: Growth with gate voltage

**Claim (verbatim).** "Therefore, the current amplitude should increase with increasing electron and hole densities, i.e., with the absolute value of the gate voltage." (Sec. V, p. 9)

**Internal evidence.** Eq. (11) contains derivatives of v_F³τ_al Ξ and of τ_tr with respect to energy; none of these functions is given. Fig. 3(a) shows |JL1| rising and saturating with |UG| for electrons, and Fig. 7 signs change with gate.

**Literature.** None.

**Alternatives.** Any of several energy dependences.

**Standard practice.** A stated disorder model (P-6).

**Strongest reading.** Under particular assumptions the current can grow with density.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (11), (13)
- **Would settle it:** State the energy dependence of Ξ and Λ.
- **Summary:** The energy dependence of Ξ, Λ and τ is unspecified, so Eq. (11) does not fix how the current varies with Fermi energy.

### E-07: Gate control

**Claim (verbatim).** "All contributions can be controlled by a gate voltage" (Abstract)

**Internal evidence.** Figs. 3, 5(a–e) and 7 show all fitted terms changing with UG, mostly by large factors and often in sign. The a-axis terms also vary (Fig. 6). Fig. 5(f) disagrees with (a)–(e) in values (C-04) but also varies.

**Literature.** Consistent with Ref. [23] [C-001].

**Alternatives.** Gate also changes resistance, which enters J = V/R.

**Standard practice.** Not needed beyond the sweeps.

**Strongest reading.** All terms depend on gate voltage.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Every current term shown in Figs. 3, 5 and 7 varies strongly with gate voltage.

### E-08: Opposite signs for electrons and holes

**Claim (verbatim).** "and have opposite signs for electron and hole conductivity." (Abstract; Sec. VI)

**Internal evidence.** Refits, sample #B, 300 K (nA/W):

| UG (V) | −11 | −2 | 4 | 10 | 16 |
|---|---|---|---|---|---|
| J0 | 90 | −52 | −20 | −11 | −30 |
| JL1 | 56 | 34 | 9 | −51 | −106 |
| JL2 | −3 | 10 | 24 | −1 | −56 |

J0 has the same sign at −2 V as for electrons. JL2 at −11 V is −2.6 ± 1.5 and Fig. 5(f) gives +18 (C-04), so it is not relied on. At 50 K, at UG = −2, −5, −7 V (all holes), J0 is −1.5, +2.2, +9.7 and JL1 is +1.7, +0.12, −5.3 (×10^4). In sample #A, JL1 reverses close to UG = 0, but J0 crosses zero near +4 to +9 V (Fig. 3(b)). The sentence in Sec. VI that all currents reverse close to the CNP, and agree with the odd-in-q theory, does not hold for these.

**Literature.** Theory: terms odd in q [C-002]; two-carrier transport near CNP can shift crossings, as the paper notes.

**Alternatives.** Sec. VI attributes an inversion point at small positive UG in sample #B to two-carrier conduction. That covers JL1, not J0, which inverts at negative UG (between −11 and −2 V), nor sign changes within hole voltages at 50 K.

**Standard practice.** A sign claim needs all terms on the same footing (P-6).

**Strongest reading.** In sample #A at large |UG|, JL1 and J0 each have opposite signs for the two carrier types.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a)–(e), Fig. 7, Fig. 3(b)
- **Would settle it:** Gate sweeps of all six terms, with low-temperature CNP stated, on more than one device.
- **Summary:** In sample #B, J0 is negative both at −2 V (holes) and at 4–16 V (electrons); at 50 K, J0 and JL1 change sign among hole voltages.

### E-09: No feature at the Weyl point

**Check.** Figs. 3 and 5(f) are smooth through positive UG at 300 K. The Weyl-point position in UG is not determined, and thermal broadening (kT ≈ 26 meV) would smear a feature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No feature is visible in the room-temperature gate sweeps.

### E-10: Role of chirality

**Claim (verbatim).** "Consequently, the chiral axis of the bulk Te is not special, so, for the currents excited by linearly polarized radiation, the material’s chirality plays no essential role." (Sec. VI, p. 11)

**Internal evidence.** Similar sizes of J^a and J^c show that c is not singled out in magnitude. Handedness is a different property: its effect on individual tensor components needs opposite enantiomers. None is identified.

**Literature.** No source on chirality was opened for this review.

**Alternatives.** Chirality could set signs of some components.

**Standard practice.** Enantiomer comparison.

**Strongest reading.** The currents along c are not much larger than those along a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VI, Fig. 6
- **Would settle it:** Devices of both handedness, with chirality determined.
- **Summary:** Chirality of the samples is not determined or varied, so its role is not tested.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
