# Phase 2: Claims registry

29 claims in 7 groups. Headline claims: D-01, D-04, D-05, D-07, G-01.

## Group A: Background and prior work

### A-01
- **Text (verbatim):** "Noise correlations provide spatial constraints on individual TLFs, but quantitative location estimates depend on assumptions about the TLF’s dipole orientation, magnitude and depth [3]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, a statement about a cited paper
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-02
- **Text (verbatim):** "Related electrostatic triangulation methods have also been used to locate individual donors in silicon [14]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, a statement about a cited paper
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-23

### A-03
- **Text (verbatim):** "Earlier attempts to locate TLFs or compare simulated TLFs with experimentally measured noise spectra have focused on correlations between noise spectra measured at different quantum dots or on changes in a quantum dot’s chemical potential induced by the TLF [3, 16]."
- **Location:** Introduction, p.2
- **Type:** comparison
- **Tier:** 1, characterization of prior work
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [3], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Experimental inputs and simulation setup

### B-01
- **Text (verbatim):** "We simulated the exact device used in recent experimental characterization of a single TLF [15]"
- **Location:** Simulation framework, p.2; Fig. 1, Fig. 2(d)
- **Type:** method
- **Tier:** 2, a modelling claim that every later localization depends on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) layer stack and thicknesses, Fig. 2(d) gate layout; no gate-stack detail beyond that
- **References cited for it:** [15]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-15, P-26

### B-02
- **Text (verbatim):** "The device was tuned so that there is 1 electron under P3, 0 electrons under P4 and 18 electrons under the charge sensing dot, P. These were the settings chosen for consistency with experiment."
- **Location:** Simulation framework, p.2
- **Type:** method
- **Tier:** 1, input setting
- **Headline:** no
- **Evidence offered in the paper:** asserted; "consistent with experiment" is not shown
- **References cited for it:** [15] (indirect)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-26

### B-03
- **Text (verbatim):** "is modelled as a point charge switching between two closely spaced locations … consistent with the treatment adopted in similar prior work [16, 17]."
- **Location:** Simulation framework, pp.2 to 3; Appendix C, p.7
- **Type:** model
- **Tier:** 1, standard modelling choice, stated as an approximation
- **Headline:** no
- **Evidence offered in the paper:** citations [16, 17]
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

### B-04
- **Text (verbatim):** "The detuning lever arms for P, T2, T1, S and SS2 are mea… respectively (95% confidence interval bounds)[15]."
- **Location:** p.3
- **Type:** quantity
- **Tier:** 1, values taken from a cited paper
- **Headline:** no
- **Evidence offered in the paper:** citation to [15]; the values are P −5.6 (+0.6, −0.4), T2 1.33 (+0.27, −0.18), T1 0.24 (+0.85, −0.60), S −0.03 (+0.75, −0.43), SS2 0.005 (+0.048, −0.052) µeV/mV
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-05
- **Text (verbatim):** "The plunger-gate lever arm, αp was experimentally determined to be 0.053 eV/V."
- **Location:** p.3
- **Type:** quantity
- **Tier:** 1, a calibration constant
- **Headline:** no
- **Evidence offered in the paper:** asserted, with no uncertainty and no source
- **References cited for it:** none (the sentence follows a citation of [15])
- **Supplementary material:** partly needed; any measurement is in [15]'s supplement, not in this paper
- **Checklist items:** P-3, P-5

### B-06
- **Text (verbatim):** "we used higher-order spline interpolation to efficiently sample the large parameter space while retaining the accuracy needed to resolve angstrom-scale charge motion."
- **Location:** Appendix C, p.8
- **Type:** method
- **Tier:** 2, a numerical-accuracy claim that sets how finely the region can be resolved
- **Headline:** no
- **Evidence offered in the paper:** asserted; a mesh-refinement test (3% and 0.1%, p.7) is given for the mesh but no interpolation error
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-10, P-26

### B-07
- **Text (verbatim):** "Finally, the magnitude of the monopole displacements varied from 1 Å to 10 Å. This is a proxy for the electric dipole moment of the defect and is a range consistent with what has been measured experimentally [18]."
- **Location:** Simulation framework, p.2
- **Type:** citation
- **Tier:** 1, a statement about a cited paper
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-25

## Group C: Observables and matching procedure

### C-01
- **Text (verbatim):** "From this relation, ϵ was inferred at each applied gate voltage, and a linear fit of ϵ versus gate voltage offset"
- **Location:** p.3; Eq. for ΔE
- **Type:** method
- **Tier:** 2, extraction of the quantity that carries most of the localization
- **Headline:** no
- **Evidence offered in the paper:** a description of the detailed-balance relation and its Teff; the fit and its data are in [15]
- **References cited for it:** [15]
- **Depends on:** B-04
- **Supplementary material:** partly needed; in [15]'s supplement, which was read
- **Checklist items:** P-3, P-4, P-5, P-24, P-27

