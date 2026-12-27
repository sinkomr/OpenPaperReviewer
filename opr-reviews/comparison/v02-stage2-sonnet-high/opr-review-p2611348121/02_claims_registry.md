# Phase 2: Claims registry

36 claims in six groups. Headline claims (title, abstract and conclusions depend on them): C-01, C-02, C-03, C-06, C-08, D-01, D-04, D-07.

## Group A: Device model and simulation set-up

### A-01
- **Text (verbatim):** "We simulated the exact device used in recent experimental characterization of a single TLF [15] using selfconsistent Schrodinger-Poisson simulations."
- **Location:** Simulation framework, p. 2; Fig. 1a, 2d
- **Type:** method
- **Tier:** 1, routine simulation method, but "exact device" carries the lateral precision claim
- **Headline:** no
- **Evidence offered in the paper:** Stack parameters (p. 2) and Fig. 1a, 2d; no statement of the gate-layer topology or of the source of the gate-edge positions
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-18

### A-02
- **Text (verbatim):** "The TLF is assumed to correspond to a defect switching between two stable charge configurations and so is modelled as a point charge switching between two closely spaced locations."
- **Location:** Simulation framework, p. 2; App. C
- **Type:** model
- **Tier:** 1, a stated modelling assumption
- **Headline:** no
- **Evidence offered in the paper:** stated as an assumption; the equivalence of a displaced elementary charge and a general charge-configuration change is argued in the next sentence
- **References cited for it:** [16, 17]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### A-03
- **Text (verbatim):** "the calculated multipole moment of the changing charge configuration is approximated to that of a monopole moving between two locations, consistent with the treatment adopted in similar prior work [16, 17]."
- **Location:** Simulation framework, p. 2
- **Type:** citation
- **Tier:** 1, support for a modelling convention
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [16, 17]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-25

### A-04
- **Text (verbatim):** "the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]."
- **Location:** Simulation framework, p. 2
- **Type:** comparison
- **Tier:** 2, justifies the searched parameter range and bears on the plausibility of the inferred 3 to 4 eÅ
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-26

### A-05
- **Text (verbatim):** "Evaluating this quantity at both TLF positions allows us to account for changes in environmental screening as the charge switches state, an effect that becomes important near gates and charge reservoirs in the 2DEG."
- **Location:** App. C, p. 7
- **Type:** method
- **Tier:** 1, standard electrostatics
- **Headline:** no
- **Evidence offered in the paper:** asserted; definition of the excluded potential in the same paragraph and the equations on p. 3
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group B: Experimental inputs taken from the earlier work

### B-01
- **Text (verbatim):** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V."
- **Location:** Simulation framework, p. 3
- **Type:** quantity
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** asserted, with no uncertainty and no citation attached to the sentence
- **References cited for it:** [15] (indirectly, the paragraph cites [15])
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### B-02
- **Text (verbatim):** "The detuning lever arms for P, T2, T1, S and SS2 are measured to be −5.6+0.6−0.4 , 1.33+0.27−0.18 , 0.24+0.85−0.60 , −0.03+0.75−0.43 and 0.005+0.048−0.052 µeV/mV respectively (95% confidence interval bounds)[15]."
- **Location:** Simulation framework, p. 3
- **Type:** citation
- **Tier:** 1, numbers taken from the earlier work
- **Headline:** no
- **Evidence offered in the paper:** citation; the values are printed once
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-03
- **Text (verbatim):** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset provided the detuning lever arm"
- **Location:** Simulation framework, p. 3
- **Type:** method
- **Tier:** 2, the lever arms carry most of the localization
- **Headline:** no
- **Evidence offered in the paper:** the detailed-balance relation and the definition of the lever arm; no fit shown
- **References cited for it:** [15]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-27

### B-04
- **Text (verbatim):** "the experimentally measured value of 200 µV[15]"
- **Location:** App. A, p. 7
- **Type:** quantity
- **Tier:** 2, the sensor-shift value is one of the six constraints
- **Headline:** no
- **Evidence offered in the paper:** citation; the value and its uncertainty appear nowhere else in the paper
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-28

### B-05
- **Text (verbatim):** "Improvements in simulation methods, together with multiple high-confidence measurements of the same TLF, enabled the spatial triangulation scheme implemented here."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the six datasets are listed on p. 3
- **References cited for it:** [15]
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-27

## Group C: Triangulation of the measured fluctuator

