# Phase 2: Claims registry

34 claims in six groups. Page numbers are PDF pages. "[15]" is Ye et al., PRB 110, 235305 (2024), the source of every experimental input. The paper is a computational reanalysis of data from [15]; it reports no new measurements.

## Group A: Experimental inputs and device model

### A-01
- **Text (verbatim):** "We simulated the exact device used in recent experimental characterization of a single TLF [15]"
- **Location:** Simulation Framework, p. 2; Fig. 1
- **Type:** method
- **Tier:** 2, a fidelity claim on which every simulated number depends
- **Headline:** no
- **Evidence offered in the paper:** layer thicknesses and the gate layout in Fig. 1 and Fig. 2(d); no comparison of any simulated quantity with a measurement on the device
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-22, P-23

### A-02
- **Text (verbatim):** "The device was tuned so that there is 1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot, P."
- **Location:** Simulation Framework, p. 2
- **Type:** method
- **Tier:** 1, a model input
- **Headline:** no
- **Evidence offered in the paper:** "These were the settings chosen for consistency with experiment"; Appendix B calls the 18 electrons an estimate and tests 16 and 20
- **References cited for it:** none directly (device from [15])
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-22

### A-03
- **Text (verbatim):** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V."
- **Location:** Simulation Framework, p. 3
- **Type:** quantity
- **Tier:** 1, a routine calibration value
- **Headline:** no
- **Evidence offered in the paper:** asserted, no uncertainty and no figure; implied source [15]
- **References cited for it:** [15] (implied)
- **Supplementary material:** partly needed; [15] describes the procedure
- **Checklist items:** P-3, P-5

### A-04
- **Text (verbatim):** "The detuning lever arms for P, T2, T1, S and SS2 are" ... "µeV/mV respectively (95% confidence interval bounds)[15]."
- **Location:** Simulation Framework, p. 3
- **Type:** citation
- **Tier:** 1, values imported from [15]
- **Headline:** no
- **Evidence offered in the paper:** values with asymmetric 95% bounds: P -5.6 (+0.6, -0.4); T2 1.33 (+0.27, -0.18); T1 0.24 (+0.85, -0.60); S -0.03 (+0.75, -0.43); SS2 0.005 (+0.048, -0.052) µeV/mV
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### A-05
- **Text (verbatim):** "In our simulations, we determine the change in chemical potential at the sensing dot due to the fluctuating TLF and match this to an experimentally determined ∆µ."
- **Location:** Simulation Framework, p. 3; Appendix A (200 µV)
- **Type:** comparison
- **Tier:** 2, the sensor observable is one of the six constraints
- **Headline:** no
- **Evidence offered in the paper:** the value of Δμ and its uncertainty are not stated in the main text; "200 µV [15]" appears only in Appendix A
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-5

### A-06
- **Text (verbatim):** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset"
- **Location:** Simulation Framework, p. 3
- **Type:** method
- **Tier:** 2, how the detuning lever arms were obtained
- **Headline:** no
- **Evidence offered in the paper:** one paragraph with the detailed-balance relation; the experiment is in [15]
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-26

## Group B: Simulation and matching method

### B-01
- **Text (verbatim):** "modelled as a point charge switching between two closely spaced locations" ... "consistent with the treatment adopted in similar prior work [16, 17]"
- **Location:** Simulation Framework, p. 2; Appendix C
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** assertion plus citations
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed
- **Checklist items:** P-23

### B-02
- **Text (verbatim):** "We considered candidate defect locations in proximity to the P gate, to which the TLF is most strongly coupled."
- **Location:** Simulation Framework, p. 2; Fig. 2(d)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the λ_P value of -5.6 µeV/mV against at most 1.33 for the others (p. 3)
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "the simulated gate voltage is reduced by 1 mV for each gate for which we are determining the detuning lever arm."
- **Location:** Simulation Framework, p. 3 (equations for λ_sim)
- **Type:** model
- **Tier:** 1, a finite-difference lever arm
- **Headline:** no
- **Evidence offered in the paper:** the formulas on p. 3
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-04
- **Text (verbatim):** "Evaluating this quantity at both TLF positions allows us to account for changes in environmental screening as the charge switches state, an effect that becomes important near gates and charge reservoirs in the 2DEG."
- **Location:** Appendix C, p. 7
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a definition of the "excluded potential"; no numerical demonstration of the size of the screening change
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-22

