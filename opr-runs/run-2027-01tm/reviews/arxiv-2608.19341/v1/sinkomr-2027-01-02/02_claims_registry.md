# Phase 2: Claims registry

## Group A: Setup, geometry and novelty

### A-01
- **Text (verbatim):** "Our image and XRD sequences thus show snapshots of the progression of the cumulative damage from thermal cycling on each XFEL pulse over 15 minutes on a 63 µm thick sample."
- **Location:** Sec. 2, p. 3-4
- **Type:** method
- **Tier:** 1, standard pump-probe-by-successive-pulses
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7

### A-02
- **Text (verbatim):** "it is either possible to quantify bulk dynamics or resolve microscale effects of ablation but a simultaneous measurement across length scales has not yet been achieved."
- **Location:** Sec. 1, p. 3
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [14], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-03
- **Text (verbatim):** "collected XRD covering a range of 22◦ ≤ 2θ ≤ 45◦ with the azimuthal range of −13.5◦ ≤ θ ≤ 45.6◦."
- **Location:** Methods, p. 8
- **Type:** method
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### A-04
- **Text (verbatim):** "we use an upstream lens to focus the XFEL beam down to the 15-µm diameter oval that defines our field of view"
- **Location:** Sec. 2, p. 3
- **Type:** method
- **Tier:** 1, instrument setting
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### A-05
- **Text (verbatim):** "Spatial Resolution ~ 100 nm"
- **Location:** Fig. 6a, p. 9
- **Type:** method
- **Tier:** 1, instrument performance
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

## Group B: TXM and material removal

### B-01
- **Text (verbatim):** "We observed that the XFEL forms a hole in the initial crystal within 100 shots at every XFEL flux"
- **Location:** Sec. 3, p. 4
- **Type:** observation
- **Tier:** 1, direct imaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### B-02
- **Text (verbatim):** "rapid hole formation via vaporization within 100 pulses"
- **Location:** Abstract; Sec. 5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 7
- **Depends on:** B-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### B-03
- **Text (verbatim):** "differences in slope indicate distinct active damage pathways. These results demonstrate that low-flux measurements are required to resolve the complex radiation-damage pathways at this time resolution."
- **Location:** Fig. 3 caption, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism from curve shape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### B-04
- **Text (verbatim):** "Comparison between the experimentally measured transmitted intensity and the simulation shows good agreement for the first 100 pulses in both the 40 µm and 63 µm thick samples when we use 12 µm of material removed"
- **Location:** Sec. 3, p. 5
- **Type:** comparison
- **Tier:** 2, model validation
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-26

### B-05
- **Text (verbatim):** "We would expect that the 40 µm and 63 µm thick samples are drilled through in 3-4 pulses and 4-5 pulses respectively, ... This is consistent with measurement of the transmission through the sample as shown in Figure 2."
- **Location:** Sec. 3, p. 4
- **Type:** comparison
- **Tier:** 1, consistency check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-06
- **Text (verbatim):** "We therefore interpret the vertical lines in the TXM image as melted material being ejected from the sample."
- **Location:** Sec. 3, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 3c
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### B-07
- **Text (verbatim):** "our XRD results indicate that transformations continue for all 27,000 pulses from the XFEL."
- **Location:** Sec. 3, p. 5
- **Type:** observation
- **Tier:** 1, direct
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Thermal model

### C-01
- **Text (verbatim):** "Finite-element modeling confirms that X-rays penetrate 13.47 µm"
- **Location:** Abstract
- **Type:** model
- **Tier:** 1, tabulated attenuation
- **Headline:** no
- **Evidence offered in the paper:** Methods: COMSOL
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-02
- **Text (verbatim):** "driving local temperatures above 1600 K with subsequent cooling between pulses."
- **Location:** Abstract; Sec. 3
- **Type:** model
- **Tier:** 1, heat-flow estimate
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-27

### C-03
- **Text (verbatim):** "approximately the first 16-20 µm of the sample would be expected to vaporize, and melting is expected down to approximately 30-35 µm into the sample."
- **Location:** Sec. 3, p. 4
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-27

### C-04
- **Text (verbatim):** "(5) the Bi2Se3 molecule is decomposed into its atoms; (6) the free vapor atoms are heated as an ideal gas. ... and the enthalpy of formation of 213 kJ/kg."
- **Location:** Methods: COMSOL, p. 8-9
- **Type:** method
- **Tier:** 1, model input
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-27

