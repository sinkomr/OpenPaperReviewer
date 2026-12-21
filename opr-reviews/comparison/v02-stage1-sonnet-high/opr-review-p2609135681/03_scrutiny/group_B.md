# Group B: Structure: XRD and SEM

### B-01: No measurable change in crystallinity or order

**Claim (verbatim).** "XRD shows no measurable change in long range crystallinity or order." (Abstract)

**Internal evidence.** Fig. 2 shows four films (52.8, 266, 788, 1300 Ω/sq) with the (111) peak dominant in each and at ≈33.7° to 33.8° within reading error. The same paragraph, however, says the (111) reflection "shifts toward lower diffraction angles" and that (200) grows as R□ falls; in Fig. 2 the (200) hump is clear at 52.8 Ω/sq, weak at 266 and 788, and absent at 1300 Ω/sq, and the paper itself reads the changes as "consistent with increasing structural disorder" (p3). So the abstract's "no measurable change" is stronger than the body ("little change in crystallinity", p2). Crystallinity is quantified by peak width, rocking curves and lattice parameter; none is given, and the (111) FWHM is ≈1° in all four traces by eye.

**Literature.** For reactively sputtered ZrNx, higher N2 fraction is reported to change the structure from near-stoichiometric columnar ZrN to mixed ZrN and α-ZrNx phases [C-009]; this paper's four XRD films reach only 1300 Ω/sq, below the most resistive (6 sccm) film of Fig. 1, which has no XRD shown.

**Alternatives.** Changes in strain, micro-strain broadening or amorphous fraction would not show in a log-scale θ-2θ scan with the (111) position unchanged within ±0.1°.

**Standard practice.** Peak positions, FWHM and lattice parameter for each film, ideally a rocking curve (P-9, P-18). Needed for "no measurable change"; optional for the weaker "little change".

**Strongest reading.** All four films are (111)-dominant fcc ZrN with no extra phase peaks in 25° to 60°; (200) intensity falls and the (111) position may shift slightly as R□ rises; no widths are reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Sec. III p2-3
- **Would settle it:** a table of (111) position, FWHM and (200)/(111) ratio for every film, including the most resistive one.
- **Summary:** All films are (111)-dominant, but the text itself reports a peak shift and (200) loss.

### B-02: The (111) peak shifts to lower angle with R□

**Claim (verbatim).** "As R□ increases, the (111) reflection shifts toward lower diffraction angles" (Sec. III p2-3)

**Internal evidence.** In Fig. 2 the apexes sit at ≈33.7° to 33.8° for all four films; with the dashed line at 33.8° as the only scale, a shift of 0.1° or less cannot be separated from the reading error (≈0.1°) and from sample-height or alignment offsets. No peak position, lattice parameter or uncertainty is tabulated.

**Strongest reading.** At most a shift ≲0.1° is suggested for the most resistive film; this is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** fitted (111) positions with uncertainties for all films, measured against an internal standard (Si substrate peak).
- **Summary:** No quantified peak position; a shift is not resolvable in Fig. 2.

### B-03: (200) intensity increases as R□ decreases

**Check.** Fig. 2: (200) at ≈39.3° is clear in the 52.8 Ω/sq trace, weak in 266 and 788 Ω/sq and not discernible in 1300 Ω/sq. The trend is visible by eye; intensities are offset curves in arbitrary units, so a quantitative ratio is not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The (200) peak fades from 52.8 to 1300 Ω/sq in Fig. 2.

### B-04: Peak shift means lattice expansion from disorder

**Claim (verbatim).** "The shift to lower angle corresponds to an increase in lattice spacing, consistent with increasing structural disorder." (Sec. III p3)

**Internal evidence.** Lower 2θ does mean larger d-spacing. The attribution to "structural disorder" is asserted. No composition, strain or stress measurement is given.

