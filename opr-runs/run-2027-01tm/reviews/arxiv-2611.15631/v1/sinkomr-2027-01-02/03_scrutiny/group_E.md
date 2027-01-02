# Group E: Topology, mechanism and significance

### E-01: Strong topological insulator at every α

**Claim (verbatim).** "Wannier charge-center calculations yield (ν0; ν1 ν2 ν3) = (1; 000) for every considered value of α." (p.5)

**Internal evidence.** No Wannier-centre plot, Wannier fit quality or parity table appears; the supplement's "Topological characterization" heading is empty. Orbital character at Z reverses between α = 0.75 and 0.5 (E-04, E-05), which makes the unshown evidence matter.

**Literature.** For the ordered stacking, an independent parity calculation gives a strong topological insulator, and a surface Dirac cone above E_F is reported by time-resolved ARPES [C-001]. It says nothing about the α-dependence.

**Alternatives.** For α ≤ 0.5 a trivial or different index from a second inversion at Z is not excluded by anything shown.

**Strongest reading.** Ge2Bi2Te5 is likely a strong topological insulator when ordered; constancy of the index with disorder is asserted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.5, p.7, SI p.7 (empty section); C-001
- **Would settle it:** Wannier-centre evolution and parity eigenvalues at all eight TRIM for each α.
- **Summary:** The invariant is stated with no evidence shown for the disordered cases.

### E-02: Both crystals are topological insulators

**Claim (verbatim).** "both studied crystals are in the topological insulating regime." (p.5)

**Internal evidence.** The measured ARPES covers occupied states of p-type metallic crystals; it does not see the gap or a Dirac point. The statement therefore rests on the calculation.

**Literature.** A surface state above E_F in a crystal of the same compound [C-001] makes it plausible.

**Strongest reading.** The calculation, as reported, places both compositions in a strong topological phase; these crystals were not tested experimentally.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-001
- **Would settle it:** pump-probe or surface-doped ARPES showing the Dirac cone in these crystals.
- **Summary:** Rests on calculation, not on these measurements.

### E-03: TRIM points covered

**Claim (verbatim).** "The chosen k-path covers all four symmetry-inequivalent time-reversal invariant momentum (TRIM) points" (p.5)

**Internal evidence.** The space group is P-3m1 (Table 1S), a hexagonal Bravais lattice. Its TRIM are Γ, A = (0,0,½), three M = (½,0,0)-type and three L = (½,0,½)-type points. The listed F = (½,0,0) and L = (½,½,0) are both M points, equivalent by threefold symmetry; Fig. 4 shows the same energies at both. The kz = ½ zone-face point (½,0,½) is absent. The labels Z, F, L belong to a rhombohedral cell.

**Strongest reading.** Γ, A and M are covered; L is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1S, p.5, Fig. 4e
- **Would settle it:** bands and parities at (½,0,½).
- **Summary:** One TRIM star is listed twice and another is missing.

### E-04: Order of orbital inversion

**Check.** In Fig. 5a–f the Te/cation colouring is inverted at Γ for all α and at Z only for α ≤ 0.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the plotted colouring.

### E-05: Reversal at Z is not a parity inversion

**Claim (verbatim).** "the orbital character reversal does not lead to a true parity inversion and therefore does not alter the topological invariant." (p.7)

**Internal evidence.** Asserted, prefaced "as is apparently the case". P-3m1 has inversion symmetry, so if the calculated structures keep it (the disorder model is not stated) parity eigenvalues are directly computable; none are given. With three M and three L points, ν0 is set by the product over one representative of each of Γ, A, M, L (Fu–Kane; calculation), so a parity exchange at A alone would change ν0.

**Alternatives.** A genuine parity exchange at Z (A) between α = 0.75 and 0.5, compensated or not elsewhere; or a parity exchange that the Wannier calculation missed. Nothing excludes either.

**Literature.** [21] determines irreducible representations for its ordered structure [C-001]; not for disordered ones.