### C-01
- **Text (verbatim):** "We localize the fluctuator to a region spanning 31 nm by 1 nm laterally and 4 nm vertically within the bulk of the atomic layer deposited aluminum oxide"
- **Location:** Abstract; Intro p. 1 to 2; Results p. 4; Conclusion p. 5; Fig. 2c, 2d
- **Type:** quantity
- **Tier:** 3, nanometre-scale precision from an indirect electrostatic inversion, with no independent check
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, 2d; Fig. 8; Appendix B for uncertainties; synthetic tests in Fig. 3 and Fig. 7
- **References cited for it:** [15]
- **Depends on:** A-01, A-02, B-02, B-04, E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-8, P-11, P-12, P-13, P-24, P-25, P-29

### C-02
- **Text (verbatim):** "identifying the material hosting this individual charge-noise source"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, a material assignment rests on a model-dependent location
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (z = 6 to 10 nm against an oxide of 0 to 15 nm); Fig. 1a
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### C-03
- **Text (verbatim):** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ."
- **Location:** Abstract; Results p. 4; Fig. 8
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 (last row: z orientation, 3 and 4 eÅ); Fig. 2b caption
- **Depends on:** A-02, B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-15, P-26

### C-04
- **Text (verbatim):** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### C-05
- **Text (verbatim):** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)."
- **Location:** Results, p. 4; Fig. 2c, 2d
- **Type:** quantity
- **Tier:** 2, a numerical output of the procedure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, 2d
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### C-06
- **Text (verbatim):** "The TLF-induced chemical potential shifts alone were insufficient to constrain the TLF location, as shown in Fig. 2(a) and Fig. 8 (Appendix E)."
- **Location:** Results, p. 4; Intro p. 2; Fig. 2a, Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a (large shell-like volume), Fig. 8 (row "Sensor": all orientations and all |p|)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-07
- **Text (verbatim):** "Incorporating the gate-TLF detuning lever arms was critical to localizing the TLF, as shown in Fig. 2(b) and Fig. 8."
- **Location:** Results, p. 4; Conclusion p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-18

### C-08
- **Text (verbatim):** "The measurements also rule out the charge-trap model considered in Appendix A."
- **Location:** Introduction, p. 1 to 2; App. A, Fig. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** App. A and Fig. 5 (shifts of at least 2.4 mV against a measured 200 µV)
- **References cited for it:** [15]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17

## Group D: Method demonstration, validation and orientation dependence

### D-01
- **Text (verbatim):** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
- **Location:** Abstract; Introduction p. 1
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** pp. 2 to 3 (procedure), Fig. 2, Fig. 3, App. C to E
- **References cited for it:** [14] (as related precedent)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-24

### D-02
- **Text (verbatim):** "Validation of the localization procedure using synthetic fluctuators and its sensitivity to measurement uncertainty."
- **Location:** Fig. 3 caption, p. 3; Results p. 4; App. D
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 7, p. 4 text (five synthetic fluctuators)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20, P-29

### D-03
- **Text (verbatim):** "Fig. 3(c) shows the localization obtained when the assumed uncertainties are reduced to 20 µV for the gate-referred voltage shift and 0.1 µeV/mV for the detuning lever arms. The tighter uncertainty bounds substantially improve the localization."
- **Location:** Results, p. 4; Fig. 3b, 3c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, 3c and the quoted bounds (z = 16 to 38 nm; x = -160 to -158 nm; y = 195 to 200 nm)
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### D-04
- **Text (verbatim):** "This method is generally more effective at more precisely localizing vertically oriented fluctuators."
- **Location:** Results, p. 4; Conclusion p. 5; App. D; Fig. 3, 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** five synthetic fluctuators (two vertical, three horizontal) in Fig. 3 and Fig. 7
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

### D-05
- **Text (verbatim):** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."
- **Location:** Results, p. 4; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a to d (counts of sub-threshold configurations per orientation)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

### D-06
- **Text (verbatim):** "Additionally, among the synthetic TLFs tested, vertically oriented fluctuators exhibit, on average, larger gate-TLF detuning lever arms than their horizontally oriented counterparts."
- **Location:** Results, p. 4; App. D
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; no lever-arm values for the synthetic fluctuators are shown
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-17

### D-07
- **Text (verbatim):** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations"
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** five synthetic fluctuators; Fig. 3, Fig. 7, App. D
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-29

## Group E: Uncertainty treatment and numerical accuracy

### E-01
- **Text (verbatim):** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence."
- **Location:** Results, p. 4; p. 3 (acceptance rule)
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the overlap rule on p. 3; Fig. 2, Fig. 8
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-21

### E-02
- **Text (verbatim):** "On the modeling side, two inputs are not precisely known: the dielectric constant of the ALD aluminum oxide and the number of electrons in the sensing dot."
- **Location:** App. B, p. 7; Fig. 6
- **Type:** method
- **Tier:** 2, the uncertainty budget decides the width of the localization region
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (one depth linecut, 16/18/20 electrons, eps_r = 8 against 10)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-8, P-29