**Literature.** A lattice-parameter increase is an ordinary consequence of excess nitrogen or vacancies: DFT on vacancy-ordered Zr3N4 gives a lattice constant "expanded ... compared to ZrN by about 0.75%" [C-008]. Ion-bombardment compressive stress also expands the out-of-plane spacing (reviewer's general knowledge, not a cited source).

**Alternatives.** Nitrogen over-stoichiometry or vacancies; oxygen incorporation (base pressure 1e-7 Torr); biaxial stress from the ion beam. None is excluded.

**Standard practice.** Composition by RBS or XPS, a stress measurement, and a peak-shape analysis (P-8, P-29).

**Strongest reading.** If the shift exists, it indicates a larger lattice spacing; its cause is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Sec. III p3; C-008
- **Would settle it:** composition (N/Zr, O) and stress for the films with and without the shift.
- **Summary:** Lattice expansion is not tied to disorder over composition or stress.

### B-05: Smaller grains at larger R□

**Check.** Fig. 3d: nine films, width falling from ≈33.6 nm at 53 Ω/□ to ≈20.8 nm at 1300 Ω/□; the trend exceeds the scatter (about ±2 nm among the four films at 725 to 790 Ω/□ spanning 24.8 to 29.2 nm). The SEM panels agree qualitatively. The measurement method, number of columns per film and uncertainty are not stated, and no fit statistics are given for the "linear" line. The observation stands; the word "inverse" is loose (the relation is linear and decreasing).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Nine points in Fig. 3d show columnar width falling from ≈34 to ≈21 nm with R□.

### B-06: Consistent with grain-boundary-limited scattering

**Claim (verbatim).** "showing an inverse relationship consistent with grain-boundary-limited scattering" (Fig. 3 caption, p3)

**Internal evidence.** R□ changes by a factor 25 (52.8 to 1300 Ω/□) while the columnar width changes by a factor 1.6 (≈34 to ≈21 nm). If boundary scattering alone set the resistivity and scaled as 1/d (reviewer's first-order assumption), that width change would raise R□ by ≈1.6, not 25. Some other change (composition, boundary transmission, vacancies) must dominate. The columns are 21 to 34 nm wide and the film is 200 nm thick, so lateral transport crosses many boundaries, but no model is fitted.

**Literature.** In nanocrystalline TiNx the main electron scattering sites are grain boundaries for stoichiometric films and Ti vacancies for over-stoichiometric (x ≈ 1.1) films [C-010]; the N-rich films here may be in the second regime.

**Alternatives.** Vacancy or interstitial scattering, oxygen content, and boundary composition. A correlation between two quantities that both depend on N2 flow does not separate them.

**Standard practice.** Resistivity against grain size at fixed composition, or a Mayadas-Shatzkes-type fit with stated parameters (P-8).

**Strongest reading.** Narrower columns accompany higher R□; grain-boundary scattering is one possible contributor and not shown to be the dominant one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 3d; C-010
- **Would settle it:** resistivity versus grain width for films of one composition, or a measurement of boundary resistance (for example by conductive AFM).
- **Summary:** A 1.6-fold width change cannot account for a 25-fold R□ change on its own.

### B-07: ZrN has highest Tc with (111) columnar growth

**Check.** The sentence is about ZrN but is cited to refs. [4] and [18], on TiN and NbN. The TiN paper reports TiN(111) as the predominant phase for its conditions and that the ion beam does not "sufficiently promote any predominant orientation outside of TiN (111)" (the source reads "do no sufficiently promote") [C-001]; the NbN paper reports textured δ-NbN [C-002]. Neither links Tc to orientation in ZrN, and this paper's Fig. 2 shows (111) for all films, so it cannot show the dependence either. Tc here is 2 to 3.8 K, while a ZrN abstract reports up to 7.32 K [C-003]; no orientation-versus-Tc data are provided.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001; C-002
- **Would settle it:** Tc against (111) fraction for ZrN films of different orientation.
- **Summary:** No cited source or figure ties ZrN's highest Tc to (111) columns.

### B-08: Strong ZrN(111) texture

**Check.** In Fig. 2 the (111) peak reaches ≈1e6 (arbitrary log units) and the (200) ≈7e4 above a ≈2e4 background for the 52.8 Ω/sq film, a ratio ≲0.05; for the other films it is smaller. Random ZrN powder has (200)/(111) of order 0.5 (reviewer's recollection, not opened), so (111) texture is strong in a θ-2θ sense. No rocking curve or pole figure is given, and only one film (788 Ω/sq) is stated to be superconducting.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** (111) dominates the θ-2θ scans by more than an order of magnitude.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06 (E-08, C-10)
- Registry changes made in this phase: none
