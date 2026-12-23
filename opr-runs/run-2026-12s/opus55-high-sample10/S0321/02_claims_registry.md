# Phase 2: Claims registry

47 claims in five groups (A 6, B 11, C 5, D 14, E 11). Groups follow the paper: A methods and inputs; B transverse observations (Sec. III A); C transverse interpretation; D longitudinal observations and interpretation (Sec. III B); E overall conclusions, abstract and significance (Sec. III C, IV).

## Group A: Sample, instrument, inputs

### A-01
- **Text (verbatim):** "A high-quality single crystal of ErFeO3 was grown using an optical travelling-solvent floating-zone furnace at Shanghai University. The crystal quality and orientation were verified using the neutron Laue diffractometer Joey"
- **Location:** Sec. II, p. 3–4
- **Type:** method
- **Tier:** 1, standard growth and alignment
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no Laue pattern, mosaic or composition shown)
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-02
- **Text (verbatim):** "Inelastic neutron scattering (INS) measurements were performed on the thermal-neutron triple-axis spectrometer Taipan operating in constant-Ef mode with an open-40′-40′-open collimation configuration."
- **Location:** Sec. II, p. 4
- **Type:** method
- **Tier:** 1, standard instrument
- **Headline:** no
- **Evidence offered in the paper:** asserted; instrument reference
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-26

### A-03
- **Text (verbatim):** "The experimental spectra were fitted using resolution-convoluted models implemented in the Python packages TasVisAn and InsPy."
- **Location:** Sec. II, p. 4
- **Type:** method
- **Tier:** 1, standard approach
- **Headline:** no
- **Evidence offered in the paper:** fitted curves in Figs. 1, 3; method reference
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-10, P-21

### A-04
- **Text (verbatim):** "The first and second CF excitations were identified near 5.5 meV and 12.5 meV, respectively, placing them within the energy range of low-lying acoustic phonons"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, value imported from earlier work
- **Headline:** no
- **Evidence offered in the paper:** reference [14]; consistent 300 K peaks in Figs. 2a, 4a
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-05
- **Text (verbatim):** "Phonon dispersions were calculated using the finite-displacement method implemented in Phonopy,[23, 24] and the resulting phonon spectra were visualized using Euphonic."
- **Location:** Sec. II, p. 4
- **Type:** method
- **Tier:** 1, standard method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; dispersions in Figs. 2a, 4a
- **References cited for it:** [17]–[25]
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-29

### A-06
- **Text (verbatim):** "More recently, hybrid CF-phonon excitations and vibronic bound states have been reported in spin-ice systems including Ho2Ti2O7,[8] Ho2Sn2O7[9] and Ho2Ge2O7[10]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, literature summary
- **Headline:** no
- **Evidence offered in the paper:** references [8], [9], [10]
- **References cited for it:** [8], [9], [10]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Transverse observations (Sec. III A)

### B-01
- **Text (verbatim):** "The most intense mode exhibits a clear dispersion and rapidly decreasing intensity with increasing q, consistent with a transverse acoustic (TA) phonon branch."
- **Location:** Sec. III A, p. 4; Figs. 1, 2a
- **Type:** interpretation
- **Tier:** 1, routine assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-23

### B-02
- **Text (verbatim):** "At the positions with q > 0.1, another two peaks appear at 5.5 meV and 12.5 meV, showing less variation with momentum transfer, which correspond to the first and second CF excitations"
- **Location:** Sec. III A, p. 4; Figs. 1a, 2a
- **Type:** observation
- **Tier:** 1, consistent with prior CF scheme
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, Fig. 2a
- **References cited for it:** [14]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-23

### B-03
- **Text (verbatim):** "the second CF excitation undergoes a noticeable softening for q ≥ 0.3, shifting from approximately 12.5 meV to 11.8 meV at q = 0.5. Simultaneously, its linewidth becomes narrower."
- **Location:** Sec. III A, p. 4–5; Fig. 2a, 2c (300 K)
- **Type:** observation
- **Tier:** 2, q-dependent shift of a nominally local excitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, 2c
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-20, P-22

