# Phase 3: Group B (structure and microstructure)

Date written: 2026-12-15. Passages and figures re-read for this group: Section III (p. 2-3), Fig. 2 (XRD), Fig. 3(a-d) (SEM and columnar width), Table I. Values taken from plots are approximate readings of the embedded figures; the calculations are in `work/2609.13568v1/calc.py` and are reproduced in `07_verification.md`. Sources opened for this group: ref. 19 (abstract), ref. 23 (record only; its corrigendum could not be opened), ref. 30 (Mei et al., abstract; an uncited entry of the reference list, used as a benchmark).

### B-01: "almost three orders of magnitude in sheet resistance"

**Check.** The values shown span 52.8 to 1300 Ω/sq in Figs. 2 and 3(d) (factor 24.6, 1.39 decades). The Fig. 7 axis (the largest set, 25 films) runs from about 14 to about 770 Ω/sq (1.74 decades, read against the axis minor ticks), and the union of all plotted values, 14 to 1300 Ω/sq, is 1.97 decades. No figure or table shows a span near three decades, and there is no table of films. The Fig. 1 films (R only normalised to 90 K) could extend the range, but their R□ is not given. As written, the span is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3(d), 7 (R□ values and axis range)
- **Would settle it:** A table of all films with R□ and the temperature at which it is quoted.

### B-02: XRD "shows no measurable change in long range crystallinity or order" (H-3)

**Claim (verbatim).** "XRD shows no measurable change in long range crystallinity or order." (Abstract; Section III, p. 2-3, Fig. 2)

**Internal evidence.** Fig. 2 shows four θ-2θ scans (R□ = 52.8, 266, 788, 1300 Ω/sq) on a log axis, vertically offset by factors of about 10 to 10^4 (baselines 2×10^4, 1.5×10^3, 2.5×10^2 and about 6 counts), so peak heights cannot be compared between patterns. By eye the (111) peak keeps a similar width in all four and (111) is the dominant reflection. What does change: the (111) centre moves from about 33.75° to about 33.6° (0.4 percent in d, my calculation), the (200) peak is visible at 52.8 Ω/sq and weak or absent at 788 and 1300 Ω/sq, and a narrow feature near 56.2 to 56.5° has about a tenth of the (111) width. The paper's own text says the (111) peak shifts and (200) changes with R□ (B-03), which is a measurable change in order; the abstract and the text (p. 2: "little change in crystallinity") differ in strength. No peak positions, widths, integrated intensities, lattice parameters or uncertainties are reported, the diffractometer and radiation are not described (Methods has no XRD entry), and no zero-offset or sample-height correction is mentioned (P-3, P-5, P-8). Without widths, "no measurable change in long range crystallinity or order" cannot be checked from the figure alone.

**Literature.** Ref. 19 (abstract) reports that conventionally sputtered ZrNx changes structure with N2 fraction [C-003]; ref. 30 (abstract) shows what a ZrN diffraction study usually reports (lattice parameter, x-ray coherence lengths) [C-011]. The paper offers no such numbers.

**Alternatives.** Similar peak widths on a log axis can hide a factor-of-two change in width. A shift of about 0.15° is comparable to a few steps of the scan and to what a sample-height error of a fraction of a millimetre gives, so it may not be real. The narrow 56° feature is near where Si (311) would fall with Cu Kα (56.1°, my calculation; radiation not stated), so it need not be the ZrN (220) line the paper's dashed line assigns it to. Nothing in the paper excludes these.

**Standard practice.** A claim of no change in crystallinity across a series needs peak widths and positions with uncertainties from a stated fitting procedure, and rocking curves for texture (P-3, P-8, P-10; benchmark in [C-011]). Four patterns, one per R□, with no widths, are not that.

**Strongest reading.** In four films spanning 52.8 to 1300 Ω/sq the (111) reflection dominates and keeps a similar apparent width; its position changes by about 0.15° and the (200) intensity falls with rising R□. Whether crystallinity changes is not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Section III p. 2-3 (peak shift and (200) change described in the text)
- **Would settle it:** Peak position, FWHM and integrated intensity with uncertainties for every film, from a stated fitting procedure, with a zero-offset check against the substrate reflection.

### B-03: (111) shifts to lower angle and (200) strengthens as R□ changes

**Check.** The description matches Fig. 2: (111) lies at about 33.75° for 52.8 Ω/sq and at about 33.6° for 1300 Ω/sq, and the (200) peak is distinct only in the lowest-R□ film. The (200) statement is borne out visually. The shift is about two scan steps, is not quantified and no uncertainty or offset correction is given, so only the direction is reported, not a measured change. The offsets between curves also prevent a read of intensity ratios other than within one pattern.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Fitted peak positions with uncertainties for all four films.

### B-04: the shift "corresponds to an increase in lattice spacing, consistent with increasing structural disorder"

**Claim (verbatim).** "The shift to lower angle corresponds to an increase in lattice spacing, consistent with increasing structural disorder." (Section III, p. 3)

**Internal evidence.** The shift in d is about +0.4 percent (my calculation from the reading in B-03). No strain analysis (Williamson-Hall), lattice parameter or width is shown.