### B-05
- **Text (verbatim):** "Since the simulated observables varied smoothly as a function of TLF position, we used higher-order spline interpolation to efficiently sample the large parameter space while retaining the accuracy needed to resolve angstrom-scale charge motion."
- **Location:** Appendix C, p. 8
- **Type:** method
- **Tier:** 2, interpolation underlies every candidate configuration
- **Headline:** no
- **Evidence offered in the paper:** asserted; a mesh-refinement test (3% and 0.1%) is given in Appendix B; no interpolation error
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-22

### B-06
- **Text (verbatim):** "For each parameter, we take the maximum relative deviation from the nominal result along the linecut as the corresponding uncertainty and propagate it into the simulated detuning lever arms and gate-referred voltage shifts."
- **Location:** Appendix B, p. 7; Fig. 6
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6; parameters varied: ε_r 8 versus 10, 16/18/20 sensor-dot electrons, mesh
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-23

### B-07
- **Text (verbatim):** "We varied the location, orientation and magnitude of displacement of the monopole and determined the configurations consistent with each dataset within 95 % confidence."
- **Location:** Results, p. 4; acceptance rule p. 3
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the acceptance rule (interval overlap, p. 3); Fig. 8
- **References cited for it:** [15]
- **Depends on:** A-04, A-05, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20, P-25

### B-08
- **Text (verbatim):** "These additional measurements provide independent constraints on the TLF response, enabling spatial triangulation rather than localization based on a single experimental signature."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 and Fig. 8; the five lever arms come from [15]
- **References cited for it:** [15]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-26

## Group C: Localization of the experimental fluctuator

### C-01
- **Text (verbatim):** "We demonstrate that just using the chemical potential shift leads to an underconstrained problem and that multiple TLF locations, orientations and dipole moments are consistent with the same chemical potential shift."
- **Location:** Introduction, p. 2; Fig. 2(a); Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) (a large volume) and Fig. 8, rows "Sensor" and "Sensor and P"
- **References cited for it:** none
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-02
- **Text (verbatim):** "Incorporating the gate-TLF detuning lever arms was critical to localizing the TLF, as shown in Fig. 2(b) and Fig. 8."
- **Location:** Results, p. 4
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b); Fig. 8
- **References cited for it:** none
- **Depends on:** A-04, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-03
- **Text (verbatim):** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)."
- **Location:** Results, p. 4; Abstract 4; Conclusion; Fig. 2(c), (d)
- **Type:** quantity
- **Tier:** 3, a nanometre-scale position of a single defect from electrostatics, finer than earlier localization by tens of nanometres, so it needs evidence that excludes model-error explanations
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); the acceptance rule and Appendix B uncertainties; synthetic tests in Fig. 3 and 7
- **References cited for it:** [15]
- **Depends on:** A-01, A-04, A-05, B-05, B-06, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-12, P-22 to P-25

### C-04
- **Text (verbatim):** "The TLF was determined to be vertically oriented, with an electric dipole moment consistent with charge displacements of both 3 Å and 4 Å."
- **Location:** Results, p. 4; Abstract 5; Fig. 8
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 (last row: only z-oriented, 3 and 4 eÅ remain)
- **References cited for it:** none
- **Depends on:** A-04, A-05, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-23

### C-05
- **Text (verbatim):** "we determine that the TLF is located in the ALD aluminum oxide."
- **Location:** Results, p. 4; Abstract 4; Fig. 2(c)
- **Type:** interpretation
- **Tier:** 3, a material identification for one noise source, resting on the 3D localization
- **Headline:** yes
- **Evidence offered in the paper:** the depth range z = 6 to 10 nm against an oxide spanning z = 0 to 15 nm (Fig. 1a)
- **References cited for it:** none
- **Depends on:** C-03, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### C-06
- **Text (verbatim):** "within the bulk of the atomic layer deposited aluminum oxide"
- **Location:** Abstract 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the depth range; the search excluded "the interfaces between layers" (p. 2)
- **References cited for it:** none
- **Depends on:** C-03, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
- **Location:** Abstract 2; Introduction; Conclusion
- **Type:** method
- **Tier:** 2, a new method within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** one application to data from [15] and five synthetic fluctuators (Fig. 3, 7)
- **References cited for it:** [15]
- **Depends on:** C-02, C-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-13, P-24

## Group D: Validation on synthetic fluctuators

### D-01
- **Text (verbatim):** "In Fig. 3, we demonstrate localization for one of the vertically oriented synthetic fluctuators with an electric dipole moment of 6 eÅ."
- **Location:** Results, p. 4; Fig. 3
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) and (c) and the text extents; the true location is not stated in the text for Fig. 3
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-21, P-24