### B-04
- **Text (verbatim):** "These observations suggest an interaction between the second CF excitation and the TA phonon branch in this momentum range."
- **Location:** Sec. III A, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (300 K)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### B-05
- **Text (verbatim):** "At 650 K and 750 K, thermal population effects strongly suppress the intrinsic CF transitions, while the TA phonon intensity increases substantially."
- **Location:** Sec. III A, p. 5
- **Type:** interpretation
- **Tier:** 1, expected thermal behaviour
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no thermal-factor calculation)
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-06
- **Text (verbatim):** "The main thermal impact causes the disappearance of the first CF excitation peak at 5.5 meV at these two temperatures."
- **Location:** Sec. III A, p. 5; Figs. 1b, 1c, 2a
- **Type:** interpretation
- **Tier:** 1, attribution of a disappearance
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 1c (no first-CF points at 650/750 K in Fig. 2)
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-07
- **Text (verbatim):** "For the second CF excitation, the peak is hardly to be seen at the low q range (q = 0.1 and 0.2)."
- **Location:** Sec. III A, p. 5; Figs. 1b, 1c, 2
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 1c; Fig. 2b, 2c points at q = 0.1, 0.2
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-21

### B-08
- **Text (verbatim):** "a well-defined excitation remains visible near 11.8 meV for q = 0.3 ~ 0.5 at 650 K and for q = 0.4 and 0.5 at 750 K."
- **Location:** Sec. III A, p. 5; Figs. 1b, 1c, 2a
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 1c, 2a
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### B-09
- **Text (verbatim):** "Remarkably, this peak becomes sharper and more intense than that observed at 300 K."
- **Location:** Sec. III A, p. 5; Figs. 1, 2b, 2c
- **Type:** comparison
- **Tier:** 2, anomalous temperature dependence
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1, 2b, 2c
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-24, P-26

### B-10
- **Text (verbatim):** "Such momentum-dependent behaviour cannot be explained by thermal effects alone and is consistent with enhanced CF-phonon coupling when the phonon and CF excitation energies become comparable."
- **Location:** Sec. III A, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1, 2
- **Depends on:** B-07, B-08, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23, P-30

### B-11
- **Text (verbatim):** "In this range, the CF excitation develops a weak but distinct dispersion that follows the trend of the TA phonon dispersion (Fig. 2(a)). In particular, the CF peak centre at q = 0.5 slightly higher in energy than that at q = 0.4"
- **Location:** Sec. III A, p. 5; Fig. 2a
- **Type:** observation
- **Tier:** 2, dispersion of a local excitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (650, 750 K)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-22

## Group C: Transverse interpretation

### C-01
- **Text (verbatim):** "This behaviour is markedly different from the nearly q-independent CF excitation expected for a localized CF transition and provides evidence that the CF excitation is strongly coupled to the phonon mode."
- **Location:** Sec. III A, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-11
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### C-02
- **Text (verbatim):** "In the q > 0.3 region, the second CF excitation acquires a dispersion with a slope comparable to that of the TA phonon, indicating that the CF excitation has acquired phonon-like character."
- **Location:** Sec. III A, p. 6; Fig. 2a
- **Type:** comparison
- **Tier:** 2, quantitative comparison of slopes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-11
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-20

### C-03
- **Text (verbatim):** "The enhanced intensity can be understood as intensity borrowing from the strongly scattering phonon mode, while the linewidth change reflects the modified lifetime of the hybrid excitation."
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2b, 2c
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### C-04
- **Text (verbatim):** "Together with the correlated evolution of the CF and TA-phonon branches, these observations provide strong evidence for substantial CF–phonon hybridization in this q range."
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-09, B-11, C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### C-05
- **Text (verbatim):** "Thus, the second CF excitation and the TA phonon undergo strong hybridization in this specific q region, resulting in pronounced modifications of both the CF and phonon excitations."
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** conditional argument ("If the observed branches exhibit a clear repulsion…"); Fig. 2a
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-13

