# Phase 2: Claims registry

42 claims in six groups. Headline claims are those the title and abstract depend on (marked yes). Page numbers are the printed page numbers.

## Group A: Motivation and prior art

### A-01
- **Text (verbatim):** "The distribution of grain sizes in a polycrystalline material can be determined from a 2D x-ray diffraction pattern by counting and characterizing diffraction spots, so long as the spots are discrete."
- **Location:** Abstract, p. 1; Introduction p. 1-2
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** asserted; Introduction cites [9]-[16] for the spot-counting and spottiness literature
- **References cited for it:** [9], [10], [11], [12], [13], [14], [15], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-02
- **Text (verbatim):** "As a result, the spot-counting approach to grain size determination is infeasible for many situations of practical interest."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 1, a motivating statement; its strength depends on how many practical cases have strong overlap
- **Headline:** no
- **Evidence offered in the paper:** the sentence before it in the abstract and "A persistent challenge in all of these approaches is spot overlap" (p. 2); no survey of cases
- **References cited for it:** [10]-[14]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-03
- **Text (verbatim):** "The well-known Scherrer equation allows determination of an average grain size from peak broadening, but only works for small grains (typically < 200 nm) [3]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, textbook statement
- **Headline:** no
- **Evidence offered in the paper:** cites [3]
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-04
- **Text (verbatim):** "But EBSD also has some limitations, including the need for careful sample preparation and relatively long acquisition times for large areas [2]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, standard knowledge
- **Headline:** no
- **Evidence offered in the paper:** cites [2]
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-05
- **Text (verbatim):** "DCT can be performed in the laboratory but struggles to reliably measure the shape of grains smaller than about 40 µm [4–7]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** cites [4]-[7]
- **References cited for it:** [4], [5], [6], [7]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-06
- **Text (verbatim):** "Our hierarchical Bayesian approach, which jointly infers the intensity prior, extends previous approaches to intensity distribution recovery [11, 13, 25]."
- **Location:** Discussion, p. 6
- **Type:** comparison
- **Tier:** 1, a statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** cites [11] (patent), [13], [25]; no comparison on any common data set
- **References cited for it:** [11], [13], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Method and model

### B-01
- **Text (verbatim):** "Joint inference enables intensity information to be shared across the diffraction ring, meaning well-resolved spots can help constrain intensity distribution to inform decomposition in areas with high spot crowding [20, 21]."
- **Location:** Introduction, p. 2; Sec. 4.2, p. 7
- **Type:** method
- **Tier:** 2, the mechanism by which the method is said to work
- **Headline:** no
- **Evidence offered in the paper:** asserted in the text, supported only indirectly by Figs. 2-4 (no comparison against a fit without the shared prior); cites [20], [21]
- **References cited for it:** [20], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-02
- **Text (verbatim):** "Joint inference removes the need to prescribe fixed intensity or grain-size expectation before running analysis."
- **Location:** Discussion, p. 6; also Sec. 3 p. 7 ("reducing the need for preliminary spot fitting or calibration scans")
- **Type:** method
- **Tier:** 2, a claim of reduced need for expert input
- **Headline:** no
- **Evidence offered in the paper:** asserted; Sec. 6.3 states that the intensity-population means have explicitly supplied bounds (m_min, m_max), that the spot density prior is a "supplied whole-ring recipe" (ρ = 0.005 per pixel, α_c = 1), and that the log-σ prior is bounded
- **References cited for it:** [18], [22]
- **Depends on:** B-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-10, P-25

### B-03
- **Text (verbatim):** "GSD histogram convergence, and therefore completion of our analysis, is defined by that root-mean-square falling below 0.003."
- **Location:** Sec. 6.4, p. 11; Sec. 4.2, p. 7-8
- **Type:** method
- **Tier:** 1, a definition of the stopping rule
- **Headline:** no
- **Evidence offered in the paper:** the rule itself (MCSE of the histogram bars, two chains, [28])
- **References cited for it:** [28]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-24

