# Phase 2: Claims registry

Forty claims in six groups. Pages are PDF pages. "SI" = the Supporting Information bound into the PDF (pp. 16–20). The checklist items P-1 to P-29 are in `01_checklist_and_references.md`.

## Group A: Devices and the edge/bulk separation

### A-01
- **Text (verbatim):** "we compare in Figure 1 two six-probe Hall bars fabricated from the same InAs/GaInSb/InAs TQW wafer, differing only in their gate dielectrics"
- **Location:** Sec. 2, p. 3; SI S1, p. 16
- **Type:** method
- **Tier:** 2: the dielectric comparison rests on it being a like-for-like pair
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 insets; SI S1 (thicknesses ≈ 100 nm and ≈ 75 nm)
- **References cited for it:** [43], [50]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-28, P-20, P-16

### A-02
- **Text (verbatim):** "We first verify that bulk conduction is negligible near the charge neutrality point in both devices (bulk conductance is about 1 % or less of the edge conductance, Fig. S1)."
- **Location:** Sec. 2, p. 4; SI S3, p. 17, Fig. S1
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1; SI S3 text (fit sensitivity ≈ 0.2 µS, Gb ≈ 0.13 µS, Gedges ≈ 13 and 19 µS)
- **References cited for it:** [19]
- **Depends on:** A-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-24, P-3, P-9

### A-03
- **Text (verbatim):** "For diffusive helical edges, the backscattering length follows as λ = Ge·h/e²."
- **Location:** Sec. 2, p. 4; SI S3, p. 17
- **Type:** method
- **Tier:** 1: definition from the cited method
- **Headline:** no
- **Evidence offered in the paper:** derivation by reference to [19]; SI S3 gives the segment resistance (h/e²)·l/λ
- **References cited for it:** [19]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-25

### A-04
- **Text (verbatim):** "For the SiO₂/Si₃N₄ device, a single Ge reproduces all configurations, indicating homogeneous edges."
- **Location:** Sec. 2, p. 4; SI S3, p. 17
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; SI S3 lists four configurations for this device (eight for HfO₂)
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-24, P-11

### A-05
- **Text (verbatim):** "The larger uncertainties for the HfO₂ device in Fig. 2(b) reflect a slight variation in λ between individual edge segments."
- **Location:** Sec. 2, p. 4; Fig. 2 caption, p. 5
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; no per-segment fit shown
- **References cited for it:** none
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-8

## Group B: Edge backscattering length, dielectric and training

### B-01
- **Text (verbatim):** "Notably, the HfO₂ device exhibits a consistently lower peak resistance throughout the training sequence."
- **Location:** Sec. 2, p. 3, Fig. 1
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a,b)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-18

### B-02
- **Text (verbatim):** "With successive training cycles, λ increases from (3.0 ± 0.4) to (5.2 ± 0.1) µm for SiO₂/Si₃N₄ and from (5.0 ± 0.9) to (7.8 ± 0.9) µm for HfO₂, before decreasing again."
- **Location:** Sec. 2, p. 4, Fig. 2
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b); SI S3 (fit)
- **References cited for it:** [19]
- **Depends on:** A-02, A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-11, P-22, P-23

### B-03
- **Text (verbatim):** "Gate training increases these lengths by about 100 % for SiO₂/Si₃N₄ and 77 % for HfO₂, reaching 7.8 µm with HfO₂."
- **Location:** Abstract, p. 1; Sec. 2, p. 4; Conclusion, p. 10
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes: abstract result
- **Evidence offered in the paper:** Fig. 2; text values
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17, P-21, P-22

### B-04
- **Text (verbatim):** "Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields longer edge backscattering lengths in Hall bars."
- **Location:** Abstract, p. 1; Conclusion, p. 10
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes: abstract result and title theme
- **Evidence offered in the paper:** Figs. 1, 2, S1; one Hall bar per dielectric
- **References cited for it:** [43], [50]
- **Depends on:** A-01, A-02, A-04, B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-20, P-24, P-25, P-28

### B-05
- **Text (verbatim):** "Importantly, HfO₂ exhibits longer backscattering lengths than SiO₂/Si₃N₄ in all three states: at the optimum (7.8 versus 5.2 µm), after the first training cycle (5.0 versus 3.0 µm), and in the down sweeps (4.4 versus 2.6 µm)."
- **Location:** Sec. 2, p. 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-22

