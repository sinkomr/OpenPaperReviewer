# Phase 2: Claims registry

Paper: arXiv:2611.34812v1. Page numbers are the PDF's printed pages. Claim texts are verbatim from the paper's text, trimmed with ellipses where needed. Tier says how much evidence a claim needs, not whether it is right.

## Group A: Experimental inputs and simulation framework

### A-01
- **Text (verbatim):** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using self-consistent Schrodinger-Poisson simulations."
- **Location:** Simulation framework, p. 2; Fig. 1a
- **Type:** method
- **Tier:** 2, every result depends on the model reproducing the real electrostatics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a schematic; layer thicknesses and occupancy listed in the text; no comparison of the simulation with any measured quantity of the device other than those used as inputs to the search
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-24

### A-02
- **Text (verbatim):** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V."
- **Location:** Simulation framework, p. 3
- **Type:** quantity
- **Tier:** 1, a routine calibrated lever arm
- **Headline:** no
- **Evidence offered in the paper:** asserted; no uncertainty or method given here
- **References cited for it:** none directly ([15] is cited in the same passage)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-03
- **Text (verbatim):** "The detuning lever arms for P, T2, T1, S and SS2 are measured to be … µeV/mV respectively (95% confidence interval bounds)[15]."
- **Location:** p. 3 (values: P −5.6 +0.6/−0.4; T2 1.33 +0.27/−0.18; T1 0.24 +0.85/−0.60; S −0.03 +0.75/−0.43; SS2 0.005 +0.048/−0.052)
- **Type:** quantity
- **Tier:** 2, the five numbers carry the localization
- **Headline:** no
- **Evidence offered in the paper:** values given with asymmetric 95 % intervals; nothing shown of the underlying traces
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-3, P-8, P-9

### A-04
- **Text (verbatim):** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm"
- **Location:** p. 3
- **Type:** method
- **Tier:** 2, the extraction of ε from rates needs T_eff and t
- **Headline:** no
- **Evidence offered in the paper:** a verbal description of the detailed-balance relation; T_eff and t are not given here
- **References cited for it:** [15]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### A-05
- **Text (verbatim):** "While the change in charge configurations may not physically correspond to a single charge moving, the calculated multipole moment of the changing charge configuration is approximated to that of a monopole moving between two locations, consistent with the treatment adopted in similar prior work [16, 17]."
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, a standard modelling choice if cited work does the same
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

### A-06
- **Text (verbatim):** "On the simulation side, locally adaptive meshing and interpolation of the smoothly varying simulated observables enabled an efficient search over TLF configurations while maintaining the numerical accuracy required (Appendix C)"
- **Location:** Intro, p. 2; App. B, App. C, pp. 7 to 8
- **Type:** method
- **Tier:** 1, standard numerical practice if the error is quantified
- **Headline:** no
- **Evidence offered in the paper:** a mesh-refinement test (changes of 3 % and 0.1 % at one plane, App. B); a statement that the observables vary smoothly; no interpolation-error figure
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### A-07
- **Text (verbatim):** "the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, a citation for a plausible range
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group B: Search procedure and uncertainty treatment

### B-01
- **Text (verbatim):** "A candidate fluctuator configuration was deemed consistent with experiment only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval."
- **Location:** p. 3
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a verbal definition; Fig. 8 shows the resulting sets
- **References cited for it:** none
- **Depends on:** A-03, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20, P-22

### B-02
- **Text (verbatim):** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence."
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Fig. 8; no stated overall confidence level for the combined region
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-22

### B-03
- **Text (verbatim):** "On the modeling side, two inputs are not precisely known: the dielectric constant of the ALD aluminum oxide and the number of electrons in the sensing dot."
- **Location:** App. B, p. 7; Fig. 6
- **Type:** method
- **Tier:** 2, the claim that these are the only imprecise inputs bounds the uncertainty budget
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, a linecut at one position set with εr = 8 vs 10 and 16/18/20 electrons; the maximum relative deviation is used for all positions
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-24, P-25