**Strongest reading.** It is a possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7, Fig. 5
- **Would settle it:** irreducible representations and parities of the band-edge states at Γ, A, M, L against α.
- **Summary:** The explanation is not computed.

### E-06: Mechanism through Bi weight and spin–orbit coupling

**Claim (verbatim).** "which increases the contribution of Bi-derived states near the valence-band maximum and enhances the effective contribution of spin–orbit coupling, thereby stabilizing the topological electronic structure." (Abstract)

**Internal evidence.** Fig. 4 is at α = 0.41 only; Fig. 5 colours Ge and Bi together. No Bi weight against α is shown, and the text's "partial density-of-states calculations" are not plotted. Moving Bi to M1 removes it from M2, and the total Bi content is fixed, so a net gain in spin–orbit strength at the band edges is not automatic. No calculation with scaled spin–orbit coupling is given.

**Alternatives.** Changes in on-site potential (Ge 4p against Bi 6p levels), bond lengths and interlayer spacing with α; none is separated (P-5).

**Strongest reading.** Gap-edge states have weight on M1 (Fig. 4d), and M1 gets more Bi as disorder increases, so stronger spin–orbit coupling there is a plausible contributor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** Bi-projected band-edge weight against α, and gaps with spin–orbit strength scaled separately from the potential.
- **Summary:** Mechanism is plausible and not isolated.

### E-07: Topological nature established here

**Claim (verbatim).** "we establish the topological nature of Ge2Bi2Te5 through a direct comparison between the measured and calculated electronic band structures [21]." (p.7)

**Internal evidence.** The comparison concerns occupied bands and is qualitative (D-02).

**Literature.** [21] had already reported Ge2Bi2Te5 as a strong topological insulator from time-resolved ARPES above E_F and calculations [C-001].

**Strongest reading.** The paper adds calculations with disorder and static ARPES consistent with the earlier identification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p.7
- **Would settle it:** rewording that says [21], cited at the end of the sentence, had already made the identification.
- **Summary:** The identification precedes this work, and the comparison does not probe topology.

### E-08: Route to Dirac or Weyl semimetal

**Check.** No calculation with magnetic atoms, distortion or strain is given. Breaking inversion or time reversal near a gap of meV size could produce such states, but which one and whether it does is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** a calculation of one such perturbation with node positions and chiralities.
- **Summary:** Speculation without calculation.

### E-09: Central claim of evolution

**Claim (verbatim).** "we demonstrate how cation intermixing drives the evolution of its electronic structure from a narrow avoided crossing to a substantially enlarged inverted band gap." (Abstract)

**Internal evidence.** The evolution is in the calculations (D-04). The two measured crystals (α ≈ 0.41, 0.32) are both on the "enlarged" side of the stated crossover, their occupied-band differences are confounded with doping (D-11), and ARPES does not see the gap.

**Alternatives.** Model dependence (disorder model, functional, structure) is untested (P-7).

**Strongest reading.** Calculations predict that the path gap grows as Ge/Bi intermixing increases; ARPES is qualitatively compatible at two intermixed compositions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3, 5
- **Would settle it:** gap measurements (pump-probe ARPES or optics) on crystals spanning α above and below 0.5.
- **Summary:** A calculated trend, not a measured evolution.

### E-10: Disorder controllable in growth

**Claim (verbatim).** "cation disorder, which can be controlled during crystal growth, provides an additional degree of freedom for engineering topological electronic structures" (Abstract)

**Internal evidence.** Two crystals from two methods give α ≈ 0.41 and 0.32 (A-07). No parameter was varied systematically, reproducibility is not shown, and nothing above α = 0.41 was obtained, so the crossover at 0.5 was not crossed.

**Strongest reading.** Two growth routes gave crystals with modestly different α.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, conclusion
- **Would settle it:** a growth or annealing series with α measured on several crystals per condition, reaching α > 0.5.
- **Summary:** Control is inferred from two crystals.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