### B-06
- **Text (verbatim):** "The nonmonotonic evolution of λ correlates closely with the hysteresis width ΔV"
- **Location:** Sec. 2, p. 5, Fig. 2
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (λ and ΔV on twin axes); no statistic
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### B-07
- **Text (verbatim):** "This common behavior points to two competing processes: one that improves helical-edge transport, plausibly through a favorable rearrangement of trapped charges and the local potential landscape, and another, associated with increasing hysteresis, that counteracts this improvement."
- **Location:** Sec. 2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** correlation only (B-06); cites [51–53] for oxide dependence
- **References cited for it:** [21], [44], [51], [52], [53]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-08
- **Text (verbatim):** "For a given electrostatic disorder, a higher oxide permittivity, as found in HfO₂, suppresses more effectively Coulomb-potential fluctuations [36,54], potentially modifying the energy alignment, occupation, and coupling of localized states involved in edge backscattering."
- **Location:** Sec. 2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument by citation; no measurement or estimate
- **References cited for it:** [36], [54]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

## Group C: Corbino-disk bulk resistivity

### C-01
- **Text (verbatim):** "As can be seen, gate training increases the maximum bulk resistivity at all temperatures shown."
- **Location:** Sec. 3, p. 6, Fig. 3
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (4.2, 30, 60 K)
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19, P-20

### C-02
- **Text (verbatim):** "At 4.2 K, the maximum bulk resistivity increases by approximately a factor of four, while a gain of more than a factor of two persists at 60 K."
- **Location:** Sec. 3, p. 6, Figs. 3, 4(b)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4(a,b)
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-22

### C-03
- **Text (verbatim):** "Gate training increases the maximum bulk resistivity by approximately 300 % at 4.2 K, 120 % at 60 K, and 60 % at 80 K."
- **Location:** Sec. 3, p. 7, Fig. 4(b)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-22

### C-04
- **Text (verbatim):** "Corbino measurements reveal a fourfold higher maximum bulk resistivity at 4.2 K, with gains persisting to at least 80 K."
- **Location:** Abstract, p. 1; Sec. 3, pp. 6–7; Conclusion, p. 10
- **Type:** observation
- **Tier:** 2
- **Headline:** yes: abstract result
- **Evidence offered in the paper:** Figs. 3, 4; SI S2 (training repeated at each temperature)
- **References cited for it:** none
- **Depends on:** C-01, C-02, C-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-5, P-6, P-20, P-29

## Group D: Bulk gap and hopping analysis

### D-01
- **Text (verbatim):** "Importantly, the extracted bulk gap energy remains approximately unchanged upon gate training and close to the calculated value of 39 meV (Fig. 4(c))."
- **Location:** Sec. 3, p. 7, Fig. 4(c); Abstract ("despite an unchanged bulk gap")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes: the abstract draws on it ("despite an unchanged bulk gap")
- **Evidence offered in the paper:** Fig. 4(c); caption (80–110 K Arrhenius fit, window-shift error bars)
- **References cited for it:** none (compare [36])
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-26

### D-02
- **Text (verbatim):** "These observations are consistent with a rearrangement of trapped charges that modifies the electrostatic potential landscape, and potentially the spatial and energetic configuration of electron and hole puddles."
- **Location:** Sec. 3, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b,c) parameter changes only
- **References cited for it:** none
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "Low-temperature data are consistent with variable-range hopping"
- **Location:** Abstract, p. 1; Sec. 3, p. 8, Fig. 5(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes: abstract result
- **Evidence offered in the paper:** Fig. 5(a), SI S5
- **References cited for it:** [59], [60], [61]
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-27, P-11

### D-04
- **Text (verbatim):** "well described by two-dimensional Mott variable-range hopping"
- **Location:** Sec. 3, p. 8, Fig. 5(a); SI S5, p. 19
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a); SI S5 ("Mott law gives a slightly better fit"; ES not excluded)
- **References cited for it:** [59], [60]
- **Depends on:** D-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-27, P-3

