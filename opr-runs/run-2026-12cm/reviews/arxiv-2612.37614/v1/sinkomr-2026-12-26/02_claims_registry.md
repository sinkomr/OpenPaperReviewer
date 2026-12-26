# Phase 2: Claims registry

## Group A: Films and measurement geometry

### A-01
- **Text (verbatim):** "a multimodal workflow was developed in which autonomous experiments with in-situ grazing-incidence small- and wide-angle X-ray scattering explored a time-temperature space, and the selected conditions triggered X-ray absorption near-edge structure spectroscopy and electron microscopy."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, instrument workflow
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2.3, 2.4, 3.5, 3.6; Table 1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### A-02
- **Text (verbatim):** "The temperature profile was calibrated using salts with different melting points,19 spanning approximately 100 °C to 817 °C."
- **Location:** Sec. 2.1, p. 6
- **Type:** method
- **Tier:** 1, standard calibration
- **Headline:** no
- **Evidence offered in the paper:** ref. [19]
- **References cited for it:** [19]
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

### A-03
- **Text (verbatim):** "Each Sc layer was 225 nm thick, resulting in an overall Mn to Sc atomic ratio of 2 to 1, rather than 1 to 1, to limit X-ray attenuation by the top Sc layer. Each Cr layer was 255 nm thick, resulting in an overall 1 to 1 atomic ratio of Ni to Cr."
- **Location:** Sec. 2.1, p. 5
- **Type:** quantity
- **Tier:** 1, arithmetic on layer thicknesses
- **Headline:** no
- **Evidence offered in the paper:** stated thicknesses and alloy composition
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### A-04
- **Text (verbatim):** "This grazing-incidence geometry enhances surface sensitivity, enabling nanoscale structural and morphological features within the thin films to be detected."
- **Location:** Sec. 2.2, p. 7
- **Type:** method
- **Tier:** 2, decides which part of the stack the maps describe
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group B: Autonomous method

### B-01
- **Text (verbatim):** "The acquisition function was defined as the posterior variance, that is, the model's own estimate of how uncertain its prediction is at each point of the parameter space, corresponding to an uncertainty-driven sampling strategy."
- **Location:** Sec. 2.4, p. 11
- **Type:** method
- **Tier:** 1, standard gpCAM strategy
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.4, SI S1, S3
- **References cited for it:** [23]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2

### B-02
- **Text (verbatim):** "the autonomously selected conditions remain a valid sampling of the (𝑡, 𝑥) space for this reanalysis."
- **Location:** Sec. 2.5, p. 12
- **Type:** method
- **Tier:** 1, follows from the acquisition rule
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.5, SI S2; circles in Figs. 3, 4
- **Depends on:** B-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "the real-time Rg model of these dense nanostructures showed stripe-like discontinuities rather than smooth variation and contained several out-of-range fits (Figure S3)"
- **Location:** Sec. 3.3, p. 22
- **Type:** observation
- **Tier:** 1, shown in SI
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-5

### B-04
- **Text (verbatim):** "This approach enables efficient exploration of irreversible materials transformations and provides informative data for machine-learning-guided materials design."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a performance claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted; no comparison design
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22

## Group C: End-state scans

### C-01
- **Text (verbatim):** "In regime I (about 200 °C to 465 °C), the as-deposited nanostructure coarsens while 𝜉 remains comparable to 𝑑"
- **Location:** Sec. 3.2, p. 20
- **Type:** observation
- **Tier:** 1, routine end-state scan
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, d
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-02
- **Text (verbatim):** "In regime II (about 490 °C to 755 °C), a finer nanostructure forms, with 𝜉 several times greater than 𝑑, suggesting the formation of a relatively uniform, spatially correlated nanostructure."
- **Location:** Sec. 3.2, p. 20
- **Type:** interpretation
- **Tier:** 2, order claim from peak width
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "Meanwhile, Sc transforms from α-Sc to β-Sc at 300 °C"
- **Location:** Sec. 3.2, p. 21
- **Type:** observation
- **Tier:** 2, phase identification
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2e, S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### C-04
- **Text (verbatim):** "subsequently forms a stable phase as Sc2O3 at 500 °C, suggesting limited interaction between the dealloying agent, Sc, and the V-Mn parent-alloy layer during heating."
- **Location:** Sec. 3.2, p. 21
- **Type:** interpretation
- **Tier:** 2, phase identification and inference
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2e, S1, 6g
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8

### C-05
- **Text (verbatim):** "Above 700 °C, FCC Cu-rich and Cr2O3 phases dominate the system, accompanied by a minor Cr-containing FCC Ni-rich phase."
- **Location:** Sec. 3.2, p. 22
- **Type:** observation
- **Tier:** 1, multiple reflections
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2f, S2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

