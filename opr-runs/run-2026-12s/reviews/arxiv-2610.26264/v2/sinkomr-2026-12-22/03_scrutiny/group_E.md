# Group E: Pairing symmetry

### E-01: 1D irreps in D2h

**Check.** Elementary group theory: all irreps of D2h are one-dimensional, so a single irrep at one transition cannot break TRS with SOC [C-002]. Accidentally degenerate irreps or two successive transitions remain possible, which matters given the onset in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct for a single order parameter at one transition.

### E-02: point nodes of the four states

**Claim (verbatim).** "four TRS-breaking superconducting instabilities are symmetry allowed [6, 60]. However, all of these states necessarily possess point nodes" (Sec. V, p. 5)

**Internal evidence.** Asserted by citation.

**Literature.** Hillier et al. list d = ηΓ(k) with Γ odd basis functions (e.g. sin kz), all nonunitary [C-002]; such functions vanish on planes, giving line nodes, and one spin channel can be ungapped. Weng et al. call all allowed nonunitary states nodal [C-006].

**Alternatives.** Fermi surfaces avoiding the node planes could be gapped; not argued.

**Standard practice.** Give the gap functions (P-14).

**Strongest reading.** The four states are nodal, so they conflict with a full gap; 'point nodes' is not what the basis functions give.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-006
- **Would settle it:** List gap functions and their zeros.
- **Summary:** Nodal yes; 'necessarily point nodes' no.

### E-03: nonsymmorphicity gives no multicomponent order parameter

**Check.** For zero-momentum order parameters the translations act trivially, so irreps are those of D2h. Sumita and Yanase [C-009] classify gap nodes, supporting the first half; the second half follows from group theory rather than from that paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Correct, though the cited work mainly covers the node half.

### E-04: phase frustration route

**Claim (verbatim).** "the presence of multiple orbital degrees of freedom enables phase frustration between competing superconducting condensates, providing a natural route to spontaneous TRS breaking while preserving a fully open quasiparticle gap" (Sec. V, p. 6)

**Internal evidence.** No model, interband couplings or gap spectrum is given.

**Literature.** Frustration-driven TRSB needs at least three coupled components with suitable repulsive interactions, or a tuned two-component s+is; the iron-based example [C-004] also has a split onset below Tc.

**Alternatives.** Accidental degeneracy of two irreps.

**Standard practice.** Show a gap equation or GL free energy with its frustration condition (P-14).

**Strongest reading.** A possibility permitted in principle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-004
- **Would settle it:** A multiband GL or BdG calculation with DFT-derived couplings.
- **Summary:** No calculation shows that RuB2 is frustrated.

### E-05: closely spaced sheets favour interorbital pairing

**Claim (verbatim).** "the nearly parallel and closely spaced Fermi-surface sheets found in RuB2 provide a favorable electronic environment for stabilizing interorbital pairing states" (Sec. V, p. 6)

**Internal evidence.** Fig. 3c,d show SOC sheets that are doubly degenerate; no pair of distinct, nearly parallel sheets is identified or quantified.

**Literature.** INT theory needs orbital degrees of freedom near each other in energy [C-006]; it does not follow from sheet geometry shown here.

**Alternatives.** The apparent pairs in Fig. S4 are Kramers partners (D-04).

**Standard practice.** Quantify sheet separation and orbital content (P-13).

**Strongest reading.** Ru-4d multiorbital character at E_F (D-02).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. S4
- **Would settle it:** Identify the sheets and their separation.
- **Summary:** The figures show no identified closely spaced distinct sheets.

### E-06: INT state as candidate

**Claim (verbatim).** "our Ginzburg–Landau analysis suggests that an internally antisymmetric nonunitary spin-triplet state is a promising candidate for the superconducting order parameter" (Abstract; Sec. V)

**Internal evidence.** Sec. V gives a symmetry classification and then a pairing matrix ansatz by analogy. No Ginzburg–Landau free energy, invariants or coefficients appear anywhere, although abstract and Sec. V attribute the suggestion to a GL analysis. The choice does not use a computed RuB2 quantity beyond 'multiorbital'.

**Literature.** The INT state is proposed for LaNiGa2 [C-006], [C-012], a system where TRSB onsets at Tc [C-002].

**Alternatives.** Two-irrep s+is or multiband s-wave states also give TRSB with a full gap; not compared.

**Standard practice.** Write the free energy and the competing states (P-14).

**Strongest reading.** INT is one literature state compatible with D2h-type symmetry that could be considered for RuB2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Abstract; C-006
- **Would settle it:** Present the GL analysis and compare alternatives.
- **Summary:** The candidate is borrowed by analogy; the stated GL analysis is not shown.

### E-07: candidate consistent with TRSB and full gap

**Claim (verbatim).** "consistent with both the observed time-reversal symmetry breaking and the fully gapped superconducting state" (Abstract; Sec. V)

**Internal evidence.** Nonunitary q ≠ 0 gives TRSB by construction. A full gap is asserted from a 'uniform amplitude Δ0'; no quasiparticle spectrum is computed. For equal-spin nonunitary states the two gaps scale as √(1 ± |q|), open for every |q| < 1 and closed only in the fully polarised limit, so the full gap is generic. The larger issue is spin–orbit coupling: the paper calls it appreciable and says it then forbids single-band TRSB, while the INT construction it borrows is made in the weak-SOC limit [C-006]; Sec. V does not state that assumption for INT.

**Literature.** Weng et al. construct a nodeless two-gap INT state for LaNiGa2 [C-006].

**Alternatives.** Strong SOC would remove the three-component d vector that allows TRSB; for |q| near 1 one gap is small.

**Standard practice.** Compute the BdG spectrum with RuB2 bands and state the SOC assumption (P-14).

**Strongest reading.** INT can be fully gapped and TRS-breaking if SOC is weak enough; not shown for RuB2. Consistency does not select it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-006
- **Would settle it:** BdG gap spectrum on the DFT-derived model including SOC.
- **Summary:** Consistency assumes weak spin–orbit coupling, which is not stated for INT, and no RuB2 spectrum is computed.

### E-08: INT can generate internal fields

**Check.** Nonunitary triplet states carry a spin polarisation without needing broken inversion [C-002], [C-006]. No magnitude is estimated for RuB2 (note, given C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established property of nonunitary states.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
