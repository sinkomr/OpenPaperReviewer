# Phase 3: Group A, Sample, data acquisition and processing

### A-01: XRD shows the target composition

**Claim (verbatim).** "The pattern revealed the target composition with ~93 % purity and a small amount (~7%) of monoclinic β-Li₂TiO₃ as a secondary phase." (Methods, Powder X-ray diffraction, p. 11)

**Internal evidence.** Fig. 1a shows a rocksalt pattern with weak extra peaks; the fit gives about 7 wt% β-Li2TiO3 (no uncertainty given). Reagent masses on p. 11 give Li/Ti = 2.498 and F/Ti = 0.499 (recomputed), so the weighed composition is the target one.

**Literature.** None needed.

**Alternatives.** Li or F loss at 800 °C, and Li:Ti taken up by the impurity, would leave the XRD pattern almost unchanged. By my mass balance, 7 wt% Li2TiO3 (7.8 mol%) in an otherwise on-stoichiometry sample would give a rocksalt phase near Li2.54 per Ti and F0.54 per Ti; the furnace atmosphere is not stated.

**Standard practice.** A composition claim normally rests on ICP and a fluorine analysis (P-1).

**Strongest reading.** A rocksalt phase with about 7 wt% β-Li2TiO3; its composition is nominal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; p. 3; p. 12
- **Would settle it:** ICP for Li/Ti and a quantitative F analysis (ion-selective electrode or 19F NMR), with the furnace atmosphere stated.
- **Summary:** XRD shows the rocksalt phase and the impurity fraction, not the Li or F content of the rocksalt phase.

### A-02: Lattice parameter

**Check.** Fig. 1a shows a close fit. The quoted 0.000011 Å is a least-squares standard deviation; no internal standard is described, so the absolute uncertainty is likely larger. No conclusion depends on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine Rietveld value; the quoted uncertainty is the fit's statistical error only.

### A-03: STEM-EDX F/Ti ratio

**Check.** Ti:O:F = 23:67:10 gives F/Ti = 0.43 (recomputed). The paper states the light-element uncertainty; no number is given for it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratio follows from the quoted percentages and is hedged.

### A-04: Model insensitive to composition

**Check.** Supplementary Fig. 9 shows model diffuse scattering at the EDX composition that is visually like Fig. 2. The test changes Li/Ti slightly; anions are not distinguished in the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Li2.43TiO3F0.43 model looks like the nominal one.

### A-05: Two crystallites agree

**Check.** The two halves of Supplementary Fig. 10 match in position, sign and relative strength of the main features, for a thinner and a larger crystallite. This is the paper's strongest control against crystal-specific and thickness-dependent artefacts. No numerical agreement measure is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two crystallites of different size give visibly matching maps.

### A-06: Bragg removal by seed-skewness punch

**Claim (verbatim).** "Here, we use a seed-skewness algorithm to determine the extent of the Bragg peaks." (Results, p. 4; Supplementary Methods 2)

**Internal evidence.** The punch is described with x_crit = 15, one dilation, radius-5 spheres for other reflections, nearest-neighbour fill and noise beyond 10.43 Å⁻¹. Supplementary Figs. 1 and 2 show two reflections.

**Literature.** Schmidt et al. note that dynamical scattering in electron 3D-ΔPDF remains to be addressed [C-007].

**Alternatives.** Residual inelastic and Bragg tails could add to integrated 3D-ΔPDF values. Thin radial streaks are visible through spots in the experimental half of Fig. 2e.

**Standard practice.** Vary x_crit, dilation and fill, and show the integrated values are stable (P-6).

**Strongest reading.** The punch removes most Bragg intensity; its effect on the integrated values is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Figs. 1, 2; Fig. 2e
- **Would settle it:** Integrated (½½0), (100) and (½00) values for a range of punch parameters.
- **Summary:** The algorithm is described, but its parameters are not varied and radial residuals remain.

### A-07: Reciprocal lattice unit in caption

**Claim (verbatim).** "(1 r.l.u. ~ 4.1 Å)" (Fig. 1 caption, p. 2)

**Internal evidence.** The same sentence says real-space coordinates are in cubic unit cells; Methods gives a lattice parameter of 4.10 Å. A length of 4.1 Å is one unit cell; one r.l.u. is about 1/4.1 Å⁻¹ (times 2π if so defined).

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Labels and units should match (P-4).

**Strongest reading.** Read as: 1 unit cell ≈ 4.1 Å.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1 caption; p. 11
- **Would settle it:** Correct the caption.
- **Summary:** 4.1 Å is the cubic cell edge; a reciprocal lattice unit is an inverse length.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