### C-05
- **Text (verbatim):** "Together, this confirms the re-solidification between X-ray pulses as predicted in our thermal model"
- **Location:** Sec. 3, p. 5
- **Type:** interpretation
- **Tier:** 1, consistency with model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: XRD and Williamson-Hall

### D-01
- **Text (verbatim):** "Our in-situ diffraction shows a transition from single-crystal diffraction to a spotty ring indicative of powder-adjacent diffraction scattering under repeated XFEL irradiation"
- **Location:** Sec. 3, p. 5
- **Type:** observation
- **Tier:** 1, direct
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d-h
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### D-02
- **Text (verbatim):** "Williamson-Hall analysis reveals a progressive transformation from single-crystal to nanocrystalline structure, with grain sizes decreasing from micron to nanometer scale."
- **Location:** Abstract; Sec. 5
- **Type:** quantity
- **Tier:** 2, new quantitative result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11, P-15, P-19, P-23, P-24

### D-03
- **Text (verbatim):** "At 100% transmission we see a rapid decrease in crystallite size as a function of time with grains after cycle 1 on the order of sub 10nm. Conversely at 20% exposure, the grains decrease from an order of 100nm to sub 10nm"
- **Location:** Sec. 3, p. 5
- **Type:** quantity
- **Tier:** 2, numbers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20

### D-04
- **Text (verbatim):** "We see that this transition varies as a function of X-ray intensity, with higher X-ray flux driving a faster transition to nanopolycrystallinity."
- **Location:** Sec. 4, p. 5
- **Type:** comparison
- **Tier:** 2, dose dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### D-05
- **Text (verbatim):** "the X-ray diffraction patterns remain consistent in broadness and 2θ throughout the ablation process"
- **Location:** Sec. 3, p. 5
- **Type:** observation
- **Tier:** 1, direct
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### D-06
- **Text (verbatim):** "confirms that this second, slower pathway is a boundary-density effect, not a bulk phase or lattice-parameter change."
- **Location:** Sec. 4, p. 5-6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4b,c, 5a-c
- **Depends on:** D-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-07
- **Text (verbatim):** "Our Williamson–Hall (WH) analysis of the in-situ XRD quantifies this evolution as a progressive reduction in crystallite size with a concurrent change in microstrain."
- **Location:** Sec. 3, p. 5
- **Type:** quantity
- **Tier:** 2, numbers
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-20

## Group E: SEM

### E-01
- **Text (verbatim):** "Scanning electron microscopy identifies three characteristic morphologies"
- **Location:** Abstract; Sec. 3
- **Type:** observation
- **Tier:** 1, direct imaging
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### E-02
- **Text (verbatim):** "morphologies corresponding to different thermal histories"
- **Location:** Abstract; Sec. 3
- **Type:** interpretation
- **Tier:** 2, mapping of morphology to history
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "average grain size in (1) range from approximately 5µm to 1µm, in (2) range from approximately 3µm to 0.1µm, in (3) the sputter length increases as a function of distance from crater."
- **Location:** Sec. 3, p. 5
- **Type:** quantity
- **Tier:** 1, image analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-17

### E-04
- **Text (verbatim):** "the streaks of amorphous material below the damaged spot are typical of the patterns one would see from a material that sputters, suggesting that the material transformations initiated by the XFEL include melting."
- **Location:** Sec. 3, p. 5
- **Type:** interpretation
- **Tier:** 1, routine reading of SEM
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Mechanism and significance

### F-01
- **Text (verbatim):** "followed by slower grain refinement and material sputtering over thousands of thermal cycles."
- **Location:** Abstract; Sec. 4
- **Type:** interpretation
- **Tier:** 2, two-stage mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 5
- **Depends on:** B-07, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-02
- **Text (verbatim):** "Our results demonstrate that grain-boundary formation creates a feedback mechanism that accelerates damage in later pulses."
- **Location:** Abstract; Sec. 4-5
- **Type:** interpretation
- **Tier:** 3, new mechanism
- **Headline:** yes
- **Evidence offered in the paper:** asserted; Figs. 3, 4
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### F-03
- **Text (verbatim):** "repeated irradiation cycles should progressively suppress coherent, high-mobility topological transport and shift the material toward disordered, boundary-limited conduction"
- **Location:** Sec. 4, p. 6
- **Type:** interpretation
- **Tier:** 2, prediction of transport
- **Headline:** no
- **Evidence offered in the paper:** no transport measured
- **References cited for it:** [35], [7], [12], [28]
- **Depends on:** D-02, G-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "the surface-state coherence time under intense X-ray pulses is limited not by direct ionization (which would favor Coulomb explosion) but by the accumulated grain-boundary disorder from repeated thermal cycling."
- **Location:** Sec. 5, p. 7
- **Type:** interpretation
- **Tier:** 3, exceptional claim on a quantity not measured
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-05
- **Text (verbatim):** "The agreement between COMSOL thermal predictions, TXM-derived hole-drilling rates, and WH grain-size evolution validates thermal modeling as a predictive tool"
- **Location:** Sec. 5, p. 7
- **Type:** comparison
- **Tier:** 2, model validation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4, 8
- **Depends on:** B-04, C-03, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-26