## Group D: Longitudinal observations and interpretation (Sec. III B)

### D-01
- **Text (verbatim):** "Owing to the rapid decrease in phonon intensity with increasing momentum transfer, the longitudinal acoustic (LA) phonon can be clearly identified only in the q = 0.1 scan."
- **Location:** Sec. III B, p. 7
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### D-02
- **Text (verbatim):** "At q = 0.1, an LA phonon is detected near 3.7 meV and partially overlaps with the first CF excitation."
- **Location:** Sec. III B, p. 7; Figs. 3, 4a
- **Type:** interpretation
- **Tier:** 1, branch assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, Fig. 4a (unlabelled point at q = 0.1)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17, P-28

### D-03
- **Text (verbatim):** "Two CF excitation peaks are observed at approximately 5.3 meV and 12.5 meV throughout the measured q range."
- **Location:** Sec. III B, p. 7; Figs. 3a, 4a
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3a, 4a
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-04
- **Text (verbatim):** "As q increases from 0.2 to 0.5, both CF excitation energies remain nearly unchanged, and no obvious anomalies are observed in either their intensities or linewidths. These results suggest that the coupling between the CF excitations and the LA phonon is relatively weak at 300 K."
- **Location:** Sec. III B, p. 7; Fig. 4
- **Type:** observation
- **Tier:** 1, null observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (300 K)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-05
- **Text (verbatim):** "At q = 0.1, the second CF excitation expected near 12.5 meV is no longer observed, whereas the LA phonon near 3.7 meV becomes substantially more intense."
- **Location:** Sec. III B, p. 7–8; Fig. 3b, 3c
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, 3c
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-24

### D-06
- **Text (verbatim):** "The higher-energy peak appears near 10 meV, considerably below the position of the second CF excitation observed in the transverse scans. Comparison with the calculated longitudinal phonon dispersion indicates that this feature is consistent with the LA phonon mode."
- **Location:** Sec. III B, p. 8; Fig. 4a
- **Type:** comparison
- **Tier:** 1, assignment by comparison with DFT
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (q = 0.2, 650/750 K vs DFT)
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-15

### D-07
- **Text (verbatim):** "At both 650 K and 750 K, the first CF excitation shifts upward from approximately 5.3 meV to about 7 meV. At the same time, the higher-energy excitation moves to around 12 meV."
- **Location:** Sec. III B, p. 8; Fig. 4a (q = 0.3)
- **Type:** observation
- **Tier:** 2, renormalization of a CF level
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b, 3c, 4a
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23, P-24

### D-08
- **Text (verbatim):** "Based on its energy and evolution, this high energy feature is attributed to the second CF excitation because the intensity contribution of the LA phonon at this q position is expected to be very weak according to the DFT calculations."
- **Location:** Sec. III B, p. 8
- **Type:** interpretation
- **Tier:** 1, assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-28

### D-09
- **Text (verbatim):** "At 750 K, the peak softens to approximately 11.4 meV, while the first CF excitation becomes strongly suppressed and eventually disappears."
- **Location:** Sec. III B, p. 8; Fig. 4a (q = 0.4, 0.5)
- **Type:** observation
- **Tier:** 1, observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3c, 4a
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-10
- **Text (verbatim):** "The observed CF excitation follows a similar trend, displaying a dispersion that closely resembles the calculated LA branch. The persistence of the CF peak at high q, together with its phonon-like momentum dependence, provides strong evidence that the second CF excitation remains coupled to the LA phonon"
- **Location:** Sec. III B, p. 8; Fig. 4a
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (650/750 K vs DFT)
- **Depends on:** D-08, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25, P-28, P-30

### D-11
- **Text (verbatim):** "This evolution suggests that the excitation does not behave as an isolated CF transition. Instead, its energy and spectral weight vary systematically with q, consistent with interactions with the LA phonon branch."
- **Location:** Sec. III B, p. 8 (first CF at 650/750 K)
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b, 3c, 4a (q = 0.2, 0.3 only)
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21, P-23

