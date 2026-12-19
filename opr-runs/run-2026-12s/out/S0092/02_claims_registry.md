# Phase 2: Claims registry

39 claims in 8 groups. Eight are headline. The title claim is entered as H-02 and is not headline: the abstract itself states which quantities were measured over which temperature range, so the title's scope is a wording issue.

## Group A: Device, design and background

### A-01
- **Text (verbatim):** "From bottom to top, the multilayer junction comprises a 120 nm Nb base electrode (M1), followed by a 10 nm bottom Al layer, an AlOx tunnel barrier approximately 1-2 nm thick, and a 5 nm top Al layer."
- **Location:** Sec. 2, p. 4; Fig. 1
- **Type:** method
- **Tier:** 1, a standard stack taken from Ref. [22]
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 micrographs; "All thicknesses in this section are nominal deposition values based on previous calibrations" (p. 5)
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### A-02
- **Text (verbatim):** "the critical temperature is approximately 1.2 K, corresponding to a superconducting gap ∆ ∼ 180 µeV and a pair-breaking frequency of fpb = 2∆/h ∼ 90 GHz"
- **Location:** Introduction, p. 2
- **Type:** quantity
- **Tier:** 1, textbook BCS values
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2b shows Δ_Al = 182 µeV
- **References cited for it:** [1], [6], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "At fixed 3 He circulation, the mixing-chamber cooling power of a dilution refrigerator scales approximately as T 2 [12, 13]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, standard dilution-refrigerator scaling
- **Headline:** no
- **Evidence offered in the paper:** asserted, with references
- **References cited for it:** [12], [13]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "Anferov et al. demonstrated an optically defined niobium multilayer junction process that yielded coherence times up to 62 µs with reduced quasiparticle sensitivity above 160 mK [22]."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, a reported prior result
- **Headline:** no
- **Evidence offered in the paper:** reference [22]
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-05
- **Text (verbatim):** "transmon qubits operating at 11-24 GHz were shown to maintain coherence above 200 mK [5], and a millimetre-wave qubit at 72 GHz was operated at 0.87 K using only 4 He refrigeration [23]"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, reported prior results
- **Headline:** no
- **Evidence offered in the paper:** references [5], [23]
- **References cited for it:** [5], [23]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Proximity-effect modelling

