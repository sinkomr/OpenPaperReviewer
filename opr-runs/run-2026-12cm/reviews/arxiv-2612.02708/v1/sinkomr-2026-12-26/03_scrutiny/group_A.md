# Phase 3: Group A, Setup, anchoring and model

### A-01: well dimensions

**Check.** The text gives 25 × 50 µm, Fig. 1a labels 50 × 100 µm. The Fig. 2b 50 µm bar gives a well of about 102 × 62 µm (±4 µm); the Fig. 1e 25 µm bar gives about 54 × 35 µm (±2 µm). In Fig. 3d two end points on one long edge start 61 µm apart (+41, −20 µm), longer than a 50 µm side. The imaged wells have aspect ratios of about 1.4–1.7, not 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 text; Fig. 1a, 1e, 2b, 3d
- **Would settle it:** the mould design dimensions and calibrated sizes of the imaged wells
- **Summary:** Stated size disagrees with Fig. 1a, Fig. 3d and the scale bars.

### A-02: Fig. 1c caption

**Check.** The caption assigns homeotropic anchoring to water and tangential to air; the drawing in the same panel, Figs. 2a,e,i and all text assign the reverse.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1c caption and drawing; p. 2
- **Would settle it:** swapping the two words
- **Summary:** Caption reverses the two anchoring conditions.

### A-03: wall tilt angle

**Claim (verbatim).** "the true easy axis at the microwell walls is tilted away from the surface normal by 23.6° ± 6.2°" (Sec. II, p. 3; Sec. C methods)

**Internal evidence.** Only the number and a schematic are given. No conoscopic image, number of cells, cell thickness, objective numerical aperture or formula is shown, and ±6.2° is undefined (P-2). The heading of Methods C (p. 7) says the epoxy was DMOAP functionalized, so the surface treatment is stated; its text speaks only of "flat epoxy surfaces" and gives no procedure for them.

**Literature.** Miller et al. state that DMOAP causes perpendicular anchoring of most nematics on glass [C-001]; a 24° tilt on DMOAP-treated epoxy is therefore a departure that needs its data.

**Alternatives.** A hybrid cell has a director that varies through its thickness, so the cross shift reflects a thickness average, not the epoxy surface angle, unless a model converts it (reviewer judgement, P-12). Azimuthally degenerate (conical) tilt would not give one displaced cross. Nothing excludes either.

**Standard practice.** Show the conoscopy images and the model that converts cross shift to surface angle (P-12).

**Strongest reading.** Some deviation from perpendicular anchoring may exist on the epoxy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Methods C, p. 7; C-001
- **Would settle it:** conoscopy or crystal-rotation data on DMOAP-treated epoxy with the fitted director model
- **Summary:** Input angle of the study is given with no conoscopy data or conversion model.

### A-04: simulation geometry

**Claim (verbatim).** "using boundary conditions matched to the experimental geometry" (Sec. II, p. 3)

**Internal evidence.** Table I gives 64 × 128 × 64 sites, a 1:2:1 box. A 25 × 50 × 13 µm well is 1:2:0.52, and the 50 × 100 µm wells of Fig. 1a would be 1:2:0.26. The yz slices in Figs. 1i and 2d are about as tall as wide, agreeing with Table I. No lattice spacing or padding layer is mentioned. The simulated POM images also have aspect about 1.55–1.67, not 2.

**Literature.** The solver references were not needed for this point.

**Alternatives.** The extra height could be a buffer or non-LC region; the paper mentions none, and the drawn director fills the box. The authors could say "geometry" means only the anchoring directions on each face; the sentence speaks of a three-dimensional well and no rescaling of depth is disclosed.

**Standard practice.** State the length unit and box-to-well mapping, and the anchoring extrapolation length (P-13).

**Strongest reading.** Boundary orientations (24° walls, 0° or 90° top) match the intended anchoring.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Figs. 1i, 2d; p. 2 dimensions
- **Would settle it:** rerunning with the measured depth-to-width ratio and reporting the lattice spacing
- **Summary:** Simulated depth-to-width is about 1; the stated wells are about 0.5 or less.

### A-05: meaning of s(r)

**Check.** Schimming and Viñals define the scalar in this decomposition as non-negative and maximal at the core [C-007]; it is not the inverse of the order parameter S. The paper itself says it peaks at the core; the "inverse" reading has no derivation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. E, p. 8; C-007
- **Would settle it:** a derivation relating s to S, or removing the sentence
- **Summary:** The inverse-order-parameter reading is not derived.

## Group A summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: none
