# Phase 2: Claims registry

## Group A: Concept and detector design

### A-01
- **Text (verbatim):** "Here we introduce a cryogenic HPGe detector architecture that achieves single electron-hole pair sensitivity by calorimetrically measuring ionization at temperatures near 20 mK."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3, 5
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-13, P-21

### A-02
- **Text (verbatim):** "Owing to the point-contact geometry, most of the athermal phonon energy is deposited within approximately 1 mm of the TES"
- **Location:** Sec. II, p. 2; Fig. 1(c)
- **Type:** model
- **Tier:** 1, routine method or consistency statement
- **Headline:** yes
- **Evidence offered in the paper:** COMSOL simulation, Fig. 1(c)
- **References cited for it:** [35]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### A-03
- **Text (verbatim):** "This localization enables scaling of the Ge absorber to larger volumes while preserving the TES signal amplitude."
- **Location:** Sec. II, p. 2; also Sec. VI (kilogram-scale)
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c) simulation only
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-20

### A-04
- **Text (verbatim):** "the point-contact geometry efficiently concentrates a substantial fraction of the energy released during charge drift onto a millimeter-scale TES layer, enhancing its sensitivity by more than two orders of magnitude."
- **Location:** Sec. VI, p. 8
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### A-05
- **Text (verbatim):** "The measured TES time response of approximately 10 µs supports counting rates up to ∼10 kHz when readout of the additional NTD-Ge thermal-phonon sensor is not required."
- **Location:** Sec. VI, p. 8
- **Type:** method
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d); App. C
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-06
- **Text (verbatim):** "enabling eV-scale sensitivity ultimately set by the semiconductor band gap."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; Sec. III
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Single-electron sensitivity and resolution

### B-01
- **Text (verbatim):** "With this architecture, we demonstrate single e-h pair sensitivity in a 40-g Ge crystal"
- **Location:** Sec. I, p. 2; Sec. VI
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-21

### B-02
- **Text (verbatim):** "the first demonstration of an HPGe detector achieving single e-h pair sensitivity with a baseline resolution below 0.1 e-h pairs (rms)."
- **Location:** Sec. III, p. 4 (resolution part)
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; Eq. (2)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11

### B-03
- **Text (verbatim):** "To our knowledge, this represents the first demonstration of an HPGe detector achieving single e-h pair sensitivity"
- **Location:** Sec. III, p. 4
- **Type:** significance
- **Tier:** 3, priority or benchmark-level statement
- **Headline:** yes
- **Evidence offered in the paper:** asserted; literature context in Intro
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-04
- **Text (verbatim):** "No excess noise is observed as the NTL voltage increases from 0 to 90 V, leading to a monotonic improvement in signal-to-noise ratio and a baseline resolution of 0.06 e-h pairs at 90 V."
- **Location:** Sec. III, p. 4
- **Type:** observation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-05
- **Text (verbatim):** "For bias voltages VNTL ≳ 50 V, the Gaussian component of the e-h peaks exhibits an rms width that depends only on the phonon energy transmitted to the TES, ETES , and is well described by"
- **Location:** Sec. III, p. 4, Eqs. (1)-(2)
- **Type:** quantity
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1), (2); no fit plot
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### B-06
- **Text (verbatim):** "with individual e-h peaks no longer resolvable above approximately 20 e-h pairs in the present device."
- **Location:** Sec. III, p. 4
- **Type:** observation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** extrapolation; Figs. 2, 3
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-07
- **Text (verbatim):** "We attribute the observed peak asymmetry primarily to the reduced sensitivity of the TES to events in which charge is collected on the bonding pads rather than directly on the TES."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; 'see Appendix A'
- **References cited for it:** [39], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### B-08
- **Text (verbatim):** "the fraction of events populating the low-energy tail remains essentially unchanged."
- **Location:** Sec. III, p. 4
- **Type:** observation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-19

### B-09
- **Text (verbatim):** "The 160 eV M-shell line has an rms energy resolution of (8.5 ± 1.7) eV, consistent with statistical fluctuations in e-h pair creation corresponding to a Fano factor of 0.15 ± 0.07"
- **Location:** Sec. III, p. 4
- **Type:** quantity
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **References cited for it:** [12], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-10
- **Text (verbatim):** "The rms resolutions of the 1.30 keV and 10.37 keV lines are approximately 120 eV and 1.1 keV, respectively, substantially exceeding the Fano limit."
- **Location:** Sec. III, p. 4
- **Type:** quantity
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(a), 4
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Low-energy background

### C-01
- **Text (verbatim):** "This low-energy background, on the order of 500 Hz, shows no dependence on the applied Ge bias for VNTL ≲ 70 V"
- **Location:** Sec. IV, p. 5
- **Type:** observation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18

### C-02
- **Text (verbatim):** "is primarily attributed to far-infrared photons producing single-charge excitations in the Ge absorber"
- **Location:** Sec. IV, p. 5; Sec. VI
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** analogy with Si; bias independence
- **References cited for it:** [17], [41]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### C-03
- **Text (verbatim):** "Additional detector-intrinsic background contributions become apparent at NTL voltages ≳ 70 V. These include electric-field-assisted tunnel ionization of Ge impurities [42], as well as charge injection associated with leakage currents"
- **Location:** Sec. IV, p. 5
- **Type:** interpretation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [42]
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Background discrimination

### D-01
- **Text (verbatim):** "Beyond single-charge detection, the device rejects the low-energy excess background that limits existing cryogenic low-threshold technologies"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 3, priority or benchmark-level statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Sec. V
- **References cited for it:** [28]-[30]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-22, P-23