### D-12
- **Text (verbatim):** "A plausible interpretation is that the first CF excitation merges with the low-energy LA phonon near q = 0.1, gradually separates at intermediate q, and becomes progressively weakened as the LA phonon intensity decreases towards the zone boundary."
- **Location:** Sec. III B, p. 8
- **Type:** interpretation
- **Tier:** 2, mechanism (stated as plausible)
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4a
- **Depends on:** D-02, D-11
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-13
- **Text (verbatim):** "In contrast, the nearly momentum-independent intensity observed at 300 K is characteristic of an uncoupled CF excitation."
- **Location:** Sec. III B, p. 8–9
- **Type:** observation
- **Tier:** 1, observation used as baseline
- **Headline:** no
- **Evidence offered in the paper:** asserted; first-CF intensities at 300 K are not plotted in Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-17, P-27

### D-14
- **Text (verbatim):** "According to the DFT calculations shown in Fig. 5(b), the LA phonon intensity decreases substantially with increasing q and becomes extremely weak near the zone boundary. The excitation observed near 11 meV is therefore most naturally assigned to the second CF transition."
- **Location:** Sec. III B, p. 9; Fig. 5b
- **Type:** model
- **Tier:** 1, reading of calculated spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-23

## Group E: Overall conclusions, abstract and significance

### E-01
- **Text (verbatim):** "Pronounced modifications of the excitation spectra, including energy shifts, intensity redistribution, and linewidth changes, were observed as a consequence of CF-phonon coupling."
- **Location:** Abstract, sentence 2
- **Type:** interpretation
- **Tier:** 2, new result in established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–4
- **Depends on:** B-03, B-09, B-10, D-07, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-13, P-30

### E-02
- **Text (verbatim):** "Significant renormalization of the first and second CF excitations, located near 5 meV and 12 meV, respectively, was detected along both transverse and longitudinal directions in the vicinity of the reciprocal-space point Q = (2, 0, 4)."
- **Location:** Abstract, sentence 3; Conclusion p. 11
- **Type:** observation
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2a, 4a
- **Depends on:** B-03, B-11, D-07, D-10, D-11
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-20, P-30

### E-03
- **Text (verbatim):** "The coupling effects become more prominent as the temperature increases from 300 K to 650 K, while a slight suppression is observed at 750 K."
- **Location:** Abstract, sentence 4; Conclusion p. 11
- **Type:** observation
- **Tier:** 2, temperature trend
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–4 (three temperatures)
- **Depends on:** B-08, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-20, P-30

### E-04
- **Text (verbatim):** "Remarkably, CF excitation peaks that are strongly weakened by thermal population effects re-emerge in specific momentum regions through interaction with phonon modes."
- **Location:** Abstract, sentence 5; Conclusion p. 11
- **Type:** interpretation
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2
- **Depends on:** B-05, B-07, B-08, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-24

### E-05
- **Text (verbatim):** "The coupled excitations exhibit characteristic signatures of hybridization, including energy renormalization, intensity enhancement, and linewidth narrowing."
- **Location:** Abstract, sentence 6; Sec. III C p. 10
- **Type:** interpretation
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 4
- **Depends on:** B-09, C-03, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-24, P-25, P-26

### E-06
- **Text (verbatim):** "Density-functional-theory-based phonon calculations further support the interpretation of CF-phonon coupling in ErFeO3."
- **Location:** Abstract, sentence 7; Sec. III C p. 10
- **Type:** model
- **Tier:** 1, supporting calculation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2a, 4a, 5
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-29

### E-07
- **Text (verbatim):** "Such behaviour strongly suggests a transfer of spectral weight from the phonon branch to the CF excitations through mode hybridization."
- **Location:** Sec. III C, p. 10; restated in Conclusion p. 11 ("enables substantial spectral-weight transfer between the two modes")
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no (supporting mechanism; the abstract states the observation as E-04 and E-05)
- **Evidence offered in the paper:** Figs. 2b, 4b (no phonon intensities shown)
- **Depends on:** B-09, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-24

