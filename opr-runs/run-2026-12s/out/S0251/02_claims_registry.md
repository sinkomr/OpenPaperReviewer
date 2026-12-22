# Claims registry

## Group A: Samples and structure

### A-01
- **Text (verbatim):** "Figure 1b shows representative transmission electron microscopy images revealing the crystalline and amorphous natures of the SrTiO3 thin films."
- **Location:** Sec. 2.1; Fig. 1b
- **Type:** observation
- **Tier:** 1, routine structural check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "the 8 nm film grown under the amorphous conditions is partially crystalline"
- **Location:** Sec. 2.1
- **Type:** observation
- **Tier:** 1, routine structural check
- **Headline:** no
- **Evidence offered in the paper:** Supplementary S2
- **Supplementary material:** fully needed; not available

### A-03
- **Text (verbatim):** "The energy-dispersive X-ray spectroscopy line profiles reveal the presence of an interlayer (1–2 nm) at the SrTiO3/Si interface, which is assigned to either SiOx or a SrTiSiO silicate"
- **Location:** Sec. 2.1
- **Type:** observation
- **Tier:** 1, common at oxide/Si interfaces
- **Headline:** no
- **Evidence offered in the paper:** Supplementary S2; Fig. 1b
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-11

### A-04
- **Text (verbatim):** "A Pt thickness of 92 nm was used for all samples in the model, consistent with the cross-sectional transmission electron microscopy measurements (Supplementary Information S1)."
- **Location:** Sec. 4.3
- **Type:** method
- **Tier:** 1, routine input
- **Headline:** no
- **Evidence offered in the paper:** Supplementary S1
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2


## Group B: TDTR measurement and fitting

### B-01
- **Text (verbatim):** "For each sample, the Geff values remain nearly constant across different modulation frequencies fEOM. This consistency indicates that the measurements are robust and reliable for these samples."
- **Location:** Sec. 2.2; Fig. 2c,d
- **Type:** interpretation
- **Tier:** 1, standard consistency test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-1, P-9

### B-02
- **Text (verbatim):** "Both parameters remain weakly correlated over the entire delay-time range, except for the 8 nm a-SrTiO3 film at high modulation frequencies (correlation of about −0.8), so they can be determined separately for most samples"
- **Location:** Sec. 4.3
- **Type:** method
- **Tier:** 1, routine fit diagnostic
- **Headline:** no
- **Evidence offered in the paper:** Supplementary S3, S4
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "For the 2 nm thick samples, Geff is comparable between c-SrTiO3 and a-SrTiO3. As the SrTiO3 film thickness increases, Geff decreases in both systems."
- **Location:** Sec. 2.2; Fig. 2c,d
- **Type:** observation
- **Tier:** 1, expected for a resistive film
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c,d
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-04
- **Text (verbatim):** "Because the SrTiO3 film thickness is less than 1/4.24 of the thermal penetration depth in the film (49 nm for c-SrTiO3 and 17 nm for a-SrTiO3), the film and the Pt/SrTiO3 and SrTiO3/Si interfaces were treated together as a single effective interfacial layer"
- **Location:** Sec. 4.3
- **Type:** method
- **Tier:** 1, common TDTR simplification
- **Headline:** no
- **Evidence offered in the paper:** stated criterion
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-10


## Group C: Series model, conductivity and limits

### C-01
- **Text (verbatim):** "the increase in 1/Geff with thickness indicates a contribution of the SrTiO3 layer itself to the thermal boundary resistance"
- **Location:** Sec. 2.3; Fig. 3a
- **Type:** interpretation
- **Tier:** 1, standard reading of a thickness series
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** B-03
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "The Gd=0 of a-SrTiO3 (~150 MW m−2 K−1) is approximately twice as large as that of c-SrTiO3 (~70 MW m−2 K−1)."
- **Location:** Sec. 2.3; Fig. 3b; Conclusions
- **Type:** quantity
- **Tier:** 2, new value in a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** B-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-1, P-11

### C-03
- **Text (verbatim):** "The measured values are comparable to the Gd=0 values reported for Al/oxide/Si structures with atomic-layer-deposited oxide layers16, which are 144.5 (Al2O3), 110.7 (HfO2), and 124.8 (TiO2) MW m−2 K−1."
- **Location:** Sec. 2.3
- **Type:** comparison
- **Tier:** 1, contextual comparison
- **Headline:** no
- **Evidence offered in the paper:** cited values
- **References cited for it:** [16]
- **Depends on:** C-02
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "The enhancement of Gd=0 for the amorphous materials can be attributed to stronger interfacial bonding that improves elastic phonon transmission and increased anharmonicity that promotes inelastic transmission17."
- **Location:** Sec. 2.3
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [17], [11], [18], [19]
- **Depends on:** C-02
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "The thermal conductivity of the c-SrTiO3 films is about 2 W m−1 K−1."
- **Location:** Sec. 2.4; Fig. 3c
- **Type:** quantity
- **Tier:** 2, thin-film value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,c
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-11

