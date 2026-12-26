# Group A: Growth, structure and microstructure

Citation ids used here: C-001 ref 4 (Draher et al., arXiv:2210.15065v3, full text); C-003 ref 29 (Chen et al., arXiv:2201.04340v2, full text of the preprint); C-006 ref 23 (Anders, record only); C-013 Mayadas and Shatzkes (record only, unverified judgement). The sources table is built in Phase 7.

### A-01: Power density range

**Check.** The text gives 3.18 to 4.82 W/cm^2 (p2). Table I on the same page gives 2.41 to 4.82 W/cm^2, Fig. 7 (p5) shows five films at 2.41 W/cm^2, and Fig. 8 uses 4.39 W/cm^2, a value that appears in neither the text nor Table I. Three different sets of powers are therefore stated, and the quoted lower bound is contradicted by the paper's own table and figure.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I and Sec. II (p2); Fig. 7 legend (p5)
- **Would settle it:** a table giving N2 flow, power and substrate temperature for every film.
- **Summary:** text says 3.18 to 4.82 W/cm^2, Table I and Fig. 7 use 2.41 W/cm^2 and Fig. 8 uses 4.39.

### A-02: Deposition temperature range

**Check.** Table I gives "300 C to 500 C". The text and captions describe films grown at room temperature (Fig. 3 caption, Fig. 7 caption, p5 text) and at 250 C (p5, Fig. 6). Both stated ranges cannot hold for the same set of films. The error does not change a conclusion but it makes the growth conditions of the headline Fig. 7 set unclear (P-15).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I (p2); Figs. 3, 6, 7 captions; p5 text
- **Would settle it:** per-film growth table, as for A-01.
- **Summary:** Table I says 300 to 500 C; the films shown were grown at room temperature and 250 C.

### A-03: Measurement temperature range

**Check.** Methods say most films were measured "from 300 K to 3 K", some down to 100 mK. The paper's own data reach 1.7 to 1.9 K for most films (Fig. 1 base 1.68 K, Fig. 4a 1.8 K, Fig. 6 1.9 K) and about 0.05 K for two films (Fig. 1, 4 and 6 sccm). The strongest reading is that most films were measured to about 1.7 K and two to about 0.05 K. The Al pads used on the contacts (p2) are superconducting below about 1.2 K, which could matter for the 0.05 K curves; the paper does not say whether they were used as voltage probes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II (p2); Fig. 1 caption; Fig. 4a; Fig. 6
- **Would settle it:** state the actual temperature range per figure and the contact geometry for the dilution-refrigerator runs.
- **Summary:** stated 3 K floor disagrees with the 1.7 to 1.9 K and 0.05 K data shown.

### A-04: Sheet resistance as the measure of disorder

**Claim (verbatim).** "Because electronic disorder, reflected in sheet resistance, is more consistent at quantifying the resulting film state, samples are organized and compared using electrical transport metrics." (p2)

**Internal evidence.** Asserted. All films are 200 nm thick, so R_s is proportional to resistivity (52.8 Ohm/sq is about 1000 microOhm cm; 740 Ohm/sq about 15 mOhm cm; 15 Ohm/sq about 300 microOhm cm). Resistivity of this size is set by carrier density, scattering and composition together. No measurement separates them: composition (N/Zr, oxygen), Hall density, residual resistivity ratio, strain and defect density are all absent. XRD, called uninformative on p3, is the only structural probe besides SEM.

**Literature.** The opened preprint of Chen et al. on ZrNx (C-003) found that nitrogen content tunes resistivity and Tc and that interstitial N atoms, seen by STEM, localise carriers and reduce the mobile-electron count; there, composition was measured by EDX, and Raman intensity and residual resistivity were compared as disorder indicators. That is the kind of independent evidence this paper lacks.

**Alternatives.** Stoichiometry and carrier-density change with N2 flow; oxygen or nitrogen-vacancy content; stress from ion bombardment; grain-boundary density (A-08). Nothing in the paper excludes any of these.

**Standard practice.** A disorder-driven claim normally pairs R_s with at least one independent measure of disorder or composition (P-28, P-7).