### C-02
- **Text (verbatim):** "In our simulations, we determine the change in chemical potential at the sensing dot due to the fluctuating TLF and match this to an experimentally determined ∆µ."
- **Location:** p.3; Appendix A, p.7
- **Type:** method
- **Tier:** 2, one of the six constraints and the one that, with the lever arms, places the TLF in the oxide
- **Headline:** no
- **Evidence offered in the paper:** the procedure only; no value or tolerance for the experimental ∆µ in the main text; "200 µV [15]" appears in Appendix A
- **References cited for it:** [15]
- **Depends on:** B-05
- **Supplementary material:** partly needed; in [15]'s supplement, which was read
- **Checklist items:** P-3, P-4, P-5, P-27

### C-03
- **Text (verbatim):** "A candidate fluctuator configuration was deemed consistent with experiment only if, for every measured observable, the simulation interval defined by the estimated numerical uncertainty overlapped the corresponding experimental confidence interval."
- **Location:** p.3
- **Type:** method
- **Tier:** 1, a stated procedure
- **Headline:** no
- **Evidence offered in the paper:** the sentence itself; Fig. 8 shows its progressive application
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

## Group D: Localization of the TLF

### D-01
- **Text (verbatim):** "Here, we demonstrate a spatial triangulation method that combines the gate dependence of a TLF's detuning with the chemical potential shifts it induces in a sensing dot."
- **Location:** Abstract s2; Introduction pp.1 to 2; Conclusion p.5
- **Type:** method
- **Tier:** 2, a new method within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** application to one TLF (Figs. 2, 8) and synthetic tests (Figs. 3, 7)
- **References cited for it:** [15], [14]
- **Depends on:** C-01, C-02, C-03, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11, P-12, P-22, P-23

### D-02
- **Text (verbatim):** "We demonstrate that just using the chemical potential shift leads to an underconstrained problem and that multiple TLF locations, orientations and dipole moments are consistent with the same chemical potential shift."
- **Location:** Introduction p.2; Results p.4; Fig. 2(a); Fig. 8
- **Type:** model
- **Tier:** 1, a plain consequence of one observable and many unknowns
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) and the "Sensor" row of Fig. 8
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "Incorporating the gate-TLF detuning lever arms was critical to localizing the TLF, as shown in Fig. 2(b) and Fig. 8."
- **Location:** Results, p.4
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b), Fig. 8
- **References cited for it:** none
- **Depends on:** C-01, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-12

### D-04
- **Text (verbatim):** "The TLF was localized to a region bounded by x = -157 nm and x = -156 nm, y = 230 nm and y = 261 nm, and z = 6 nm and z = 10 nm, as shown in Fig. 2(c)."
- **Location:** Results, p.4; Abstract s4; Conclusion p.5; Fig. 2(c), (d)
- **Type:** quantity
- **Tier:** 3, sub-nanometre-scale lateral localization of a single defect from electrical data beats the paper's own account of prior precision
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c), the overlap procedure, Appendix B uncertainties, synthetic tests (Fig. 3, Fig. 7)
- **References cited for it:** [15]
- **Depends on:** B-01, B-03, B-04, B-05, B-06, C-01, C-02, C-03, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-12, P-19, P-20, P-21, P-22, P-23, P-26

### D-05
- **Text (verbatim):** "within the bulk of the atomic layer deposited aluminum oxide, identifying the material hosting this individual charge-noise source."
- **Location:** Abstract s4; Results p.4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** z = 6 to 10 nm against an oxide of 0 to 15 nm (Fig. 1(a), Fig. 2(c))
- **References cited for it:** none
- **Depends on:** D-04, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-26

### D-06
- **Text (verbatim):** "The TLF was determined to be vertically oriented"
- **Location:** Results, p.4; Fig. 2(b), Fig. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 rows "Sensor, P and T2" and below; orientations limited to the x, y, z axes
- **References cited for it:** none
- **Depends on:** C-01, C-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21, P-27

### D-07
- **Text (verbatim):** "The measurements are consistent with a vertically oriented TLF with a magnitude of 3 to 4 eÅ."
- **Location:** Abstract s5; Results p.4 ("both 3 Å and 4 Å"); Fig. 8
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 last row; dipole magnitudes tested in 1 Å steps from 1 to 10
- **References cited for it:** [18] (range only)
- **Depends on:** D-06, C-01, B-04, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-24, P-25

## Group E: Synthetic validation and orientation dependence