### B-04
- **Text (verbatim):** "The inferred full integrated intensities are converted to apparent component volumes using a reflection-specific volume/count coefficient, and then to spherical-equivalent diameters."
- **Location:** Sec. 4.3, p. 8; Sec. 6.6 Eqs. 7-8, p. 12-13
- **Type:** method
- **Tier:** 3, the physical link that turns an intensity histogram into a grain-size distribution rests on a kinematic partiality model and absolute flux calibration; it has not been tested against independent known grain sizes
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 7-8 (inverting eqs. 2-3 of [27]); the synthetic tests (Figs. 2-4, 6), in which the data were generated with the model of [27]; the EBSD comparison (Fig. 5)
- **References cited for it:** [27]
- **Depends on:** none
- **Supplementary material:** needed, available (Sec. 6.6); the inputs used for the experimental data are not given
- **Checklist items:** P-4, P-5, P-15

### B-05
- **Text (verbatim):** "we ascribe 2/3 of the flux to a Kα1 incident beam and 1/3 of the flux to a Kα2 beam, then combine detector responses."
- **Location:** Sec. 6.6, p. 13
- **Type:** method
- **Tier:** 1, a standard line-intensity ratio
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-06
- **Text (verbatim):** "Baseline simulations use parameters matching the physical configuration of our XRD instrument [8, 23]."
- **Location:** Sec. 4.1, p. 7; Sec. 6.2, p. 9
- **Type:** method
- **Tier:** 1, a statement of setup
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6.2 lists wavelength, detector, thickness, distance, flux "matching a calibrated response from the physical instrument", scan time 150 s
- **References cited for it:** [8], [23]
- **Supplementary material:** needed, available
- **Checklist items:** P-5, P-16

### B-07
- **Text (verbatim):** "we additionally set our X-ray spot size to 510 µm: the maximum spot size on the associated physical instrument [23]."
- **Location:** Sec. 2.1, p. 3
- **Type:** citation
- **Tier:** 1, a stated instrument limit
- **Headline:** no
- **Evidence offered in the paper:** cites [23]
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group C: Results on synthetic diffraction patterns

### C-01
- **Text (verbatim):** "this hierarchical model allows recovery of diffraction peak intensities across a wide variety of grain-size distributions"
- **Location:** Abstract, p. 1; Sec. 2.1, Figs. 2, 3, 6
- **Type:** observation
- **Tier:** 2, a new result inside an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (modes 4, 6, 8, 10 µm), Fig. 3 (10-40 µm, aggregates), Fig. 6 (3 µm). All lognormal with σ_lnD = 0.25 (Sec. 6.2); one pattern per condition except Fig. 3
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-20, P-23, P-25

### C-02
- **Text (verbatim):** "recovery of diffraction peak intensities across a wide variety of grain-size distributions and crystallographic textures"
- **Location:** Abstract, p. 1; Sec. 2.1, Fig. 4
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 only: one 8 µm lognormal GSD, [0 0 1] fibre texture at 1, 25, 45, 65 MRD, one pattern each
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-20, P-25

### C-03
- **Text (verbatim):** "But in larger regimes (6 µm to 10 µm) the intensity and grain-size distribution are accurately recovered even though there is substantial overlap of the diffraction spots."
- **Location:** Sec. 2.1, p. 3, Fig. 2
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f-h, j-l (RMSE 0.0192/0.0097/0.0072 and 0.0168/0.0070/0.0106)
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-23