### B-01
- **Text (verbatim):** "Usadel-equation calculations using literature-based material parameters predict a proximity-enhanced gap in a 10 nm Al layer of approximately 85% of the bulk Nb value."
- **Location:** Abstract; Sec. 3, p. 8 and Fig. 2b; Sec. 7, p. 18
- **Type:** model
- **Tier:** 2, a new calculation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (1)-(6), Table 1, Fig. 2
- **References cited for it:** [25], [28], [29], [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17, P-24

### B-02
- **Text (verbatim):** "At the Al thicknesses of approximately 5 nm and 10 nm used in this study, the calculated energy gaps remain approximately 92% and 85% of the bulk Nb gap, respectively, demonstrating strong proximitisation throughout the Al layers."
- **Location:** Sec. 3, p. 8; Fig. 2b
- **Type:** model
- **Tier:** 2, as B-01
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; the model has 120 nm Nb on one side of the Al layer
- **References cited for it:** [25], [28]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-24

### B-03
- **Text (verbatim):** "the thin Al interlayers are coupled to the outer Nb layers through the superconducting proximity effect [22, 24], resulting in a superconducting gap that is much larger than that of bare Al"
- **Location:** Sec. 3, p. 5
- **Type:** interpretation
- **Tier:** 1, established proximity physics, applied to these devices
- **Headline:** no
- **Evidence offered in the paper:** references [22], [24]; the Usadel calculation (Fig. 2); no measurement of the gap or Tc of the fabricated stack
- **References cited for it:** [22], [24]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-24

## Group C: Characterisation at 50 mK

### C-01
- **Text (verbatim):** "The resulting dispersive punchout shift is 1.8 MHz."
- **Location:** Sec. 4, p. 10; Fig. 3a; Table 2
- **Type:** quantity
- **Tier:** 1, a routine reading from a punchout
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (5.7717 and 5.7735 GHz)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-25

### C-02
- **Text (verbatim):** "The resulting anharmonicity of −130 MHz is consistent with the design expectations."
- **Location:** Sec. 4, p. 10; Fig. 3b; Table 2
- **Type:** quantity
- **Tier:** 1, a routine spectroscopy result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b peaks at 8.755, 8.690 and 8.625 GHz; E_C/h = 130 MHz in Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-03
- **Text (verbatim):** "At 50 mK, a device with an 8.755 GHz qubit transition exhibits energy-relaxation times of 1.5-2.5 µs and Ramsey dephasing times of 2.0-3.0 µs."
- **Location:** Abstract; Sec. 4, p. 11; Fig. 3c,d; Table 2
- **Type:** observation
- **Tier:** 1, routine measurement of a modest result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c,d (one run each: T1 = 2.13 µs, T2* = 2.79 µs); Table 2 ranges over five runs; Fig. 4 means at 50 mK
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-20, P-23

### C-04
- **Text (verbatim):** "The devices investigated in this work were not specifically optimised for coherence, and subsequent fabrication iterations have achieved improved coherence times."
- **Location:** Sec. 4, p. 11
- **Type:** observation
- **Tier:** 1, a modest statement about other devices
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-14

### C-05
- **Text (verbatim):** "this does not affect the central novelty of the present study, i.e., the experimental demonstration and quantitative characterisation of a … dispersive response in Nb-based transmon circuits up to 2 K"
- **Location:** Sec. 4, p. 11
- **Type:** significance
- **Tier:** 2, a novelty statement
- **Headline:** no
- **Evidence offered in the paper:** Secs. 5, 6
- **Depends on:** E-01, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: Temperature dependence of coherence (50-450 mK)

### D-01
- **Text (verbatim):** "Time-domain measurements track the evolution of these coherence times to 400 mK."
- **Location:** Abstract; Sec. 4, p. 11; Fig. 4
- **Type:** observation
- **Tier:** 1, routine measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (T1 to 450 mK, T2* to 400 mK; averages of five measurements, s.d. error bars)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-23

### D-02
- **Text (verbatim):** "The qubit relaxation time T1 shown in the left sub-figure can be well-fitted using the model in Appendix H of Ref. [5] derived from Refs. [35–37]"
- **Location:** Sec. 4, p. 11; Fig. 4a
- **Type:** model
- **Tier:** 1, a published model applied to new data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a black dashed line; parameters not given
- **References cited for it:** [5], [35], [36], [37]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-27

### D-03
- **Text (verbatim):** "The underlying physics appears to be dominated by the quasiparticle population, governed by Eqs. (1) – (2) of Ref. [38], which likewise produce good agreement with the measured data"
- **Location:** Sec. 4, p. 11; Fig. 4a
- **Type:** interpretation
- **Tier:** 2, a mechanism assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a green dotted line; fit parameters (gap, quasiparticle density) not given
- **References cited for it:** [38], [5]
- **Depends on:** D-01, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24, P-27

### D-04
- **Text (verbatim):** "The existing data and fitted models describe the observed temperature dependence within the resolution of the present measurement series."
- **Location:** Sec. 4, p. 11; Fig. 4, Fig. S3
- **Type:** model
- **Tier:** 1, a statement about fit quality
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b and Fig. S3 curves; no goodness-of-fit
- **References cited for it:** [5], [38], [39], [40]
- **Depends on:** D-01
- **Supplementary material:** partly needed; Fig. S3 was available
- **Checklist items:** P-3, P-11, P-23, P-27

## Group E: Temperature dependence of the dispersive response (50 mK to 2 K)

### E-01
- **Text (verbatim):** "Power-dependent resonator spectroscopy reveals an identifiable dispersive signature up to 2 K, albeit with substantial deterioration near the highest temperature."
- **Location:** Abstract; Sec. 5, p. 12; Fig. 5; Sec. 7
- **Type:** observation
- **Tier:** 2, a new temperature range for this kind of measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 (four temperatures, one map each, different colour scales); no quantitative extraction at 1.6 K or 2 K
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-13, P-18, P-22

### E-02
- **Text (verbatim):** "A resolvable separation between the low-power, qubit-dressed resonance and the high-power, decoupled resonance is observed at 50 mK, 1 K, and 1.6 K."
- **Location:** Sec. 5, p. 12; Fig. 5
- **Type:** observation
- **Tier:** 1, a plain reading of a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-03
- **Text (verbatim):** "The temperature-dependent changes in the high-power decoupled reference resonance are approximately an order of magnitude smaller than those of the low-power dressed resonance."
- **Location:** Sec. 5, p. 13; Fig. 6a,b
- **Type:** observation
- **Tier:** 1, a comparison of two plotted series
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-17, P-18

### E-04
- **Text (verbatim):** "We therefore identify the temperature dependence of the resonator-qubit interaction as the dominant contribution to the observed response in the dressed resonance."
- **Location:** Sec. 5, p. 13
- **Type:** interpretation
- **Tier:** 2, a separation of contributions by comparison with a reference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b; the dressed resonance is measured at −60 dBm and the decoupled reference at 0 dBm
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### E-05
- **Text (verbatim):** "The decoupled Q-factor exhibits a sharp decrease between 1 K and 1.2 K. This behaviour is likely the result of Al bondwires transitioning to their normal state"
- **Location:** Sec. 5, p. 13; Fig. 6a
- **Type:** interpretation
- **Tier:** 1, a hedged ordinary explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a; Al Tc ≈ 1.2 K (p. 2, Table 1)
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-06
- **Text (verbatim):** "the fit provides a good description of the frequency detuning data with an R2 value of 0.991, with a best-fit frequency ffit = 9.3 GHz"
- **Location:** Sec. 5, p. 15; Fig. 6b; Eq. (7)
- **Type:** quantity
- **Tier:** 1, a two-parameter fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b; the fit uses points from 50 mK to ≈ 1.2 K
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-11, P-23

### E-07
- **Text (verbatim):** "The close agreement between the measured points and the best-fit curve indicates that the temperature dependence of the extracted dressed detuning follows the thermal occupation of a bosonic mode."
- **Location:** Sec. 5, p. 15; Fig. 6b
- **Type:** interpretation
- **Tier:** 2, a mechanism inferred from a functional form
- **Headline:** no
- **Evidence offered in the paper:** R² = 0.991 (f_fit free) and 0.985 (f_fit = 5.77 GHz); f_fit = 9.3 GHz "close to the measured qubit transition frequency"
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-21

### E-08
- **Text (verbatim):** "The dressed-resonance frequency shift and inverse quality-factor change exhibit Bose-Einstein-like temperature dependences"
- **Location:** Abstract; Sec. 5, p. 15; Fig. 6b; Sec. 7
- **Type:** observation
- **Tier:** 1, a description of a fit to plotted data
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b; R² = 0.991 (detuning) and 0.976 (inverse Q, with f_fit from the detuning)
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-23

### E-09
- **Text (verbatim):** "The correlated temperature dependences of the resonance detuning and inverse Q-factor are consistent with their interpretation as the dispersive and dissipative components of a common causal response connected by the Kramers-Kronig relations."
- **Location:** Sec. 5, p. 15
- **Type:** interpretation
- **Tier:** 2, a physical interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b (detuning and inverse Q overlay after separate axis scaling)
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18

## Group F: Model and mechanism

### F-01
- **Text (verbatim):** "This dependence can be understood through the third-order occupation-dependent term in the Jaynes-Cummings Hamiltonian"
- **Location:** Introduction, p. 4; Sec. 5, p. 15, Eqs. (8)-(9)
- **Type:** interpretation
- **Tier:** 2, a mechanism assignment for the measured temperature dependence
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (8)-(9) from Ref. [46]; the QuTiP simulation of Fig. 6c (full model only); text on p. 16-17 describing the second-order-only variant
- **References cited for it:** [46], [51]
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25, P-26, P-28

### F-02
- **Text (verbatim):** "the temperature-dependence thus also enters through the Bose-Einstein occupations in the Lindblad operators, resulting in leading-order corrections proportional to nr,j (T )"
- **Location:** Sec. 5, p. 16, Eq. (10)
- **Type:** model
- **Tier:** 1, a standard thermal master equation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (10) and Sec. S3
- **References cited for it:** [47]-[50]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### F-03
- **Text (verbatim):** "consistent with a driven open-system circuit-QED model"
- **Location:** Abstract; Sec. 5, pp. 15-17; Fig. 6c; Sec. 7
- **Type:** comparison
- **Tier:** 2, a model comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6c; Table 3; R² = 0.996 against the simulated detuning; no overlay with the data
- **Depends on:** E-08, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-19, P-28

### F-04
- **Text (verbatim):** "The simulation also replicates the close correspondence between the detuning and the change in inverse Q-factor. The model therefore reproduces the dominant temperature-dependent response of the coupled resonator-qubit system."
- **Location:** Sec. 5, p. 16; Fig. 6b,c
- **Type:** comparison
- **Tier:** 2, a quantitative model comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b and 6c, plotted in separate panels with different right-hand axes
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19, P-28

### F-05
- **Text (verbatim):** "In both cases, the model still produces changes in both resonance detuning and inverse Q-factor with temperature."
- **Location:** Sec. 5, pp. 16-17
- **Type:** model
- **Tier:** 1, a statement about the result of a calculation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no figure or number is given for either variant
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-28

### F-06
- **Text (verbatim):** "The readout power is −60 dBm at the output of the vector network analyser, corresponding to a resonator occupancy of approximately 4–8 photons."
- **Location:** Sec. 5, p. 13; Sec. S3, p. 21
- **Type:** quantity
- **Tier:** 1, a routine calibration number
- **Headline:** no
- **Evidence offered in the paper:** asserted; powers are referenced at the VNA output; the simulation drive is "0.01 photons" (S3)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-26

## Group G: Comparison with an Al reference

### G-01
- **Text (verbatim):** "In contrast, an Al-based reference circuit measured in the same cryostat shows substantial degradation by 500 mK."
- **Location:** Abstract; Sec. 6, p. 17; Fig. 7; Fig. S4
- **Type:** observation
- **Tier:** 1, a plain reading of a map
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7 (four temperatures); Fig. S4 (50 mK characterisation)
- **Supplementary material:** partly needed; Fig. S4 was available
- **Checklist items:** P-6, P-18

### G-02
- **Text (verbatim):** "This behaviour is consistent with the larger superconducting energy gap of the Nb-based electrodes compared with Al."
- **Location:** Sec. 6, p. 18
- **Type:** interpretation
- **Tier:** 2, an attribution of a difference between two devices
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 against Fig. 5; the two devices differ in several ways (Table 2, Fig. S4)
- **Depends on:** G-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13

## Group H: Scope and significance

### H-01
- **Text (verbatim):** "These results establish the persistence of a coupled microwave response at elevated temperature."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, the paper's main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 5, 6
- **Depends on:** E-01, E-08, G-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### H-02
- **Text (verbatim):** "Characterisation of Superconducting Qubits up to 2 K"
- **Location:** Title, p. 1
- **Type:** significance
- **Tier:** 1, a statement of scope
- **Headline:** no, because the abstract states which quantities were measured over which range (time-domain "to 400 mK", spectroscopy "up to 2 K")
- **Evidence offered in the paper:** Figs. 4-6
- **Depends on:** D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### H-03
- **Text (verbatim):** "Our results demonstrate that Nb/Al/AlOx /Al/Nb multilayer transmons can sustain dispersive coupling at temperatures far exceeding those accessible to conventional Al-based devices, thereby positioning them as promising technologies for scalable quantum architectures."
- **Location:** Introduction, p. 4
- **Type:** significance
- **Tier:** 2, a claim of promise
- **Headline:** no
- **Evidence offered in the paper:** Secs. 5, 6
- **Depends on:** E-01, G-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### H-04
- **Text (verbatim):** "Thermal occupation at the present 5.77 GHz resonator and 8.755 GHz qubit frequencies remains substantial at 2 K."
- **Location:** Sec. 7, p. 18
- **Type:** quantity
- **Tier:** 1, a Bose-Einstein occupation
- **Headline:** no
- **Evidence offered in the paper:** asserted (follows from the stated frequencies)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### H-05
- **Text (verbatim):** "Overall, the results in this present study provide a quantitative foundation for the development of higher-temperature and higher-frequency quantum architectures."
- **Location:** Sec. 7, p. 18
- **Type:** significance
- **Tier:** 1, a modest statement of relevance
- **Headline:** no
- **Evidence offered in the paper:** the paper as a whole
- **Depends on:** D-01, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting transmons are conventionally operated…" | A-02, A-03 |
| Abstract 2: "In this study, we fabricate…" | A-01, E-01, H-02 |
| Abstract 3: "Usadel-equation calculations…" | B-01, B-02, B-03 |
| Abstract 4: "At 50 mK, a device with an 8.755 GHz…" | C-01, C-02, C-03 |
| Abstract 5: "Time-domain measurements track…" | D-01, D-02, D-03, D-04 |
| Abstract 6: "Power-dependent resonator spectroscopy reveals…" | E-01, E-02, F-06 |
| Abstract 7: "The dressed-resonance frequency shift…" | E-03, E-04, E-05, E-06, E-07, E-08, E-09, F-01, F-02, F-03, F-04, F-05 |
| Abstract 8: "In contrast, an Al-based reference circuit…" | G-01, G-02 |
| Abstract 9: "These results establish the persistence…" | H-01, H-03, H-05 |
| Sec. 7, 1: "We fabricated Nb/Al/AlOx/Al/Nb multilayer transmons…" | A-01, E-01 |
| Sec. 7, 2: "Usadel-equation simulations with literature-derived…" | B-01, B-02 |
| Sec. 7, 3: "For a 120 nm Nb layer coupled to a 10 nm Al layer…" | B-01 |
| Sec. 7, 4: "At 50 mK, a transmon with a transition frequency…" | C-01, C-02, C-03 |
| Sec. 7, 5: "Existing time-domain measurements trace the reduction…" | D-01, D-02, D-03, D-04 |
| Sec. 7, 6: "Power-dependent resonator spectroscopy reveals…" | E-01, G-01 |
| Sec. 7, 7: "The measured changes in resonance frequency…" | E-08, F-03 |
| Sec. 7, 8: "Thermal occupation at the present 5.77 GHz resonator…" | H-04 |
| Sec. 7, 9: "Realising practical higher-temperature operation…" | H-05 |
| Sec. 7, 10: "Overall, the results in this present study…" | H-05 |
| Introduction, last paragraph: "Crucially, the separation between the low-power…" | E-01, E-02 |
| Introduction, last paragraph: "Our results demonstrate that…" | H-03 |
| Introduction, last paragraph: "Comparing the dressed and decoupled quantities…" | E-03, E-04 |
| Introduction, last paragraph: "QuTiP simulations incorporating these processes reproduce…" | F-03, F-04 |

## Reading list for Phase 4

High-priority references in Phase 1, plus the main outside support for headline and tier-2 claims: [5] (D-02, D-03, A-05), [46] (F-01), [38] (D-03), [22] (A-04, B-03), [23] (A-05), [51] (transmon dispersive shift and the F-01 assessment), [28], [32], [25] (inputs of B-01). The last three are journal papers behind paywalls; Phase 4 tries each and records what could be reached.
