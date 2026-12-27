# Group B: Structure and microstructure

### B-01: no measurable change in crystallinity

**Claim (verbatim).** "XRD shows no measurable change in long range crystallinity or order." (Abstract; also Sec. III, p. 2)

**Internal evidence.** Fig. 2 shows four traces (52.8, 266, 788, 1300 Ohm/sq). The text itself says the (111) peak "shifts toward lower diffraction angles" with rising R and that (200) grows "in intensity as R□ decreases" (a change). In the figure the 52.8 Ohm/sq (111) peak is visibly broader (full width of the order of a degree, read from the plot) than the 1300 Ohm/sq peak (a few tenths of a degree), which is a change in coherence length by the usual Scherrer reading, and in the direction opposite to the "reduced crystalline coherence" at high nitrogen that the paper cites (F-04). No peak position, width, lattice parameter or uncertainty is tabulated. The body text is softer ("little change"); the abstract is categorical.

**Literature.** Ref. 19 (abstract, C-004) reports a change from columnar crystalline ZrN to a glassy mixed phase at high nitrogen fraction; the paper's range is different.

**Alternatives.** The apparent width differences come from different film textures, instrument aperture, or sample alignment (traces appear vertically offset, no offset stated).

**Standard practice.** Report peak positions and widths with uncertainties (P-28); state radiation, geometry and offsets (P-5, P-18).

**Strongest reading.** All four films show cubic ZrN with a dominant (111) reflection; changes in width, position and secondary-peak intensity are present but not quantified.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III pp. 2-3 (shift and intensity statements), Fig. 2
- **Would settle it:** a table of (111) position, FWHM and lattice parameter with uncertainties for every film.

### B-02: (111) shift as a disorder indicator

**Claim (verbatim).** "As R□ increases, the (111) reflection shifts toward lower diffraction angles ... The shift to lower angle corresponds to an increase in lattice spacing, consistent with increasing structural disorder." (Sec. III, pp. 2-3)

**Internal evidence.** In Fig. 2 the (111) peaks of all four films sit within a fraction of a degree of the dashed 33.8 degree line; no shift of the 1300 Ohm/sq peak relative to the 52.8 Ohm/sq peak can be read at the figure's resolution, and no values are given. A shift of order 0.1 degree is comparable to a specimen-height error in a Bragg-Brentano geometry, whose size is unstated.

**Literature.** Refs. 19-22 are cited for the general trend.

**Alternatives.** Nitrogen over- or under-stoichiometry, oxygen incorporation or biaxial strain (thermal or growth stress in 200 nm films) shift the lattice parameter without structural "disorder"; specimen displacement. Nothing rules these out; composition is not measured.

**Standard practice.** Report 2-theta with an internal standard (substrate peak) or a lattice parameter with uncertainty (P-28, P-3).

**Strongest reading.** A shift may exist; the paper shows no evidence that quantifies it, and "disorder" is only one of several reasons for lattice expansion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** lattice parameters with uncertainties from a calibrated scan with the Si substrate peak as reference, plus composition.

### B-03: column width against sheet resistance

**Check.** Fig. 3d (about 10 films) shows columnar width falling from about 34 nm at about 50 Ohm/sq to about 21 nm at about 1300 Ohm/sq with scatter of about 3 nm; a linear trend line is drawn. The claim as written, a linear relationship with a negative slope, is a fair description of the figure; there is no fit uncertainty, and the word "inverse" does not mean proportional to 1/R (see B-04). How widths were measured (height in the film, number of columns) is not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: grain-boundary-limited scattering

**Claim (verbatim).** "showing an inverse relationship consistent with grain-boundary-limited scattering" (Fig. 3 caption, p. 3)

**Internal evidence.** Over the plotted set R changes by a factor of about 25 (52.8 to 1300 Ohm/sq at fixed 200 nm thickness, so resistivity changes by the same factor) while the column width changes by a factor of about 1.6 (34 nm to 21 nm). A resistivity scaling as 1/grain size would give a factor of 1.6, not 25 (recomputed in 07_verification.md). The correlation is real as drawn but the magnitude points to something else controlling R (composition, nitrogen content, oxygen, defects inside columns).

