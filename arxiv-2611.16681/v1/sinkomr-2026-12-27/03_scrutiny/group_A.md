# Phase 3: Group A, Growth and structure

### A-01: Defect networks form on SrTiO3(111)

**Claim (verbatim).** "symmetry-mismatched epitaxy of tetragonal FeSe films on SrTiO3(111) naturally generates networks of screw dislocations and tilt grain boundaries composed of periodic arrays of edge dislocations." (Abstract)

**Internal evidence.** Figs. 2c–f show spiral centres, lines of periodically spaced defects, a Burgers circuit and lattice rotations. This establishes that such films contain these defects. 'Periodic' is approximate: the three dislocations of Fig. 4a are spaced about 4.9 and 3.5 nm (read from the image, ±0.3 nm).

**Literature.** No reference record was needed for the observation.

**Alternatives.** Spirals also arise without symmetry mismatch (ref. 34 reports them for Bi2Se3 on graphene, pinned at substrate steps and coalescence boundaries [C-008]). A comparison with growth on SrTiO3(001) is said to be in Fig. S1, which was not available.

**Standard practice.** A causal statement needs a comparison substrate and the observed boundary angles set against the predicted ones (P-3, P-13).

**Strongest reading.** FeSe/SrTiO3(111) films grown this way contain screw dislocations and grain boundaries with edge-dislocation arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c–f; paper: p. 4–5
- **Would settle it:** A histogram of boundary misorientations over many boundaries, with the same growth on SrTiO3(001).
- **Summary:** Screw dislocations and dislocation-array boundaries are shown; their origin in symmetry mismatch is argued, not tested, and the proposed domain geometry predicts other angles (A-02).

### A-02: Three 120° domains produce the defects

**Claim (verbatim).** "yielding three equivalent rotational domains, each relative to the others by 120°. As these domains expand laterally during growth, they inevitably coalesce to form two types of topological defects" (p. 5)

**Internal evidence.** No measurement of the three domain orientations is shown in the main text. Calculation: a square lattice repeats every 90°, so orientations 0°, 120°, 240° are equivalent to 0°, 30°, 60°, and any two differ by 30°. Lattice rotations read from Fig. 2e by FFT of each side are 5.7°, 7.5°, 18.9° and 20° (±0.5°); Figs. 2f and 4a give 5° and 4.8°.

**Literature.** Refs. 37 and 38 are general reviews of 2D epitaxy and were not opened; the objection does not rest on them.

**Alternatives.** Small-angle boundaries could come from slight misalignment of islands around one preferred orientation; the paper does not discuss this.

**Standard practice.** A domain-orientation map or low-energy electron diffraction would test the three-domain picture (P-13).

**Strongest reading.** Domains of different in-plane orientation meet and form boundaries; the three-fold 120° mechanism is not shown to produce the low-angle ones.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e; paper: Fig. 2f
- **Would settle it:** An orientation histogram of islands or a diffraction pattern, showing which alignments occur and how they produce 5–20° boundaries.
- **Summary:** For a square lattice, 120° domains differ by 30°; the boundaries shown have misorientations near 5°, 6°, 7.5°, 19° and 20°, none near 30°.

### A-03: Dots are edge dislocations with b = [a,0]

**Check.** Fig. 2f shows the circuit and its closure failure. Calculation: d = a/(2 sin 2.5°) = 0.377 nm/0.0872 = 4.3 nm; the spacing read from the panel is about 4.4 ± 0.3 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Burgers circuit on an atomically resolved image; spacing and 5° rotation in that panel agree with Frank's relation.

### A-04: Spacing falls as angle rises, per Eq. 1

**Claim (verbatim).** "As the rotation angle θ increases, the dislocation spacing decreases (Figure 2e and Figure S3), as expected from the low-angle GB model (Eq. 1)." (p. 5)

**Internal evidence.** Calculation with Frank's relation d = b/(2 sin θ/2), b = 0.377 nm (McQueen a [C-004]; the lattice period in the panels is 0.374–0.38 nm). Labelled angles predict 5.7, 3.1, 1.17 and 0.34 nm for 3.8°, 7.0°, 18.5°, 68.3°. Read spacings are 3.6 ± 0.2, 2.8 ± 0.2, 1.15 ± 0.1 and about 1.5 ± 0.3 nm. With the FFT rotations (5.7°, 7.5°, 18.9°, 20°) the predictions are 3.8, 2.9, 1.15 and 1.09 nm, which agree except for some excess in the last panel, where the dislocations overlap.

**Literature.** McQueen et al. give a = 3.773 Å for bulk tetragonal FeSe [C-004].

**Alternatives.** A scale-bar error is excluded: the lattice period in each panel matches a.

**Standard practice.** State how angles were measured, with uncertainties (P-2). Fig. S3 was not available.

**Strongest reading.** Dislocation spacing falls with misorientation as Frank's relation requires, up to about 20°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Remeasured angles with uncertainties for each panel, quoted modulo 90°.
- **Summary:** The trend holds once angles are corrected, but the 3.8° panel rotates by about 5.7°, and 68.3° is equivalent to 21.7° on a square lattice.

### A-05: Screw dislocations drive spiral growth

**Check.** Figs. 2c,d show a step terminating at a core with winding terraces; a step ending on a terrace requires a dislocation with a c-axis component. The microscopic growth path in Fig. 2b is a schematic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** A spiral step-terrace structure around a core is the standard signature of a screw component along c.

### A-06: Spiral step height

**Claim (verbatim).** "Atomic-resolution STM imaging (Figure 2d) confirms a step height of 0.4 nm, consistent with a single FeSe trilayer." (p. 6)

**Internal evidence.** No line profile or uncertainty is given.

**Literature.** McQueen et al. refine c = 5.5258 Å for Fe1.01Se at 298 K [C-004].

**Alternatives.** Calculation: 0.40/0.553 = 0.72. Epitaxial strain of a few percent cannot make up 28%. A miscalibrated z scale or a mistyped value would; Fig. 2c–d alone cannot tell which.

**Standard practice.** Quote a measured profile with the z calibration (P-2, P-8).

**Strongest reading.** The spiral steps are consistent with single layers if the height is in fact about 0.55 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-004
- **Would settle it:** A height profile across the spiral step with the z-piezo calibration.
- **Summary:** One FeSe layer is c = 0.55 nm; 0.4 nm is about 28% smaller. No height profile is shown.

### A-07: Spiral density falls with thickness

**Check.** The sentence has no figure, table or supplementary pointer, and ref. 34 concerns Bi2Se3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Spiral density against thickness from a growth series.
- **Summary:** No thickness series, image or count is shown or pointed to.

### A-08: Scalable, tunable route

**Claim (verbatim).** "Our work demonstrates symmetry mismatch epitaxy as a scalable route toward template topological defect networks and their associated quantum states in solid-state materials." (Abstract; p. 4, 13)

**Internal evidence.** The paper shows that one film/substrate pair forms defect networks spontaneously. It varies no growth parameter and shows no control of defect position, density or angle; the intro's 'tunable densities' and 'wafer scale' have no data.

**Literature.** No source establishes scalability for this system in the paper.

**Alternatives.** Coalescence defects occur in many films; their presence is not the same as a controllable route.

**Standard practice.** A growth series with defect statistics (P-7, P-10).

**Strongest reading.** Symmetry-mismatched growth is a candidate way to obtain dislocation arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: p. 4
- **Would settle it:** Defect density and angle distribution as a function of growth temperature, rate and thickness.
- **Summary:** One film system with spontaneously formed defects is shown; no control of density, no large-area or second-material data.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
