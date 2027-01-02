# Group D: Insulating phase and the transition

### D-01: Change in band topology accompanies the MIT

**Claim (verbatim).** "Here, we demonstrate how the prototypical material of K2 Cr8 O16 undergoes a ferromagnetic MIT accompanied by a change in band topology." (abstract)

**Internal evidence.** Calculation only: crossings above EF in the U = 0 tetragonal metal (Fig. 3c); "Z4 index = 0" for the U = 4 monoclinic insulator (p. 4), which has a gap only after a rigid 0.12 eV increase (SM S3A). No measurement probes topology.

**Literature.** Zhao et al. predicted the metallic-phase Weyl points [19] [C-005].

**Alternatives.** The difference may follow from comparing different U values and an adjusted gap rather than from the transition.

**Standard practice.** Same functional for both structures; all indices; ideally a transport or spectroscopy probe (P-13).

**Strongest reading.** In these DFT settings the metal has band crossings above EF and the insulator has a trivial Z4 value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 4, SM S3A; C-005
- **Would settle it:** both phases computed at matched U, without a shift, with all invariants.
- **Summary:** A calculated contrast exists, but it is not measured and mixes settings between phases.

### D-02: Weyl points removed by translation-symmetry reduction

**Claim (verbatim).** "the disappearance of Weyl points is a direct consequence of translation symmetry reduction due to the tetragonalto-monoclinic structural distortion, establishing the MIT as a topological phase transition within the FM state." (p. 4)

**Internal evidence.** SM S3B says Wannier models of both phases were searched for nodes, but only metallic-phase results are tabulated. The two calculations differ in U as well as structure, so the cause is not isolated. Breaking translation symmetry removes Weyl points pairwise by folding opposite charges together; that needs node separation qCDW, which C-05 contradicts. Small distortions otherwise move Weyl points but do not delete them. The metallic nodes are 0.1 eV above EF, so gapping the spectrum at EF does not by itself require their removal. SM S3A states that the monoclinic gap was raised by 0.12 eV to reach 40 meV, implying the computed bands overlap by about 80 meV.

**Literature.** [17] obtains a 0.03-0.13 eV gap from the distorted structure at U = 2-3 eV without a shift [C-002]; Kim et al. obtain 0.125 eV [C-003].

**Alternatives.** Nodes annihilating because of the larger exchange-correlation splitting at U = 4 eV.

**Standard practice.** Follow the nodes along the distortion amplitude at fixed U (P-3, P-13).

**Strongest reading.** The monoclinic structure has a different symmetry; how or whether nodes vanish is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: p. 4, Fig. 3, SM S3A
- **Would settle it:** node trajectories as the distortion is switched on, at one U.
- **Summary:** Neither the mechanism nor the removal is demonstrated, and structure and U change together.

### D-03: Insulator is trivial (Z4 = 0)

**Claim (verbatim).** "By calculating the parity eigenvalues at all time-reversal invariant momentum points [35], we confirm that the insulating monoclinic phase is a trivial insulator (i.e., Z4 index = 0)." (p. 4)

**Internal evidence.** No parity table, Z2 indices or Chern numbers. The gap depends on the rigid shift (SM S3A).

**Literature.** Inversion-symmetric insulators without time reversal are classified by the parities and three Chern numbers [C-010]; one index alone does not fix triviality. A ferromagnet may have nonzero Chern numbers.

**Alternatives.** Layered Chern or weak phases with Z4 = 0.

**Standard practice.** Report all indices (P-12).

**Strongest reading.** Z4 = 0 for the shifted DFT+U bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; C-010
- **Would settle it:** parity counts at the eight points and the Chern vector.
- **Summary:** Z4 = 0 alone does not establish a trivial insulator.

### D-04: Degeneracy lifting opens the gap

**Claim (verbatim).** "Across the MIT, the distorted octahedral complex breaks the degeneracy between dxz and the dyz orbitals, thereby opening a gap." (conclusion)

**Internal evidence.** The calculation adds U = 4 eV and then a 0.12 eV shift to get a 40 meV gap (SM S3A); neither Fig. 3d's caption nor the main text mentions the shift. So distortion plus U did not open a gap here, and no test isolates dxz/dyz splitting.

**Literature.** A gap from the distorted structure with U is reported by [17] (U = 2-3 eV), Kim et al. and [38] [C-002, C-003, C-004]; [17] and Kim et al. attribute it to tetramer formation in the four-chain column.

**Alternatives.** Cr-O bond alternation (Peierls) with U.

**Standard practice.** Disclose shifts where bands are plotted (P-4).

**Strongest reading.** The distorted structure with on-site U is insulating, as earlier work found.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM S3A, Fig. 3d; C-002; C-003
- **Would settle it:** unshifted bands and orbital-resolved analysis against distortion amplitude.
- **Summary:** Earlier work supports a distortion-plus-U gap; this calculation needed an added shift and does not show the orbital mechanism.

### D-05: Correlations stabilise the insulator

**Claim (verbatim).** "where electron correlations play a key role in stabilizing the insulating state" (abstract)

**Internal evidence.** U = 4 eV is used for the insulator; the paper shows no U = 0 monoclinic comparison.

**Literature.** Kim et al. find no gap and no structural instability without U [C-003]; [38] finds strong correlations and distortion necessary [C-004].

**Alternatives.** Distortion alone: excluded in those calculations.

**Standard practice.** U dependence (P-3).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Established by earlier calculations with and without U, though not tested in this paper.

### D-06: Topological MIT established

**Claim (verbatim).** "Instead, we establish the transition as a topological MIT within the ferromagnetic phase (topological-FM-MIT)" (abstract)

**Internal evidence.** Rests on D-01 to D-04. No measurement of topology, no demonstration that node removal drives or defines the transition (D-02), triviality incompletely shown (D-03), computed gap adjusted (D-04). The Weyl points are above EF in a metal with other Fermi surfaces (Fig. 3c).

**Literature.** Earlier work explains the MIT as a correlation-assisted Peierls distortion [C-002, C-003, C-004].

**Alternatives.** A structural Peierls-type MIT in which distant band crossings are incidental.

**Standard practice.** Show that the change of invariant is tied to the gap opening at EF (P-5).

**Strongest reading.** The calculated metal has Weyl crossings 0.1 eV above EF; the transition is not thereby shown to be topological in origin or character.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 3, p. 4, SM S3A; C-002
- **Would settle it:** a topological response or surface state that changes at TMIT, or a calculation showing nodes at EF gapped by the transition.
- **Summary:** Bands crossing far from the gap do not make the transition a topological one.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
