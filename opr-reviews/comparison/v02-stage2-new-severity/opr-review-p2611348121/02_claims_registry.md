# Phase 2: Claims registry

Thirty-five claims in seven groups. All supplementary items the paper refers to (Appendices A to E) are in the PDF. Experimental inputs come from [15], which was opened.

## Group A: Simulation framework

### A-01
- **Text (verbatim):** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using selfconsistent Schrodinger-Poisson simulations."
- **Location:** Simulation Framework, p. 2; Fig. 1
- **Type:** method
- **Tier:** 2, the whole localization rests on the model's fidelity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) stack and gate layout; layer thicknesses; Fig. 2(d) gate layout
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-23

### A-02
- **Text (verbatim):** "The device was tuned so that there is 1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot, P. These were the settings chosen for consistency with experiment."
- **Location:** Simulation Framework, p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; sensitivity to 16 and 20 electrons in App. B, Fig. 6
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-23

### A-03
- **Text (verbatim):** "The TLF is assumed to correspond to a defect switching between two stable charge configurations and so is modelled as a point charge switching between two closely spaced locations."
- **Location:** Simulation Framework, p. 2; App. C, p. 7 to 8
- **Type:** method
- **Tier:** 1, a standard modelling assumption
- **Headline:** no
- **Evidence offered in the paper:** stated assumption; "consistent with the treatment adopted in similar prior work [16, 17]"
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-27

### A-04
- **Text (verbatim):** "Finally, the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]."
- **Location:** Simulation Framework, p. 2
- **Type:** comparison
- **Tier:** 2, a comparison with a cited measurement that the dipole result is judged against
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-25, P-27

### A-05
- **Text (verbatim):** "locally adaptive meshing and interpolation of the smoothly varying simulated observables enabled an efficient search over TLF configurations while maintaining the numerical accuracy required (Appendix C)"
- **Location:** Introduction, p. 2; App. C, p. 7 to 8; App. B
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** App. C description; mesh test of 3% and 0.1% in a plane 1 nm above the quantum well (App. B)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-10

## Group B: Experimental inputs from [15]

### B-01
- **Text (verbatim):** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V."
- **Location:** Results/Simulation Framework, p. 3
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; no uncertainty
- **References cited for it:** [15] (cited for ΔV_g,eq in the preceding sentence)
- **Supplementary material:** not needed (method in [15] SI)
- **Checklist items:** P-3, P-5

### B-02
- **Text (verbatim):** "an order of magnitude higher than the experimentally measured value of 200 µV[15]"
- **Location:** Appendix A, p. 7
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only; the value is the gate-referred voltage shift that all matching uses
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15

### B-03
- **Text (verbatim):** "The detuning lever arms for P, T2, T1, S and SS2 are measured to be ... µeV/mV respectively (95% confidence interval bounds)[15]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only; values printed on p. 3
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### B-04
- **Text (verbatim):** "ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm"
- **Location:** p. 3
- **Type:** method
- **Tier:** 2, the absolute scale of every lever arm rests on it
- **Headline:** no
- **Evidence offered in the paper:** description only; deferred to [15]
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8, P-26

## Group C: Localization results

### C-01
- **Text (verbatim):** "we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
- **Location:** Abstract; Introduction p. 1 to 2
- **Type:** method
- **Tier:** 2, a new method within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 7, 8; synthetic tests (pp. 4, 8)
- **Depends on:** A-01, A-05, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11, P-19, P-24

### C-02
- **Text (verbatim):** "Based on the overlap of the configurations consistent with the various experimental measurements, we determine that the TLF is located in the ALD aluminum oxide."
- **Location:** Results, p. 4; Fig. 2(c)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2(c), 8
- **Depends on:** A-01, B-02, B-03, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-27

### C-03
- **Text (verbatim):** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)."
- **Location:** Results, p. 4; Abstract; Conclusion p. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c), 2(d)
- **Depends on:** C-02, E-01, E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10, P-11, P-24

### C-04
- **Text (verbatim):** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å."
- **Location:** Results, p. 4; Abstract "3 to 4 eÅ"; Fig. 8
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 last row; Fig. 2(b) caption
- **References cited for it:** none (comparison to [18] is in A-04)
- **Depends on:** C-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-25, P-27

### C-05
- **Text (verbatim):** "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source."
- **Location:** Abstract; Introduction p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); layer boundaries in Fig. 1(a)
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-13, P-27

### C-06
- **Text (verbatim):** "The TLF-induced chemical potential shifts alone were insufficient to constrain the TLF location, as shown in Fig. 2(a) and Fig. 8 (Appendix E)."
- **Location:** Results, p. 4; Fig. 2(a); Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a), Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-07
- **Text (verbatim):** "Incorporating the gate-TLF detuning lever arms was critical to localizing the TLF, as shown in Fig. 2(b) and Fig. 8."
- **Location:** Results, p. 4; Fig. 2(b), Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b), Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-08
- **Text (verbatim):** "These additional measurements provide independent constraints on the TLF response, enabling spatial triangulation rather than localization based on a single experimental signature."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 progressive constraints; lever arm values on p. 3
- **References cited for it:** [15]
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-21

## Group D: Validation and generality

### D-01
- **Text (verbatim):** "To assess the robustness of the localization methodology, we generated several synthetic fluctuators spanning different locations, orientations, and electric dipole moment magnitudes."
- **Location:** Results, p. 4; Fig. 3; Fig. 7; App. D
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 7; App. D (five synthetic TLFs)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19, P-21, P-24

