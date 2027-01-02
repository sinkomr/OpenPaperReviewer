# Phase 2: Claims registry

## Group A: Devices, fitting and extracted parameters

### A-01
- **Text (verbatim):** "Both as-purchased films consist of a 200-nm Au/210-nm YBCO/10-nm CeO2/r-plane sapphire stack and have Tc ≈ 87 K and residual resistivity ratios ∼ 3."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, vendor film specification
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (commercial films)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-02
- **Text (verbatim):** "Here Qc is a complex number to account for the impedance mismatch to prevent overestimating the extracted Qi [25]."
- **Location:** Sec. II, p. 3
- **Type:** method
- **Tier:** 1, standard fit practice
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1; Fig. 1(b,c)
- **References cited for it:** [25], [26]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-03
- **Text (verbatim):** "The extracted zero-temperature penetration depths are λab(0) = 232±6 nm for chip 1 and λab(0) = 160 ± 9 nm for chip 2."
- **Location:** Sec. III, p. 4; Fig. A1
- **Type:** quantity
- **Tier:** 2, derived through simulation and a fitted model
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1; App. A
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### A-04
- **Text (verbatim):** "despite the different geometries, our approach is able to find a global λab (0) across each chip"
- **Location:** App. A, p. 6
- **Type:** observation
- **Tier:** 1, internal consistency check
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-05
- **Text (verbatim):** "which is dominated by the growth method of the respective film."
- **Location:** App. A, p. 6
- **Type:** interpretation
- **Tier:** 2, causal attribution from two chips
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

## Group B: Loss level, power dependence and low-temperature trends

### B-01
- **Text (verbatim):** "The resonators exhibit internal quality factors Qi in the range of 4×103to 104at 70 mK"
- **Location:** Abstract; Sec. II
- **Type:** quantity
- **Tier:** 2, measured device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); Table A1
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### B-02
- **Text (verbatim):** "which increase to a maximum of approximately 8 × 103to 1.2 × 104 near 6 K."
- **Location:** Abstract; Sec. II, p. 3
- **Type:** quantity
- **Tier:** 2, measured device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); Table A1
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-03
- **Text (verbatim):** "consistent with devices fabricated with similar films [19, 21, 22]."
- **Location:** Sec. II, p. 3
- **Type:** comparison
- **Tier:** 1, routine comparison
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [19], [21], [22]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-04
- **Text (verbatim):** "the loss exhibits no observable microwave-power dependence."
- **Location:** Abstract; Sec. II; Fig. 2(a)
- **Type:** observation
- **Tier:** 2, central evidence against TLS
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-14

