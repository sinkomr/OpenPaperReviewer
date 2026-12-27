# Claims registry

## Group A: Devices and architecture

### A-01
- **Text (verbatim):** "Junctions are realized by selectively etching a gap with a length of ∼100 nm in the top aluminum layer. The JJAs consist of a chain of Josephson junctions with spacing a = 1 µm"
- **Location:** Sec. II, p. 2; Fig. 1a,b
- **Type:** method
- **Tier:** 1, routine fabrication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a,b
- **References cited for it:** [37], [91], [92]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-02
- **Text (verbatim):** "CJ is small due to the planar geometry, resulting in a high plasma frequency on the order of 1 THz, well above the accessible frequency range. Consequently, all measurements are performed in the linear regime of ω(k)."
- **Location:** Sec. II, pp. 2-3
- **Type:** model
- **Tier:** 1, estimate within a standard circuit model
- **Headline:** no
- **Evidence offered in the paper:** Circuit model, Fig. 1c,d; no values of CJ or C0
- **References cited for it:** [86]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "both the geometric and kinetic inductance contributions are expected to be at least a factor 100 smaller than the Josephson inductance."
- **Location:** Sec. III, p. 3
- **Type:** model
- **Tier:** 1, routine inductance budget
- **Headline:** no
- **Evidence offered in the paper:** Asserted; no film or geometric inductance values
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "we successfully mitigated the severe dissipation typically caused by Abrikosov vortex motion in thin films subjected to out-of-plane magnetic fields."
- **Location:** Sec. VI, p. 5; also Sec. I, p. 2
- **Type:** interpretation
- **Tier:** 2, a performance claim against planar resonators
- **Headline:** no
- **Evidence offered in the paper:** Visibility of resonances up to 8 mT (Fig. 2b); design argument in Sec. I (film segmented into islands)
- **References cited for it:** [78]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

## Group B: Modes and Josephson inductance

### B-01
- **Text (verbatim):** "The Josephson inductance of the constituent planar junctions can be derived by probing the low-energy plasmon modes of these devices."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, established technique
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2a-c; Eq. 1; App. A
- **References cited for it:** [86], [94]
- **Depends on:** A-01, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### B-02
- **Text (verbatim):** "The shift of the resonance frequencies can be reproduced using a model including the coupling capacitance, discussed in Appendix A. Fitting the model parameters to the measured resonance frequencies yields a value for both the coupling capacitance CC"
- **Location:** Sec. III, p. 3; App. A
- **Type:** model
- **Tier:** 1, textbook circuit model
- **Headline:** no
- **Evidence offered in the paper:** App. A, Eqs. A1-A2; two frequencies of Fig. 2a
- **References cited for it:** [100]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "this means that the relation ω ∝ 1/ LJ is still valid in the case of strong coupling."
- **Location:** App. A, p. 6
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eq. A2
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "At zero field, Josephson inductances of 180 pH and 1.5 nH per junction were determined for devices A and B, respectively."
- **Location:** Sec. III, p. 3; footnote [95]
- **Type:** quantity
- **Tier:** 2, new device values
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1 with calculated C0; C0 not given
- **References cited for it:** [79], [95]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### B-05
- **Text (verbatim):** "the relative shift in magnetic field remains unaffected by this uncertainty."
- **Location:** Sec. III, p. 3
- **Type:** method
- **Tier:** 1, ratio measurement
- **Headline:** no
- **Evidence offered in the paper:** f(B)/f(0) cancels C0
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "Resonances of both JJAs are visible in the spectrum. In addition, the higher Josephson inductance of these junctions enables the direct observation of multiple harmonics of the JJAs."
- **Location:** Sec. IV, p. 4; Fig. 2c
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-07
- **Text (verbatim):** "Here, we demonstrate their tunability over a broad range of out-of-plane magnetic fields."
- **Location:** Abstract; Secs. I and VI
- **Type:** observation
- **Tier:** 2, new result for this platform
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group C: Interference model, CPR and transparency of device A

