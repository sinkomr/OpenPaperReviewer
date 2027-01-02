# Phase 3: Group C, Magnetoresistance isotherms

### C-01: x=1.21 merges

**Check.** This is the paper's only null case, and no data for it are shown. Its normal state has a resistivity minimum at 27 K, so whether isotherms merge or cross weakly at the 0.1 % level cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.B (no figure)
- **Would settle it:** Plot the x = 1.21 isotherms on the same relative resistivity scale as Fig. 5.
- **Summary:** The control film's magnetoresistance is not shown.

### C-02: broad crossing

**Claim (verbatim).** "Clearly, the magnetoresistance isotherms at low temperatures do not converge into a horizontal line under large perpendicular fields" (III.B, p.4, Fig. 5)

**Internal evidence.** Fig. 5 shows crossings that move steadily with temperature in all four panels (about 4.2-5.5 T for panel (a)). The crossings lie within about 0.5 % of the high-field resistivity, and the curves are smooth and ordered.

**Alternatives.** Weak normal-state ρ(T) combined with a moving superconducting onset produces the same pattern; this bears on the interpretation (E-01), not on the observation.

**Standard practice.** No repeat sweep, excitation check or temperature-stability figure (P-2); optional for the observation.

**Caveat.** The panels labelled x≃1.35 have ρ ≈ 0.84 mΩ cm, which is the x≃1.30 film in Fig. 2(a) and not x≃1.35 (≈1.4 mΩ cm). This is judged separately in E-08.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Moving crossing points are directly visible.

### C-03: four films similar

**Check.** Isotherms, collapses and zν(B) for x = 1.30 and 1.42 are not shown; only Table II fit parameters are given. The x = 1.30 and 1.35 rows are nearly identical (B*⊥ = 5.54 T both; B*∥ = 3.34 and 3.36 T), which matters given E-08.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; III.B
- **Would settle it:** Show Figs. 5, 8, 9 for x = 1.30 and 1.42 (supplement).
- **Summary:** Data for two of the four films are not shown.

### C-04: not 3D power law

**Check.** Eq. (5) with d = 3 requires T^(1/z)ρ to cross at one point. ρ changes by under 1 % across the range while T changes by a factor of 2.6-5, so no positive power of 1/z can give a crossing: the conclusion holds for any finite z, not only z = 1. It tests only the single-crossing power law, not 3D activated scaling (D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Summary:** With ρ nearly T-independent, a 3D single-crossing form is excluded for any finite z.

### C-05: z=1 for all d

**Claim (verbatim).** "For disordered superconductor undergoing superconductor-insulator (or metal) transition, the dynamic exponent z is equal to 1 for all d." (III.B, p.5)

**Literature.** Ref. [2], cited in the paper for the scaling form, states that the dirty-boson superfluid-insulator transition has z exactly equal to d [C-001]. Ref. [3] (abstract) [C-002] does not state z = 1 for all d. By recollection, not verified here, z = 1 is argued for bosons with long-range Coulomb interaction, which would apply to charged superconductors; so the statement may be true but the cited work does not show it.

**Effect.** C-04 does not depend on the value of z.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: III.B
- **Would settle it:** Cite a source for z = 1 and state its assumption (long-range Coulomb interaction).
- **Summary:** The cited short-range dirty-boson work gives z = d, not z = 1; another basis for z = 1 is not given.

### C-06: field-tuned transition

**Check.** Zero-resistance states are destroyed by field into states with ρ near the low-temperature normal value, rising slightly on cooling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6
- **Summary:** Field-driven loss of superconductivity is shown.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