### B-05
- **Text (verbatim):** "This indicates that the microwave loss of YBCO samples are likely not dominated by TLS loss in spite of a 10 nm thick CeO2 buffer layer."
- **Location:** Sec. II, p. 3
- **Type:** interpretation
- **Tier:** 2, inference from power data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### B-06
- **Text (verbatim):** "At low temperatures, both Qi and the fractional shift of the resonance frequency ∆fr/fr increases with temperature"
- **Location:** Abstract; Figs. 2(b,c)
- **Type:** observation
- **Tier:** 1, directly plotted
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2(b), 2(c), 3(b), 4(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-07
- **Text (verbatim):** "neither response saturates on the temperature scale set by the resonator frequency"
- **Location:** Abstract; Figs. 3(b), 4(b)
- **Type:** observation
- **Tier:** 2, bears on the TLS interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3(b), 4(b)
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Frequency shift versus temperature

### C-01
- **Text (verbatim):** "it fails to reproduce the low-T features."
- **Location:** Sec. III, p. 4; Fig. 3(b)
- **Type:** model
- **Tier:** 2, model comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-15

### C-02
- **Text (verbatim):** "For a TLS bath large enough to produce the observed upturn, the accompanying minimum near 100 mK would be clearly resolved in our data."
- **Location:** Sec. III, p. 4
- **Type:** model
- **Tier:** 1, follows from Eq. 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2; Fig. 3(b)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-03
- **Text (verbatim):** "their low-temperature trend extends considerably beyond the temperature scale of hfr/kB expected from a TLS bath."
- **Location:** Sec. VI, p. 5 (also Sec. I)
- **Type:** interpretation
- **Tier:** 2, argument against the standard model
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2
- **References cited for it:** [8], [11]
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-04
- **Text (verbatim):** "We show that low-temperature frequency upturn may be better described by an additional paramagnetic response"
- **Location:** Abstract; Sec. III; Fig. 3
- **Type:** model
- **Tier:** 2, main fitting result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; Table A1
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### C-05
- **Text (verbatim):** "The fits yield β = 2.07 ± 0.06 for chip 1 and β = 2.26 ± 0.04 for chip 2"
- **Location:** Sec. III, p. 4; Table A1
- **Type:** quantity
- **Tier:** 1, within expectations
- **Headline:** no
- **Evidence offered in the paper:** Table A1
- **References cited for it:** [13], [18], [19]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group D: Origin of the frequency upturn

### D-01
- **Text (verbatim):** "We show that the low temperature ∆fr/fr is consistent with a paramagnetic response from dilute magnetic moments or Andreev bound states in the YBCO film [14, 16]"
- **Location:** Sec. VI, p. 5; Abstract
- **Type:** interpretation
- **Tier:** 2, main physical interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 6, Fig. 3, Table A1
- **References cited for it:** [14], [16]
- **Depends on:** C-04, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### D-02
- **Text (verbatim):** "regard the paramagnetic fit as phenomenologically consistent with contributions from either localized magnetic moments"
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Eq. 6, Table A1
- **References cited for it:** [14], [15]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "We therefore do not introduce a separate Andreev bound state fit and instead regard the paramagnetic fit as phenomenologically consistent with contributions from either localized magnetic moments or surface Andreev bound states."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** none specific
- **References cited for it:** [16], [17], [35]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-04
- **Text (verbatim):** "which cancels out the µr dependence."
- **Location:** Sec. V, p. 5
- **Type:** model
- **Tier:** 1, algebra from Eq. 6
- **Headline:** no
- **Evidence offered in the paper:** Eq. 6
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-05
- **Text (verbatim):** "the microwave drive used in the present measurements is many orders of magnitude weaker than the power scale reported to suppress the Andreev bound state response [14, 35]."
- **Location:** Sec. V, p. 5
- **Type:** citation
- **Tier:** 1, supporting remark
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [14], [35]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-06
- **Text (verbatim):** "substitution of nonmagnetic ions such as lithium and zinc on Cu sites can induce local magnetic moments that are detectable by nuclear magnetic resonance [15, 32–34]."
- **Location:** Sec. III, p. 4
- **Type:** citation
- **Tier:** 1, established result
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [15], [32], [33], [34]
- **Supplementary material:** not needed

## Group E: Loss versus temperature and quasiparticle analysis

### E-01
- **Text (verbatim):** "the resulting Qi fit increases and then begins to saturate within the temperature scale of hfr/kB, while the measured Qi continues to increase until ∼ 6 K."
- **Location:** Sec. IV, p. 5; Fig. 4(b)
- **Type:** model
- **Tier:** 2, argument against TLS loss
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-02
- **Text (verbatim):** "the low-temperature loss follows an approximately logarithmic temperature dependence"
- **Location:** Abstract; Sec. IV; Table A1
- **Type:** observation
- **Tier:** 2, main empirical result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(b); Table A1
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### E-03
- **Text (verbatim):** "Temperature dependence of Qi of a representative resonator at low temperature fitted to Eq. 10 and 11."
- **Location:** Fig. 4(b) caption
- **Type:** method
- **Tier:** 1, figure labelling with content
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-04
- **Text (verbatim):** "σ1 falls in the range of 106 S/m and increases with temperature, consistent with previous observations [18, 27, 36]."
- **Location:** Sec. IV, p. 4; Fig. 4(a)
- **Type:** quantity
- **Tier:** 2, derived under an assumption
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **References cited for it:** [18], [27], [36]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### E-05
- **Text (verbatim):** "previous studies have reported τ in the range of 1 ps for YBCO [18, 36]. This results in ωτ ≪ 1"
- **Location:** Sec. IV, p. 5
- **Type:** citation
- **Tier:** 1, number used in an argument
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [18], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-06
- **Text (verbatim):** "Kondo scattering [37], which has been observed in cuprates with heavy impurities [38–40]."
- **Location:** Sec. IV, p. 5
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [38], [39], [40]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "We therefore conclude that Kondo scattering is likely not responsible for the observed logarithmic trend."
- **Location:** Sec. IV, p. 5
- **Type:** interpretation
- **Tier:** 2, exclusion of a mechanism
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 7, 8
- **References cited for it:** [37]
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-08
- **Text (verbatim):** "is not captured by existing models of either TLS loss or quasiparticle dissipation in d-wave superconductors."
- **Location:** Sec. I, p. 1
- **Type:** comparison
- **Tier:** 2, exclusion claim; judged for the quasiparticle part
- **Headline:** no
- **Evidence offered in the paper:** argument in Sec. IV
- **References cited for it:** [13], [27]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### E-09
- **Text (verbatim):** "it is plausible that it is related to the same low-temperature degrees of freedom responsible for the paramagnetic frequency shift."
- **Location:** Sec. V, p. 5
- **Type:** interpretation
- **Tier:** 2, speculative link
- **Headline:** no
- **Evidence offered in the paper:** similar temperature range
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group F: High-temperature behaviour and overall conclusions

### F-01
- **Text (verbatim):** "Although the model describes the high-T behavior well"
- **Location:** Sec. III, p. 4; Fig. 3(a)
- **Type:** model
- **Tier:** 1, expected behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **References cited for it:** [13], [18], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-02
- **Text (verbatim):** "The high temperature response is consistent with the temperature dependence of λab and τ expected from d-wave superconductors [13, 18, 27]."
- **Location:** Sec. VI, p. 5 (also Sec. I); judged for τ
- **Type:** interpretation
- **Tier:** 2, conclusion statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **References cited for it:** [13], [18], [27]
- **Depends on:** F-01, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-10

### F-03
- **Text (verbatim):** "the resonators reach maximum internal quality factors of approximately 7 × 103to 1.7 × 104 near 6 to 8 K."
- **Location:** Sec. V, p. 5
- **Type:** quantity
- **Tier:** 2, device performance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c); Table A1
- **Supplementary material:** not needed
- **Checklist items:** P-3