## Group D: Time-temperature maps

### D-01
- **Text (verbatim):** "The reconstructed characteristic length increases slightly with temperature but appears nearly constant over time. However, because only a limited number of GISAXS measurements yielded resolvable scattering peaks, the available data do not allow a reliable determination of the time dependence"
- **Location:** Sec. 3.3, p. 23
- **Type:** observation
- **Tier:** 1, a stated limitation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b, S4a
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14

### D-02
- **Text (verbatim):** "Autonomous mapping of Cr/Cu-Ni/Cr identified a morphological transition above 700 °C"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new result from in-situ mapping
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3c, 3d, S4b; 2d
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-19

### D-03
- **Text (verbatim):** "further growth after 2000 seconds"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, kinetic statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14, P-15

### D-04
- **Text (verbatim):** "Above 700 °C, the fitted peak around 𝑞 = 2.93 Å−1 matches V (110), consistent with the formation of metallic V"
- **Location:** Sec. 3.4, p. 25
- **Type:** interpretation
- **Tier:** 2, phase assignment
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4a, 2e, S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### D-05
- **Text (verbatim):** "This growing Cu-rich signal indicates that the parent-alloy layer becomes increasingly Cu-rich as Ni is depleted from the layer."
- **Location:** Sec. 3.4, p. 27
- **Type:** interpretation
- **Tier:** 2, central structural evidence for Ni removal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e, f
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-06
- **Text (verbatim):** "These observations suggest that the underlying phase transformations precede and potentially drive the subsequent morphological evolution"
- **Location:** Sec. 3.4, p. 27
- **Type:** interpretation
- **Tier:** 2, ordering of transitions
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3c, 4
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group E: XANES, microscopy and pathways

### E-01
- **Text (verbatim):** "Mn remains in the unreacted V-Mn parent alloy across all investigated treatment durations below 600 °C."
- **Location:** Sec. 3.5, p. 29
- **Type:** observation
- **Tier:** 1, spectra overlay pristine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-02
- **Text (verbatim):** "The Cr/Cu-Ni/Cr system shown in Figure 5b shows no significant time-dependent changes"
- **Location:** Sec. 3.5, p. 29
- **Type:** observation
- **Tier:** 1, spectral comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-21

### E-03
- **Text (verbatim):** "As shown in Figure 5c, Mn in the Sc/V-Mn/Sc system transforms into MnO above 700 °C."
- **Location:** Sec. 3.5, p. 30
- **Type:** observation
- **Tier:** 2, oxidation state from XANES
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-04
- **Text (verbatim):** "This shift indicates a change in the local coordination environment that is consistent with the incorporation of Cr into the FCC Ni-rich phase, as presented previously in XANES simulation,32 while Ni remains in a metallic state."
- **Location:** Sec. 3.5, p. 30
- **Type:** interpretation
- **Tier:** 2, chemical evidence for Cr uptake
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **References cited for it:** [32]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### E-05
- **Text (verbatim):** "The Sc/V-Mn/Sc thin film contains discrete dark regions dispersed throughout the parent-alloy layer, whereas the Cr/Cu-Ni/Cr thin film develops an interconnected, bicontinuous contrast that extends from the interface into the Cr layers."
- **Location:** Sec. 3.6, p. 30
- **Type:** observation
- **Tier:** 2, 3D topology from 2D sections
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a–f
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-06
- **Text (verbatim):** "These local observations are consistent with the temperature-dependent characteristic lengths obtained by GISAXS (Figure 2b, d)."
- **Location:** Sec. 3.6, p. 30
- **Type:** comparison
- **Tier:** 2, cross-technique check
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 2b, 2d
- **Supplementary material:** not needed
- **Checklist items:** P-19

### E-07
- **Text (verbatim):** "In the Cr/Cu-Ni/Cr thin film, as shown in Figure 6h, Ni diffuses out of the parent-alloy layer and into the solvent-metal layer."
- **Location:** Sec. 3.6, p. 31
- **Type:** observation
- **Tier:** 2, direct elemental map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6h
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-08
- **Text (verbatim):** "In Cr/Cu-Ni/Cr, dealloying proceeded mainly through Ni diffusion into the Cr layers"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, mechanism from one EDS section
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6h; Sec. 3.6
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-09
- **Text (verbatim):** "forming an interconnected Ni(Cr) nanostructure"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, topology and phase identity
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6e, f, h
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-10
- **Text (verbatim):** "In Sc/V-Mn/Sc, oxidation-driven phase separation formed V-rich nanoscale domains"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2e, 5c, 6b, c, g
- **References cited for it:** [33]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-11
- **Text (verbatim):** "without Mn-Sc interdiffusion"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a null result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6g; Fig. 2e
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-12
- **Text (verbatim):** "leaving V-rich nanoscale domains with a characteristic spacing on the order of 10 nm within a matrix of Mn-rich V-Mn and MnO."
- **Location:** Conclusion, p. 39
- **Type:** quantity
- **Tier:** 2, a length scale stated in the conclusion only, so not headline
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 3b; Fig. 6
- **Depends on:** E-10
- **Supplementary material:** not needed
- **Checklist items:** P-19

