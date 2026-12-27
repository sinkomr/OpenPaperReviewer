# Group C: Symmetry analysis and k·p model

### C-01: Bulk inversion asymmetry can be neglected

**Claim (verbatim).** "The bulk inversion symmetry breaking terms in HgTe are insignificant, typically of the order of ∼ 1 meV [17, 18], and can be neglected in the modelling of many transport experiments." (p. 4)

**Internal evidence.** The main text then works "in the inversion symmetric limit" (p. 4) and says BIA terms "would also contribute to the antisymmetric perturbation and enter into HA" (p. 6). SI D says the opposite about the calculation actually done: "We have included non-axial and bulk inversion asymmetric contributions, with the standard coefficient values [23]." Which calculation Figs. 3 and 4 show is therefore unclear (P-3). The size matters here: a term of ∼ 1 meV that anticommutes with isoparity is larger than the isoparity splitting it would compete with (αj = 0.38 meV, C-07) and equal to the crossover scale the paper quotes (D-09). If Figs. 3–4 do include BIA, the near-±1 isoparity at ΔV = 0 in Fig. 4(b) shows that its projected effect on these LLs is small, which would justify the neglect for this purpose; but the paper does not say so.

**Literature.** That BIA terms anticommute with isoparity is derived in [19] (Eq. 21) [C-001], which also says they are "typically weaker than the symmetric terms". The ∼ 1 meV figure from [17], [18] was not checked (books, not opened) [C-006, unverified].

**Alternatives.** Not applicable.

**Standard practice.** P-29: show the k·p result with and without BIA.

**Strongest reading.** BIA terms are small compared with the symmetric k·p terms; whether they are negligible against a 0.4 meV splitting is not shown, and the paper is inconsistent about whether they were included.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; p. 6; SI D; C-001
- **Would settle it:** Fig. 4(a,b) recomputed with BIA switched off and on, with the change in αj and ⟨P̃z⟩ at ΔV = 0.

### C-02: Definition of isoparity

**Check.** Eqs. (2)–(3) reproduce R(mz) and Q exactly as in [19] (Eqs. 8 and 23) [C-001]; Q = iR(mz) is recomputed correctly. Commutation with the Kane Hamiltonian is shown in [19].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: A perpendicular field preserves isoparity and lifts the degeneracy

**Claim (verbatim).** "The magnetic field in z direction preserves the symmetry under reflection in z, so that isoparity P̃z remains a good quantum number, but it lifts the degeneracy between P̃z = ±1 eigenstates [19]." (p. 5)

**Internal evidence.** Fig. 3(a) colours the symmetric-potential LLs red and blue (⟨P̃z⟩ = ±1) and shows pairs with the same index split in density.

**Literature.** [19] states: "In a finite perpendicular magnetic field B = Bz ẑ the block degeneracy is lifted, but each Hamiltonian eigenstate is still" an isoparity eigenstate, and derives that Zeeman and orbital terms preserve isoparity for B ∥ z [C-001]. [19] works with quantum wells; the symmetry argument does not depend on thickness and applies to the 70 nm layer.

**Alternatives.** Not applicable to a symmetry statement.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(a); C-001

### C-04: The starred states have isoparity ±1

**Check.** In Fig. 3(b) the |Γ6,+½⟩, |Γ8,+3/2⟩, |Γ8,−½⟩ components look even and |Γ6,−½⟩, |Γ8,+½⟩, |Γ8,−3/2⟩ odd, and the Q entries match Eq. (3); the eigenvalue +1 follows. The envelope functions extend across the whole 70 nm layer, not only near the interfaces, which shows strong overlap of the two surface states at this field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: An asymmetric potential breaks isoparity

**Check.** Fig. 3(e,f) shows the starred states weighted towards one interface each with ΔV = 5 meV, and Fig. 3(d) shows ⟨P̃z⟩ near 0 and many LL crossings. The linear potential is a simplification (SI D, P-30), which does not affect this qualitative statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: The electric field anticommutes with isoparity

**Check.** [19] Eq. (17) gives [V^even, Q] = 0 and {V^odd, Q} = 0, so the odd part of the potential anticommutes with isoparity [C-001]. The abstract of [20] confirms that gate-induced structural inversion asymmetry breaks this symmetry in effective models [C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Two-level model reproduces the k·p levels

**Claim (verbatim).** "For the highlighted pair of Landau levels, the fit parameters are Ej = 7.38 meV, αj = 0.38 meV, and s = 0.35. ... we observe good agreement between the perturbation theory and the k · p result." (p. 6)

**Internal evidence.** Fig. 4(a) shows the k·p dots lying on the fitted Eq. (6) curves for five pairs over ΔV = −1 to 6 meV; Fig. 4(b) shows ⟨P̃z⟩ from k·p agreeing with ±α/ΔE from Eq. (8). Ej and αj are taken from ΔV = 0 and s from the large-ΔV slope; no residuals are given, but deviations in the plot are smaller than the symbol size. Read from Fig. 4(a), the starred levels sit at about 7.0 and 7.8 meV, consistent with Ej ± αj = 7.00 and 7.76 meV. The level crossings near ΔV = 5 meV between levels of different pairs are not part of the two-level model, which the paper's model does not claim to describe.

**Literature.** Not applicable.

**Alternatives.** Not applicable; this is model against model.

**Standard practice.** P-28: the functional form follows from the two-level Hamiltonian and fits the calculated points.

**Strongest reading.** As written, for the pairs shown at 0.75 T.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)

### C-08: Crossover at ∆V = 1.1 meV

**Check.** αj/s = 0.38/0.35 = 1.09 meV, as stated, and the dotted lines in Fig. 4(b) cross the k·p curves near ±1 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group C summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-06, C-07
- Registry changes made in this phase: none
