# Group E: Symmetry and topology

### E-01: Twofold degeneracy, no Weyl

**Check.** Standard PT argument for a centrosymmetric non-magnetic crystal; the computed splitting is below 0.3 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: III.E; Fig. 7a
- **Summary:** Textbook symmetry result.

### E-02: Five fourfold lines

**Claim (verbatim).** "Spin–orbit coupling removes the surfaces but leaves five fourfold nodal lines, X–S, S–Y, U–R, R–T and S–R" (III.E, p.6; abstract)

**Internal evidence.** Fig. 7(a) shows lifting only on Y–T and U–X. I checked the group theory: on the kx=1/2 and ky=1/2 planes, a second anticommuting operation (the z mirror at kz=0 or 1/2, or the second glide where the planes meet) gives fourfold degeneracy on exactly these five lines.

**Literature.** Nonsymmorphic groups can protect Dirac degeneracies [C-005].

**Alternatives.** Accidental degeneracy is excluded by the symmetry.

**Standard practice.** Irreducible representations would make it explicit; optional.

**Strongest reading.** As claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; III.E
- **Summary:** Matches symmetry analysis and computed bands.

### E-03: Crossings at EF

**Claim (verbatim).** "Three fourfold branches cross the Fermi level along S–R and one along R–T (Fig. 7b), so that Yb3 Pd4 Bi8 hosts symmetry-enforced Dirac points at EF ." (III.E, p.6; abstract)

**Internal evidence.** Fig. 7(b) marks three crossings on S–R (kz ≈ 0.127, 0.21, 0.245); Fig. 7(a) shows a crossing on R–T. A fourfold band crossing EF along a symmetry line gives a fourfold point at EF.

**Literature.** [C-005].

**Alternatives.** The energy of the crossings depends on functional and on the 4f treatment, but their existence on lines is generic. These are points on Dirac nodal lines, not isolated Dirac points.

**Standard practice.** Met for a DFT study; no experimental probe.

**Strongest reading.** As claimed, within the calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a,b
- **Summary:** Computed fourfold branches cross EF.

### E-04: Count of nodal lines

**Claim (verbatim).** "fourfold-degenerate nodal lines on the zone boundary, four of which cross EF and give symmetry-enforced Dirac crossings." (IV, p.8; also abstract)

**Internal evidence.** III.E lists five lines (segments), of which only S–R and R–T carry crossings: four crossing branches on two lines. 'Nodal lines, four of which cross' reads as four of the five lines. It is treated as non-headline because the physics is carried by E-03.

**Literature.** None.

**Alternatives.** Counting each fourfold branch as its own line would make the sentence right, but III.E uses 'line' for the segment.

**Standard practice.** Use one term consistently.

**Strongest reading.** Four fourfold crossings of EF, on two lines.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.E; IV
- **Would settle it:** Write 'four crossings on two of the lines'.
- **Summary:** Four branches cross, on two lines, not four lines.

### E-05: Linear transverse cone

**Claim (verbatim).** "The degeneracy at EF is a genuine fourfold Dirac crossing, carried by a nodal line that runs along c∗ and disperses linearly in the two perpendicular directions." (III.E, p.8)

**Internal evidence.** Fig. 7(c) shows linear splitting near δk=0 for the branch nearest kz=0.127; slopes 0.50 and 0.54 eV Å convert to 0.76 and 0.82×10^5 m/s (text 0.83). The cut is 0.0035 r.l.u. from the crossing, as stated. The other three crossings were not cut, which the text says; the abstract's 'linear transverse dispersion' generalises it.

**Literature.** [C-005].

**Alternatives.** None at this crossing.

**Standard practice.** Cut the other crossings too (note).

**Strongest reading.** Linear transverse dispersion shown at one crossing and expected generically at the others.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Summary:** Cuts at one crossing show linear splitting.

### E-06: Cone anisotropy

**Claim (verbatim).** "the cone is strongly anisotropic overall even though it is nearly isotropic in the plane perpendicular to the line." (III.E, p.8)

**Internal evidence.** Along the line the four states stay degenerate; the 2.2 eV Å slope is the dispersion of the node energy, not a splitting of a cone.

**Literature.** None.

**Alternatives.** Describe it as a steeply dispersing (tilted) nodal line.

**Standard practice.** Distinguish node dispersion from cone velocity.

**Strongest reading.** The node energy disperses about four times faster along the line than the cone splits across it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.E
- **Would settle it:** Reword in terms of nodal-line dispersion.
- **Summary:** Along-line slope is node dispersion, not cone anisotropy.

### E-07: No Z2; parity

**Claim (verbatim).** "the compound is metallic, so that a Z2 invariant is not defined. The parity products at Γ and Z are both −1, indicating no band inversion between them." (III.E, p.6)

**Internal evidence.** Metallicity alone does not forbid a Z2 index; what forbids it is the lack of a continuous direct gap, which here follows from the symmetry-enforced crossings but is not the reason given. Parities are stated without a table.

**Literature.** From recollection, Z2 indices are routinely assigned to metals with a continuous gap.

**Alternatives.** Not applicable.

**Standard practice.** Tabulate parities and band index.

**Strongest reading.** No Z2 is assigned for these bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: III.E
- **Would settle it:** State the band index and whether a continuous gap exists.
- **Summary:** Metallicity alone is not the criterion.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