### D-02
- **Text (verbatim):** "This method is generally more effective at more precisely localizing vertically oriented fluctuators."
- **Location:** Results, p. 4; Appendix D; Fig. 3, 7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** two vertical (Fig. 3, Fig. 7b) and three horizontal (Fig. 7a, c, d) synthetic fluctuators
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21

### D-03
- **Text (verbatim):** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."
- **Location:** Results, p. 4; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 counts of configurations below a 20 µV threshold, by orientation
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

### D-04
- **Text (verbatim):** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations,"
- **Location:** Conclusion, p. 4 to 5; Fig. 3, 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** five synthetic fluctuators; for three of them the allowed volume is large (Appendix D: "The localization volumes are large for the fluctuators shown in Fig. 7(a) and (d)")
- **References cited for it:** none
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-24

## Group E: Alternatives and plausibility

### E-01
- **Text (verbatim):** "The measurements also rule out the charge-trap model considered in Appendix A."
- **Location:** Introduction, p. 1 to 2; Appendix A
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Appendix A, Fig. 5
- **References cited for it:** [15] for the measured value
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-02
- **Text (verbatim):** "the gate-referred voltage shift of the charge trap is found to be at least 2.4 mV, which is an order of magnitude higher than the experimentally measured value of 200 µV[15]"
- **Location:** Appendix A, p. 7; Fig. 5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a) to (c), the colour scales
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-03
- **Text (verbatim):** "Finally, the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]."
- **Location:** Simulation Framework, p. 2
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a citation
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group F: Context and significance

### F-01
- **Text (verbatim):** "Charge noise remains one of the central obstacles to achieving high-fidelity gate operations in semiconductor spin qubits [1]."
- **Location:** Introduction, p. 1; Abstract 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-02
- **Text (verbatim):** "Measurements across devices have linked reduced charge noise to thinner gate dielectrics [2], improved semiconductor-dielectric interfaces and improved structural quality achieved by reducing the silicon quantum well thickness [9]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [2], [9]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-03
- **Text (verbatim):** "Noise correlations provide spatial constraints on individual TLFs, but quantitative location estimates depend on assumptions about the TLF's dipole orientation, magnitude and depth [3]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-04
- **Text (verbatim):** "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-05
- **Text (verbatim):** "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot's chemical potential induced by the TLF [3, 16]."
- **Location:** Introduction, p. 2
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [3], [16]
- **Supplementary material:** not needed
- **Checklist items:** none

### F-06
- **Text (verbatim):** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."
- **Location:** Abstract 6; Conclusion
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the single localization (C-03, C-05) and synthetic tests (D-01 to D-04)
- **References cited for it:** none
- **Depends on:** C-05, C-06, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities" | F-01, F-03 |
| Abstract 2: "Here, we demonstrate a spatial triangulation method" | C-07, C-01, C-02 |
| Abstract 3: "Applying this method to previously reported measurements" | A-01, A-04, A-05, B-07 |
| Abstract 4: "We localize the fluctuator to a region spanning 31 nm by 1 nm" | C-03, C-05, C-06 |
| Abstract 5: "The measurements are consistent with a vertically oriented TLF" | C-04 |
| Abstract 6: "This approach provides a route to determining which materials" | F-06 |
| Conclusion 1: "We have developed a methodology for spatially localizing" | C-07 |
| Conclusion 2: "By combining fluctuator-induced chemical-potential shifts ... we constrain the location" | C-03 |
| Conclusion 3: "The inclusion of gate-TLF detuning lever arms provides additional spatial constraints" | C-02 |
| Conclusion 4: "We further demonstrate the applicability of this approach" | D-04, D-02, D-03 |
| Conclusion 5: "Additional measurements in devices with higher gate densities" | none (a recommendation for future work, not a claim) |
| Conclusion 6: "More broadly, our results establish a framework" | F-06 |
| Introduction: "The measurements also rule out the charge-trap model" | E-01, E-02 |

## Reading list for Phase 4

- [15] Ye et al., PRB 110, 235305 (high priority; source of A-03 to A-06, C-03, E-02).
- [18] Hung et al., PR Applied 17, 034025 (E-03, C-04).
- [16] Kępa et al., APL 123, 034005 and [17] Sarabi et al., PRL 116, 167002 (B-01, F-05).
- [3] Rojas-Arias et al., PRL 136, 027001 (F-03, F-05).
- [14] Asaad et al., Nature 579, 205 (F-04).
- [2] Connors et al., PRB 100, 165305 and [9] Paquelet Wuetz et al., Nat. Commun. 14, 1385 (F-02).
- [1] (F-01) is background: read only as a record check.