### E-08
- **Text (verbatim):** "The overall experimental and theoretical results therefore provide compelling evidence for strong CF-phonon coupling in ErFeO3."
- **Location:** Conclusion, p. 11
- **Type:** interpretation
- **Tier:** 2, main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–5
- **Depends on:** E-01, E-02, E-04, E-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-13, P-25

### E-09
- **Text (verbatim):** "More broadly, the present work demonstrates that low-energy CF excitations in rare-earth orthoferrites can couple strongly to acoustic phonons over an extended region of reciprocal space."
- **Location:** Conclusion, p. 11; cf. Abstract sentence 8
- **Type:** significance
- **Tier:** 2, generalization
- **Headline:** yes
- **Evidence offered in the paper:** one compound, one zone, q = 0.1–0.5 in two directions
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

### E-10
- **Text (verbatim):** "These findings highlight the important role of CF-phonon interactions in shaping the excitation spectra of rare-earth materials and establish ErFeO3 as a promising model system for studying hybrid electronic-lattice excitations."
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** E-08
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-11
- **Text (verbatim):** "These signatures were observed for both transverse and longitudinal acoustic phonon branches and become considerably more pronounced at elevated temperatures."
- **Location:** Conclusion, p. 11
- **Type:** observation
- **Tier:** 2, summary of results
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 4
- **Depends on:** E-02, E-03, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Crystal-field (CF) excitations and their coupling…" | A-02, A-03 (scope statement) |
| Abstract 2: "Pronounced modifications of the excitation spectra…" | E-01 |
| Abstract 3: "Significant renormalization of the first and second CF…" | E-02, B-03, D-07, D-10 |
| Abstract 4: "The coupling effects become more prominent…" | E-03 |
| Abstract 5: "Remarkably, CF excitation peaks that are strongly weakened…" | E-04, B-05, B-08 |
| Abstract 6: "The coupled excitations exhibit characteristic signatures…" | E-05, B-09, C-03 |
| Abstract 7: "Density-functional-theory-based phonon calculations…" | E-06, A-05 |
| Abstract 8: "These results demonstrate that strong interactions…" | E-08, E-09 |
| Conclusion 1: "We have investigated the interaction…" | A-02, A-05 |
| Conclusion 2: "Pronounced coupling effects were observed near…" | E-02 |
| Conclusion 3: "The coupling manifests itself through energy renormalization…" | E-05, B-11, D-10 |
| Conclusion 4: "These signatures were observed for both…" | E-11, E-03 |
| Conclusion 5: "A particularly notable result is the persistence and enhancement…" | E-04 |
| Conclusion 6: "This behaviour is consistent with hybridization…spectral-weight transfer" | E-07 |
| Conclusion 7: "The overall experimental and theoretical results…compelling evidence" | E-08 |
| Conclusion 8: "More broadly, the present work demonstrates…" | E-09 |
| Conclusion 9: "These findings highlight the important role…" | E-10 |

## Reading list for Phase 4

- [14] Deng, Physica B 726, 418310 (2026): high priority (source of the CF scheme; bears on B-05, A-04, and the internal-field alternative for E-01–E-04). Read as arXiv:2505.04976.
- [2] Thalmeier & Fulde, PRL 49, 1588 (1982): high priority (theoretical basis of C-01–C-05). Closed access; record only reachable.
- [12] Čermák et al., PNAS 116, 6695 (2019): benchmark for standard practice (P-23, P-25, P-27); read as arXiv:1812.01020.
- [8] Gaudet et al., PRB 98, 014419 (2018): benchmark (P-25) and source for the Ho2Sn2O7/Ho2Ge2O7 statement behind A-06; read as arXiv:1805.08909.
- [9], [10]: checked for the A-06 citation.
