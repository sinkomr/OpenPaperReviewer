# Phase 2: Claims registry

Headline flags follow the rule that a headline claim is one the title and abstract depend on. Three candidates named in Phase 0 are not flagged: the "two orders of magnitude" comparison (E-05, tier 1, a ratio the abstract does not use), the significance sentence about stray-field magnetometry (F-06, forward-looking) and "colossal ... similar to what was reported in previous work" (B-05, a premise whose quantification the paper's conclusions do not need, as long as the rotation is large against what the equivalent-field reading predicts; B-01 and B-03 carry that). "Validating the original theoretical estimates" (F-04) is a conclusion of the last section, not of the abstract, and is not flagged.

## Group A: Drive, device and detector calibration

### A-01
- **Text (verbatim):** "ensure better than 95% polarization purity at the sample position"
- **Location:** Sec. "Helicity Dependent Polarization Rotation inside 6H-SiC", p. 5; S4, p. 23-25
- **Type:** method
- **Tier:** 1, a routine optical characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4.3 (analyzer scan, "ellipticity of 0.95")
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-5, P-7

### A-02
- **Text (verbatim):** "The pump spectrum lay entirely within the Reststrahlen band and the SiC sample thickness was sufficient to suppress the pump transmission to the GaP detector."
- **Location:** p. 7; S6.2, p. 26
- **Type:** method
- **Tier:** 2, the null result depends on the pump not reaching the detector
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (pump spectrum); S6.2 (control with linear pump, 15 um stack against 35 um stack; data not shown)
- **Depends on:** none
- **Supplementary material:** partly needed; available, but the control data are not shown
- **Checklist items:** P-6, P-25

### A-03
- **Text (verbatim):** "The sensitivity of these detectors was calibrated using the same polarization analysis setup used for the measurements."
- **Location:** S7, p. 28
- **Type:** method
- **Tier:** 2, the bound is no better than the calibration
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7.1 (Helmholtz coil, gaussmeter), Verdet constant "~120 rad T-1 m-1"
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-5, P-17

### A-04
- **Text (verbatim):** "reach a polarization uncertainty of ~5 nrad per point as demonstrated in the data shown in Figure 4, the total acquisition time was ~110 hours"
- **Location:** S3.2, p. 21
- **Type:** quantity
- **Tier:** 2, sets the sensitivity of the null result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b error bars; shot-noise estimate in S3.2
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-17, P-23

## Group B: Polarization rotation inside 6H-SiC

### B-01
- **Text (verbatim):** "Upon photo-excitation a time-dependent polarization rotation signal was observed, peaking at ~3 µrad."
- **Location:** p. 5; Fig. 3b, p. 6; Figs. S5.1, S9.1
- **Type:** observation
- **Tier:** 2, a new measurement within an established approach
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; S5 (Fig. S5.1); S9 (Fig. S9.1)
- **Depends on:** A-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-16, P-19, P-23

### B-02
- **Text (verbatim):** "averaged the measured rotation over these angles to extract the polarization independent component, suppressing contributions from pump-induced linear birefringence and dichroism"
- **Location:** p. 5; S1.3, p. 17; S5, p. 25
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1.1 (calculated polarimetry), Fig. S5.1
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-9, P-10

### B-03
- **Text (verbatim):** "this could correspond to magnetizations as high as ... 0.3 T"
- **Location:** Abstract; p. 5-6; S2, p. 19
- **Type:** quantity
- **Tier:** 1, a unit conversion with a measured Verdet constant
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b; Fig. S2.2 (Verdet constant 19 rad/T/m); the depth of the magnetized layer is not stated for this conversion
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-5, P-17

### B-04
- **Text (verbatim):** "or as low as 4 µT"
- **Location:** Abstract; p. 6; S2, p. 18
- **Type:** quantity
- **Tier:** 1, a product of two stated numbers
- **Headline:** yes
- **Evidence offered in the paper:** chi_SiC = -1.3e-5 (Fig. S2.1), Beq from B-03
- **References cited for it:** [2, 5, 21] for the assumption
- **Depends on:** B-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17

### B-05
- **Text (verbatim):** "we observe a colossal polarization rotation inside a driven SiC crystal, similar to what was reported in previous work."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2
- **Headline:** no (see the note above)
- **Evidence offered in the paper:** Fig. 3b; no numerical comparison with other work
- **References cited for it:** [4], [5] (indirectly)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### B-06
- **Text (verbatim):** "with a fluence of 10 mJ/cm2, above the saturation fluence threshold"
- **Location:** Fig. 3 caption, p. 6; S9, p. 31-32
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9.1 and a fit with F_sat = 6.17 mJ/cm2
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-16, P-18, P-23

## Group C: Interpretation of the in-sample rotation

### C-01
- **Text (verbatim):** "can produce large anomalous Faraday rotations that are unrelated to magnetism"
- **Location:** p. 2; S1, p. 15-18
- **Type:** model
- **Tier:** 2, a theoretical possibility in an active area
- **Headline:** no
- **Evidence offered in the paper:** S1.1 (symmetry derivation of the antisymmetric part of chi(3))
- **References cited for it:** [14]-[17]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-28

### C-02
- **Text (verbatim):** "Hence, it is very doubtful that polarization rotation in the driven solid can be used at all to establish the magnitude of the phonon-induced magnetization."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the spread 4 microT to 0.3 T (B-03, B-04); S1
- **References cited for it:** [2], [5], [21]
- **Depends on:** B-03, B-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### C-03
- **Text (verbatim):** "spurious effects related to nonlinear mixing do not"
- **Location:** p. 2 (the sentence begins "Yet, while an induced magnetization generates a magnetic stray field that extends outside the photo-excited volume")
- **Type:** model
- **Tier:** 1, Maxwell's equations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; Fig. S8.1 (simulated field)
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "significant controversy has arisen on whether sizeable “true” magnetizations accompany circular phonons"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, a statement about the state of the field
- **Headline:** no
- **Evidence offered in the paper:** the introduction (p. 2) citing Refs 4-7, 12-17
- **References cited for it:** [4]-[7], [12]-[17]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-05
- **Text (verbatim):** "The optical excitation of circular phonons has opened up non-equilibrium phenomena with no equilibrium counterparts"
- **Location:** Abstract; p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** Refs 1-10 in the introduction (p. 2)
- **References cited for it:** [1]-[10]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: Stray-field measurement

### D-01
- **Text (verbatim):** "No pump-induced magnetic stray field was resolved within an experimental uncertainty of better than 1 µT, corresponding to a Faraday rotation of 10 nrad for the specific detector thickness considered here"
- **Location:** p. 8; Fig. 4b, p. 7; S3.2, S7
- **Type:** observation
- **Tier:** 2
- **Headline:** yes (the abstract's measurement of "the magnetic stray field outside the driven sample")
- **Evidence offered in the paper:** Fig. 4b; S3.2; S6.2; S7
- **Depends on:** A-02, A-03, A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-6, P-10, P-23, P-24

### D-02
- **Text (verbatim):** "A ~60 µm thick GaP (100) detector was placed 5 µm above a 35 µm thick 6H-SiC crystal."
- **Location:** p. 8 (simulation geometry); S6.1, p. 26; S8, p. 29
- **Type:** method
- **Tier:** 2, the calibration factor depends on this geometry
- **Headline:** no
- **Evidence offered in the paper:** S6.1 (wedged GaP lying on the SiC, thin edge 50 um, ~70 um spacer at the thick side) and Fig. S6.1 micrographs; no measured gap or thickness at the probe position
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-16, P-26

## Group E: Calibration and bound on the magnetization

### E-01
- **Text (verbatim):** "The photo-induced magnetization was assumed to be spatially homogeneous within a thin disk whose diameter matched that of the pump beam and whose thickness corresponded to the pump penetration depth."
- **Location:** p. 8; S8, p. 29 ("The spatial profile of the magnetization was assumed Gaussian")
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a, S8.1; S8
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-4, P-11, P-16

### E-02
- **Text (verbatim):** "The experimental uncertainty sets an upper bound for the phonon-induced magnetization of ... < 1 mT"
- **Location:** p. 9; Fig. 5c, p. 10; Abstract (mu0 M < 0.001 T)
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b, Fig. 5b, S8 (Figs. S8.2, S8.3)
- **Depends on:** D-01, D-02, E-01, A-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-11, P-17, P-21, P-24, P-26, P-27

### E-03
- **Text (verbatim):** "The experiments reported here exclude a transient magnetization of this magnitude."
- **Location:** p. 9 (this magnitude: 300 mT); Fig. 5c
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-04
- **Text (verbatim):** "changing the assumption of the penetration depth between these values rescales the upper bound given for the phonon generated magnetization by no more than a factor of two"
- **Location:** S8, p. 30; Fig. S8.3, p. 31
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8.3
- **Depends on:** E-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-4, P-11

### E-05
- **Text (verbatim):** "This bound is more than two orders of magnitude smaller than what one would conclude by estimating an induced magnetization generating a magnetic induction equal to the field"
- **Location:** p. 9 (the field is B_eq, 0.3 T)
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** B-03 and E-02
- **Depends on:** B-03, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group F: Conclusions and significance

### F-01
- **Text (verbatim):** "Circular phonons generate negligible magnetization in insulators"
- **Location:** Title
- **Type:** interpretation
- **Tier:** 3, a general statement that would contradict published claims for other materials
- **Headline:** yes
- **Evidence offered in the paper:** data for one material (6H-SiC) and one mode (E1, 25.8 THz); no argument for generality
- **References cited for it:** [4]-[7] as the claims being disputed
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-14

### F-02
- **Text (verbatim):** "we unambiguously determine that the magnetization in SiC is negligibly small"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** E-02, Fig. 5c
- **Depends on:** D-01, E-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-12, P-14, P-24

### F-03
- **Text (verbatim):** "the observation of a large helicity-dependent polarization rotation in an insulator does not imply a comparably large magnetization"
- **Location:** Discussion and Conclusions, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** B-01, D-01, E-02
- **Depends on:** B-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### F-04
- **Text (verbatim):** "validating the original theoretical estimates"
- **Location:** Discussion and Conclusions, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (a conclusion of the last section, not of the abstract)
- **Evidence offered in the paper:** E-02; the estimate "~10^-4 microB" (F-05), not converted into a magnetization in tesla
- **References cited for it:** [11]
- **Depends on:** E-02, F-05
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-27

### F-05
- **Text (verbatim):** "these moments are expected to be small even under strong excitation"
- **Location:** p. 2 (followed by "(~10-4 microB)" and Ref. 11)
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Ref. 11
- **References cited for it:** [11]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-27

### F-06
- **Text (verbatim):** "ultrafast stray-field magnetometry provides an experimental basis to extract macroscopic magnetization in driven and non-equilibrium quantum solids, bypassing many of the controversial interpretations that have plagued the field of optomagnetism"
- **Location:** Discussion and Conclusions, p. 9
- **Type:** significance
- **Tier:** 2
- **Headline:** no (forward-looking; see the note above)
- **Evidence offered in the paper:** the single null measurement; S7.2 (YBCO step, reproduced from Ref. 6)
- **References cited for it:** [18], [19]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-14, P-24

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The optical excitation of circular phonons has opened up..." | C-05 |
| Abstract 2: "In this area, significant controversy has arisen on whether sizeable..." | C-04 |
| Abstract 3: "Several confounding factors cloud the interpretation..." | C-01, C-02, C-03 |
| Abstract 4: "Here we resolve these ambiguities by measuring both polarization rotation..." | B-01, D-01, F-03 |
| Abstract 5: "For a 5 MV/cm mid-infrared drive, we observe a colossal polarization rotation..." | B-01, B-05 |
| Abstract 6: "Depending on the assumptions made, this could correspond to magnetizations as high as..." | B-03, B-04 |
| Abstract 7: "However, when measuring the magnetic stray field outside the driven sample..." | D-01, E-02, F-02 |
| Title: "Circular phonons generate negligible magnetization in insulators" | F-01 |
| Conclusion 1 (p. 9): "Taken together, the measurements discussed above demonstrate that..." | F-03, F-04 |
| Conclusion 2 (p. 9): "We determine an upper bound on the phonon-induced magnetization of..." | E-02 |
| Conclusion 3 (p. 9): "This bound is more than two orders of magnitude smaller..." | E-05 |
| Conclusion 4 (p. 9): "More broadly, ultrafast stray-field magnetometry provides..." | F-06 |
| Conclusion 5 (p. 9): "In the future, wide application of this method will likely be extended..." | none (a prediction, not a testable claim of the work) |

## Reading list for Phase 4

Refs 4, 11, 14, 16 and 19 (all high in Phase 1). Ref 4 is the main outside support for the framing (B-03, B-04, F-01, F-03); Ref 11 for F-04 and F-05; Refs 14 and 16 for C-01 and C-02; Ref 19 for A-03, D-01 and F-06.