### D-02
- **Text (verbatim):** "The tighter uncertainty bounds substantially improve the localization. Only vertically oriented TLF configurations remain consistent with the simulated measurements, all with a dipole moment magnitude of 6 eÅ except for one with a magnitude of 5 eÅ."
- **Location:** Results, p. 4; Fig. 3(c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-22

### D-03
- **Text (verbatim):** "localization is more effective for vertically oriented fluctuators due to their greater influence on the sensing dot's chemical potential and larger gate-TLF detuning lever arms."
- **Location:** Conclusion, p. 5; Results p. 4; App. D
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (vertical case), Fig. 7(a) to (d); Fig. 4; "Fig. 6(b)" cited in App. D
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21

### D-04
- **Text (verbatim):** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."
- **Location:** Results, p. 4; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a) to (d)
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-21

### D-05
- **Text (verbatim):** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations"
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 7; App. D
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

## Group E: Acceptance rule and uncertainty

### E-01
- **Text (verbatim):** "A candidate fluctuator configuration was deemed consistent with experiment only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval."
- **Location:** Simulation Framework, p. 3
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** description only
- **Depends on:** B-03, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-20, P-21

### E-02
- **Text (verbatim):** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence."
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** description only
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20

### E-03
- **Text (verbatim):** "For each parameter, we take the maximum relative deviation from the nominal result along the linecut as the corresponding uncertainty and propagate it into the simulated detuning lever arms and gate-referred voltage shifts."
- **Location:** Appendix B, p. 7; Fig. 6
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10

## Group F: Charge-trap alternative

### F-01
- **Text (verbatim):** "We determined that the simulations rule out charge traps at any of these locations because the gate-referred voltage shift of the charge trap is found to be at least 2.4 mV"
- **Location:** Appendix A, p. 7; Fig. 5
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a) to (c)
- **References cited for it:** [15] (for the 200 µV comparison value)
- **Depends on:** A-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16, P-27

### F-02
- **Text (verbatim):** "The measurements also rule out the charge-trap model considered in Appendix A."
- **Location:** Introduction, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Appendix A, Fig. 5
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-27

## Group G: Context, citations and significance

### G-01
- **Text (verbatim):** "Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging."
- **Location:** Abstract; Introduction p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [1] to [4]
- **References cited for it:** [1] to [4]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-02
- **Text (verbatim):** "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot's chemical potential induced by the TLF [3, 16]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [3], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-03
- **Text (verbatim):** "Noise correlations provide spatial constraints on individual TLFs, but quantitative location estimates depend on assumptions about the TLF's dipole orientation, magnitude and depth [3]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-04
- **Text (verbatim):** "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-05
- **Text (verbatim):** "Measurements across devices have linked reduced charge noise to thinner gate dielectrics [2], improved semiconductor-dielectric interfaces and improved structural quality achieved by reducing the silicon quantum well thickness [9]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-06
- **Text (verbatim):** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."
- **Location:** Abstract; Introduction p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** one TLF in one device (Fig. 2); synthetic tests (Figs. 3, 7)
- **Depends on:** C-01, C-05, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12, P-13, P-19, P-27

### G-07
- **Text (verbatim):** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures."
- **Location:** Conclusion, pp. 4 to 5
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; the measurements are those of [15]
- **References cited for it:** [15] (implied)
- **Depends on:** C-01, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-26

### G-08
- **Text (verbatim):** "More broadly, our results establish a framework for using semiconductor quantum dots as local probes of their electrostatic environment, offering a pathway toward identifying microscopic sources of charge noise and understanding their impact on qubit performance."
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-01, G-06
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities…" | G-01 |
| Abstract 2: "Here, we demonstrate a spatial triangulation method…" | C-01, C-08 |
| Abstract 3: "Applying this method to previously reported measurements…" | A-01, C-01, C-03, C-04, B-02, B-03 |
| Abstract 4: "We localize the fluctuator to a region spanning 31 nm…" | C-02, C-03, C-05 |
| Abstract 5: "The measurements are consistent with a vertically oriented TLF…" | C-04, A-04 |
| Abstract 6: "This approach provides a route to determining…" | G-06 |
| Introduction p. 1: "The measurements also rule out the charge-trap model…" | F-01, F-02 |
| Introduction p. 2: "Earlier attempts to locate TLFs…" and "We demonstrate that just using the chemical potential shift…" | G-02, C-06 |
| Introduction p. 2: "Here, we use multiple gate-TLF detuning lever arms…" | C-07, C-08, B-03 |
| Introduction p. 2: "On the simulation side, locally adaptive meshing…" | A-05 |
| Conclusion 1: "We have developed a methodology…" | G-07 |
| Conclusion 2: "By combining fluctuator-induced chemical-potential shifts… we constrain the location…" | C-03, C-05, A-01 |
| Conclusion 3: "The inclusion of gate-TLF detuning lever arms provides additional spatial constraints…" | C-06, C-07 |
| Conclusion 4: "We further demonstrate the applicability…, finding that localization is more effective for vertically oriented fluctuators…" | D-05, D-03, D-04 |
| Conclusion 5: "Additional measurements in devices with higher gate densities… could provide further validation" | D-05 (stated limitation) |
| Conclusion 6: "More broadly, our results establish a framework…" | G-08 |

## Reading list

Phase 4: [15] (source of all experimental inputs; high) and [18] (basis of the dipole range; high). [3], [14] and [16] are read in Phase 3 at the depth noted in the claim blocks.
