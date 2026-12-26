# Phase 3: Group C

### C-01: graphite case near the ferromagnetic transition

**Claim (verbatim).** "on e.g. a graphite substrate, its ground state is close to a ferromagnetic transition" (Results, p. 2)

**Internal evidence.** Stated by citation only, to [12], which treats a free-standing layer [C-003].

**Literature.** Amini et al. put NiI2 on HOPG on the verge of the transition (J3/J1 = -0.263) from a wavevector of about 0.17 ΓK, which reads the 1.78 nm stripe period as half the spiral period [C-002]. Later spin-polarized studies assign a period of about 1.75 nm to the spin spiral itself [C-010, C-012], about 0.33 ΓK. In a J1-J3 model a larger wavevector means a larger |J3/J1|, further from the transition.

**Alternatives.** The two readings of the stripe period; other exchange terms.

**Standard practice.** Cite the source of the estimate and note the disagreement.

**Strongest reading.** Theory places NiI2 in a range where exchange changes can move the ground state; how close it is on graphite is disputed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-003; C-010; C-012
- **Would settle it:** A J3/J1 estimate from the spin-resolved wavevector.
- **Summary:** closeness rests on one reading of the stripe period that later data dispute

### C-02: NbSe2 near a ferromagnetic instability

**Check.** Wickramaratne et al. report this from DFT, more strongly for the monolayer than for the bulk [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** source says so

### C-03: calculated spiral wavevector

**Claim (verbatim).** "the minimum energy E(q0) appears at finite q = q0, where q0 ≈ 2/5ΓK is the physical spin spiral" (Results, p. 2)

**Internal evidence.** Fig. 1d has its minimum at about 0.42 ΓK from Γ, matching the value quoted.

**Literature.** Spin-polarized STM gives periods of 1.74 to 1.76 nm on graphene-type substrates [C-010, C-012], about 0.33 ΓK and so near the calculated value. Amini et al. obtained about 0.17 ΓK on HOPG by reading a similar stripe period as half the spiral period [C-002].

**Alternatives.** The calculated q depends on functional, U and structure, none of which is stated (taken up under C-04).

**Standard practice.** State the DFT settings and compare with the measured q (P-2, P-3).

**Strongest reading.** The free-standing calculation has a spiral minimum near 0.4 ΓK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-010; C-012
- **Summary:** matches Fig. 1d and is near the spin-resolved measurements

### C-04: DFT ferromagnetic ground state on NbSe2

**Claim (verbatim).** "E(q) directly reflects the emergence of a ferromagnetic ground state for monolayer NiI2 on NbSe2" (Results, p. 2; Fig. 1e)

**Internal evidence.** Fig. 1e shows a minimum at Γ with E(K) about 15 meV and E(M) about 12 meV. The paper gives no code, functional, U, spin-orbit coupling, k-mesh, supercell, strain or interlayer distance, and no ancillary files. The lattices differ by 3.91/3.44 = 1.14, so either a large commensurate cell or a strain of about 12–14 % is needed; which was used decides how to read the result.

**Literature.** Exchange in NiI2 is a competition that theory finds tunable [C-003], and Amini et al. note that DFT tends to overestimate |J3/J1| [C-002], so strain or the choice of settings could move the minimum.

**Alternatives.** Strain imposed by the computational cell; choice of U; hole doping of NiI2 (the measured 1 eV band shift) rather than any RKKY effect.

**Standard practice.** Report the structure and settings, and compare strained free-standing NiI2 with the heterostructure (P-2, P-18).

**Defence.** The method (generalized Bloch theorem, spiral ansatz) is described on p. 2; the Methods section has no theory part.

**Strongest reading.** As plotted, the authors' calculation has a ferromagnetic minimum; whether it applies to the grown film cannot be judged.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, p. 2
- **Would settle it:** The DFT input files, supercell and strain, and E(q) for NiI2 alone in the same strained geometry.
- **Summary:** calculation settings and geometry are not given

### C-05: RKKY renormalization as the mechanism

**Claim (verbatim).** "Such a transition is driven by a substrate-induced renormalization of the magnetic interactions, stemming from the ferromagnetic RKKY interaction of NbSe2." (Discussion, p. 5; Abstract)

**Internal evidence.** No calculation or measurement isolates an RKKY term; no exchange constants are extracted with or without the substrate. p. 2 says the emergence 'can be rationalized' this way, while the Discussion and abstract state it as fact.

**Literature.** Wickramaratne et al. support a ferromagnetic susceptibility in NbSe2 [C-004] but compute no NbSe2-mediated interaction between Ni moments.

**Alternatives.** Strain, hybridization, charge transfer (about 1 eV band shift, Fig. 2b) and screening, all of which the introduction itself lists.

**Standard practice.** Decompose the exchange constants and vary each factor (P-6, P-18).

**Defence.** p. 2 says the result 'can be rationalized' by RKKY coupling, offered as an explanation; the Discussion states it as established, and nothing shown tests it.

**Strongest reading.** The substrate may change the NiI2 exchange; RKKY coupling is one hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 2, p. 5, Fig. 1e; C-004
- **Would settle it:** Exchange constants from DFT for NiI2 alone, strained, doped and on NbSe2, with the NbSe2 contribution separated.
- **Summary:** no analysis separates RKKY from other substrate effects

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
