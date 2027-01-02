# Group E: First-principles calculations and topology

### E-01: Co states dominate near EF

**Check.** Fig. 7b shows Co-1 about 11, Co-2 about 5, Co-3 about 2 and Y below 1 states/eV/u.c. at EF. The Co-1 lead reflects partly that it is the most numerous Co site; per atom the ordering may differ, which the paper does not state.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Total Co-1 weight is largest in Fig. 7b.

### E-02: Database indicates likely Weyl states

**Claim (verbatim).** "According to the Topological Magnetic Materials database [61-64], YCo3 is considered likely to host Weyl states near the Fermi level." (p. 7)

**Literature.** Robredo et al. [64] list Y1Co3 (MSG 166.101): enforced semimetal at U = 0, 2, 3 and 4 eV, and at U = 1 eV a phase with η4I = 2, labelled AXI/3DQAH (C-007). Their enforced-semimetal class means that bands cross along a momentum path with the Fermi level crossing both. In a ferromagnet with spin-orbit coupling, such crossings on the threefold axis are expected to be Weyl points (reviewer's symmetry judgement; the entry does not say "Weyl"). [62]'s arXiv copy does not list YCo3 (C-022); [61] and [63] were not opened.

**Alternatives.** Not applicable.

**Strongest reading.** As written: "likely" is a fair reading of the entry, for La-free YCo3 and depending on U.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The cited database entry has symmetry-enforced crossings at four of five U values, consistent with likely Weyl states.

### E-03: Crossings within a few meV of EF

**Check.** In Fig. 7a the arrows A and B− mark crossings close to EF. The plot cannot resolve 4–5 meV, and DFT band positions for this correlated 3d compound are not accurate to that level; U, lattice and La are not treated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a
- **Summary:** The calculated crossings are near EF as plotted.

### E-04: B− has chirality −1

**Claim (verbatim).** "…we determined that the point B− carries a chiral charge of −1, which unambiguously identifies it as a Weyl point." (p. 7)

**Internal evidence.** p. 7 says only that node position and chirality were calculated. No method (Wannier model, Wilson loop, Berry flux), node coordinates, gap or numerical result is shown, and the methods section does not mention a chirality calculation.

**Alternatives.** A symmetry-protected or slightly gapped crossing on Γ–T; chirality depends on the numerics.

**Standard practice.** Node coordinates and energy, and the computed flux or Wilson loop (P-22).

**Strongest reading.** The authors report a value; it cannot be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3, 7
- **Would settle it:** the Wilson-loop result and node coordinates.
- **Summary:** The chirality is asserted with no stated method or supporting data.

### E-05: B+ as time-reversal counterpart of B−

**Claim (verbatim).** "Its time-reversal counterpart, the point B+, carries a chiral charge of +1, forming a Weyl pair with the point B−." (p. 7)

**Internal evidence.** The calculation is for the ferromagnetic state, in which time-reversal symmetry is broken (C-004 states the same for ferromagnetic Co3Sn2S2). In Fig. 7a, B+ lies about 60 meV above EF while B− is at about 0. In the centrosymmetric R-3m structure, the partner of a node at k is its inversion image at −k, at the same energy with opposite chirality. Two points at different energies are not symmetry partners. If the space group were R3m (A-01), inversion would not be available either.

**Alternatives.** B+ could be a different node of opposite chirality; then it is not a "counterpart".

**Strongest reading.** Two calculated crossings of interest exist; they are not symmetry-related partners. No conclusion uses the pairing: the Conclusion (pp. 7–8) rests on crossings near EF and on Weyl nodes generally, so correcting the sentence leaves the conclusions as judged.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7a, p. 4, p. 7; C-004
- **Would settle it:** listing all nodes with coordinates, energies and chiralities.
- **Summary:** A ferromagnet has no time-reversal partner, and the two points are at different energies.

### E-06: Calculations support intrinsic AHE and ANE

**Claim (verbatim).** "Below TC, we observe pronounced intrinsic AHE and ANE, which are supported by the firstprinciples calculations." (p. 2)

**Internal evidence.** Fig. 7 gives bands and density of states. No anomalous Hall or Nernst conductivity, Berry curvature or magnetic moment is calculated.

**Alternatives.** Any ferromagnet has crossings near EF in a dense band structure; their presence does not fix the size or sign of σxy or αxy.

**Standard practice.** Integrate the Berry curvature and compare with experiment, as Wang et al. did for Co3Sn2S2 (C-004) (P-23).

**Strongest reading.** The calculations show bands near EF that could carry Berry curvature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, Fig. 7
- **Would settle it:** calculated σxy(EF) and αxy(T) with the computed moment.
- **Summary:** No transport quantity is calculated.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