### C-04
- **Text (verbatim):** "For the smallest grain sizes, diffraction spot overlap is severe and the RJMCMC method cannot accurately recover the intensity distribution."
- **Location:** Sec. 2.1, p. 3, Fig. 2a, e, i
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, i (RMSE 0.0540, 0.0548; recovered histogram displaced to larger values)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-05
- **Text (verbatim):** "the mean nearest-neighbor spacing of the spots is approximately 0.786 times the nominal full widths at half-maximum (FWHM) and 74.7 % of the spots have a neighbor within one FWHM"
- **Location:** Sec. 2.1, p. 3 (6 µm mode)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; these numbers are computed from the simulator catalog and not shown in a figure
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-06
- **Text (verbatim):** "the root mean squared error (RMSE) of the intensity distribution recovery is less than 0.02 (fig. 2 b, f, j)"
- **Location:** Sec. 2.1, p. 3, Fig. 2
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f (0.0192) and 2j (0.0168)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### C-07
- **Text (verbatim):** "From the recovered peak intensities we infer grain-size distributions themselves"
- **Location:** Abstract, p. 1; Figs. 2-5
- **Type:** model
- **Tier:** 3, recovering a size distribution from overlapping spots in one stationary pattern goes beyond the spot-counting approaches the paper cites; in experiment it relies on B-04 and on an independent EBSD check
- **Headline:** yes
- **Evidence offered in the paper:** GSD histograms in Figs. 2i-l, 3, 4e-h (synthetic) and 5e-h (experimental, against EBSD)
- **References cited for it:** [24], [27]
- **Depends on:** B-04, C-01, D-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-12, P-15, P-27

### C-08
- **Text (verbatim):** "Pooling results reduced the GSD RMSE when compared to single diffraction scans in all cases shown."
- **Location:** Sec. 2.1, p. 3, Fig. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-h; no RMSE values are printed on Fig. 3
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### C-09
- **Text (verbatim):** "histograms with greater than 1000 counted spots seem to show smooth recovery"
- **Location:** Sec. 2.1, p. 3-4, Fig. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** spot counts printed on Fig. 3 panels (1,232; 6,358; 863; 290; 174; 121; 61; 19)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-10
- **Text (verbatim):** "increasing the strength of the texture causes a shift in recovered GSD towards higher relative grain sizes in patterns with more spot overlap"
- **Location:** Sec. 2.1, p. 4, Fig. 4
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e-h (RMSE 0.0070, 0.0101, 0.0161, 0.0275)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20

### C-11
- **Text (verbatim):** "This behavior is consistent with unresolved intensity from weaker diffraction spots (smaller grains) being absorbed by brighter nearby peaks."
- **Location:** Sec. 2.1, p. 4
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** argument only; no diagnostic of merged components
- **References cited for it:** none
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-12
- **Text (verbatim):** "overlap associated with smaller grain size or texturing can cause over-prediction in XRD-derived GSD."
- **Location:** Discussion, p. 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2e/i, 4h (synthetic) and 5e, f (experimental)
- **References cited for it:** none
- **Depends on:** C-04, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-13
- **Text (verbatim):** "characterize the regimes of grain size and texture for which this approach is practical"
- **Location:** Abstract, p. 1; Discussion p. 6 ("Sweeps of synthetic XRD data across a wide range of grain-size regimes and texture strengths demonstrate the conditions under which our approach can adequately recover GSD")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4, 6; no stated acceptance criterion and no map over grain size and texture jointly
- **References cited for it:** none
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-21, P-23

## Group D: Comparison with EBSD on Cu-Ti foils

### D-01
- **Text (verbatim):** "we converted the GSD from the XRD measurements (which are based on a volume fraction) to equivalent area-weighted fractions through a spherical section transformation [24]."
- **Location:** Sec. 2.2, p. 5; Sec. 6.6 Eq. 9, p. 13
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. 9 and area weighting; the reference implementation is described, no test on non-spherical grains
- **References cited for it:** [24]
- **Supplementary material:** needed, available
- **Checklist items:** P-27

### D-02
- **Text (verbatim):** "The small grain sizes and strong texture of this specimen are consistent with conditions for which grain sizes were over-predicted in analyzing synthetic data (Figures 2 and 4)."
- **Location:** Sec. 2.2, p. 5, Fig. 5a, e
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5e against Figs. 2 and 4; no texture measurement of the specimen
- **References cited for it:** none
- **Depends on:** C-12
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-28

