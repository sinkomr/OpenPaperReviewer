# Group F: Altermagnetism and transport

### F-01: Both phases altermagnetic

**Claim (verbatim).** "Furthermore, both magnetic structures belong to symmetry classes compatible with altermagnetism." (Abstract; §5)

**Internal evidence.** FINDSPINGROUP output is described, not reproduced.

**Literature.** Ref. 30 Table 1 [C-006]: spin space group analysis gives g-wave altermagnetism in every phase. The tool is described in ref. 28 [C-017].

**Alternatives.** None that changes the classification; it does not depend on the in-plane azimuth at the spin-group level.

**Standard practice.** Met for a symmetry statement.

**Strongest reading.** As written. The statement is not new to this paper.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §4 p. 15; C-006
- **Summary:** Ref. 30 independently lists hematite as g-wave altermagnetic in all its magnetic phases.

### F-02: Spin textures with SOC

**Claim (verbatim).** "they both exhibit a g-wave spin texture without SOC, whereas the C2/c structure exhibits an s-wave texture and the low-temperature R-3c structure a d-wave spin texture when SOC is included." (§4, p. 15)

**Internal evidence.** No output, basis functions or coordinate frame.

**Literature.** g-wave without SOC agrees with ref. 30 [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Give the spin-group symbol, input file and allowed k-polynomials (P-2).

**Strongest reading.** s-wave for a group that allows a net moment is as expected.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-017
- **Would settle it:** The mcif/scif input and the program's output.
- **Summary:** The g-wave part agrees with ref. 30; the program output for the SOC textures is not given.

### F-03: Anomalous Hall symmetry

**Claim (verbatim).** "For the C2/c structure, the AHE is forbidden without SOC, whereas SOC permits a nonzero yz component of the anomalous Hall conductivity, σyz=−σzy. In contrast, the AHE is symmetry-forbidden both with and without SOC for the low-temperature R-3c structure." (§4, p. 15)

**Internal evidence / calculation.** The Hall vector is axial. In R-3c (point group -3m, no primed operations) its components transform as nontrivial irreps (A2g ⊕ Eg), so it vanishes. In 2/m it may lie along the twofold axis only, so yz requires that axis to be x; the frame is not stated. In 2'/m' it lies perpendicular to the axis.

**Literature.** Ref. 30 gives (0,0,0) for R-3c and all three components allowed by Néel direction for the canted phase [C-006].

**Alternatives.** C2'/c' (E-04).

**Standard practice.** State the Cartesian frame.

**Strongest reading.** AHE forbidden below T_M, allowed above.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 7; C-006
- **Would settle it:** The frame definition and the choice of in-plane group.
- **Summary:** The R-3c result stands; the yz form holds for C2/c in a frame with x along the twofold axis, and would differ for C2'/c'.

### F-04: Vanishing dipoles

**Check.** Tables 6 and 7 both list −x,−y,−z with +1. The three quantities are odd under inversion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 6, Table 7
- **Summary:** Both structures keep an unprimed inversion centre, which forbids these inversion-odd tensors.

### F-05: Consistency with earlier work

**Claim (verbatim).** "These results are consistent with the established altermagnetic character of hematite and with the symmetry-dependent transport behaviour reported in previous theoretical and experimental studies [29,30]." (§4, p. 15)

**Internal evidence.** Asserted.

**Literature.** Ref. 29 (arXiv version) lists Fe2O3 in its table of magnetic point groups admitting a Hall vector, under point group -1; it does not classify hematite as altermagnetic or treat the Morin transition [C-005]. Ref. 30 reports Hall transport in Ti-doped films with a field-induced signal and XMCD imaging [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Say where the cited work differs.

**Strongest reading.** Consistent on altermagnetism and on the absence of a zero-field Hall vector in the c-axis phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; C-006
- **Would settle it:** Wording and the group assignment.
- **Summary:** Ref. 30 supports the altermagnetic character; ref. 29 only lists Fe2O3 as a Hall-admissible candidate, and ref. 30's canted-phase group is C2'/c', not C2/c.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