### B-04
- **Text (verbatim):** "We considered candidate defect locations in proximity to the P gate, to which the TLF is most strongly coupled."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the lever-arm values on p. 3 (|λ_P| = 5.6 µeV/mV is the largest); the search box in Fig. 2d
- **References cited for it:** none
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group C: Role of the two kinds of observable

### C-01
- **Text (verbatim):** "We demonstrate that just using the chemical potential shift leads to an underconstrained problem and that multiple TLF locations, orientations and dipole moments are consistent with the same chemical potential shift."
- **Location:** Intro, p. 2; Fig. 2a, Fig. 8 (row "Sensor")
- **Type:** model
- **Tier:** 1, one observable cannot fix five unknowns
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, Fig. 8
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### C-02
- **Text (verbatim):** "These additional measurements provide independent constraints on the TLF response, enabling spatial triangulation rather than localization based on a single experimental signature."
- **Location:** Intro, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (changed in Phase 3 from yes: this is an introductory framing sentence; what the abstract depends on is the combination of the two observables, which is covered by F-01, and the independence wording does not carry a title or abstract conclusion)
- **Evidence offered in the paper:** Figs. 2b, 8; the five lever-arm values on p. 3; no check of independence among the five
- **References cited for it:** [15]
- **Depends on:** A-03, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-20

### C-03
- **Text (verbatim):** "Incorporating the gate-TLF detuning lever arms was critical to localizing the TLF, as shown in Fig. 2(b) and Fig. 8."
- **Location:** Results, p. 4; Fig. 2b, Fig. 8
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, Fig. 8
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20

## Group D: Localization, orientation and dipole results

### D-01
- **Text (verbatim):** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)."
- **Location:** Results, p. 4; Abstract 4; Fig. 2c, 2d; Conclusion
- **Type:** quantity
- **Tier:** 3, a 1 nm lateral width for a defect found by electrical measurement exceeds the localization precision of earlier approaches described in the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, 2d; Fig. 8; the consistency test on p. 3; App. B for uncertainties; synthetic tests in Figs. 3, 7
- **References cited for it:** [15]
- **Depends on:** A-01, A-03, A-05, B-01, B-02, B-03, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10, P-11, P-12, P-21, P-22, P-23, P-24