**Literature.** No source was opened for a grain-boundary scattering model; none is cited.

**Alternatives.** Nitrogen non-stoichiometry changes both grain size (through growth kinetics) and carrier density; the correlation then reflects a common cause. Nothing in the paper separates these.

**Standard practice.** Compare with a quantitative grain-boundary model (P-8); measure composition.

**Strongest reading.** Sheet resistance and column width are negatively correlated in about 10 films; the data are not shown to be quantitatively consistent with grain-boundary scattering, and by ratio they are not.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Would settle it:** a quantitative model comparison with composition measured for the same films.

### B-05: structure-zone assignments

**Claim (verbatim).** "700Ω/□–800Ω/□ in 3(a), show individual and distinct columnar structures with some recrystallization, which we best describe as being in zone T." (Sec. III, p. 3)

**Internal evidence.** The assignment is made by eye from three SEM images (Fig. 3a-c, 100 nm scale bar). Recrystallization is asserted, not shown (no electron diffraction, no grain-size evolution with annealing). The zone model's variables (homologous temperature and ion energy) are not related to the growth parameters of the films. Ref. 23 carries a 2024 corrigendum whose content was not opened (C-015, unverified).

**Alternatives.** Column coarsening in a continuous column-growth zone without recrystallization.

**Standard practice.** State T/Tm and the energy flux used to place the films on the diagram (P-28).

**Strongest reading.** The three films differ visibly in column width and column merging; mapping to zones T, 2 and 3 and the term "recrystallization" are not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c
- **Would settle it:** the zone placement computed from the stated deposition parameters.

### B-06: (111) texture and type-II behaviour

**Claim (verbatim).** "Superconducting films exhibit strong ZrN(111) texture and type-II behavior" (Conclusion, p. 5)

**Internal evidence.** Fig. 2 shows the (111) reflection dominant in all four films, with weak (200) and (220); only the 788 Ohm/sq film is stated to be superconducting. The (111) dominance is visible; "strong texture" is not quantified (no rocking curve, no intensity ratios against a powder pattern). Type-II behaviour follows from Hc2 of about 5 T (Fig. 4) for a single film; field-dependent data exist for one film only.

**Literature.** None needed for the observation.

**Alternatives.** None that matter for the weak form of the claim.

**Standard practice.** P-28; P-20 (number of films).

**Strongest reading.** (111) is the dominant reflection in four films and the one film measured in field shows an Hc2 of several tesla.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4
- **Would settle it:** rocking-curve widths for the superconducting films.

### B-07: range of sheet resistance

**Claim (verbatim).** "spanning almost three orders of magnitude in sheet resistance" (Sec. III, p. 2)

**Internal evidence.** Fig. 2 labels 52.8 to 1300 Ohm/sq; Fig. 3d spans about 50 to 1300 Ohm/sq; Fig. 7's R axis runs from about 15 to about 800 Ohm/sq (about 1.7 decades, read from the log axis). Nowhere in the paper is a sheet resistance below about 15 or above about 1300 Ohm/sq shown. Fig. 1 shows normalized resistances only, so the sheet resistance of the 4 and 6 sccm samples is not known; if their R□ is far larger the claim could be true for the whole set, but the paper does not show it. The same phrase in the abstract, "over four orders of magnitude" for T0 against sheet resistance, refers to T0.

**Literature.** Not applicable.

**Alternatives.** The 6 sccm film (insulating in Fig. 1) has a sheet resistance of tens of kOhm and the range is real; not shown.

**Standard practice.** P-16, P-18: absolute R for every film in Fig. 1.

**Strongest reading.** The films shown span about 2 decades of sheet resistance (about 15 to 1300 Ohm/sq).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3d, 7
- **Would settle it:** the sheet resistance at a stated temperature for every film.

## Group B summary

- Verdicts: 1 Supported, 3 Unsupported, 1 Partially Supported, 2 Contradicted, 0 Cannot Evaluate (B-03 Supported; B-02, B-04, B-05 Unsupported; B-06 Partially Supported; B-01, B-07 Contradicted)
- Claims that other groups depend on: B-03 (column width, used in D-04), B-07
- Registry changes made in this phase: none
