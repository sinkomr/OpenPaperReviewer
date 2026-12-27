# Group C

### C-01: Low-field frequencies described by DFT

**Claim (verbatim).** "The SdH frequencies observed in the low-field region up to 17.5 T are well described by first-principles band-structure calculations based on the B3g + B2u noncollinear magnetic structure determined by neutron diffraction."

**Internal evidence.** Fig. 3(b) overlays data on calculated branches of five bands. Table I: α 92 T vs 126 (37 % off), γ 402 vs 364 (38 T), δ 437 vs 440, ε 499 vs 530, ζ 573 vs 590. The calculated branches are dense: between 360 and 620 T at B∥a Table I itself lists six orbits, so an arbitrary frequency lies on average 15 T from one of them; the assigned γ, δ, ε, ζ lie 38, 3, 31 and 17 T away, mean 22 T (reanalysis/output.txt). Closeness at one angle therefore does not discriminate. The angular dependence helps more: several observed branches are flat like the calculated 59 and 63 sheets, while the flat α branch near 92 T is not matched in shape by the band-60 branch from 126 T. Many calculated orbits have no observed counterpart. The paper's own text says 'reasonably well described'.

**Literature.** Calculation inputs rest on refs. [3], [6], [9] [C-001, C-002, C-004].

**Alternatives.** A different magnetic structure or a shifted Fermi level could give a comparably dense set of orbits. No alternative structure, non-magnetic calculation or band-shift fit is shown.

**Standard practice.** Quantum-oscillation assignments normally rest on angle dependence and mass together, with any band shifts stated (P-19); [C-006] shows that practice. No quantitative measure of agreement is given.

**Strongest reading.** The calculation produces orbits of the observed size (roughly 60–600 T), and a tentative assignment of the main branches exists, several within 10 % and α about 37 % off.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Table I; C-006
- **Would settle it:** Calculated frequencies and angle dependence for alternative magnetic states, with a stated figure of merit and band shifts.
- **Summary:** Scale agrees, but the dense calculated spectrum makes the match weakly discriminating.

### C-02: Orbit assignments

**Check.** The text words these as tentative ('most naturally', 'likely'). They are consistent with Table I in order of magnitude; β is absent from Table I, and δ is matched to two orbits whose masses differ by a factor of two. As tentative assignments they are plausible, not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Table I
- **Would settle it:** Angle-dependent masses compared with each candidate orbit.
- **Summary:** Assignments are plausible but not unique.

### C-03: 800–900 T as second harmonics

**Check.** 2γ = 804 T and 2δ = 874 T fall in the range, but 2ε = 998 T does not (P-12). The observed low-field points near 830–855 T also match γ + δ = 839 T, a sum frequency that magnetic interaction or breakdown can give. The narrower statement: some of these may be harmonics of γ or δ; ε cannot contribute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, Table I, Fig. 3(a)
- **Would settle it:** Mass of the 800–900 T peaks (double for a harmonic, sum for a combination).
- **Summary:** Twice ε is 998 T, outside the range.

### C-04: Masses of γ–ζ and band masses

**Check.** Table I: mean of 1.36, 1.51, 1.28, 1.43 is 1.40; candidate band masses 0.72–0.83 with 0.42 for band 63. The solid lines of Fig. S4 reproduce the tabulated masses with one effective field of about 9.5 T, which the paper does not state. Those lines and points are shifted vertically by about +0.02 (δ), +0.04 (ε) and −0.02 (ζ) in units of 10⁻³, which the caption does not say (reanalysis/output.txt).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I and Fig. S4 agree; offsets and field value are unstated.

### C-05: Factor-of-two mass enhancement

**Claim (verbatim).** "The effective masses are enhanced by approximately a factor of two relative to the calculated band masses."

**Internal evidence.** Ratios from Table I: α 0.69/0.79 = 0.87; γ 1.36/0.72 = 1.9; δ 1.51/0.83 = 1.8 (band 59) or 1.51/0.42 = 3.6 (band 63); ε 1.28/0.75 = 1.7; ζ 1.43/0.75 = 1.9. The body restricts the statement to γ, δ, ε, ζ; the abstract does not.

**Literature.** None needed beyond the paper.

**Alternatives.** If an assignment is wrong the ratio changes, though most candidate band masses are 0.7–0.8.

**Standard practice.** Scope of an abstract statement should match the body (P-10).

**Strongest reading.** For γ, δ (band 59 choice), ε and ζ, masses are about 1.7–1.9 times the candidate band masses; the α pocket shows no enhancement on its assignment.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** State the factor for γ–ζ only, or report a secure assignment and mass ratio for α.
- **Summary:** True for γ–ζ on the proposed assignments; α has a ratio of 0.87.

### C-06: Origin of the enhancement

**Check.** Many-body renormalization is the ordinary reading of m*/m_band > 1, but nothing separates electron–phonon from electron–electron terms, and spin-fluctuation coupling, which ref. [17] invokes for MnSi [C-006], is not mentioned. Band-structure error also enters the ratio.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: p. 2
- **Would settle it:** Independent estimate of λ_ep and comparison with specific heat.
- **Summary:** Renormalization is plausible; the channels named are not shown.

### C-07: Enhancements quoted for MnSi, Mn3Sn, Mn3Ge

**Check.** Ref. [17] tabulates an overall m*/m_b of 5.1 from dHvA [C-006]. Ref. [19] renormalizes its DFT bandwidth by 1.18 for Mn3Ge and cites a factor of five for Mn3Sn [C-007]; ref. [18] itself was not opened. The Mn3Sn and Mn3Ge numbers are ARPES bandwidth factors, not cyclotron mass ratios, which the paper does not say.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Numbers match sources read, though they are different kinds of ratio.

### C-08: MnP enhancement 2.8

**Check.** The abstracts of refs. [15] and [16] give a specific-heat coefficient and dHvA masses of 0.7–10 m0 but no enhancement factor [C-008, C-009]; full texts were not reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-009
- **Would settle it:** The passage of ref. [15] or [16] that gives 2.8.
- **Summary:** The factor 2.8 is not in the abstracts and full text was not reached.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