### F-06
- **Text (verbatim):** "our demonstration of simultaneous TXM and XRD at XFEL repetition rates establishes a general methodology for studying dose-dependent transformations"
- **Location:** Abstract; Sec. 5
- **Type:** significance
- **Tier:** 2, methodological claim
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **References cited for it:** [18]
- **Depends on:** A-01, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group G: Claims taken from the literature

### G-01
- **Text (verbatim):** "Bi2Se3 has emerged as a candidate material for applications in energy harvesting, electronics/spintronics, optoelectronics, photocatalysis, and biomedical imaging and therapy"
- **Location:** Sec. 1, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [3], [9], [21], [23], [44]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-02
- **Text (verbatim):** "A study by Sahu et al demonstrated that for polycrystalline Bi2Se3 with 20nm crystals there exists a very high carrier concentration (1020 cm−2 ) and very low mobility"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, imported numbers
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### G-03
- **Text (verbatim):** "Prior studies of polycrystalline and nanopolycrystalline Bi2Se3 consistently report that higher boundary density brings increased carrier concentration and reduced mobility relative to single crystals"
- **Location:** Sec. 4, p. 6
- **Type:** citation
- **Tier:** 2, supports transport argument
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [35], [7], [12], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "One study highlighted the importance of skin depth (the area over which energy is deposited) in material ablation, with the larger penetration depth of X-rays predicted to cause bulk insulator behavior"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [20]
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "Theoretical studies have conversely predicted that in topological insulators, the coulomb explosion type ablation would dominate other mechanisms of ablation, leading to a more rapidly ablating material"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [29]
- **Supplementary material:** not needed

### G-06
- **Text (verbatim):** "Park et al conducted a series of experiments using far-field High-Energy Diffraction Microscopy (HEDM) and combined Small and Wide Angle X-Ray Scattering (SAXS/WAXS) to study grain-resolved strain, texture, and nano-precipitation in metals [31]. While these experiments were able to quantify the effects of ablation"
- **Location:** Sec. 1, p. 3
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [31]
- **Supplementary material:** not needed

### G-07
- **Text (verbatim):** "in topological insulators, each ablation cycle regenerates metallic surface states on the newly exposed surface until disorder strength reaches a critical point that drives the material into a non-topological state"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, theory premise
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [35]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Bismuth selenide (Bi2Se3) is a topological..." | G-01 |
| Abstract 2: "However, its response to radiation..." | motivation; A-02 |
| Abstract 3: "We investigate cumulative X-ray damage..." | A-01 |
| Abstract 4: "We observe distinct damage mechanisms..." | B-02, F-01 |
| Abstract 5: "Williamson-Hall analysis reveals..." | D-02 |
| Abstract 6: "Finite-element modeling confirms..." | C-01, C-02 |
| Abstract 7: "Scanning electron microscopy identifies..." | E-01, E-02 |
| Abstract 8: "Our results demonstrate that grain-boundary..." | F-02 |
| Abstract 9: "This work establishes a methodology..." | F-06 |
| Conclusion: "X-ray irradiation transforms..." / "Initially ablation occurs..." | B-02 |
| Conclusion: "After the initial hole is drilled..." | F-01, D-02 |
| Conclusion: "Our Williamson-Hall and SEM analysis..." | D-02, E-03 |
| Conclusion: "Because grain boundaries both scatter..." | F-02, F-03 |
| Conclusion: "Ablation does not just remove material..." | F-03 |
| Conclusion: "Beyond Bi2Se3, our demonstration..." / "The ability to track..." / "This approach is applicable..." | F-06 |
| Conclusion: "For topological materials specifically..." | F-04 |
| Conclusion: "The agreement between COMSOL..." | F-05 |

## Reading list

[18], [35], [7], [36], [31], [20], [29]. The records of [2], [3], [9], [21], [23], [44] were checked; there is no readable work behind the listed DOIs that the paper could be compared with.
