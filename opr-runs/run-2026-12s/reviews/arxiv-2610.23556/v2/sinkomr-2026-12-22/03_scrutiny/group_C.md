# Phase 3: Group C, Symmetry analysis and models

### C-01: P4mm as starting symmetry

**Check.** Offered as a supposition from coherent epitaxy and is reasonable as a highest-symmetry starting point. It neglects octahedral tilts (seen as cell doubling in the film of ref. [6] [C-002]) and, with the distances taken symmetric, a mirror normal to c (P4/mmm) is also possible; neither is tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-002
- **Would settle it:** Superlattice reflections from tilts and a polarity test.
- **Summary:** A plausible working assumption, not established; tilts and a c mirror are not examined.

### C-02: Irrep rule on a four-fold axis

**Claim (verbatim).** "if the irrep character is -1, the magnetic moment must be zero." (Sec. III, p. 3)

**Internal evidence.** For a site on a four-fold axis the axial moment splits into m_z (a one-dimensional representation) and (m_x, m_y) (the two-dimensional representation E). In E the character of the C4 rotation is 0, not ±1, and in-plane moments are allowed. The statement covers only the one-dimensional representations (+1: m ∥ c; −1: m = 0).

**Literature.** Standard representation theory; no source was opened for it.

**Alternatives.** Not applicable.

**Standard practice.** List all representations of the little group.

**Strongest reading.** Within one-dimensional representations the rule is correct.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** The magnetic representation decomposition for P4mm, k = 0.
- **Summary:** Omits the two-dimensional representation that allows in-plane moments.

### C-03: In-plane component excludes P4mm

**Claim (verbatim).** "The presence of an in-plane ferromagnetic component in the SQUID measurements (see section V) rules out the P4mm space group, as it requires a C4v symmetry axis." (Sec. III, p. 3)

**Internal evidence.** A uniform in-plane moment breaks the four-fold axis of the magnetic symmetry. It does not show that the crystal (paramagnetic) structure lacks it: in-plane order is the E representation of P4mm (C-02). The in-plane component is measured under or after a field that itself breaks the symmetry.

**Literature.** None opened.

**Alternatives.** Soft or multidomain in-plane ferromagnetism in a tetragonal lattice; Fig. 6 shows moments following the field.

**Standard practice.** Distinguish paramagnetic space group from magnetic group.

**Strongest reading.** The field-aligned magnetic state does not have four-fold symmetry about c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Figs. 6, 7
- **Would settle it:** Magnetisation or torque versus in-plane angle, and structural refinement above and below TC.
- **Summary:** Excludes a four-fold magnetic symmetry for the magnetised state, not the P4mm crystal structure.

### C-04: Existence of a two-fold axis

**Claim (verbatim).** "Associated with group theory, they show the existence in this system of a two fold rotation axis along the c direction." (Sec. VI, p. 7)

**Internal evidence.** The argument is that remanence follows the applied direction (a or c), so a symmetry is taken to select c or in-plane. Hysteretic remanence along whichever direction was magnetised is what any ferromagnet with no symmetry axis also shows, including a multidomain one. A two-fold axis restricts moments; observing moments along two directions cannot demonstrate that the axis exists. The SQUID also measures only the component along the field (E-06).

**Literature.** None needed.

Headline flag: set to no, because the title and abstract do not depend on the symmetry statement.

**Alternatives.** No two-fold axis (tilted structure, P1-type), domains, or a field-rotatable moment give the same loops.

**Standard practice.** Diffraction evidence (systematic absences, refinement) or a full angular magnetometry study.

**Strongest reading.** The data are compatible with a two-fold axis along c; they do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, Sec. VI, Fig. 7
- **Would settle it:** Structural refinement of the superlattice, or vector/torque magnetometry over angle.
- **Summary:** Remanence along the applied direction is expected with or without a two-fold axis.

### C-05: Calculated intensities (Table I)

**Claim (verbatim).** "Using the Pmm2 group, we calculated the intensities of all purely-magnetic diffraction peaks accessible in our experimental configuration, for all the possible magnetic structure models (see Fig. 3)." (Sec. III, p. 3-4; Table I)

**Internal evidence.** Two problems, both computable from the paper. (i) For the trilayers drawn in Fig. 3, the structure factor per trilayer |Σ s_j exp(2πi l z_j)| (z = 1/12, 3/12, 5/12 of the 24.1 Å cell) is: at l = 1/2, 2.73 for uniform (model 6) and 0.73 for + − + (model 8); at l = 5/2 and 7/2, 0.73 for uniform and 2.73 for + − +. Table I gives (1 0 5/2, 7/2) to model 6 and (1 0 1/2) to model 8, the reverse. With the printed assignment the predicted intensity would be about (0.73/2.73)² ≈ 1/14 of that for the swapped one. The in-plane entries (model 2 at 13/2, model 4 at 5/2 and 7/2) are consistent with Fig. 3. Table II z values give the same ordering. (ii) The Fig. 4 curves, which the caption says use Table I and (0 0 12) = 5400 counts, should peak 406, 432, 510 and 653 counts above background for models 2, 4, 6, 8 (7.52, 8, 9.45, 12.1 %); they peak about 150, 210, 200, 200. The four drawn peaks have about the same width in l (about 0.14) and a different common counting time would rescale all four, but the ratios do not match (model 4/model 2: 1.06 tabulated, 1.4 plotted; model 8/model 4: 1.5 and 0.95). The moment assumed is not stated (P-14).

**Literature.** Kinematic structure-factor arithmetic; no source needed.

**Alternatives.** Labels of models 6 and 8 interchanged, unstated per-scan counting times or widths, or a different structural input. None is described.

**Standard practice.** State moment, form factor, wavelength, corrections and counting time (P-3, P-15).

**Strongest reading.** Each of the four structures has at least one half-integer reflection of measurable size at one of the measured positions.

**Severity.** An interchange of labels 6 and 8 accounts for the table, and both (1 0 1/2) and (1 0 5/2) were measured and are empty (Fig. 4; Sec. IV), so correcting it leaves the eliminations in place. The drawn curves are lower than the tabulated values imply, so they do not overstate the signal looked for. The missing moment limit is judged under D-02.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table I, Table II, Fig. 4 caption
- **Would settle it:** The FullProf inputs with moment, counting times and the recalculated table.
- **Summary:** Table I entries for models 6 and 8 do not match Fig. 3, and Fig. 4 curve heights do not follow Table I.

### C-06: Models 3 and 7 are not testable

**Check.** Models 1, 3, 5, 7 repeat every 24.1 Å period, so they add intensity only at integer l, on nuclear reflections (Fig. 3); the paper states this and why the nuclear part cannot be subtracted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Table I
- **Summary:** Follows from the propagation vector.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