### E-01
- **Text (verbatim):** "To assess the robustness of the localization methodology, we generated several synthetic fluctuators spanning different locations, orientations, and electric dipole moment magnitudes."
- **Location:** Results, p.4; Fig. 3, Fig. 7, Appendix D
- **Type:** method
- **Tier:** 2, the paper's only check that the procedure recovers a known answer
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (one fluctuator at two uncertainty levels), Fig. 7 (four more at one level)
- **References cited for it:** none
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-18, P-19, P-23

### E-02
- **Text (verbatim):** "Within these uncertainty bounds, the synthetic fluctuator is confined to a relatively large volume."
- **Location:** Results, p.4; Fig. 3(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) and the extents in the text (z = 5 to 79 nm, x = -179 to -65 nm, y = 178 to 265 nm)
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-03
- **Text (verbatim):** "Only vertically oriented TLF configurations remain consistent with the simulated measurements, all with a dipole moment magnitude of 6 eÅ except for one with a magnitude of 5 eÅ."
- **Location:** Results, p.4; Fig. 3(c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) and text extents (z = 16 to 38 nm, x = -160 to -158 nm, y = 195 to 200 nm)
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-04
- **Text (verbatim):** "This method is generally more effective at more precisely localizing vertically oriented fluctuators."
- **Location:** Results, p.4; Conclusion p.5; Appendix D, p.8
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 7 (two vertical and three horizontal synthetic fluctuators); "larger gate-TLF detuning lever arms" cited to Fig. 6(b), which does not show it
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19

### E-05
- **Text (verbatim):** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."
- **Location:** Results, p.4; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a) to (d), counts of configurations under a 20 µV threshold
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-21

## Group F: Charge-trap alternative

### F-01
- **Text (verbatim):** "the simulations rule out charge traps at any of these locations because the gate-referred voltage shift of the charge trap is found to be at least 2.4 mV, which is an order of magnitude higher than the experimentally measured value of 200 µV[15]"
- **Location:** Appendix A, p.7; Fig. 5; Introduction p.2 ("The measurements also rule out the charge-trap model considered in Appendix A")
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a) to (c): 2420 to 2460 µV at 0.1 nm, 2600 to 3100 µV at 1 nm, 10 to 50 mV at 66 nm
- **References cited for it:** [15] (the 200 µV value)
- **Depends on:** B-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16, P-26

### F-02
- **Text (verbatim):** "For a charge trap to mimic the behavior of a TLF, it must be within tunneling distance of a charge reservoir or metallic gate for electron exchange."
- **Location:** Appendix A, p.7
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group G: Significance and generality

### G-01
- **Text (verbatim):** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices."
- **Location:** Abstract s6; Introduction p.2
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** one TLF in one device; synthetic tests
- **References cited for it:** none
- **Depends on:** D-01, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12, P-13, P-23

### G-02
- **Text (verbatim):** "our results establish a framework for using semiconductor quantum dots as local probes of their electrostatic environment"
- **Location:** Conclusion, p.5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the same single application
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Charge noise from two-level fluctuators (TLFs) limits gate fidelities…" | A-01, A-03 |
| Abstract 2: "Here, we demonstrate a spatial triangulation method…" | D-01, D-02, D-03 |
| Abstract 3: "Applying this method to previously reported measurements…" | B-01, B-03, B-04, C-01, C-02, C-03, D-01 |
| Abstract 4: "We localize the fluctuator to a region spanning 31 nm by 1 nm…" | D-04, D-05, B-06 |
| Abstract 5: "The measurements are consistent with a vertically oriented TLF…" | D-06, D-07, B-07 |
| Abstract 6: "This approach provides a route to determining which materials…" | G-01 |
| Conclusion 1: "We have developed a methodology for spatially localizing…" | D-01, D-04 |
| Conclusion 2: "By combining fluctuator-induced chemical-potential shifts…" | D-04, D-03 |
| Conclusion 3: "We further demonstrate the applicability of this approach across a range of fluctuator positions…" | E-01, E-04 |
| Conclusion 4: "Additional measurements in devices with higher gate densities…" | stated limitation; no claim (see D-04, E-01) |
| Conclusion 5: "More broadly, our results establish a framework…" | G-02 |
| Introduction: "The measurements also rule out the charge-trap model…" | F-01, F-02 |
| Introduction: "Improvements in simulation methods, together with multiple high-confidence measurements…" | B-06, C-01 |
| Results: "…the TLF is located in the ALD aluminum oxide." | D-05 |
| Results: "…it is much more likely that a vertically oriented fluctuator is measured…" | E-05 |

## Reading list for Phase 4

High priority from Phase 1: [15], [18]. Main outside support for a headline or tier-3 claim: [15] (all inputs of D-04, D-07), [18] (D-07's range). Added for verdicts that turn on them: [16] and [17] (B-03, F-01), [3] (A-01, and the physical expectation for D-06), [14] (A-02 and the benchmark for P-22, P-23).