### D-03
- **Text (verbatim):** "For the 4 at.% Ti sample, the agreement between the XRD and EBSD GSDs is better."
- **Location:** Sec. 2.2, p. 5, Fig. 5c, g
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5g
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### D-04
- **Text (verbatim):** "Although it is not apparent from the figure, the integrated intensity around the {1 1 1} ring is about 22% lower for the 4 at.% Ti sample than for the 3 at.% Ti sample, suggesting that the total volume of crystals contributing to the {1 1 1} ring is also lower, likely due to texture."
- **Location:** Sec. 2.2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a number stated in the text only; no texture measurement
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17, P-28

### D-05
- **Text (verbatim):** "A smaller volume of scattering crystals, with similar grain-size distribution, implies less spot crowding, enabling recovery of smaller grains in the 4 at.% Ti sample."
- **Location:** Sec. 2.2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument; Fig. 5f, g (spot counts 2,177 and 3,643)
- **References cited for it:** none
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18

### D-06
- **Text (verbatim):** "Even closer agreement is observed for the 5 at.% Ti sample, with its larger average grain size."
- **Location:** Sec. 2.2, p. 5, Fig. 5d, h
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5h
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### D-07
- **Text (verbatim):** "shows good agreement with EBSD in the more favorable experimental cases"
- **Location:** Discussion, p. 6
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5g, h; no quantitative agreement measure
- **References cited for it:** none
- **Depends on:** D-01, D-03, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-20, P-21, P-28

### D-08
- **Text (verbatim):** "we demonstrate the application of our technique by comparing grain-size distributions in Cu-Ti alloy specimens obtained from 2D x-ray diffraction patterns with those from electron backscatter diffraction (EBSD)"
- **Location:** Abstract, p. 1; Sec. 2.2 ("We validate our analysis method using experimentally-measured XRD patterns")
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; four compositions (0.7, 3, 4, 5 at.% Ti), one XRD pattern and one EBSD distribution each
- **References cited for it:** [23], [24]
- **Depends on:** B-04, D-01, D-07
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-12, P-16, P-20, P-26, P-28

## Group E: Experimental design guidance

### E-01
- **Text (verbatim):** "As expected, under a fixed pixel-width assumption, the histogram RMSE decreases monotonically with increasing detector distance."
- **Location:** Sec. 2.3, p. 5, Fig. 6
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6e-h (RMSE 0.0859, 0.0474, 0.0303, 0.0178); one pattern per distance
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20

### E-02
- **Text (verbatim):** "To a reasonable approximation, a given diffraction spot subtends a fixed solid angle on the detector. Thus, spot crowding can be reduced by increasing the distance between sample and detector"
- **Location:** Sec. 2.3, p. 5
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** argument; Fig. 6 (with spot width held constant in pixels, caption)
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### E-03
- **Text (verbatim):** "Compared to EBSD, accessing these experimental volume regimes through XRD by taking more scans is more efficient due to shorter scan times and the lack of surface preparation requirements."
- **Location:** Sec. 2.1, p. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; no scan times given for EBSD or for the XRD of the experimental samples
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16

### E-04
- **Text (verbatim):** "It is additionally possible to recover even smaller grains by characterizing smaller gauge volumes or using an hkl diffraction ring with a lower multiplicity."
- **Location:** Sec. 2.1, p. 3
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; not tested (Fig. 2 uses the {1 1 1} ring and the 250 µm spot throughout)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group F: Significance and practical value

