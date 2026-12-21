# Phase 2: Claims registry

44 claims in seven groups. Headline claims are marked; the headline list of `00_extraction.md` maps as H-1 → D-01; H-2 → C-03, C-04; H-3 → D-07; H-4 → E-01, E-04; H-5 → E-07 (resonance fields; the linewidth clause is E-08, not headline, see its entry); H-6 → E-09; H-7 → F-01; H-8 → E-12; H-9 → D-08; H-10 → F-06; H-11 → B-01, B-02 (not headline in the registry: TC is context, not a conclusion); H-12 → G-01.

## Group A: Sample and imported material facts

### A-01
- **Text (verbatim):** "The crystals investigated in the present work were taken from the same growth batch as those characterized in Ref. [15], where the Co concentration was determined by energy-dispersive X-ray spectroscopy (EDS); the crystals used for the FMR measurements correspond to a Co substitution level of approximately 28%."
- **Location:** Experimental Details, p. 5
- **Type:** method
- **Tier:** 1, standard sample description
- **Headline:** no
- **Evidence offered in the paper:** reference to EDS in [15]; no measurement on the crystal used
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-27, P-28

### A-02
- **Text (verbatim):** "Cobalt (Co) preferentially occupies Fe1 sites"
- **Location:** Introduction, p. 3 (also p. 8 "preferentially substituted by Co [15]")
- **Type:** citation
- **Tier:** 1, imported literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [15]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "and has been reported to stabilize a rhombohedral structure with ABC stacking, thereby modifying local magnetic environments and magnetic anisotropy [15]."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, imported literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-04
- **Text (verbatim):** "For a Co concentration of x ≈ 0.28, the magnetic easy axis changes from out-of-plane in the parent compound to in-plane, while the Curie temperature is enhanced and the ferromagnetic order is maintained above room temperature [15]."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [15]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "the low-temperature magnetic anomaly observed near 120 K in pristine F5GT is suppressed at this Co concentration"
- **Location:** Introduction, p. 3; repeated p. 10
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [15]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "The absence of a corresponding anomaly in static magnetization suggests that the magnetic behavior differs substantially from that of the parent compound [16]."
- **Location:** Introduction, p. 3 (and "Co-doped ... provides a route to stabilizing an easy-plane ferromagnetic state with an enhanced ordering temperature [16]", p. 3)
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [16]
- **Supplementary material:** not needed

## Group B: Static magnetization

### B-01
- **Text (verbatim):** "The minimum of dM/dT evaluates the Curie temperature (TC ) = 335 K."
- **Location:** Results, p. 6; Fig. 1(b)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b), Fig. S1(a)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-25, P-26

### B-02
- **Text (verbatim):** "This is higher than the 310 K reported for undoped F5GT [6], consistent with the enhancement of TC by Co substitution [15, 18]."
- **Location:** Results, p. 6
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** B-01 and citations
- **References cited for it:** [6], [15], [18]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-34

## Group C: Room-temperature FMR and parameters

### C-01
- **Text (verbatim):** "A single resonance is observed throughout this range, with the resonance field (Hr ) shifting systematically to higher values with increasing frequency."
- **Location:** Results, p. 7; Fig. 2(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "The frequency (f) dependence of Hr is well described by the in-plane Kittel relation [23, 24]"
- **Location:** Results, p. 8; Fig. 2(c); Eq. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)
- **References cited for it:** [23], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-32

### C-03
- **Text (verbatim):** "gef f = 2.45 ± 0.03 and 4πMef f = 3515 ± 335 Oe."
- **Location:** Results, p. 8; Fig. 2(c); abstract ("effective g factor of approximately 2.45")
- **Type:** quantity
- **Tier:** 2, new material parameter from a standard analysis
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c), Eq. 3
- **References cited for it:** [25]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-22, P-33

### C-04
- **Text (verbatim):** "A linear fit of ∆H versus f [Eq. 4] gives a Gilbert damping parameter α = 0.15 and inhomogeneous linewidth broadening ∆H0 = 63 Oe"
- **Location:** Results, p. 8; Fig. 2(d); abstract ("effective Gilbert damping parameter of approximately 0.15 near room temperature")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d), Eq. 4
- **References cited for it:** [22]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21, P-23

