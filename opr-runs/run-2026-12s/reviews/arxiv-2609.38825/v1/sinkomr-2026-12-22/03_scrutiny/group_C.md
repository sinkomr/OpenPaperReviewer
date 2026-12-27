# Group C: Polarization

### C-01: Phonons peak along b

**Check.** Fig. 1e shows all three lines maximal along b; 'as dictated by the lattice' is loose, since the axis depends on excitation energy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e; C-009
- **Summary:** Fig. 1e shows all three lines maximal along b; 'as dictated by the lattice' is loose, since the axis depends on excitation energy.

### C-02: Magnon bands peak off axis

**Check.** Read from Fig. 1e the two bands peak about 55° from a; its physical meaning is judged in C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** Read from Fig. 1e the two bands peak about 55° from a; its physical meaning is judged in C-03.

### C-03: Polarization pattern as the Fleury–Loudon fingerprint

**Claim (verbatim).** "This is exactly the bond-projection response of the FL vertex, so the emission follows the interlayer magnetic bond geometry rather than the crystal lattice" (p. 4; SI S6)

**Internal evidence.** Table S1 gives Jz1 four bonds, along both diagonals (±a/2, ±b/2). Reflection θ → −θ swaps the two diagonals and leaves Σ|F(q)|² unchanged, so for parallel, or unpolarized, detection the Fleury–Loudon intensity is mirror symmetric about a and b. My calculation with Table S1: parallel detection would give two equal maxima per 180° at ±55° for the op+op saddle and a maximum along b for the zone-centre ac+op edge; unpolarized detection gives a maximum along b for both. Fig. 1e shows one maximum per 180° for both bands, at about 55° from a: about 395 and 315 counts there against roughly 85 and 70 at the mirror angle, with minima (about 50 and 40) 90° from the maximum. A fixed analyzer, or an equivalent polarization selection in the collection path, set along one diagonal would reproduce a one-sided pattern of this kind from the same vertex (my calculation, op+op: maximum at 55°, mirror angle at 0.19 of it). The phonons in the same panel are symmetric about b, which argues against such an oblique selection but does not exclude it if the Raman tensor elements are complex.

**Literature.** Not applicable: this is a symmetry argument from the paper's own Eq. S12.

**Alternatives.** A polarization-selective or misaligned element in the detection path (analyzer, grating, mirrors) oblique to the crystal axes, or a broken mirror symmetry of the sample or spot (strain, stacking fault, domain). The paper describes no analyzer and tests none.

**Standard practice.** Measure with defined analyzer in co- and cross-polarization, rotate the sample, repeat on a second spot (P-12). (P-12)

**Strongest reading.** The two broad bands have a polarization dependence different from that of the Ag phonons.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e, Eq. S12, S18, Table S1
- **Would settle it:** Repeat Fig. 1e with the sample rotated by 90° and with a stated analyzer; a lattice property rotates with the crystal, and with parallel or unpolarized detection the FL vertex must give a mirror-symmetric pattern.
- **Summary:** For the described geometry the vertex gives I(+θ) = I(−θ), but the data differ about five-fold between ±55°; an undescribed oblique detection selection could reconcile them.

### C-04: Single magnetic domain with spins along the diagonal

**Claim (verbatim).** "Instead, we observe only +ϕmax, consistent with our measurement probing a single magnetic domain." (p. 4)

**Internal evidence.** The text places the 'active spin projection' along ±ϕmax. Eq. S1 and the rest of the paper take the easy axis along b with collinear moments, and the sharp spin-flip at Bflip for B∥b (Fig. S4b) fits that. A Heisenberg bond operator S_A·S_B does not depend on the absolute spin direction, so it cannot select a diagonal.

**Literature.** Ref. [40] [C-003] and the paper's own cited work give b-axis order.

**Alternatives.** See C-03.

**Standard practice.** A magnetization-direction measurement would be needed for any such claim. (P-4, P-8)

**Strongest reading.** Nothing about spin direction follows from Fig. 1e.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Eq. S1, S6, Fig. S4; C-003
- **Would settle it:** Remove, or show a domain map and a measurement of the moment direction.
- **Summary:** The paper's model has moments along b and a vertex independent of spin direction; no domain along ±55° is consistent with it.

### C-05: Definition of the polarization angle

**Claim (verbatim).** "we plot it against ϕ, defined as twice the physical polarization angle" (SI S6)

**Internal evidence.** A π-periodic response plotted against twice the angle would show one period over 0–2π; Fig. 1e shows two, labels a at π/2 and 3π/2 and b at π, while S6 says ϕ = 0 is a.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Axis definitions must match. (P-8)

**Strongest reading.** The figure is self-consistent if ϕ is the physical angle from b.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e, SI S6
- **Would settle it:** Correct S6 or the axis labels.
- **Summary:** Fig. 1e shows two periods over 0–2π with a at π/2, which matches the physical angle measured from b, not twice the angle from a.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