**Strongest reading.** R_s of a 200 nm film is a usable empirical ordering variable for these films. It is not shown to measure disorder.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III p2, Methods p2; C-003
- **Would settle it:** composition (RBS or XPS with oxygen), Hall density and mobility, and residual resistivity ratio for the films of Figs. 7 and 8.
- **Summary:** R_s is used as the disorder axis for every later claim, but no independent measure of disorder or composition is shown.

### A-05: XRD shows no change in crystallinity

**Claim (verbatim).** "XRD shows no measurable change in long range crystallinity or order." (Abstract)

**Internal evidence.** Fig. 2 shows four films (52.8 to 1300 Ohm/sq). All four show the rock-salt (111) peak at about 33.7 degrees; (200) is clear at 52.8 Ohm/sq, weak at 266 and 788 and not visible at 1300; the (111) maximum moves by about 0.1 +- 0.05 degrees. The text of the same section says the (111) peak shifts and the (200) intensity changes. Peak widths and crystallite sizes are not given, so "long range order" is not quantified, and the (111) peak at 1300 Ohm/sq is not visibly broader than at 52.8 Ohm/sq. SEM in the same paper shows a 34 to 21 nm change in columnar width (A-08). No XRD method is given (radiation, step, geometry).

**Literature.** none needed.

**Alternatives.** The (111) peak sharpness may reflect only the oriented columns, not the disordered grain-boundary material that controls transport.

**Standard practice.** Peak position, width and relative intensity are normally tabulated (P-3, P-17).

**Strongest reading.** Four films across a factor 25 in R_s show the same single cubic phase with small changes in peak position and (200) intensity and no visible broadening of (111); no second phase is seen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. III p2-3
- **Would settle it:** FWHM and position of (111) and (200) for all films, with the radiation and a substrate reference.
- **Summary:** same phase in all four films, but "no measurable change" conflicts with the paper's own description of a shift and a changing (200) peak.

### A-06: Peak shift and (200) intensity

**Check.** (200) intensity: clear at 52.8 Ohm/sq, weaker at 266 and 788, absent at 1300 (Fig. 2); supported. (111) shift: the maximum of the 1300 Ohm/sq film lies about 0.1 degrees below that of the 52.8 Ohm/sq film, with a reading uncertainty of about 0.05 degrees; positions are not tabulated and no internal reference was used. The curves are offset on a log axis, so intensities between films cannot be compared directly, but the (200) to (111) ratio within each curve can.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** a table of fitted peak positions and widths with uncertainties.
- **Summary:** (200) trend is visible; the (111) shift is at the reading limit.

### A-07: Lattice spacing and structural disorder

**Check.** A 0.1 degree shift of the (111) peak near 33.7 degrees is a change of d of about 0.3 % (computed here), at the reading limit. A larger spacing is "consistent with" disorder, but equally with nitrogen interstitials (seen by STEM in the N-rich films of C-003), oxygen incorporation, or compressive stress from 100 eV bombardment; a symmetric theta-2theta scan measures only the out-of-plane spacing and cannot separate strain from composition. The paper offers no test of any alternative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Sec. III p3; C-003
- **Would settle it:** asymmetric or sin^2(psi) XRD for strain, and composition.
- **Summary:** the shift is near the reading limit and compositional or stress causes are not excluded.

### A-08: Columnar width decreases with R_s

**Check.** Fig. 3d gives nine films: width 33.6, 33.8, 32.7, 30.0, 27.0, 27.9, 29.2, 24.8, 20.8 nm against R_s of 53, 215, 245, 266, 725, 757, 762, 788, 1300 Ohm/sq. The linear correlation read from these values is -0.94 and the fitted slope about -0.010 nm per Ohm/sq. Fig. 3a-c shows the corresponding cross sections. The width definition and the number of columns measured per film are not given, and no uncertainty is shown, but the trend is large against the scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** nine films show a clear decrease of columnar width with R_s; width definition is not described.

### A-09: Grain-boundary-limited scattering