### C-05
- **Text (verbatim):** "The value gef f = 2.45 lies well above both the free-electron value (2.0023) and the typical value of gef f ≈ 2.1 for 3d metals [25], suggesting a sizable orbital contribution to the magnetic moment mediated by spin orbit coupling [26]."
- **Location:** Results, p. 8; also p. 14 ("which is expected for a metallic Fe/Co-Te system ... [29]")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** C-03 and citations
- **References cited for it:** [25], [26], [29]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-22

### C-06
- **Text (verbatim):** "Both gef f and α are large compared with those of conventional 3d ferromagnets."
- **Location:** Results, p. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** C-03, C-04 and literature values on p. 15
- **References cited for it:** [25], [32]-[35]
- **Depends on:** C-03, C-04
- **Supplementary material:** not needed

## Group D: Temperature dependence of the single mode (200-350 K)

### D-01
- **Text (verbatim):** "At high temperatures, the FMR response is dominated by a single broad resonance that shifts toward lower magnetic fields upon cooling." (abstract); "the resonance field of the single mode decreases substantially upon cooling, from approximately 3200 Oe at 350 K to 2000 Oe at 200 K."
- **Location:** Abstract; Results, p. 12; Figs. 3(a), 4(b), S3(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(a), 4(b), S3(a)
- **Supplementary material:** partly needed, available

### D-02
- **Text (verbatim):** "This behavior is consistent with the increasing effective internal magnetic field associated with the development of ferromagnetic order and the evolution of magnetic anisotropy below (TC ≈ 335 K)."
- **Location:** Results, p. 12
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b), Fig. 5(c)
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "The effective g factor (gef f ) is about 2.3 at 350 K. It reaches a maximum of about 2.45 ± 0.03 between 300 and 330 K. It then falls to about 1.8 ± 0.2 at 200 K [Fig. 5(a)] [29]."
- **Location:** Results, p. 13; Fig. 5(a)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a)
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-22, P-33

### D-04
- **Text (verbatim):** "Such a temperature dependence suggests that the effective gyromagnetic response evolves with the magnetic environment."
- **Location:** Results, p. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-05
- **Text (verbatim):** "4πMef f which increases with cooling, from 2.7 ± 0.3 Oe at 350 K to 17 ± 3 Oe at 200 K [Fig. 5(c)], indicating a strong enhancement of the effective magnetization at lower temperatures."
- **Location:** Results, p. 15; Fig. 5(c), S2(b)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c), Fig. S2(b)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-13, P-22

### D-06
- **Text (verbatim):** "The calculated KU shows a negative sign at room temperature, and increases with lowering temperature. The predominantly negative values of KU are consistent with easy-plane magnetic anisotropy ... reaching approximately (-2.5× 106 ) erg/cm3 at 200 K."
- **Location:** Results, p. 16; Fig. 5(d), S2(c)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d), S2(a-c), KU formula
- **References cited for it:** [6]
- **Depends on:** D-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-14, P-24, P-25

### D-07
- **Text (verbatim):** "The effective magnetic anisotropy evolves strongly with temperature, with an increasingly pronounced easy-plane contribution upon cooling toward 200 K."
- **Location:** Abstract; Results pp. 15-16; Conclusion p. 17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(c,d), S2
- **Depends on:** D-05, D-06
- **Supplementary material:** partly needed, available
- **Checklist items:** P-22, P-24, P-25

### D-08
- **Text (verbatim):** "Gilbert damping (α) gradually decreases from ∼ (0.18 − 0.19) at 340-320 K to (∼ 0.096) at 200 K"
- **Location:** Results, p. 15; Fig. 5(b)
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(b)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13, P-19, P-23

### D-09
- **Text (verbatim):** "below 200 K, the frequency range is too narrow for a reliable Kittel fit of either low- or high-field branches, because gef f and 4πMef f are strongly correlated"
- **Location:** Results, p. 13
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted, with reference to the correlation [25]
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-10
- **Text (verbatim):** "At these temperatures, the applied field aligns the ferromagnetic correlations that remain above TC . This field-polarized state precesses uniformly. Its resonance therefore still follows Eq. 3."
- **Location:** Results, p. 13 (340 and 350 K points)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group E: Low-temperature multimode response

### E-01
- **Text (verbatim):** "A marked change in the FMR response occurs below a characteristic temperature T ∗ ∼ 200 K, where an additional resonance structure develops and becomes progressively more pronounced upon further cooling."
- **Location:** Results, p. 9; abstract ("Below approximately 200 K, an additional resonance emerges"); Figs. 3(a), S3
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(a), S3(a,b)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-9, P-30