### D-05
- **Text (verbatim):** "Compared with the untrained down-sweep (TM ≈ 97 K, ρ₀ ≈ 2.1 h/e²), gate training increases TM, reaching a maximum of approximately 166 K at Vg,min = −1 V."
- **Location:** Sec. 3, p. 8, Fig. 5(b,c)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b,c); no fit uncertainties
- **References cited for it:** none
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-06
- **Text (verbatim):** "The increase in the resistivity prefactor ρ₀ further contributes to the suppression of bulk conduction."
- **Location:** Sec. 3, p. 9
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,c)
- **References cited for it:** none
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-07
- **Text (verbatim):** "For Mott hopping, assuming that the density of localized states near the Fermi level is predominantly determined by gate screening yields ξ ≈ 300–400 nm (see Supporting Information)."
- **Location:** Sec. 3, p. 9; SI S5, p. 19
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI S5 calculation (g(0) = ακ/(e²d), d = 120 nm, κ ≈ 17.4, α ≈ 0.1)
- **References cited for it:** [63], SI [6], [7]
- **Depends on:** D-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17, P-4

### D-08
- **Text (verbatim):** "For ES hopping, assuming a given effective dielectric constant yields ξ ≈ 250–350 nm."
- **Location:** Sec. 3, p. 9
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; neither κ nor TES is given
- **References cited for it:** [63]
- **Depends on:** D-04
- **Supplementary material:** partly needed; not in the supplied SI
- **Checklist items:** P-17, P-4

### D-09
- **Text (verbatim):** "This comparison may favor a picture of charge-carrier hopping between extended electron and hole puddles separated by narrow tunnel barriers, as described in Ref. [36], rather than hopping between isolated mid-gap impurity states."
- **Location:** Sec. 3, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** ξ ≈ 300–400 nm versus ħv/Δ ≈ 20–25 nm (v not given)
- **References cited for it:** [36], [62]
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### D-10
- **Text (verbatim):** "the observed increase may reflect a reduction of the localization length and hence weaker tunnel coupling between localized states, provided that g and κ remain approximately unchanged upon training in the respective models."
- **Location:** Sec. 3, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** kB TM = 13.8/(gξ²); Fig. 5(b)
- **References cited for it:** [60], [63]
- **Depends on:** D-05, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### D-11
- **Text (verbatim):** "without a corresponding change in the extracted gap, consistent with suppressed disorder-assisted conduction."
- **Location:** Sec. 3, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b,c)
- **References cited for it:** [36], [57]
- **Depends on:** D-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

## Group E: Combined claims and significance

### E-01
- **Text (verbatim):** "We demonstrate that dielectric engineering and electrostatic control provide complementary routes to simultaneously strengthen edge transport and bulk insulation in InAs/GaInSb/InAs trilayer quantum wells."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes: abstract thesis
- **Evidence offered in the paper:** Figs. 1–4; Table S1
- **References cited for it:** none
- **Depends on:** B-04, B-03, C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-13, P-14

### E-02
- **Text (verbatim):** "Our results establish dielectric engineering and electrostatic gate training as complementary routes to simultaneously improving edge transport and bulk insulation in quantum spin Hall devices, even at elevated temperatures."
- **Location:** Conclusion, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes: conclusion thesis
- **Evidence offered in the paper:** Figs. 1–4; Table S1
- **References cited for it:** none
- **Depends on:** E-01, B-04, C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14

### E-03
- **Text (verbatim):** "offering a promising route toward robust operation at 77 K and above."
- **Location:** Abstract, p. 1; Conclusion, p. 11
- **Type:** significance
- **Tier:** 3: robust QSH operation at 77 K in this system would exceed what the same group's earlier work reached (quantization to 60 K in 1–2 µm devices)
- **Headline:** yes: title and abstract
- **Evidence offered in the paper:** Fig. 4 (bulk, Corbino, ≤ 95 K); no edge measurement above 4.2 K
- **References cited for it:** none
- **Depends on:** C-04, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-14

### E-04
- **Text (verbatim):** "electrostatic disorder plays an important role in limiting both transport channels in quantum spin Hall insulators, despite their distinct underlying transport mechanisms."
- **Location:** Sec. 3, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no: a hedged discussion inference ("suggest"); the abstract does not rest on it beyond D-02 and D-11
- **Evidence offered in the paper:** B-03, C-04, D-05 (different devices and wafers)
- **References cited for it:** none
- **Depends on:** B-03, C-04, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-05
- **Text (verbatim):** "The sample with the smaller calculated inverted gap of 30 meV exhibits a higher residual bulk resistivity than the sample with a 39 meV gap (Table S1, Supporting Information)."
- **Location:** Conclusion, p. 11; SI S4, p. 18, Table S1
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-24, P-20