## Group F: Tri-signal experiment

### F-01
- **Text (verbatim):** "Autonomous decision-making jointly driven by three X-ray signals across two synchrotron beamlines was also demonstrated."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new capability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, S8; SI S3
- **Depends on:** B-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-22

### F-02
- **Text (verbatim):** "The chemical boundary from XANES slopes toward lower temperatures with increasing heating time, indicating a time-dependent, thermally activated change in the Cr chemical state that is limited by kinetics."
- **Location:** Sec. 3.7, p. 35
- **Type:** interpretation
- **Tier:** 2, kinetics from separate twins
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a, c
- **Supplementary material:** partly needed, available
- **Checklist items:** P-21, P-13

### F-03
- **Text (verbatim):** "the structural boundary from GIWAXS at approximately 700 °C to 735 °C and the morphological boundary from GISAXS at approximately 740 °C are nearly flat"
- **Location:** Sec. 3.7, p. 35
- **Type:** observation
- **Tier:** 1, read from the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group G: Mechanism and design lessons

### G-01
- **Text (verbatim):** "Upon heating, the favorable interaction between Ni and Cr provides a thermodynamic driving force for Ni diffusion from the Cu-Ni parent-alloy layer into the adjacent Cr layers"
- **Location:** Sec. 3.8, p. 37
- **Type:** interpretation
- **Tier:** 1, textbook thermodynamic argument
- **Headline:** no
- **Evidence offered in the paper:** mixing enthalpies, Fig. 6h
- **References cited for it:** [27]
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-02
- **Text (verbatim):** "autonomous exploration locates the morphological onset above 700 °C"
- **Location:** Sec. 3.8, p. 37
- **Type:** interpretation
- **Tier:** 2, onset attribution
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3c, d
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### G-03
- **Text (verbatim):** "Intermediate Cr states appear around 500 °C to 600 °C, before Cr oxide is observed (Section 3.7), consistent with Cr-Ni interdiffusion preceding surface oxidation."
- **Location:** Sec. 3.8, p. 37
- **Type:** interpretation
- **Tier:** 2, sequence inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-04
- **Text (verbatim):** "In contrast, the formation of an ordered Mn-Sc intermetallic may introduce additional kinetic constraints on interdiffusion compared with solid-solution formation."
- **Location:** Sec. 3.8, p. 38
- **Type:** interpretation
- **Tier:** 2, proposed cause
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [28]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-05
- **Text (verbatim):** "A favorable mixing enthalpy alone is therefore insufficient to predict successful SSMD."
- **Location:** Sec. 3.8, p. 38
- **Type:** significance
- **Tier:** 2, design lesson
- **Headline:** no
- **Evidence offered in the paper:** contrast of the two systems
- **Depends on:** G-04
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Thin-film solid-state metal dealloying (SSMD) produces…" | background and motivation, not a result of the paper |
| Abstract 2: "Here, a multimodal workflow…" | A-01 |
| Abstract 3: "In Sc/V-Mn/Sc…" | E-10, E-11 |
| Abstract 4: "In Cr/Cu-Ni/Cr…" | E-08, E-09 |
| Abstract 5: "Autonomous mapping…" | D-02, D-03 |
| Abstract 6: "Autonomous decision-making…" | F-01 |
| Abstract 7: "This approach enables…" | B-04 |
| Conclusion: "autonomous experimentation was used to explore…" | A-01, B-04 |
| Conclusion: "two distinctly different pathways…" | E-10, E-08 |
| Conclusion: "the absence of Mn-Sc interdiffusion…" | E-11, E-12 |
| Conclusion: "Ni diffuses from the Cu-Ni parent-alloy layer…" | E-07, E-09, E-04 |
| Conclusion: "Cross-sectional SEM and STEM-EDS measurements validate…" | E-05, E-06 |
| Conclusion: "highlights the potential role of interfacial instabilities…" | a stated possibility, not separately judged |
| Conclusion: "importance of considering not only favorable mixing enthalpy…" | G-05, G-04 |
| Conclusion: "pronounced morphological transition occurs above approximately 700 °C…" | D-02, D-03 |
| Conclusion: "The autonomous workflow efficiently identifies…" | B-04 |
| Conclusion: "integration of three techniques…" | F-01, F-02, F-03 |

## Reading list

References [19], [27], [28], [29], [30], [32], [33] (high priority) and [31] (lattice-expansion support).