### E-02
- **Text (verbatim):** "Multiple resonance features are clearly observed and shift systematically with microwave frequency, demonstrating that they represent dispersive magnetic excitations rather than a frequency-independent spectral feature."
- **Location:** Results, pp. 9-10; Fig. 3(b), S5(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b), Fig. S5(a)
- **Supplementary material:** partly needed, available

### E-03
- **Text (verbatim):** "Two distinct resonance features are required to reproduce the experimental response, confirming the presence of a high-field resonance mode and a low-field resonance mode."
- **Location:** Results, p. 11; Fig. 4(a)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-31, P-32

### E-04
- **Text (verbatim):** "an additional resonance emerges and evolves into a distinct two-mode response that persists to the lowest measured temperature of 25 K."
- **Location:** Abstract; Conclusion ("persists to the lowest measured temperature"); Figs. 3(a), 4, S3(b)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a), Fig. 4(b) (to 50 K), Fig. S3(b) (25 K spectrum)
- **Depends on:** E-01, E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-31

### E-05
- **Text (verbatim):** "The low-temperature multimode response was reproducibly observed over multiple thermal cycles."
- **Location:** Results, p. 10
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-06
- **Text (verbatim):** "Therefore, the low-field mode is unlikely to originate simply from the measurement noise or fitting uncertainty, and instead indicates a modification of the magnetic state or magnetic energy at low temperature."
- **Location:** Results, p. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(b), 4(a)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-07
- **Text (verbatim):** "The low-field mode continues to shift toward lower magnetic fields upon cooling, broadly following the trend of the high-temperature resonance. In contrast, the high-field mode remains within a comparatively narrow field range and exhibits only a weak, non-monotonic temperature dependence."
- **Location:** Results, p. 12; abstract ("The two branches exhibit different temperature dependences of their resonance fields"); Fig. 4(b)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-33

### E-08
- **Text (verbatim):** "The two branches exhibit different temperature dependences of their resonance fields and linewidths" (linewidth part)
- **Location:** Abstract; Fig. 4(c); contrasted with p. 13 and Fig. S5(b)
- **Type:** observation
- **Tier:** 2
- **Headline:** no (a clause of an abstract sentence on which no conclusion rests; the paper's body withdraws physical meaning from the low-T linewidths)
- **Evidence offered in the paper:** Fig. 4(c), Fig. S5(b)
- **Depends on:** E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-13

### E-09
- **Text (verbatim):** "the emergence of the additional mode is not accompanied by a comparably pronounced anomaly in the static magnetization."
- **Location:** Abstract; pp. 10, 11-12; Figs. 1(b), 4(b), S1(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(b), Fig. 4(b) overlay, Fig. S1(a)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-25, P-29

### E-10
- **Text (verbatim):** "This suggests that the change in the FMR response should not simply be identified with a conventional bulk magnetic transition."
- **Location:** Results, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** E-09
- **Depends on:** E-09
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-29

### E-11
- **Text (verbatim):** "The additional FMR mode observed below T ∗ ≈ 200 K should be distinguished from the low-temperature magnetic anomaly reported near 120 K in pristine F5GT, which is suppressed upon Co substitution at x ≈ 0.28 [15]."
- **Location:** Results, p. 10
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** E-01, E-09, citation
- **References cited for it:** [15]
- **Depends on:** A-05, E-01
- **Supplementary material:** not needed

### E-12
- **Text (verbatim):** "The additional feature persists to the lowest measured temperature and exhibits a systematic frequency dependence, indicating a genuine dynamical excitation rather than an artifact of spectral broadening."
- **Location:** Conclusion, pp. 16-17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b), Fig. S5(a)
- **Depends on:** E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-31

## Group F: Interpretation, mechanism and comparison

### F-01
- **Text (verbatim):** "These results reveal a dynamical crossover in CFGT that is not readily apparent from bulk magnetometry"
- **Location:** Abstract; p. 10 ("The important observation is that the crossover is dynamical"); Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, S3, S5; E-09
- **Depends on:** E-01, E-04, E-09, E-12
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-10, P-17, P-27, P-29

### F-02
- **Text (verbatim):** "the complex and inequivalent Fe/Co magnetic environments of CFGT provide a plausible setting for the emergence of multiple dynamical responses."
- **Location:** Conclusion, p. 17; pp. 10-11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; structural facts from [15]
- **References cited for it:** [15]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-03
- **Text (verbatim):** "The concurrent evolution of the anisotropy and the emergence of the multimode FMR response suggest that changes in the magnetic energy landscape may play an important role in the low-temperature dynamics."
- **Location:** Conclusion, p. 17; p. 16
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d) and Fig. 4
- **References cited for it:** [39]
- **Depends on:** D-07, E-01
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "The damping observed in CFGT is relatively large in comparison to both conventional metallic ferromagnets and several other van der Waals magnetic systems [30] [31]."
- **Location:** Results, p. 15
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** C-04, D-08 and literature values [32]-[37], [8]
- **References cited for it:** [30], [31], [32]-[37]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-34