### D-02
- **Text (verbatim):** "Based on the overlap of the configurations consistent with the various experimental measurements, we determine that the TLF is located in the ALD aluminum oxide."
- **Location:** Results, p. 4; Fig. 2c
- **Type:** model
- **Tier:** 2
- **Headline:** no (changed in Phase 3 from yes: this is the Results-section statement of the model result; the abstract's headline version is D-04, which adds the physical identification of the host material)
- **Evidence offered in the paper:** Fig. 2c; the z range 6 to 10 nm against the oxide spanning z = 0 to 15 nm in Fig. 1a
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21

### D-03
- **Text (verbatim):** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ."
- **Location:** Abstract 5; Fig. 8; Fig. 2b caption
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b caption, Fig. 8; only x, y and z orientations and integer-Å magnitudes searched
- **References cited for it:** none
- **Depends on:** A-03, B-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21, P-26

### D-04
- **Text (verbatim):** "within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source."
- **Location:** Abstract 4; Intro, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the localization result (D-01, D-02); interfaces excluded from the search (p. 2)
- **References cited for it:** none
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13, P-21

### D-05
- **Text (verbatim):** "Based on the detuning lever arm data alone, the TLF is localized to the oxide and top of the SiGe spacer."
- **Location:** Fig. 2 caption (b), p. 2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** none
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-06
- **Text (verbatim):** "The measurements also rule out the charge-trap model considered in Appendix A."
- **Location:** Intro, p. 1; App. A, p. 7; Fig. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** App. A and Fig. 5; traps tested at three depths
- **References cited for it:** [15]
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "We determined that the simulations rule out charge traps at any of these locations because the gate-referred voltage shift of the charge trap is found to be at least 2.4 mV, which is an order of magnitude higher than the experimentally measured value of 200 µV[15]"
- **Location:** App. A, p. 7; Fig. 5
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 colour bars (2420 to 2460 µV; 2600 to 3100 µV; 10 to 50 mV)
- **References cited for it:** [15]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### D-08
- **Text (verbatim):** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å."
- **Location:** Results, p. 4; Fig. 8 (split from D-03 in Phase 3: the Results sentence is stronger than the hedged Abstract sentence, so the two are judged separately)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8; only x, y and z orientations and integer-Å magnitudes searched
- **References cited for it:** none
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21, P-26

## Group E: Synthetic validation and generality

### E-01
- **Text (verbatim):** "The tighter uncertainty bounds substantially improve the localization. Only vertically oriented TLF configurations remain consistent with the simulated measurements, all with a dipole moment magnitude of 6 eÅ except for one with a magnitude of 5 eÅ."
- **Location:** Results, p. 4; Fig. 3c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **References cited for it:** none
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-23

### E-02
- **Text (verbatim):** "the localization volume contracts significantly, with the vertical range reducing to z = 16 nm to z = 38 nm and and the lateral extent in the xy plane reducing to x = -160 nm to x = -158 nm and y = 195 nm to y = 200 nm."
- **Location:** Results, p. 4; Fig. 3c
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; a single synthetic fluctuator, whose location is not stated in the text
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-23

### E-03
- **Text (verbatim):** "This method is generally more effective at more precisely localizing vertically oriented fluctuators."
- **Location:** Results, p. 4; App. D, p. 8; Fig. 7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 (four synthetic fluctuators: three horizontal, one vertical) and Fig. 3 (one vertical)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-23

### E-04
- **Text (verbatim):** "Additionally, among the synthetic TLFs tested, vertically oriented fluctuators exhibit, on average, larger gate-TLF detuning lever arms than their horizontally oriented counterparts."
- **Location:** Results, p. 4; App. D, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the lever arms of the synthetic fluctuators are not tabulated; Fig. 6b shows one set of lever arms
- **References cited for it:** none
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17, P-19

### E-05
- **Text (verbatim):** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."
- **Location:** Results, p. 4; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (counts of configurations below a 20 µV threshold, by orientation); no prior over TLF orientation
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### E-06
- **Text (verbatim):** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations"
- **Location:** Conclusion, p. 5; App. D
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 7: five synthetic fluctuators, with no coverage or bias statistic
- **References cited for it:** none
- **Depends on:** E-01, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-23

### E-07
- **Text (verbatim):** "Within these uncertainty bounds, the synthetic fluctuator is confined to a relatively large volume."
- **Location:** Results, p. 4; Fig. 3b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b and numbers in the text (z = 5 to 79 nm, x = −179 to −65 nm, y = 178 to 265 nm)
- **References cited for it:** none
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group F: Prior work, significance and scope

### F-01
- **Text (verbatim):** "In this work, we demonstrate a spatial triangulation method for locating individual charge fluctuators in three dimensions in semiconductor spin qubit devices."
- **Location:** Intro, p. 1; Abstract 2
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the application to one TLF in one device (D-01) and the synthetic tests (E-06)
- **References cited for it:** none
- **Depends on:** D-01, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-19

### F-02
- **Text (verbatim):** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures."
- **Location:** Conclusion, p. 4 to 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the measurements are from Ref. [15]; whether they are "readily accessible" is asserted
- **References cited for it:** [15]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-03
- **Text (verbatim):** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."
- **Location:** Abstract 6
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the single localization (D-04); interfaces are excluded from the search
- **References cited for it:** none
- **Depends on:** D-04, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### F-04
- **Text (verbatim):** "Noise correlations provide spatial constraints on individual TLFs, but quantitative location estimates depend on assumptions about the TLF's dipole orientation, magnitude and depth [3]."
- **Location:** Intro, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-05
- **Text (verbatim):** "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]."
- **Location:** Intro, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-06
- **Text (verbatim):** "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot's chemical potential induced by the TLF [3, 16]."
- **Location:** Intro, p. 2
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [3], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-07
- **Text (verbatim):** "More broadly, our results establish a framework for using semiconductor quantum dots as local probes of their electrostatic environment, offering a pathway toward identifying microscopic sources of charge noise and understanding their impact on qubit performance."
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; rests on D-01 and E-06
- **References cited for it:** none
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### F-08
- **Text (verbatim):** "Measurements of charge noise spectra in Si/SiGe quantum dots have revealed that low-frequency charge noise can be dominated by a small number of nearby two-level fluctuators (TLFs), with each qubit experiencing a distinct ensemble of fluctuators despite some degree of spatial correlation [2–4]."
- **Location:** Intro, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [3], [4]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-09
- **Text (verbatim):** "Measurements across devices have linked reduced charge noise to thinner gate dielectrics [2], improved semiconductor-dielectric interfaces and improved structural quality achieved by reducing the silicon quantum well thickness [9]."
- **Location:** Intro, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-10
- **Text (verbatim):** "Charge noise remains one of the central obstacles to achieving high-fidelity gate operations in semiconductor spin qubits [1]."
- **Location:** Intro, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits…" | F-10 |
| Abstract 2: "Here, we demonstrate a spatial triangulation method…" | F-01, C-02 |
| Abstract 3: "Applying this method to previously reported measurements…" | A-01, A-03, B-01, C-02, D-03 |
| Abstract 4: "We localize the fluctuator to a region spanning 31 nm…" | D-01, D-02, D-04 |
| Abstract 5: "The measurements are consistent with a vertically oriented TLF…" | D-03, D-08 |
| Abstract 6: "This approach provides a route to determining which materials…" | F-03 |
| Intro p. 1: "Measurements of charge noise spectra in Si/SiGe…" | F-08 |
| Intro p. 1: "Measurements across devices have linked reduced charge noise…" | F-09 |
| Intro p. 1: "Noise correlations provide spatial constraints…" | F-04 |
| Intro p. 1: "Related electrostatic triangulation methods…" | F-05 |
| Intro p. 1: "The measurements also rule out the charge-trap model…" | D-06, D-07 |
| Intro p. 2: "Earlier attempts to locate TLFs…" | F-06 |
| Intro p. 2: "We demonstrate that just using the chemical potential shift…" | C-01 |
| Intro p. 2: "These additional measurements provide independent constraints…" | C-02 |
| Intro p. 2: "On the simulation side, locally adaptive meshing…" | A-06 |
| Conclusion 1: "We have developed a methodology for spatially localizing…" | F-02 |
| Conclusion 2: "By combining fluctuator-induced chemical-potential shifts…" | D-01 |
| Conclusion 3: "The inclusion of gate–TLF detuning lever arms provides additional spatial constraints…" | C-03, C-01 |
| Conclusion 4: "We further demonstrate the applicability of this approach…" | E-06, E-03, E-04, E-05 |
| Conclusion 5: "Additional measurements in devices with higher gate densities…" | an author-stated limitation, no claim; it bears on D-01 and F-01 |
| Conclusion 6: "More broadly, our results establish a framework…" | F-07 |

## Reading list for Phase 4

High priority: [15]. Main outside support for statements the headline claims or the novelty framing lean on, or the basis of a method: [3] (F-04, F-06), [14] (F-05), [16] and [17] (A-05), [18] (A-07, B-01's dipole range), [2] (F-08, F-09 and the sensing technique). References [8], [1], [4] to [7], [9] to [13] are background and are not read; their records match.
