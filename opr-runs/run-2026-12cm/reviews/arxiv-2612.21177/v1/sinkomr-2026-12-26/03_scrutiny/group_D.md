# Group D: Band-node correspondence

### D-01: Exchanging operations force nodes

**Check.** Checked both cases: RG = G gives NM* = -NM*; RG = -G gives Re(NM*) = -Re(NM*) using Eq. (5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eq. (12) with RG = G or -G.

### D-02: Four nodal planes in MnTe

**Check.** The mirror normal to c and the three c-glides exchange the Mn layers; this gives the g-wave set of planes, l = 0 and three through K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Mirror at z = 1/4 and three c-glides carry c/2 and exchange sublattices.

### D-03: Band splitting obeys the same sign

**Check.** This is the standard spin-group result without spin-orbit coupling; Figs. 1c and 4 are consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard nonrelativistic collinear spin-group relation.

### D-04: NMI nodes contain band nodes

**Claim (verbatim).** "The nodes of Re(NM ∗ ) therefore include every symmetry-enforced node of the nonrelativistic splitting, whereas the converse holds only for planes fixed by a sublattice-exchanging operation" (p. 5; Abstract)

**Internal evidence.** Eqs. (12) and (13) carry the same chi_R, and the plane-fixing and plane-reversing cases match.

**Literature.** Consistent with McClarty et al. on the vanishing of the real part [C-001].

**Alternatives.** Zeros of Re(NM*) from site positions add planes (D-06), as the paper says. This concerns planes through the origin.

**Standard practice.** No measurement is needed for a symmetry statement; it presupposes the sublattice assignment. (P-15)

**Strongest reading.** Supported as written for planes through the origin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (12)-(13)
- **Summary:** Every operation forcing a band-degenerate plane also forces Re(NM*) to vanish there.

### D-05: Calculations for four altermagnets

**Claim (verbatim).** "Calculations for CrSb, MnF2 , α-Fe2 O3 , and CuFeS2 show that the NMI nodal planes contain the spin-degenerate planes of the bands across hexagonal, tetragonal, trigonal, and non-centrosymmetric lattices, in metals and insulators" (p. 2; Abstract; Fig. 4)

**Internal evidence.** Fig. 4 shows maps with the stated planes and bands degenerate or split along the chosen paths. The paths sample lines, not whole planes, so this illustrates rather than tests D-04.

**Literature.** None.

**Alternatives.** Degeneracy on a plane is guaranteed by symmetry in the calculation.

**Standard practice.** DFT meshes and cutoffs are not given.

**Strongest reading.** Supported as an illustration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Fig. 4 maps and bands agree with the symmetry argument.

### D-06: Hematite has an extra NMI node

**Check.** Checked: the Fe set {z, z+1/2} with opposite spins gives M = 0 for even l, and R-3c has no mirror normal to c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fe sites map onto each other under c/2, so M vanishes at even l; no R-3c mirror at l = 0.

### D-07: MnF2 map

**Check.** Rederived from the F positions; McClarty et al. give the same product of sines [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Rederived; same form in McClarty et al.

### D-08: CuFeS2 real part

**Check.** Re(NM*) is even in G by Eq. (5) regardless of inversion, and Fig. 4d is consistent with this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eq. (12) holds without inversion; the imaginary part is separate.

## Group D summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