**Claim (verbatim).** "showing an inverse relationship consistent with grain-boundary-limited scattering." (Fig. 3 caption)

**Internal evidence.** Fig. 3d: width falls from about 34 nm to 21 nm (a factor 1.6) while R_s rises from 53 to 1300 Ohm/sq (a factor 25). Boundary scattering at fixed boundary transparency scales as the boundary density, about 1/width, so it can account for a factor of order 1.6, not 25 (order-of-magnitude, using the standard grain-boundary model of C-013, unverified judgement). The relation shown is linear in R_s, not inverse. The rest of the change must come from boundary transparency, composition or carrier density, none of which is measured.

**Literature.** C-013 was not opened; the argument rests on the scaling only.

**Alternatives.** Nitrogen content and carrier density change together with grain width (A-04); grain width may be a consequence of the same N2 flow.

**Standard practice.** A grain-boundary model would be fitted with the boundary reflection coefficient as the free parameter, and its value checked for plausibility.

**Strongest reading.** Narrower columns accompany higher R_s; grain width alone cannot explain the size of the change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** a fitted grain-boundary model with its reflection coefficient, plus composition.
- **Summary:** anticorrelation is clear, but a factor 1.6 in width cannot give a factor 25 in R_s.

### A-10: Structure-zone assignments

**Check.** The assignments (zone T at 700 to 800 Ohm/sq, zone 2 below 700, zone 3 below 200 Ohm/sq) are made by eye from three SEM cross sections, with "recrystallization" asserted and no evidence of it (no plan-view or TEM). The Anders diagram (C-006) places zones by generalised temperature and energy parameters; neither is computed from the 100 eV ion energy and substrate temperatures used. Zone 3, a recrystallised structure, is an unexpected label for room-temperature films. The record of reference 23 carries a 2024 erratum (doi:10.1016/j.tsf.2024.140574) that was not read. The text also cites the paper as 2009; the record is 2010.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Sec. III p3; C-006
- **Would settle it:** the generalised temperature and energy parameters for each growth condition, placed on the diagram, and a plan-view image.
- **Summary:** qualitative zone labels with no stated criterion or computed parameters.

### A-11: Highest Tc with (111) texture

**Claim (verbatim).** "ZrN exhibits its highest Tc with a well defined (111) phase in its cubic structure, which usually manifests itself as columnar growth of this phase" (p3)

**Internal evidence.** No citation follows the first clause (refs 4 and 18 follow the second and concern TiN and NbN). The paper's own films reach Tc 3.8 K at most (Fig. 8), and no Tc against texture comparison is shown.

**Literature.** The preprint of Chen et al. (C-003), opened, reports a maximum onset Tc of 10 K near x = 1.00 in (00l)-oriented ZrNx films on MgO, "consistent with that of the bulk"; it does not link the highest Tc to (111) texture.

**Alternatives.** The statement may mean the rock-salt phase rather than a (111) orientation; as worded it is ambiguous.

**Standard practice.** An uncited general statement of this kind needs a reference.

**Strongest reading.** Not established; the literature opened here shows the highest ZrN Tc in films with a different orientation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p3, no citation; C-003
- **Would settle it:** a citation, or a Tc against texture comparison.
- **Summary:** uncited, and an opened source places the highest ZrN Tc in (00l)-oriented films.

### A-12: Strong (111) texture

**Check.** In Fig. 2 the (111) peak dominates the (200) peak in every film (peak-to-background ratios of about 16 at 52.8 Ohm/sq and larger at 266 and 788 Ohm/sq, read from the log plot), which indicates a strong (111) preferred orientation. No rocking curve or pole figure is shown, so the degree of texture is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** (111) dominates (200) in all four films; texture is not quantified.

## Group A summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate. (A-08 and A-12 Supported; A-05, A-06, A-09, A-03 Partially Supported; A-04, A-07, A-10, A-11 Unsupported; A-01, A-02 Contradicted.)
- Claims that other groups depend on: A-04 (C-02, C-05, E-02), A-08 (D-03)
- Registry changes made in this phase: none