### C-06
- **Text (verbatim):** "This value is much smaller than the bulk value of ~11.5 W m−1 K−1 and can be explained by phonon boundary scattering20."
- **Location:** Sec. 2.4; Abstract
- **Type:** interpretation
- **Tier:** 1, established size effect
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [20]
- **Depends on:** C-05
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "Interestingly, the thermal conductivity of the a-SrTiO3 thin film is determined to be as low as ~0.26 W m−1 K−1"
- **Location:** Sec. 2.4; Fig. 3c; Conclusions
- **Type:** quantity
- **Tier:** 3, exceptionally low value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,c
- **Depends on:** B-03, A-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-1, P-4, P-11

### C-08
- **Text (verbatim):** "which is among the lowest reported for typical amorphous materials including a-GeTe (0.20 W m−1 K−1) and a-Sb2Te3 (0.23 W m−1 K−1)21,22"
- **Location:** Sec. 2.4
- **Type:** comparison
- **Tier:** 2, ranking claim
- **Headline:** no
- **Evidence offered in the paper:** cited values
- **References cited for it:** [21], [22]
- **Depends on:** C-07
- **Supplementary material:** not needed

### C-09
- **Text (verbatim):** "This assumption is supported by the nearly linear thickness dependence of the thermal resistance of a-SrTiO3 and by similar linear behavior reported for amorphous Si and Ge films"
- **Location:** Sec. 2.4
- **Type:** method
- **Tier:** 2, premise of the limit comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; citation
- **References cited for it:** [23]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-10
- **Text (verbatim):** "With these inputs, we obtain κmin = 0.94 W m−1 K−1."
- **Location:** Sec. 2.4
- **Type:** model
- **Tier:** 1, textbook model
- **Headline:** no
- **Evidence offered in the paper:** equation; inputs in S5
- **References cited for it:** [11], [12], [24], [25]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-12

### C-11
- **Text (verbatim):** "Using the same n and sound velocities as for κmin (Supplementary Information S5), we obtain κdiff = 0.59 W m−1 K−1 at 300 K."
- **Location:** Sec. 2.4
- **Type:** model
- **Tier:** 1, published model
- **Headline:** no
- **Evidence offered in the paper:** equation; S5
- **References cited for it:** [3]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-12

### C-12
- **Text (verbatim):** "amorphous SrTiO3 has an ultralow effective thermal conductivity of 0.26 W m−1 K−1, below both the Cahill–Watson–Pohl minimum thermal conductivity and the diffuson limit of Agne et al."
- **Location:** Conclusions
- **Type:** comparison
- **Tier:** 3, below accepted benchmarks
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; model estimates
- **References cited for it:** [3], [12]
- **Depends on:** C-07, C-10, C-11
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-12

### C-13
- **Text (verbatim):** "We observe ultralow thermal conductivity of a-SrTiO3 thin films, with effective values for the 2 and 4 nm films below the diffuson limit of Agne et al.3 and the Cahill–Watson–Pohl minimum thermal conductivity12."
- **Location:** Sec. 1
- **Type:** comparison
- **Tier:** 3, below accepted benchmarks
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d implied
- **References cited for it:** [3], [12]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6

### C-14
- **Text (verbatim):** "This observation indicates that structural disorder and nanoscale confinement strongly suppress heat transport in ultrathin a-SrTiO3, making phonon propagation highly inefficient."
- **Location:** Sec. 1
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-07, C-13
- **Supplementary material:** not needed

### C-15
- **Text (verbatim):** "lies at the upper end of the ratios obtained from X-ray reflectivity measurements on amorphous SrTiO3 films (3.70–3.85 g cm−3 versus 5.13 g cm−3 for single crystals)24"
- **Location:** Sec. 2.4
- **Type:** citation
- **Tier:** 1, input value
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-16
- **Text (verbatim):** "Several other amorphous materials, such as Si, Ge, SiO2, GeTe, and Sb2Te3, exhibit thermal conductivities higher than or comparable to their respective κmin or κdiff values (Supplementary Table S2)."
- **Location:** Sec. 2.4
- **Type:** comparison
- **Tier:** 1, survey statement
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Supplementary material:** fully needed; not available

### C-17
- **Text (verbatim):** "anomalously low thermal conductivity falling below the Cahill–Watson–Pohl minimum value has been reported for amorphous silicon subject to phase engineering through rapid compression and decompression26"
- **Location:** Sec. 2.4
- **Type:** citation
- **Tier:** 1, attributed result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [26]
- **Supplementary material:** not needed

### C-18
- **Text (verbatim):** "Changes in the structural network and reduced packing density in a-SrTiO3 may contribute to the exceptionally low thermal conductivity through enhanced anharmonic vibrations and vibrational scattering."
- **Location:** Abstract; Sec. 2.4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** analogy and citations
- **References cited for it:** [11], [26], [27], [28]
- **Depends on:** C-07
- **Supplementary material:** not needed


## Group D: Apparent conductivity of Si