### C-01
- **Text (verbatim):** "numerical integration of j(x, γ) shows that the interference pattern in critical current does not deviate from the sinc-shape irrespective of the transparency τ ."
- **Location:** Sec. IV, p. 5; App. B; Fig. 3a
- **Type:** model
- **Tier:** 1, agrees with published result
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3 integrated numerically; Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-02
- **Text (verbatim):** "the interference pattern in Josephson inductance evolves from an inverted sinc-shape to a more rectangular form"
- **Location:** Sec. IV, p. 5; Fig. 3b,c
- **Type:** model
- **Tier:** 1, agrees with published result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,c
- **References cited for it:** [57]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-03
- **Text (verbatim):** "Assuming that the CPR is antisymmetric about ϕ = 0: I(ϕ) = −I(−ϕ), the pattern within the central lobe is given by (see details in Appendix B)"
- **Location:** Sec. V, p. 5; Eq. 6; App. B
- **Type:** model
- **Tier:** 1, short derivation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. B5-B11
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "Since a < 2ξ, the lattice spacing remains the relevant length scale."
- **Location:** App. B, p. 6
- **Type:** interpretation
- **Tier:** 1, geometric estimate
- **Headline:** no
- **Evidence offered in the paper:** a = 1 µm against λP and ξ estimates
- **References cited for it:** [58], [101], [102]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "For our high-transparency devices, the extracted CPR deviates significantly from the standard sinusoidal behavior"
- **Location:** Sec. VI, p. 5; Fig. 3e
- **Type:** observation
- **Tier:** 2, expected for this platform, needs a shape measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d,e; App. C
- **References cited for it:** [57]
- **Depends on:** B-05, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### C-06
- **Text (verbatim):** "the CPR is well described by the Beenakker-Furusaki form, Eq. (5), characterized by a single transparency parameter τ ."
- **Location:** Sec. V, p. 5; Fig. 3e; Sec. VI
- **Type:** comparison
- **Tier:** 2, model adequacy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e; Fig. C.2
- **References cited for it:** [57]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-07
- **Text (verbatim):** "Applying an out-of-plane magnetic field gives rise to a Fraunhofer-like diffraction pattern, from which the current-phase relation and the effective transparency can be extracted."
- **Location:** Abstract; Sec. V
- **Type:** method
- **Tier:** 2, known method applied to arrays with a resonator
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d,e; App. B, C
- **References cited for it:** [57]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### C-08
- **Text (verbatim):** "a curve fit results in a value of the effective transparency of τ ≈ 0.93 ± 0.06."
- **Location:** Sec. V, p. 5; Fig. 3d; App. C; Fig. C.2
- **Type:** quantity
- **Tier:** 2, new device value
- **Headline:** yes
- **Evidence offered in the paper:** Fit of central lobe
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### C-09
- **Text (verbatim):** "While the fit procedure in principle allows for an accuracy better than 0.1%"
- **Location:** Sec. V, p. 5
- **Type:** method
- **Tier:** 2, a precision claim
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-10
- **Text (verbatim):** "The good agreement suggests that most of the individual channel transparencies are narrowly distributed around their average value."
- **Location:** Sec. V, p. 5; Sec. VI ('highly homogeneous, nearly ballistic')
- **Type:** interpretation
- **Tier:** 2, a microscopic statement beyond the fit
- **Headline:** no
- **Evidence offered in the paper:** Quality of the single-τ fit
- **References cited for it:** [57]
- **Depends on:** C-06, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-11
- **Text (verbatim):** "we assume an induced superconducting gap of ∆∗ ≈ 130 µeV [56, 57, 99]. Using this value, we can estimate the number of channels N ≈ 123."
- **Location:** Sec. V, p. 5; Sec. VI
- **Type:** quantity
- **Tier:** 2, new derived value
- **Headline:** no
- **Evidence offered in the paper:** ΔN ≈ 16 meV from LJ and τ
- **References cited for it:** [56], [57], [99]
- **Depends on:** B-04, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Device B

