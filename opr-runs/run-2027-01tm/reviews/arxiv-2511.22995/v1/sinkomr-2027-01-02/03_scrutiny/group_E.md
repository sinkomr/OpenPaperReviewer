# Group E scrutiny: calculated topology

### E-01: SOC near EF

**Check.** Fig. 3(a) shows nearly coincident curves near EF, with visible splittings near −0.7 and −1.3 eV (P-16). Double degeneracy follows from inversion and time-reversal symmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figure and symmetry carry it.

### E-02: SOC scaling argument

**Check.** The hydrogen-like fine-structure splitting scales as Z⁴ / [n³ l(l+1)], not simply as 1/l, and applies to one-electron ions; the screened valence states of In 5p and La 5d are not described by nuclear Z⁴ (textbook result; ref. 35 not opened). The observed ordering (larger splitting in In 5p bands) comes from the DFT itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3(a)
- **Would settle it:** quoting the atomic spin–orbit constants of In 5p and La 5d instead.
- **Summary:** The qualitative outcome stands; the formula invoked does not explain it.

### E-03: continuous gap between bands 48 and 50

**Claim (verbatim).** "…the band crossings between the 48th and 50th bands around the M point are fully gapped, yielding a continuous gap throughout the entire BZ." (p. 5)

**Internal evidence.** Fig. 3(b) shows separated bands 48 and 50 along the plotted lines. Only high-symmetry lines are shown, so the "entire BZ" is not displayed. The symmetry argument names X–M, M–Γ and X–R, all C2v; Γ–X, Γ–R and M–R have higher symmetry that can protect crossings and are settled only by the plot.

**Literature.** Ref. 36 states that a rotation symmetry protects a crossing of bands with different representations, shown for C4 in Cd3As2 (C-007); it does not discuss C2v, so it supports the argument only by implication.

**Alternatives.** Crossings at general k are not generic with inversion, time reversal and SOC, so a full gap is plausible.

**Standard practice.** Minimum direct gap over a dense k mesh (P-26).

**Strongest reading.** Bands 48 and 50 are separated on the plotted paths and very probably everywhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), p. 5
- **Would settle it:** minimum 48–50 separation on a dense mesh.
- **Summary:** Shown on high-symmetry lines only.

### E-04: Z2 = 1

**Claim (verbatim).** "As listed in the table, the resulting Z2 = 1, confirming the nontrivial topological character of La3In." (p. 5)

**Internal evidence.** Recomputed from the table over bands 38–48: δ(Γ) = +1, δ(X) = −1, δ(M) = −1, δ(R) = −1. With three X and three M points the product is −1, so ν0 = 1 (P-15). Lower bands, not listed, are La 5s, 5p and In shells on Wyckoff sites whose combined parity is the same at every TRIM, so they do not change ν0 (reviewer's derivation). The invariant belongs to the 48–50 gap, most of which lies above EF, since the electron count puts the average filling near band 46 (reviewer's count, assuming In 4d in the valence).

**Literature.** The method is that of ref. 37 (C-006).

**Alternatives.** Functional dependence of the band order; not tested.

**Standard practice.** Wilson-loop cross-check (optional).

**Strongest reading.** As claimed, for the gap between bands 48 and 50 in PBE.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The tabulated parities give a strong index of 1.

### E-05: surface states in a gap above EF

**Check.** Fig. 4 shows sharp surface features at M̄ inside regions of low bulk weight at about +0.30 eV (La(2)) and +0.55 eV (LaIn) (P-16). Their character is judged in E-06.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The calculated spectra show the states.

### E-06: Dirac surface states of topological origin

**Claim (verbatim).** "The robust Dirac surface states SS3 and SS4, protected by time-reversal symmetry, appear clearly within the bulk gap, confirming their topological origin." (p. 5)

**Internal evidence.** SS3 (Fig. 4 inset, `figures/fig4_insets.png`) is an upper and a lower split pair separated at M̄ by about 0.05 ± 0.02 eV, so nothing crosses at the quoted 0.30 eV; each pair is degenerate at M̄. SS4 is one hole-like split pair meeting at M̄. These are Kramers crossings, which any spin-split surface band has at this momentum. No branch is shown connecting the two sides of a gap.

**Literature.** By ref. 37 (C-006), the surface fermion parity is the product of the parities δ of the two bulk TRIM projecting onto a surface TRIM. From the paper's table: Γ̄ −1, X̄ +1, M̄ +1. So surface states cross the gap an odd number of times on paths from Γ̄ to M̄ or to X̄. This fixes neither a Dirac cone at M̄ nor which branches carry the crossing.

**Alternatives.** Ordinary (Rashba-split) surface states are consistent with what is shown. So is SS3 or SS4 being part of the branch that the index requires; the paper does not trace it.

**Standard practice.** Follow branches from valence to conduction continuum and count crossings between surface TRIM (P-26).

**Strongest reading.** SS3 and SS4 are calculated surface states with Dirac-like Kramers crossings at M̄, in a material whose index requires topological surface states in the 48–50 gap. That these are those states is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 insets, Fig. 3(b) table; C-006
- **Would settle it:** surface spectra along Γ̄–M̄ and Γ̄–X̄ with the branches crossing the 48–50 gap traced, at higher resolution.
- **Summary:** Kramers crossings at M̄ are shown; that SS3 and SS4 are the topological states is not.

### E-07: disentangled and termination-resilient

**Claim (verbatim).** "These states are well disentangled from bulk bands, reflecting their symmetry-protected and termination-resilient nature" (p. 5)

**Internal evidence.** Both terminations host states at M̄, which is the best case for the claim. But the lower SS3 branch sits at the edge of a bulk continuum. The two terminations give different states (a gapped double pair against a single hole-like pair) at energies 0.25 eV apart, which is termination dependence.

**Literature.** Surface-state details depend on the surface Hamiltonian; only the parity of crossings is fixed (C-006).

**Alternatives.** Not applicable.

**Standard practice.** Varying surface potential (P-26).

**Strongest reading.** SS4 and the upper SS3 pair are visibly separate from the continuum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: Fig. 4
- **Would settle it:** calculations with perturbed surface potential.
- **Summary:** The figure shows strong termination dependence, not resilience.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06
- Registry changes made in this phase: none
