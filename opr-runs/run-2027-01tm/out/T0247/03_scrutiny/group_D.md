# Phase 3: Group D, DFT: Hall tensor and Weyl nodes

### D-01: Agreement with the earlier calculation

**Claim (verbatim).** "The current σzx in the hexagonal phase is slightly different from the previous theoretical result [29] due to minor variations in the lattice parameters, while the overall range remains consistent." (Sec. 2.3, p. 8)

**Internal evidence.** σzx at E_F digitised from the vector paths of Fig. 5b: 347 ± 10 S/cm. The curve swings between about 0 and 800 S/cm within 0.1 eV of E_F; no k mesh for the AHC is stated.

**Literature.** Ref. [29], Table II: |σzx| = 81 (Ω cm)⁻¹ for Mn3Ga, 330 for Mn3Ge; it states Mn3Ga has the smallest AHC [C-001].

**Alternatives.** Lattice constants, a slightly different E_F, k-mesh convergence or a different spin angle could each matter; none is tested.

**Standard practice.** State the k mesh, show convergence, and compare values at E_F (P-11).

**Strongest reading.** Both calculations give hundreds of S/cm or less over a ±0.5 eV window.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b; C-001
- **Would settle it:** A converged AHC at E_F with the same lattice constants as ref. [29].
- **Summary:** Fig. 5b gives about 347 S/cm at E_F; ref. [29] reports 81 S/cm for Mn3Ga, a factor of about 4, and no convergence test or lattice comparison is shown.

### D-02: Hall tensor symmetry

**Check.** Symmetry argument checked: with b_M ∥ z the m′ plane allows axial-vector components in the plane (σyz, σzx) and forbids σxy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An in-plane Hall vector is what the remaining mirror with time reversal allows.

### D-03: Degenerate plane

**Claim (verbatim).** "all bands on the kz = 2π/c plane have twofold degeneracy" (Sec. 2.3, p. 8)

**Internal evidence.** The text itself names the A–H–L line of Fig. 5a, which lies at k_z = π/c.

**Literature.** Standard Brillouin-zone convention.

**Alternatives.** A typo.

**Standard practice.** Correct notation.

**Strongest reading.** Bands are twofold degenerate on k_z = π/c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2.3, Fig. 5a
- **Would settle it:** Correct to π/c.
- **Summary:** The plane shown, A–H–L, is k_z = π/c; k_z = 2π/c is equivalent to the Γ plane.

### D-04: Weyl quartets

**Check.** Applying I and MzT to a node reproduces the listed set and chiralities; the octet stated for the hexagonal phase also checks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from inversion and the mirror with time reversal.

### D-05: Calculated AHC enhancement

**Claim (verbatim).** "This behavior is consistent with the calculated enhancement of the AHC resulting from the appearance of extra σyz tensor (Fig. 5d)" (Sec. 2.4, p. 12)

**Internal evidence.** Digitised at E_F: hexagonal σzx = 347; monoclinic σzx = 199, σyz = −201 S/cm; |σ| = √(199² + 201²) = 283 S/cm, a ratio of 0.82. At E_F ± 0.05 eV the ordering reverses (62 and 171 hexagonal; about 216 and 266 monoclinic), so the comparison is set by E_F. Averaged over ±0.05 to ±0.25 eV, the monoclinic vector is not larger. σzx keeps its sign; the sign relative to the net moment is not given.

**Literature.** With the 81 S/cm of ref. [29] for the hexagonal phase the monoclinic value would be larger [C-001], which is why convergence matters.

**Alternatives.** A shifted E_F or a powder average could change the ratio; neither is given.

**Standard practice.** Compare magnitudes at a stated E_F with a powder average (P-11).

**Strongest reading.** A second tensor component appears in the monoclinic phase; no enhancement at E_F is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,d
- **Would settle it:** Converged values at E_F and their powder average, with the sign relative to the magnetisation.
- **Summary:** At E_F the calculated magnitude falls from about 347 S/cm to about 283 S/cm (σzx 199, σyz −201), so no enhancement is shown at E_F.

### D-06: Weyl transition

**Claim (verbatim).** "More importantly, the MST fundamentally alters both the multiplicity and distribution of Weyl nodes, thereby driving a topological Weyl phase transition to a distinct Weyl state" (Sec. 1, p. 4)

**Internal evidence.** Fig. 6a,c show different node distributions (nodes within ±10 meV of E_F). The drop from octets to quartets follows from the lost symmetries. Node counts, positions and energies are not tabulated.

**Literature.** Yang et al. tabulate Weyl nodes for hexagonal Mn3Sn and Mn3Ge [C-002].

**Alternatives.** A different spin angle in the hexagonal phase (B-03) would move the nodes; Weyl nodes exist in both phases, so the change is a rearrangement of nodes, not a change of a topological invariant that the paper identifies.

**Standard practice.** List nodes with energy and chirality, and test robustness to the magnetic angle (P-12).

**Strongest reading.** DFT on the two refined cells, with the chosen spin structures, gives Weyl nodes of different number and arrangement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002
- **Would settle it:** A node table for both phases and an ARPES or single-crystal transport test.
- **Summary:** As a DFT prediction for the assumed structures the node sets differ, as symmetry requires; there is no node table, the magnetic inputs are not unique and nothing measures the nodes.

### D-07: Type-II to distinct state

**Claim (verbatim).** "These cooperative changes in lattice and magnetic symmetries reorganize Weyl nodes, driving a transition from a primary type-II Weyl state to a distinct Weyl state" (Abstract)

**Internal evidence.** Fig. 6b and 6d each show one pair along one cut. The Discussion hedges: the change "could be accompanied" by a change of type, then calls it a type-I state.

**Literature.** Type-II is defined by an overtilted cone [C-015].

**Alternatives.** Both phases may host both types.

**Standard practice.** Classify all nodes near E_F by their tilt (P-12).

**Strongest reading.** At least one type-II pair in the hexagonal calculation and at least one type-I pair in the monoclinic one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b,d, Sec. 3.3
- **Would settle it:** Tilt classification of every node within a stated energy window.
- **Summary:** One band cut per phase shows one tilted and one upright crossing; nothing shows that type-II nodes predominate before the transition or not after it.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