### D-02
- **Text (verbatim):** "At an NTL bias of 70 V, phonon amplification during charge drift provides sufficient gain to reject the low-energy excess down to approximately 120 eVee ."
- **Location:** Sec. V, p. 6
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-22

### D-03
- **Text (verbatim):** "an intermediate population between the electron-recoil and non-ionizing bands, attributed to charge trapping."
- **Location:** Fig. 4 caption; Sec. V
- **Type:** interpretation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Fig. 7(a)
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-04
- **Text (verbatim):** "Achieving robust separation between charge-injection and electron-recoil events, however, would require sub-eV phonon-sensor resolution"
- **Location:** Sec. V, p. 7
- **Type:** model
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (C3)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-05
- **Text (verbatim):** "establishing a pathway towards discrimination between electron- and nuclear-recoil events below 100 eV."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Sec. V; no nuclear-recoil data
- **References cited for it:** [30], [43]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### D-06
- **Text (verbatim):** "Achieving single e-h sensitivity together with effective background discrimination represents a significant advance for sub-100-eV spectroscopy"
- **Location:** Sec. VI, p. 8
- **Type:** significance
- **Tier:** 3, priority or benchmark-level statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 4
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### D-07
- **Text (verbatim):** "this enables simultaneous reconstruction of the recoil energy and ionization yield, allowing efficient separation of distinct event populations."
- **Location:** Sec. VI, p. 8
- **Type:** method
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; App. C
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-22

## Group E: Calibration and operation

### E-01
- **Text (verbatim):** "We find εR ≈ 0.2 for events occurring within 1 mm of the TES"
- **Location:** App. D, p. 12; Fig. 6
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (rank-ordering of K events)
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19, P-20

### E-02
- **Text (verbatim):** "These values enable the TES to reach a 5σ single e-h threshold for Ge biases above approximately 20 V."
- **Location:** App. D, p. 12
- **Type:** quantity
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** eps_NTL 0.095 (15 V) to 0.08 (90 V); Eq. (1)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

### E-03
- **Text (verbatim):** "The observed decrease of εNTL with bias is attributed to charge accumulation beneath the SU-8 sub-layer of the field-shaping electrode"
- **Location:** App. D, p. 12
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-04
- **Text (verbatim):** "the recoil-energy contribution to the TES signal is significantly smaller than the NTL component for ionizing events and can generally be neglected."
- **Location:** App. D, p. 12
- **Type:** model
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (D1)-(D2); Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-05
- **Text (verbatim):** "Despite the progressive degradation of the 71 Ge X-ray emission lines, the positions of the single e-h laser peaks remain stable throughout the run."
- **Location:** App. E, p. 13; Fig. 7
- **Type:** observation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group F: Context and outlook

### F-01
- **Text (verbatim):** "their performance at very low energies has long been limited by electronic noise, restricting detection thresholds to above approximately 30 electron-hole pairs (∼100 eV)."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Introduction
- **References cited for it:** [13]-[16]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "These advances open a route towards next-generation detectors for direct dark matter searches, coherent elastic neutrino-nucleus scattering, and nuclear reactor monitoring for non-proliferation applications."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** outlook
- **Depends on:** A-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "Ge detectors with crystal mass similar to our device have demonstrated phonon-energy resolutions more than an order of magnitude better using NTD-Ge thermistors [18]"
- **Location:** Sec. V, p. 6
- **Type:** citation
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-22

### F-04
- **Text (verbatim):** "Only a handful of experiments have measured the Ge ionization efficiency for nuclear recoils below 1 keV, and no data exist below 250 eV [44]."
- **Location:** Sec. VI, p. 8
- **Type:** citation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-23

### F-05
- **Text (verbatim):** "the detector design presented here is expected to yield similarly outstanding performance when implemented in high-purity silicon crystals."
- **Location:** Sec. VI, p. 8
- **Type:** significance
- **Tier:** 1, routine method or consistency statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "High-purity germanium (HPGe) detectors are among..." | F-01 (background sentence) |
| Abstract 2: "Although they operate close to..." | F-01 |
| Abstract 3: "Here we introduce..." | A-01 |
| Abstract 4: "The device integrates..." | A-02, A-06 |
| Abstract 5: "Beyond single-charge detection..." | D-01, D-05 |
| Abstract 6: "These advances open a route..." | F-02 |
| Sec. VI: "We have developed... two key advances" | A-01, A-02 |
| Sec. VI: "First, the point-contact geometry..." | A-04 |
| Sec. VI: "This enables single e-h pair ionization detection..." | B-01, A-03 |
| Sec. VI: "Second, this technology provides..." | D-01, D-05 |
| Sec. VI: "This capability relies... / Because the TES response..." | D-07, E-04 |
| Sec. VI: "Combined with an independent calorimetric sensor..." | D-07 |
| Sec. VI: "Achieving single e-h sensitivity..." | D-06 |
| Sec. VI: "The measured TES time response... / Although slower..." | A-05 |
| Sec. VI: "Fast monitoring of single-carrier drift...; temporal resolution... 500 Hz" | C-01, C-02 (the monitoring of drift, trapping and ionization processes is an outlook statement, not separately judged) |
| Sec. VI: "Further improvements in thermal-phonon sensor...; no data exist below 250 eV" | D-05, F-04 |
| Sec. VI: "Finally, the detector design... silicon" | F-05 |

## Reading list

[18] EDELWEISS 2020; [28] EXCESS workshop report; [29] Baxter et al. review; [17], [41] single-charge Si work; [30], [43] resolution benchmarks; [44] quenching review; [26] HVeV underground. Added by this review: SELENDIS and CRYOSEL Ge detectors (for B-03).
