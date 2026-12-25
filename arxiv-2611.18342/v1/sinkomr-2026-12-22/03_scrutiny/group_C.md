# Phase 3: group C, Symmetry and k.p theory

### C-01: Isoparity conservation

**Check.** iR(mz) = diag(1,-1,1,-1,1,-1,-1,1) equals Q in Eq. (3). Ref. [19] [C-005] shows isoparity commutes with the inversion-symmetric k.p Hamiltonian, including perpendicular B.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2), (3); C-005
- **Summary:** Follows from the symmetry and matches Ref. [19].

### C-02: BIA neglected

**Claim (verbatim).** "The bulk inversion symmetry breaking terms in HgTe are insignificant, typically of the order of ∼ 1 meV [17, 18], and can be neglected in the modelling of many transport experiments." (Sec. II.B, p.5)

**Internal evidence.** The quoted BIA scale (about 1 meV) exceeds the fitted alpha_j = 0.38 meV by a factor of about 2.6, so its size alone does not justify neglect here. The k.p runs include BIA (SI D) and Fig. 4b still gives |P| close to 1 at dV = 0 for the highlighted pair, so its matrix element within that pair is small.

**Literature.** Refs. [17], [18] are books and were not opened.

**Alternatives.** BIA could give a finite isoparity-antisymmetric term at u = 0; the numerics bound it for one pair only.

**Standard practice.** State the matrix element of BIA within each fitted pair (P-15).

**Strongest reading.** BIA has little effect on the highlighted pair in this k.p model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; p.6 (alpha = 0.38 meV); SI D; Fig. 4b
- **Would settle it:** k.p splitting and isoparity at dV = 0 with and without BIA for all five pairs.
- **Summary:** A 1 meV term is not small against 0.38 meV; the numerics, not this scale, justify neglect.

### C-03: Isoparity of the calculated wave functions

**Check.** In Fig. 3b the Q = +1 components are even in z and the Q = -1 components odd; Fig. 3c is the reverse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Parities of the plotted envelopes match Q.

### C-04: Field lifts the isoparity degeneracy

**Check.** Fig. 4a shows pairs split by about 0.3 to 1.1 meV at dV = 0 and 0.75 T; Fig. 3a shows the two isoparity branches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 4a; C-005
- **Summary:** The computed spectrum shows the split pairs.

### C-05: Asymmetric potential localises the states

**Check.** Fig. 3e and 3f show weight concentrated at one interface for dV = 5 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in the calculated envelopes.

### C-06: Eigenstates are symmetric and antisymmetric combinations

**Claim (verbatim).** "These isoparity eigenstates are symmetric and antisymmetric combinations of the top and bottom surface states, so that the usual picture where the two topological surface states are independent is not valid in this regime." (Sec. III, p.8)

**Internal evidence.** Figs. 3b and 3c show states with equal weight on both interfaces and definite isoparity; Fig. 4b keeps |P| near 1 for small dV. 'Symmetric and antisymmetric' refers to isoparity, which includes the orbital signs Q.

**Literature.** Ref. [19] [C-005] gives the symmetry; Zyuzin and Burkov [C-001] treat the same structure for hybridized films.

**Alternatives.** Under an exact symmetry, split eigenstates must have definite isoparity whatever splits them.

**Standard practice.** Numerical evidence only; no experiment probes the wave function (stated as model interpretation).

**Strongest reading.** In the calculation, for nondegenerate pairs at equal density, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3c; C-005
- **Summary:** The k.p states at zero imbalance sit on both surfaces with definite isoparity.

### C-07: Symmetry induces the spin splitting

**Claim (verbatim).** "This phenomenon originates in structural inversion symmetry, which remarkably induces a spin splitting" (Abstract)

**Internal evidence.** The paper's own model has a two-fold degenerate H0 (p.6): inversion symmetry at B = 0 splits nothing. The split appears only in a field. For two states |t> and |b> = M|t> exchanged by a mirror M that commutes with H, <t|H|t> = <b|H|b> and E = <t|H|t> ± |<t|H|b>|, so 2 alpha = 2|<t|H|b>|: it vanishes unless the two surface states overlap. Figs. 3b and 3c show they do in the k.p calculation. The paper notes density at both surfaces (p.7) but does not tie the splitting to this overlap or show how alpha depends on it.

**Literature.** Zyuzin and Burkov [C-001] state that the splitting of n != 0 levels needs both Zeeman coupling and hybridization and vanishes without either; Li et al. [C-002] find that all integer plateaus appear when both are nonzero. Ref. [7] [C-003] argued that in 70 nm HgTe the two surfaces stay degenerate in a field because hybridization is negligible (estimated decay length 2-3 nm). The preprint cites [7] without addressing that argument; its k.p wave functions imply a much longer decay.

**Alternatives.** (1) Field-activated inter-surface hybridization: supported by Figs. 3b, 3c, not identified as the cause. (2) Interaction-enhanced splitting: e^2/(4 pi eps0 eps l_B) = 1.44 eV nm / (21 x 29.6 nm) = 2.3 meV at 0.75 T with eps = 21 (the HgTe value in Ref. [8]), larger than alpha = 0.38 meV; this is a scale, not a prediction, and nothing excludes a contribution. (3) Residual imbalance from the gates: disfavoured by the symmetry of the map.

**Standard practice.** A thickness series, or the calculated alpha against thickness, would show the coupling (P-12). Activation or tilted-field data would measure the splitting (P-13).

**Strongest reading.** At equal density the structural symmetry makes the field-split partners isoparity eigenstates shared between the surfaces; the calculated splitting then accounts qualitatively for both plateau parities.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II.C (H0 isoparity-degenerate); Sec. II.B; C-001; C-002; C-003
- **Would settle it:** alpha from k.p for several HgTe thicknesses, showing it vanishing as the surfaces decouple, and a measured gap to compare.
- **Summary:** The splitting comes from field plus inter-surface coupling; symmetry only classifies the states.

### C-08: Contrast with two-dimensional systems

**Claim (verbatim).** "This is in contrast with two-dimensional systems, where spin splitting is caused by absence of inversion symmetry." (Abstract)

**Internal evidence.** Secs. I and III specify gate-induced Rashba splitting. The abstract drops that restriction.

**Literature.** The paper's own Sec. II.C treats a Zeeman-type term that exists with inversion symmetry.

**Alternatives.** Zeeman splitting occurs in two-dimensional systems with inversion symmetry.

**Standard practice.** Wording only.

**Strongest reading.** Zero-field (Rashba) spin splitting in two dimensions requires broken inversion symmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I; Sec. III
- **Would settle it:** Say 'zero-field (Rashba) spin splitting'.
- **Summary:** True for zero-field Rashba splitting, not for spin splitting in general.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06, C-07
- Registry changes made in this phase: none