### E-06
- **Text (verbatim):** "the main limiting factor to at least achieve the quantum spin Hall effect reproducibly around the temperature of liquid nitrogen (T = 77 K) is the material quality in these systems."
- **Location:** SI S4, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; Table S1 values only
- **References cited for it:** none
- **Depends on:** E-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-14

### E-07
- **Text (verbatim):** "On the same wafer, the multiprobe analysis of the Hall bar agrees with the direct measurement on the Corbino disk, which supports the multiprobe extraction."
- **Location:** SI S4, p. 18, Table S1
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S1 (3.3 vs 2.9 MΩ/□)
- **References cited for it:** [19]
- **Depends on:** A-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-24, P-13

### E-08
- **Text (verbatim):** "suggesting that further gains may be achievable through improved dielectric quality and interface passivation."
- **Location:** Conclusion, p. 10
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** B-06 (correlation with hysteresis); no passivation data
- **References cited for it:** none
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Statements taken from other work

### F-01
- **Text (verbatim):** "Previous studies have demonstrated that gate training can enhance edge transport in HgTe quantum wells [21,45] and increase the quantum scattering time in InAs/GaSb/InAs trilayer quantum wells (TQWs) [44]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [21], [44], [45]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "Dual-gate electric-field tuning has also been shown to suppress parasitic bulk and edge conduction in quantum spin Hall insulators at cryogenic temperatures, while simultaneously modifying the band structure [46]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [46]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "Similarly, dielectric screening can weaken electron–electron interactions along the helical edge, as experimentally demonstrated in WTe₂ quantum spin Hall systems [55]."
- **Location:** Sec. 2, p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [55]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "Residual bulk conduction and finite edge backscattering lengths limit quantum spin Hall transport, particularly at elevated temperatures."
- **Location:** Abstract, p. 1; Introduction, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [12,19–23] in the introduction
- **References cited for it:** [12], [19], [20], [21], [22], [23]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Residual bulk conduction and finite edge backscattering lengths limit…" | F-04 |
| Abstract 2: "We demonstrate that dielectric engineering and electrostatic control…" | E-01, A-01 |
| Abstract 3: "Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric…" | B-04, B-05, B-01 |
| Abstract 4: "Gate training increases these lengths by about 100 %…" | B-02, B-03 |
| Abstract 5: "Its benefits extend beyond edge transport: Corbino measurements reveal…" | C-01, C-02, C-03, C-04 |
| Abstract 6: "Low-temperature data are consistent with variable-range hopping…" | D-03, D-04, D-05, D-02, D-01, D-11 |
| Abstract 7: "These findings highlight two approaches…" | E-03, E-01 |
| Conclusion 1 (p. 10): "our results establish dielectric engineering and electrostatic gate training…" | E-02 |
| Conclusion 1b: "Hall-bar measurements show substantially longer edge backscattering lengths…" | B-04, B-05 |
| Conclusion 1c: "Gate training increases the backscattering length by approximately 100 % and 77 %…" | B-03 |
| Conclusion 1d: "The training-induced improvement continues until pronounced gate-voltage hysteresis develops…" | B-06, E-08 |
| Conclusion 2 (p. 10): "Beyond its established benefit for edge transport, gate training also improves bulk insulation…" | C-04, C-03, D-01 |
| Conclusion 2b: "The low-temperature resistivity is consistent with variable-range hopping…" | D-03, D-05, D-02 |
| Conclusion 2c: "The suppression of residual bulk conduction is particularly important…" | E-03 |
| Conclusion 3 (p. 11): "The sample with the smaller calculated inverted gap…" | E-05 |
| Conclusion 3b: "Alongside continued improvements in material quality…promising route…77 K and above" | E-03 |
| Sec. 3 final paragraph (p. 10): "Taken together, the improvements in edge transport and bulk insulation…" | E-04 |
| Sec. 2 (p. 5): "The larger λ observed with HfO₂ suggests…" | B-08, F-03, B-04 |
| SI S3 (p. 17): "Gedges stays at about 13 µS … so the bulk contribution is about 1 % or less" | A-02 |
| SI S4 (p. 18): "On the same wafer, the multiprobe analysis … agrees …" and "the main limiting factor … is the material quality" | E-07, E-06 |

## Reading list for Phase 4

[19] (basis of the method; paywalled), [12], [46], [36] (high), and [44], [55], [21] (medium, read because the introduction and p. 5 attach them to specific statements).