**Literature.** Not cited.

**Alternatives.** An expanded out-of-plane spacing is the ordinary signature of compressive in-plane stress in ion-assisted sputtered films, of over-stoichiometric nitrogen (interstitials), and of oxygen uptake; it can also be a sample-height offset. "Disorder" in the sense of the electronic transport analysis is one of several possible readings, and the paper excludes none of them (P-7, P-29). The nitrogen content is not measured.

**Standard practice.** A lattice-parameter change is attributed to a cause by measuring composition and stress (sin²ψ or a pole figure); neither is done.

**Strongest reading.** If real, a 0.4 percent expansion of (111) d-spacing with increasing R□; its cause is not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** N/Zr ratio by XPS or RBS and a stress measurement on the same films.

### B-05: prior reports that elevated nitrogen partial pressure gives nitrogen-rich, disordered ZrNx (citation)

**Check.** Ref. 19 (abstract) reports that as the N2 fraction r rises from 12 to 50 percent the structure moves from nearly stoichiometric ZrN with a columnar structure to mixed ZrN and alpha-ZrNx "with a dense glass structure" [C-003], which is the content the sentence needs. Refs. 20 (same paper as 19), 21 (TiN) and 22 (same paper as ref. 1) were not read in full. The paper's own N2 fraction (1.1 to 6 sccm in 30 sccm Ar, 3.5 to 17 percent) only partly overlaps ref. 19's range.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: columnar width falls as R□ rises (Fig. 3)

**Check.** Reading the nine points of Fig. 3(d): widths 20.8 to 33.9 nm for R□ of 52 to 1300 Ω/sq; the linear fit gives about -0.010 nm per Ω/sq, R² about 0.89 (p about 1e-4, Spearman -0.92), and still R² about 0.79 without the 1300 Ω/sq point. The three SEM images (a-c) are tilted fracture views in which the columnar character is visible in all three; the differences between 747, 215 and 52.8 Ω/sq are subtle to the eye. The number of columns measured per film, the definition of width and the uncertainty are not given (P-3, P-19). The trend of Fig. 3(d) is real in the data shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: inverse width-R□ relation "consistent with grain-boundary-limited scattering"

**Claim (verbatim).** "(d) SEM-measured columnar grain width plotted against sheet resistance across various films, showing an inverse relationship consistent with grain-boundary-limited scattering." (Fig. 3 caption, p. 3)

**Internal evidence.** The width changes by a factor 1.6 (about 34 to 21 nm) while R□ changes by a factor 25 in the same set. With a simple 1/width dependence for boundary scattering the width change accounts for a factor of order 1.6, not 25, so another change (composition, density, oxygen, voids) must carry most of the resistance change. The relation in the plot is also linear in width against R□, not the inverse form the caption words imply.

**Literature.** Not cited.

**Alternatives.** Grain-boundary scattering, a lower density of the films grown at high nitrogen flow, nitrogen over-stoichiometry and impurity scattering all produce the same correlation, and all of the same variable (nitrogen flow) drives them. Nothing excludes them (P-7).

**Standard practice.** A scattering mechanism is identified with temperature-dependent resistivity at fixed width, composition and density measurements, not from a width-R□ correlation (P-12, P-22).

**Strongest reading.** Width and R□ are correlated across nine films; "consistent with" grain-boundary scattering is permissible wording, but the width change is too small to be the main cause on its own.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Resistivity against column width at fixed composition (RBS or XPS) and film density (x-ray reflectivity).

### B-08: structure-zone assignment (zone T, zone 2, zone 3)

**Check.** The assignments rest on visual impression of three tilted-view SEM images (a-c). The three images are similar to the eye, so zone T, 2 and 3 are not clearly separated by what is shown. In Anders's diagram zones 2 and 3 correspond to high generalised temperature, whereas all films discussed are at room temperature with a 100 eV beam; the paper does not say how its films reach those zones. The source (ref. 23) is cited with a different year in the text than in the list and carries a corrigendum that could not be opened [C-013]. The sentence is a hedged qualitative classification ("best describe").

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3(a-c)
- **Would settle it:** The corrigendum and the diagram's axes, with quantitative grain-size and density data for the three films.

### B-09: superconducting films "exhibit strong ZrN(111) texture"

**Check.** In Fig. 2 the (111) peak dominates all four patterns; the (200) peak is at most a few percent of it in the lowest-R□ film (within-pattern ratio about 0.05 after background; for random orientation the (200) line is a large fraction of (111)). Only the 788 Ω/sq film is stated to be superconducting (3.2 K), and the film numbers behind the other superconducting films are not given. θ-2θ shows out-of-plane orientation only; (220) is not resolved from the narrow 56° feature, and no rocking curve or pole figure is shown. As a statement of the (111) orientation of the films imaged, it holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported (B-05, B-06, B-09), 5 Partially Supported (B-02, B-03, B-04, B-07, B-08), 1 Unsupported (B-01), 0 Contradicted, 0 Cannot Evaluate (9 claims)
- Claims that other groups depend on: B-06 (C-12, E-03, E-04), B-03 (B-04).
- Registry changes made in this phase: none.