### F-01
- **Text (verbatim):** "This method of grain-size distribution determination is expected to be particularly useful in the context of high-throughput experimentation, where the minimal sample preparation requirements and short exposure times of single-shot x-ray diffraction are substantial advantages relative to microscopy techniques."
- **Location:** Abstract, p. 1 (the sentence is in the abstract only; the Discussion, p. 6, makes the related statement "especially well-suited for high-throughput characterization of bulk materials")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; the simulated exposure is 150 s, the exposure of the experimental patterns is not stated, no analysis run time is given
- **References cited for it:** [8], [23]
- **Depends on:** C-07, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16

### F-02
- **Text (verbatim):** "is fast (∼ 1 s to 10 s per point with a laboratory system such as that in [23], or less at a synchrotron beamline)"
- **Location:** Discussion, p. 6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cites [23]; simulations use a 150 s scan time (Sec. 6.2)
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-03
- **Text (verbatim):** "Our approach to grain-size distribution determination from single-shot XRD patterns is complementary to EBSD."
- **Location:** Discussion, p. 6
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the argument that follows in the same paragraph
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** none

### F-04
- **Text (verbatim):** "the presented framework is a promising approach for autonomous and high-throughput microstructural characterization."
- **Location:** Discussion, p. 7
- **Type:** significance
- **Tier:** 1, hedged ("promising")
- **Headline:** no
- **Evidence offered in the paper:** the preceding sentence ("Combining the demonstrated ability to accommodate crowding and texture, the adaptability of a jointly learned intensity prior, and the limited sample preparation required for XRD")
- **References cited for it:** none
- **Depends on:** C-02, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The distribution of grain sizes in a polycrystalline material…" | A-01 |
| Abstract 2: "This approach breaks down if there is substantial overlap…" | A-01, A-02 |
| Abstract 3: "As a result, the spot-counting approach…" | A-02 |
| Abstract 4: "We address this limitation by applying hierarchical probabilistic learning…" | B-01, B-02 |
| Abstract 5: "Using synthetic diffraction patterns, we show how…" | C-01, C-02, C-03 |
| Abstract 6: "From the recovered peak intensities we infer…" | C-07, B-04, C-13 |
| Abstract 7: "Finally, we demonstrate the application of our technique…" | D-08, D-07 |
| Abstract 8: "This method of grain-size distribution determination is expected…" | F-01, F-02 |
| Discussion 1 (p. 6): "Our approach to grain-size distribution determination…is complementary to EBSD." | F-03, A-04 |
| Discussion 1: "Single-shot x-ray diffraction, when performed in transmission…" | F-02 |
| Discussion 2: "Recovering diffraction spot intensities is crucial…Our hierarchical Bayesian approach…extends previous approaches" | A-06, B-02 |
| Discussion 2: "Sweeps of synthetic XRD data across a wide range…demonstrate the conditions…" | C-13 |
| Discussion 3: "This intensity distribution recovery…shows good agreement with EBSD…" | D-07 |
| Discussion 3: "overlap associated with smaller grain size or texturing can cause over-prediction" | C-12 |
| Discussion 3-4: "Experimental design must therefore prioritize spot separability…" / "Performing analysis on a diffraction pattern with too few spots…" | C-08, C-09, E-01 |
| Discussion 5: "The presented multi-emitter analysis enables spot deconvolution…" | B-01, C-03 |
| Discussion 5: "An additional advantage of this framework…reducing the need for preliminary spot fitting…" | B-02 |
| Discussion 5: "Combining the demonstrated ability to accommodate crowding and texture…" | F-04, C-02 |
| Sec. 2.3, p. 5-6 (detector distance, ring multiplicity, gauge volume) | E-01, E-02, E-04 |

## Reading list for Phase 4

- High priority from Phase 1: [23] (instrument and experimental data source), [27] (basis of B-04; cannot be opened from this run; only its abstract, through Crossref, could be read in Phase 7), [24] (basis of D-01).
- Main outside support for a headline or tier-3 claim: [18] (method basis, B-01/B-02), [20] (cited for B-01; support looks mismatched), [28] (stopping rule, B-03).
- Time permitting, [21] and [3].
