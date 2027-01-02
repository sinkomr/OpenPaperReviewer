# Phase 3: Group B, Structure and microstrain

### B-01: (200) width grows

**Check.** Fig. 1b gives FWHM 0.162, 0.175, 0.187 and 0.194° (read, ±0.0005°) for x = 0, 0.02, 0.04, 0.05. No error bars or instrumental width are given, but the monotonic trend is plain in the plotted values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted widths rise monotonically with x

### B-02: Cause of broadening

**Claim (verbatim).** "indicating degradation of crystal quality and distortion in the structure" (Sec. 3, p. 3)

**Internal evidence.** Only the (200) width (Fig. 1b) is offered.

**Literature.** Peak broadening from strain or composition gradients is textbook diffraction.

**Alternatives.** Smaller crystallites, a spread of In content (lattice parameters) in a quenched ingot, or different powder preparation would also broaden (200). None is tested.

**Standard practice.** Separate size and strain with several reflections and an instrumental standard (P-15).

**Strongest reading.** The x-dependence of the width is consistent with more lattice disorder or inhomogeneity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b
- **Would settle it:** W-H plots with instrumental correction and composition mapping.
- **Summary:** Broadening is consistent with disorder but other causes are not excluded

### B-03: Peak shift and lattice parameter

**Claim (verbatim).** "An increase in peak position for (200) peaks for the synthesized samples signifies a decrease in lattice parameter" (Sec. 3, p. 3; Fig. 1b)

**Internal evidence.** Direction agrees with Fig. 2a. Size does not. Calculation: Δ2θ = −2 tanθ Δa/a. With θ ≈ 14.15° (tanθ = 0.252), a = 6.31 Å and Δa = 6.3105 − 6.3139 = −0.0034 Å, Δ2θ = 2 × 0.252 × 5.4e-4 = 2.7e-4 rad = 0.016°. Fig. 1b shows 28.335 − 28.274 = 0.061° (±0.002°), about 4 times more; that shift alone would mean Δa ≈ −0.013 Å. The result does not depend on the X-ray wavelength.

**Literature.** Bragg's law; no outside source needed.

**Alternatives.** A specimen-height or zero error that differs between mounts, refined out in Rietveld analysis, would explain the difference. The paper does not report it. With Cu Kα (assumed; not stated) a = 6.3139 Å gives 2θ = 28.25°, against 28.27° plotted, so such offsets of a few hundredths of a degree are present or the assumption is wrong.

**Standard practice.** Use an internal standard or report zero and displacement parameters (P-9).

**Strongest reading.** The shift is in the direction of a smaller lattice; its size cannot be used as measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2a
- **Would settle it:** Patterns taken with an internal Si standard.
- **Summary:** Direction agrees, but the plotted shift is about four times that implied by Fig. 2a

### B-04: Lattice parameter falls with In

**Claim (verbatim).** "in-depth structural analysis by Rietveld refinement also confirms the decrease in lattice parameters" (Sec. 1, 3; Fig. 2a)

**Internal evidence.** Fig. 2a: 6.3139, 6.3122, 6.3106, 6.3105 Å (±0.0001 reading). Monotonic. No uncertainties; the total change, 0.0034 Å, is small enough that systematic errors matter, and the last two points are indistinguishable.

**Literature.** A decrease with In agrees with the near-linear Vegard behaviour reported for Sn1-xInxTe [C-004].

**Alternatives.** Zero or displacement correlations in the refinement could move values by a similar amount; Sn-vacancy content also changes a.

**Standard practice.** Quote refinement uncertainties, ideally with an internal standard (P-10).

**Strongest reading.** The refined lattice parameter decreases with nominal In content.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-004
- **Summary:** Monotonic decrease shown and agrees in sign with published data; uncertainties are missing

### B-05: Substitution of Sn by In

**Claim (verbatim).** "In-depth structural analysis, employing Rietveld refinement of X-ray diffraction (XRD) data, confirms the substitution of Sn by In." (Abstract, p. 1; Sec. 4)

**Internal evidence.** The only evidence is the lattice contraction of Fig. 2a. No refined site occupancy is given, and In (Z = 49) and Sn (Z = 50) scatter X-rays almost identically, so occupancy refinement could hardly separate them. Composition was not measured.

