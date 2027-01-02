# Phase 3: Group E, Calculated electronic structure and topology

### E-01: Calculated DOS

**Check.** Fig. 5 shows nearly equal DOS at EF for the three cells; units should be states/eV. One configuration was chosen at random for x = 0.25.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A calculated value for ordered cells, consistent with Fig. 5.

### E-02: Interpolation validity

**Claim (verbatim).** "the agreement is good in the region near EF and the first conduction bands, where the Dirac crossing is visible (A − Γ path), showing that the topological properties are not affected by this kind of approach." (p. 6, Fig. 6)

**Internal evidence.** Interpolated lines follow the unfolded spectral weight near EF at x = 0.125.

**Alternatives.** Disorder can shift or broaden a crossing; the paper notes different z coordinates cannot be treated.

**Standard practice.** Compare invariants of supercell and interpolation (P-13).

**Strongest reading.** Bands near EF agree at x = 0.125.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Z2 from the relaxed supercell.
- **Summary:** Band agreement is shown at one composition; no invariant is compared.

### E-03: Nodal line to Dirac

**Claim (verbatim).** "upon Se substitution with a fraction of x = 0.15 shown in Fig. 7(b), the NLSM state is broken, and a type-II Dirac semimetal state (DSM) emerges" (p. 7, Fig. 7)

**Internal evidence.** The interpolated Hamiltonian is a virtual crystal with the same space group as ZrTe2. Fig. 7 panels are too small to see a change between a line and a point.

**Literature.** Ref. [63] finds a nodal line between Γ and A [C-009].

**Alternatives.** An accidental near-degeneracy in ZrTe2, or a plotting or wannierization difference.

**Standard practice.** Zoomed bands along Γ–A with irreducible representations.

**Strongest reading.** At x = 0.15 the calculation has a Dirac crossing on Γ–A.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Fig. 7
- **Would settle it:** Zoomed Γ–A bands for x = 0 and 0.15.
- **Summary:** A linear interpolation keeps the space group, so it should not remove a symmetry-enforced line degeneracy.

### E-04: Z2 range

**Claim (verbatim).** "for x ≤ 0.45, we verify that the system has a nontrivial Z2 = 1 in plane kz = 0.0 and a trivial one at kz = 0.5" (p. 9, Fig. 10)

**Internal evidence.** Fig. 10 caption: bottom row ZrTe1.55Se0.45, both Z2 = 0. Elsewhere the gap opens at x = 0.45 and the Summary says 0.4.

**Alternatives.** "≤" is a misprint for "<".

**Standard practice.** Consistent boundary with its resolution (P-7).

**Strongest reading.** Nontrivial up to at least x = 0.30, trivial at 0.45.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10c,d
- **Would settle it:** Correct the boundary; give the x step.
- **Summary:** Fig. 10 gives Z2 = 0 on both planes at x = 0.45.

### E-05: Surface states persist

**Check.** Fig. 9a–e show surface-weighted branches for each x; the claim is about the calculation and says nothing on their topological protection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Surface-weighted bands appear in all slab panels.

### E-06: Nontrivial Z2 at x = 0.15

**Claim (verbatim).** "it hosts a nontrivial Z2 invariant, with nonvanishing surface states in its (001) planes." (Abstract (ZrTe1.85Se0.15))

**Internal evidence.** Wilson loops give Z2 = 1 at kz = 0 and 0 at kz = 0.5; surface branches appear in the slab.

**Literature.** Zhu et al. list (1;000) for ZrTe2 at ambient pressure [C-002], and x = 0.15 is a small perturbation.

**Alternatives.** Disorder or Te vacancies could move EF; they would not easily undo the band inversion at this level (judgement).

**Standard practice.** Calculated, not measured (P-13).

**Strongest reading.** The calculated band structure of ordered, averaged ZrTe1.85Se0.15 is Z2 nontrivial.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b, Fig. 10; C-002
- **Summary:** Within the virtual-crystal calculation, consistent with published ZrTe2 invariants.

### E-07: Mechanism of gap opening

**Check.** Distances of 3.798, 3.760/3.790 and 3.748 Å are given; no calculation varies distance and composition separately, and the interpolation that shows the gap uses interpolated lattice parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B.2
- **Would settle it:** Calculations varying structure at fixed composition and the reverse.
- **Summary:** The mechanism is proposed from three bond lengths without a test.

### E-08: Disorder suppresses CDW

**Check.** The paper puts this forward as "the idea". Fig. 11 shows a local asymmetry around Se; no CDW instability (phonons, susceptibility) is calculated or measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11
- **Would settle it:** Phonons with and without Se, or CDW measurements against x.
- **Summary:** An ELF map of one ordered supercell does not show CDW suppression.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06
- Registry changes made in this phase: none