### D-01
- **Text (verbatim):** "device B exhibits a nearly sinusoidal CPR, consistent with low transparency [98]."
- **Location:** Sec. V, p. 5; Fig. 3f
- **Type:** interpretation
- **Tier:** 2, a comparison between films
- **Headline:** no
- **Evidence offered in the paper:** Sinc curve overlaid on Fig. 3f
- **References cited for it:** [98]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "g, Expected sinusoidal CPR for device B."
- **Location:** Fig. 3g caption
- **Type:** quantity
- **Tier:** 1, arithmetic check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3g; LJ = 1.5 nH in Fig. 3f
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-03
- **Text (verbatim):** "We assume that the low transparency originates from the quality of the aluminum film and its interface."
- **Location:** Footnote [98]
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Growth without active substrate cooling
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group E: Conclusions and outlook

### E-01
- **Text (verbatim):** "microwave spectroscopy of Josephson junction arrays (JJAs) provides a powerful and robust tool for characterizing the mesoscopic properties of superconductor-semiconductor heterostructures."
- **Location:** Sec. VI, p. 5
- **Type:** significance
- **Tier:** 2, method-level claim
- **Headline:** yes
- **Evidence offered in the paper:** Device A analysis
- **References cited for it:** [57]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-11

### E-02
- **Text (verbatim):** "JJAs can be used to achieve high inductances, suitable for the implementation of quantum circuits."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, established
- **Headline:** yes
- **Evidence offered in the paper:** Device inductance of about 51 nH
- **References cited for it:** [14]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "They also provide an excellent test-bed for studying the microscopic excitations of hybrid superconductor-semiconductor devices associated with the presence of Andreev states."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, prospective capability
- **Headline:** no
- **Evidence offered in the paper:** No excitation spectroscopy in the paper
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-04
- **Text (verbatim):** "In our device, the total inductance was 51 nH and the characteristic impedance was 1.1 kΩ by design."
- **Location:** Sec. VI, p. 5
- **Type:** quantity
- **Tier:** 2, device values
- **Headline:** no
- **Evidence offered in the paper:** Arithmetic from LJ and geometry
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-05
- **Text (verbatim):** "It can be further increased by increasing the distance to the ground plane."
- **Location:** Sec. VI, p. 5
- **Type:** model
- **Tier:** 1, electrostatics
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-06
- **Text (verbatim):** "The combination of high kinetic inductance, gate-tunability, and resilience to moderate magnetic fields makes this material platform an ideal candidate for realizing tunable superinductors."
- **Location:** Sec. VI, p. 5
- **Type:** significance
- **Tier:** 2, device-application claim
- **Headline:** no
- **Evidence offered in the paper:** Inductance; field data
- **Depends on:** E-04, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present microwave characterization…" | A-01, B-06 |
| Abstract 2: "The Josephson inductance of the…" | B-01 |
| Abstract 3: "Applying an out-of-plane magnetic field…" | C-07 |
| Abstract 4: "JJAs can be used to achieve…" | E-02 |
| Abstract 5: "They also provide an excellent test-bed…" | E-03 |
| Abstract 6: "Here, we demonstrate their tunability…" | B-07 |
| Conclusion 1: "we have demonstrated that microwave spectroscopy…" | E-01 |
| Conclusion 2: "By embedding an Al/InAs JJA…" | A-04 |
| Conclusion 3: "This architecture allowed us to resolve…" | B-07 |
| Conclusion 4: "Crucially, because the resonance frequency…" | B-01, C-07, A-03 |
| Conclusion 5: "For our high-transparency devices…" | C-05, C-06 |
| Conclusion 6: "From this geometry, we extracted…" | C-08, C-10, C-11 |
| Conclusion 7: "Beyond serving as a precise diagnostic…" | E-01 |
| Conclusion 8: "The combination of high kinetic inductance…" | E-06 |
| Conclusion 9: "In our device, the total inductance…" | E-04 |
| Conclusion 10: "It can be further increased…" | E-05 |
| Conclusion 11: "Such components are essential…" | E-06 |

## Reading list

[57] (C-001), [90] (C-002), [56] (C-003), and, brought in by the review, Masluk et al. 2012 (C-004).