**Literature.** Published a(x) is near linear, with a = 6.223 Å at x = 0.7 [C-004]. Calculation, taking the paper's a(0) = 6.3139 Å: slope = (6.223 − 6.3139)/0.7 = −0.13 Å per unit x, so x = 0.05 should give Δa ≈ −0.0065 Å. Observed −0.0034 Å, about half, corresponding to x ≈ 0.026. This assumes linearity down to x = 0 and equal Sn-vacancy content. Earlier work, as summarised in [C-004], reports near-Vegard incorporation of In with EDS levels close to nominal, for other samples. Using a(0) from this paper and a(0.7) from another laboratory adds an unquantified offset.

**Alternatives.** Part of the In may sit in secondary phases, or the In content may differ from nominal; vacancy changes also shift a.

**Standard practice.** EDS or ICP composition of the matrix (P-13).

**Strongest reading.** The contraction is consistent with some In entering the SnTe lattice; how much is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-004
- **Would settle it:** ICP or WDS analysis of the matrix phase for each sample.
- **Summary:** Contraction indicates some In incorporation, about half the expected size; composition unverified

### B-06: Atomic radius argument

**Claim (verbatim).** "The atomic radius of Sn is greater than In; replacement of Sn by In causes a decrease in lattice parameter" (Sec. 3, p. 3)

**Internal evidence.** Asserted without a radius or source.

**Literature.** In the pymatgen element table the atomic radius is 1.55 Å for In and 1.45 Å for Sn [C-005], the opposite of the statement. The van der Waals radii are ordered the other way (1.93 and 2.17 Å), and In3+ is listed at 0.80 Å six-coordinate.

**Alternatives.** The contraction is better discussed in terms of the In valence state in SnTe, which sets its ionic radius; the paper does not address it.

**Standard practice.** Name the radius used and its source.

**Strongest reading.** In substitution contracts the lattice; the neutral-atom size argument does not explain why.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-005
- **Would settle it:** State the In valence and the ionic radii relied on.
- **Summary:** Which element is larger depends on the radius scale; tabulated atomic radii put In above Sn, van der Waals radii the reverse

### B-07: Strain and dislocation density estimate

**Claim (verbatim).** "Williamson-Hall and modified Williamson-Hall methods are employed to estimate dislocation density and strain." (Abstract, p. 1; Sec. 3)

**Internal evidence.** Fig. 2b plots strain 0.00187, 0.00225, 0.00248, 0.00259 and relative dislocation density 1.00, 1.45, 1.77, 1.93. No W-H plot, reflection list, contrast factors, Burgers vector or instrumental correction is given. Calculation: strain ratios squared are (2.25/1.87)² = 1.45, (2.48/1.87)² = 1.76, (2.59/1.87)² = 1.92. The plotted densities equal these within reading error. Proportionality to strain squared is roughly expected if contrast factors change little with x, so this does not show the analysis was not done; it does mean the density curve adds little evidence beyond the strain curve.

**Literature.** Modified W-H uses dislocation contrast factors (Ungár and Borbély 1996 [C-007], not opened).

**Alternatives.** Instrumental width (not removed, as far as stated) and composition spread would enter the apparent strain.

**Standard practice.** Show the plots and parameters (P-15).

**Strongest reading.** An apparent microstrain that rises with x was extracted; no separate support for the dislocation densities is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Sec. 3
- **Would settle it:** W-H and modified W-H plots with all inputs.
- **Summary:** Strain and dislocation-density trends are plotted without the fits or inputs needed to check them

### B-08: Cause of strain and dislocations

**Claim (verbatim).** "Embedded phases, foreign elements, and In incorporation in the SnTe matrix cause an increase in strain and dislocation density (Fig. 2(b))." (Sec. 3, p. 4; Sec. 4)

**Internal evidence.** Fig. 2b shows a correlation with x only. Embedded phases are not quantified (A-04), so their effect cannot be separated; "foreign elements" are not identified.

**Literature.** Alloying and precipitates can raise microstrain; this is general knowledge, not evidence for these samples.

**Alternatives.** Composition inhomogeneity, quench stress and grinding damage would give the same trend.

**Standard practice.** A comparison at fixed x with and without secondary phases (P-6).

**Strongest reading.** Apparent strain increases with nominal In content.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Sec. 3-4
- **Would settle it:** Phase fractions per sample and annealed versus quenched comparison.
- **Summary:** No data separate embedded phases from In alloying or processing strain

## Group B summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-07
- Registry changes made in this phase: none