### E-03
- **Text (verbatim):** "we estimate the discretization error from a mesh-refinement test, which changes the sensing dot's chemical potential and excluded potential by 3% and 0.1% in the plane 1 nm above the quantum well; this error is included in the same way."
- **Location:** App. B, p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the two percentages; no figure
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### E-04
- **Text (verbatim):** "These simulation advances made it possible to compare experimental measurements against a large parameter space of TLF positions, orientations, and dipole magnitudes with sufficient accuracy to identify a unique surviving spatial cluster as shown in Fig. 2(c)."
- **Location:** App. C, p. 8
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the mesh test (E-03) addresses discretization only
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10, P-11

## Group F: Context and significance

### F-01
- **Text (verbatim):** "Charge noise from two-level fluctuators (TLFs) limits gate fidelities in semiconductor spin qubits, yet locating individual fluctuators within a device remains challenging."
- **Location:** Abstract; Introduction p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** introduction citations [1 to 4]
- **References cited for it:** [1, 2, 3]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "Noise correlations provide spatial constraints on individual TLFs, but quantitative location estimates depend on assumptions about the TLF's dipole orientation, magnitude and depth [3]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### F-03
- **Text (verbatim):** "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot's chemical potential induced by the TLF [3, 16]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **References cited for it:** [3, 16]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### F-04
- **Text (verbatim):** "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### F-05
- **Text (verbatim):** "Measurements across devices have linked reduced charge noise to thinner gate dielectrics [2], improved semiconductor-dielectric interfaces and improved structural quality achieved by reducing the silicon quantum well thickness [9]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **References cited for it:** [2, 9]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."
- **Location:** Abstract; Conclusion p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the single-fluctuator demonstration and the synthetic tests; the conclusion states further validation is needed
- **Depends on:** C-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### F-07
- **Text (verbatim):** "We have developed a methodology for spatially localizing individual charge fluctuators in semiconductor quantum dot devices using measurements readily accessible in existing architectures."
- **Location:** Conclusion, p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** pp. 2 to 3
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities..." | F-01 |
| Abstract 2: "Here, we demonstrate a spatial triangulation method..." | D-01 |
| Abstract 3: "Applying this method to previously reported measurements..." | A-01, A-02, B-02, B-04, C-01, C-03 |
| Abstract 4: "We localize the fluctuator to a region spanning 31 nm by 1 nm..." | C-01, C-02, C-05 |
| Abstract 5: "The measurements are consistent with a vertically oriented TLF..." | C-03, C-04 |
| Abstract 6: "This approach provides a route to determining which materials..." | F-06 |
| Conclusion 1: "We have developed a methodology for spatially localizing..." | F-07, D-01 |
| Conclusion 2: "By combining fluctuator-induced chemical-potential shifts with gate-TLF detuning lever arms..." | C-01, C-05, E-01, E-02 |
| Conclusion 3: "The inclusion of gate-TLF detuning lever arms provides additional spatial constraints..." | C-06, C-07 |
| Conclusion 4: "We further demonstrate the applicability of this approach..." | D-07, D-04, D-05, D-06 |
| Conclusion 5: "Additional measurements in devices with higher gate densities..." | not a claim: the authors' statement that independent validation is still to be done (used in D-02 and F-06) |
| Conclusion 6: "More broadly, our results establish a framework..." | F-06, F-07 |
| Introduction: "The measurements also rule out the charge-trap model considered in Appendix A." | C-08 |
| Introduction: "Improvements in simulation methods, together with multiple high-confidence measurements..." | B-05 |
| Introduction: "Measurements across devices have linked reduced charge noise..." | F-05 |
| Introduction: "Related electrostatic triangulation methods have also been used to locate individual donors..." | F-04 |
| Introduction: "Noise correlations provide spatial constraints..." | F-02 |
| Introduction: "Earlier attempts to locate TLFs..." | F-03 |
| Results: "To assess the robustness of the localization methodology..." | D-02, D-03 |
| Results: "We determined all TLF configurations that register a gate-referred voltage shift under the noise threshold of 20 µV..." | D-05 |

## Reading list for Phase 4

- [15] Ye et al., Phys. Rev. B 110, 235305 (2024): high priority; sole source of the data behind every claim in groups B and C.
- Read during Phase 3 because a verdict turns on them: [18] (A-04), [16] and [17] (A-03, F-03), [3] (F-02, F-03), [14] (F-04), [2] and [9] (F-05).
- Not read: [1], [4] to [8], [10] to [13], [19] to [36]. [8] was opened at abstract level only and no verdict rests on it.