### F-04
- **Text (verbatim):** "These measurements establish the millikelvin performance of patterned YBCO resonators"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, scope of the result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2; Table A1
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

### F-05
- **Text (verbatim):** "their low-temperature response cannot be understood within the conventional TLS framework alone."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2(a), 3, 4(b)
- **Depends on:** B-04, C-01, C-02, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-06
- **Text (verbatim):** "microwave response from unconventional superconducting films may mimic signatures commonly associated with TLS."
- **Location:** Sec. VI, p. 5
- **Type:** significance
- **Tier:** 1, hedged implication
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2 to 4
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the microwave response..." | A-01 (devices), F-04 |
| Abstract 2: "The resonators exhibit internal quality factors..." | B-01, B-02 |
| Abstract 3: "At low temperatures, both Qi..." | B-06 |
| Abstract 4: "However, neither response saturates..." | B-07, B-04 |
| Abstract 5: "We show that low-temperature frequency upturn..." | C-04, D-01, E-02 |
| Abstract 6: "These measurements establish..." | F-04, F-05 |
| Conclusion 1: "In summary, we characterize..." | A-01, F-04 |
| Conclusion 2: "The high temperature response is consistent..." | F-01, F-02 |
| Conclusion 3: "Although both Qi and ∆fr/fr..." | B-06, C-03, E-01 |
| Conclusion 4: "We show that the low temperature ∆fr/fr..." | D-01, D-02, D-03, E-02 |
| Conclusion 5: "Our work reveals an unresolved..." | E-02, E-08, F-06 |

## Reading list for Phase 4

[8], [14], [16], [18], [19], [35], [36] (high priority in Phase 1); [21], [22] (comparison in B-03); [26] (fit model). [38]-[40] read in part for E-06.