### D-01
- **Text (verbatim):** "This value remains independent of fEOM except for the 8 nm a-SrTiO3 film, for which κapp decreases by about 30% as fEOM increases."
- **Location:** Sec. 2.5; Fig. 4a,b
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-02
- **Text (verbatim):** "All samples show average values lower than the bulk thermal conductivity of Si"
- **Location:** Sec. 2.5; Fig. 4a,b
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "Interestingly, the apparent thermal conductivity of the Si substrate varies with the crystallinity and thickness of the overlying SrTiO3 layer."
- **Location:** Abstract; Sec. 2.5
- **Type:** observation
- **Tier:** 2, new observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** B-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-1, P-3, P-7, P-9

### D-04
- **Text (verbatim):** "Because the same Si substrate was used for all samples, these variations suggest that the extracted κapp reflects not only the thermal properties of Si but also the influence of the overlying film and interfaces."
- **Location:** Sec. 2.5
- **Type:** interpretation
- **Tier:** 2, interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### D-05
- **Text (verbatim):** "Importantly, our results indicate that the effective thermal boundary conductance Geff is not a primary factor affecting the variation of κapp."
- **Location:** Sec. 2.5; Abstract; Conclusions
- **Type:** interpretation
- **Tier:** 2, negative correlation claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-7

### D-06
- **Text (verbatim):** "A similar lack of correlation is found for Pt and Pd transducers and for Au transducers on Ti layers of varying thickness, for which κapp changes independently of Geff."
- **Location:** Sec. 2.5; Fig. 4c
- **Type:** citation
- **Tier:** 1, attributed data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [29]
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "This variation does not correlate directly with the effective thermal boundary conductance and may instead be related to the spectral phonon transmission from Pt into Si, which depends on the interfacial characteristics."
- **Location:** Abstract; Sec. 2.5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d schematic; citations
- **References cited for it:** [30], [31], [32]
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed

### D-08
- **Text (verbatim):** "This behavior suggests that the SrTiO3 layer modifies the spectral heat transmission into Si, highlighting the importance of both intrinsic film properties and interfacial spectral characteristics"
- **Location:** Conclusions
- **Type:** interpretation
- **Tier:** 3, new mechanism asserted
- **Headline:** yes
- **Evidence offered in the paper:** none beyond Sec. 2.5
- **Depends on:** D-07
- **Supplementary material:** not needed

### D-09
- **Text (verbatim):** "our calculations based on the phonon Boltzmann transport equation show that an increase in the transmission of low-frequency phonons with long mean free paths leads to a higher predicted κapp, which can even exceed the bulk value32"
- **Location:** Sec. 2.5
- **Type:** citation
- **Tier:** 1, attributed result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [32]
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "The lowest average κapp of Si accompanied by its strong fEOM dependence for the 8 nm a-SrTiO3 film can be related to the pronounced effect on the phonon spectrum via localized modes31"
- **Location:** Sec. 2.5
- **Type:** interpretation
- **Tier:** 3, specific new mechanism
- **Headline:** no
- **Evidence offered in the paper:** none
- **References cited for it:** [31]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-9


## Group E: Significance

### E-01
- **Text (verbatim):** "the heat transport mechanisms of amorphous SrTiO3 remain poorly understood"
- **Location:** Abstract; Sec. 1
- **Type:** significance
- **Tier:** 1, gap statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The ultralow thermal conductivity of a-SrTiO3 may concentrate Joule heating within the film, which is relevant to the thermal design of Si-compatible devices such as a-SrTiO3 resistive-switching memories10."
- **Location:** Sec. 3
- **Type:** significance
- **Tier:** 1, hedged implication
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [10]
- **Depends on:** C-07
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "These results suggest that understanding nanoscale thermal transport in amorphous materials and multilayer heterostructures requires consideration of not only phonon scattering within interfacial films but also the spectral characteristics of phonons transmitted across interfaces."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, general implication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-07
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Amorphous solids exhibit unique…" | background, no checkable result of this paper |
| Abstract 2: "Although strontium titanate…" | E-01 |
| Abstract 3: "We employ time-domain…" | B-03, B-04 |
| Abstract 4: "For c-SrTiO3, the thermal conductivity…" | C-05, C-06 |
| Abstract 5: "Changes in the structural network…" | C-18 |
| Abstract 6: "Interestingly, the apparent…" | D-03 |
| Abstract 7: "This variation does not correlate…" | D-05, D-07 |
| Abstract 8: "These results suggest…" | E-03 |
| Conclusions 1: "In summary, we investigated…" | B-03 |
| Conclusions 2: "By analyzing the effective…" | C-02, C-07, C-12 |
| Conclusions 3: "The ultralow thermal conductivity…" | E-02 |
| Conclusions 4: "In addition, the apparent…" | D-03, D-05 |
| Conclusions 5: "This behavior suggests…" | D-08 |

## Reading list

Refs. 3, 11, 16, 17, 20, 21, 22, 24, 26, 29, 30, 31, 32 (and 15, 25 where reachable).