### F-05
- **Text (verbatim):** "whereas bulk metallic F e5 GeT e2 shows a considerably larger of approx. 0.035 at 300 K, decreasing to about 0.007 at low temperature [8]."
- **Location:** Results, p. 15
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [8]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The substantially large α value obtained for Co-doped sample therefore appears to be characteristic of the strongly broadened magnetic response of the Co-doped crystal rather than a generic property of vdW ferromagnets."
- **Location:** Results, p. 15
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** C-04, D-08, comparison values
- **References cited for it:** [8], [36], [37]
- **Depends on:** C-04, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-34

## Group G: Significance and novelty

### G-01
- **Text (verbatim):** "Overall, these results demonstrate that CFGT hosts a considerably richer temperature-dependent dynamical response than is evident from its static magnetic properties and establish broadband FMR as a sensitive probe of the magnetic interactions and relaxation processes in this high-TC van der Waals ferromagnet."
- **Location:** Conclusion, p. 17; abstract last sentence
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the results as a whole
- **Depends on:** F-01, D-07, D-08
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "Nevertheless, despite extensive studies of its static magnetic properties, the temperature-dependent spin dynamics and magnetic relaxation processes of (CFGT) remain comparatively unexplored."
- **Location:** Introduction, p. 4
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Understanding magnetization dynamics in metallic van der Waals ferromagnets is essential…" | motivation, no claim |
| Abstract 2: "In this study, we investigate the temperature-dependent magnetization dynamics…" | A-01 |
| Abstract 3: "At high temperatures, the FMR response is dominated by a single broad resonance…" | D-01, C-01 |
| Abstract 4: "Fits to the frequency dependence of the resonance field and linewidth yield…" | C-03, C-04 |
| Abstract 5: "The effective magnetic anisotropy evolves strongly with temperature…" | D-05, D-06, D-07 |
| Abstract 6: "Below approximately 200 K, an additional resonance emerges…" | E-01, E-03, E-04 |
| Abstract 7: "The two branches exhibit different temperature dependences…" | E-07, E-08, E-09 |
| Abstract 8: "These results reveal a dynamical crossover in CFGT…" | F-01, G-01 |
| Conclusion: "At high temperatures, the FMR response is dominated by a single resonance mode…" | C-02, C-03, C-04, D-01 |
| Conclusion: "Upon cooling, these parameters evolve substantially…" | D-03, D-05, D-08 |
| Conclusion: "A particularly striking change occurs below a characteristic temperature T* ≈ 200 K…" | E-01, E-04 |
| Conclusion: "The additional feature persists to the lowest measured temperature…" | E-04, E-12 |
| Conclusion: "Notably, this dynamical crossover is not accompanied…" | E-09, F-01 |
| Conclusion: "Although the microscopic origin of the additional mode cannot be uniquely determined…" | F-02 |
| Conclusion: "The magnetic anisotropy also exhibits a strong temperature dependence. The negative anisotropy constant…" | D-06, D-07 |
| Conclusion: "The concurrent evolution of the anisotropy and the emergence of the multimode FMR response…" | F-03 |
| Conclusion: "Overall, these results demonstrate that CFGT hosts a considerably richer…" | G-01 |

## Reading list for Phase 4

- [15] May et al. 2020 (high: sample source, composition, anisotropy, TC, structure).
- [8] Alahmed et al. 2021 (high: damping and g benchmark for bulk Fe5GeTe2).
- [25] Shaw et al. 2013 (high: basis of the g–Meff correlation caveat).
- [16] Sampaio et al. 2025 (high: sole support of statements on p. 3).
- [17] Bera et al. 2024 (added: cited only as background, but it is the closest like-for-like measurement — broadband FMR on bulk Fe5GeTe2 at room temperature — and quantifies the eddy-current contribution to damping in bulk crystals, which bears on C-04, D-08 and F-06).
- [18] Tian et al. 2020 (medium; abstract-level check of TC enhancement).
