# Phase 2: Claims registry

## Group A: Samples, devices and analysis method

### A-01
- **Text (verbatim):** "we compare in Figure 1 two six-probe Hall bars fabricated from the same InAs/GaInSb/InAs TQW wafer, differing only in their gate dielectrics: SiO₂/Si₃N₄ and HfO₂"
- **Location:** p.3, para 2; S1
- **Type:** method
- **Tier:** 1, a statement of device design
- **Headline:** no
- **Evidence offered in the paper:** S1 device description (≈100 nm SiO₂/Si₃N₄ vs ≈75 nm HfO₂); Fig. 1 schematics
- **Supplementary material:** partly needed, available
- **Checklist items:** P-28, P-12

### A-02
- **Text (verbatim):** "The two dielectrics differ substantially in their relative permittivities, with estimated values of approximately 5–6 for SiO₂/Si₃N₄ [50] and 15–20 for HfO₂ [43]."
- **Location:** p.3, para 2
- **Type:** citation
- **Tier:** 1, literature values for standard dielectrics
- **Headline:** no
- **Evidence offered in the paper:** asserted from [50], [43]; not measured on these devices
- **References cited for it:** [50], [43]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "the band dispersion exhibiting an inverted gap of approximately 30 meV" … "with a calculated inverted gap of 39 meV instead of 30 meV"
- **Location:** p.3 para 2; p.6 para 3; Fig. 1(a) inset; S1
- **Type:** model
- **Tier:** 1, standard band-structure calculation for a known heterostructure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) inset; method of calculation not stated
- **References cited for it:** [47], [48] (by context)
- **Supplementary material:** partly needed, available (layer thicknesses in S1)
- **Checklist items:** P-24

### A-04
- **Text (verbatim):** "The four-probe resistances measured at each gate voltage are fitted simultaneously with a model of a two-dimensional bulk sheet of conductivity σb bordered by edge channels of edge conductivity Ge … For diffusive helical edges, the backscattering length follows as λ = Ge·h/e²."
- **Location:** p.4 para 3; S3
- **Type:** method
- **Tier:** 2, a recent method applied to new devices
- **Headline:** no
- **Evidence offered in the paper:** S3 description; Ref. [19]
- **References cited for it:** [19]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-17, P-18, P-24, P-25, P-27

### A-05
- **Text (verbatim):** "We first verify that bulk conduction is negligible near the charge neutrality point in both devices (bulk conductance is about 1 % or less of the edge conductance, Fig. S1)."
- **Location:** p.4 para 3; S3; Fig. S1
- **Type:** observation
- **Tier:** 2, required for interpreting the λ values
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1 (Vg,min = −5 V only)
- **Depends on:** A-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-16, P-10

### A-06
- **Text (verbatim):** "For the SiO₂/Si₃N₄ device, a single Ge reproduces all configurations, indicating homogeneous edges. The larger uncertainties for the HfO₂ device in Fig. 2(b) reflect a slight variation in λ between individual edge segments."
- **Location:** p.4 para 3
- **Type:** observation
- **Tier:** 1, a fit-quality statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; no residuals or per-configuration comparison shown
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17, P-26

### A-07
- **Text (verbatim):** "we study a Corbino disk, whose geometry allows bulk transport to be measured independently of edge conduction … Assuming negligible contact resistance, the bulk sheet resistivity is obtained from ρb = 2πR/ln(D2/D1)"
- **Location:** p.6 para 3
- **Type:** method
- **Tier:** 1, standard Corbino analysis
- **Headline:** no
- **Evidence offered in the paper:** formula; D1, D2 given; contact resistance not measured
- **Supplementary material:** partly needed, available (S2 measurement conditions)
- **Checklist items:** P-19, P-20, P-21, P-23

## Group B: Gate training and edge backscattering in Hall bars

### B-01
- **Text (verbatim):** "In both devices, training shifts the maximum resistance toward more negative gate voltages and strongly modifies its magnitude. The peak resistance initially decreases from approximately 120 to 74 kΩ for SiO₂/Si₃N₄ and from 60 to 44 kΩ for HfO₂, before increasing again with further training."
- **Location:** p.4 para 1; Fig. 1
- **Type:** observation
- **Tier:** 1, direct reading of raw data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-22

### B-02
- **Text (verbatim):** "While the shift of the resistance maximum is consistent with charge trapping [21,44], the reduction in its magnitude suggests enhanced edge conduction, provided that the bulk remains insulating."
- **Location:** p.4 para 1
- **Type:** interpretation
- **Tier:** 1, standard interpretation of hysteretic gate shifts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; refs
- **References cited for it:** [21], [44]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-03
- **Text (verbatim):** "With successive training cycles, λ increases from (3.0 ± 0.4) to (5.2 ± 0.1) µm for SiO₂/Si₃N₄ and from (5.0 ± 0.9) to (7.8 ± 0.9) µm for HfO₂, before decreasing again."
- **Location:** p.5 para 1; Fig. 2
- **Type:** quantity
- **Tier:** 2, new extracted values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (up-sweeps)
- **Depends on:** A-04, A-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-5, P-13, P-27

### B-04
- **Text (verbatim):** "In contrast, the mean down-sweep values remain approximately constant at (2.6 ± 0.2) and (4.4 ± 0.9) µm, respectively."
- **Location:** p.5 para 1; Fig. 2 (dashed lines)
- **Type:** quantity
- **Tier:** 2, new extracted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 dashed lines only; individual down-sweep λ values not shown
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-13

### B-05
- **Text (verbatim):** "Gate training increases these lengths by about 100 % for SiO₂/Si₃N₄ and 77 % for HfO₂, reaching 7.8 µm with HfO₂."
- **Location:** abstract; p.5 para 1 ("Relative to these down-sweep values, the optimized up-sweeps yield increases of approximately 100 % and 77 %"); p.10
- **Type:** quantity
- **Tier:** 2, a new effect size within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; ratio of max up-sweep λ to mean down-sweep λ
- **Depends on:** B-03, B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4, P-6, P-13

### B-06
- **Text (verbatim):** "Importantly, HfO₂ exhibits longer backscattering lengths than SiO₂/Si₃N₄ in all three states: at the optimum (7.8 versus 5.2 µm), after the first training cycle (5.0 versus 3.0 µm), and in the down sweeps (4.4 versus 2.6 µm)."
- **Location:** p.5 para 1; abstract ("Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields longer edge backscattering lengths in Hall bars."); p.10
- **Type:** comparison
- **Tier:** 2, a new comparison between device types
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a) vs 2(b); one device each
- **Depends on:** A-01, B-03, B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-13, P-28, P-8

### B-07
- **Text (verbatim):** "For both dielectrics, λ initially increases while ΔV is approximately zero, whereas the subsequent development of pronounced hysteresis is accompanied by a reduction in λ."
- **Location:** p.5 para 2; Fig. 2
- **Type:** observation
- **Tier:** 1, direct reading of Fig. 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (λ and ΔV on shared axis)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-08
- **Text (verbatim):** "This common behavior points to two competing processes: one that improves helical-edge transport, plausibly through a favorable rearrangement of trapped charges and the local potential landscape, and another, associated with increasing hysteresis, that counteracts this improvement."
- **Location:** p.5 para 2
- **Type:** interpretation
- **Tier:** 2, a mechanistic interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 correlation
- **References cited for it:** [51]–[53]
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-09
- **Text (verbatim):** "the correlation between hysteresis and the reduction of λ suggests that reducing hysteresis may allow further increases of the edge backscattering length."
- **Location:** p.5 para 2; p.10 ("suggesting that further gains may be achievable through improved dielectric quality and interface passivation")
- **Type:** significance
- **Tier:** 2, a forward-looking inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 correlation
- **Depends on:** B-07, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Dielectric mechanism

### C-01
- **Text (verbatim):** "The larger λ observed with HfO₂ suggests that the dielectric environment provides an additional degree of control over helical-edge transport."
- **Location:** p.5 para 3
- **Type:** interpretation
- **Tier:** 2, attributes a device difference to one variable
- **Headline:** no
- **Evidence offered in the paper:** B-06
- **Depends on:** B-06, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-28

### C-02
- **Text (verbatim):** "For a given electrostatic disorder, a higher oxide permittivity, as found in HfO₂, suppresses more effectively Coulomb-potential fluctuations [36,54], potentially modifying the energy alignment, occupation, and coupling of localized states involved in edge backscattering."
- **Location:** p.5–6
- **Type:** citation
- **Tier:** 1, a standard screening argument
- **Headline:** no
- **Evidence offered in the paper:** refs
- **References cited for it:** [36], [54]
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "dielectric screening can weaken electron–electron interactions along the helical edge, as experimentally demonstrated in WTe₂ quantum spin Hall systems [55]."
- **Location:** p.6 para 1
- **Type:** citation
- **Tier:** 1, a literature result
- **Headline:** no
- **Evidence offered in the paper:** ref
- **References cited for it:** [55], [56]
- **Supplementary material:** not needed

## Group D: Corbino bulk resistivity

### D-01
- **Text (verbatim):** "As can be seen, gate training increases the maximum bulk resistivity at all temperatures shown."
- **Location:** p.7 para 2; Fig. 3
- **Type:** observation
- **Tier:** 2, new observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (4.2, 30, 60 K)
- **Depends on:** A-07
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-22, P-29

### D-02
- **Text (verbatim):** "Corbino measurements reveal a fourfold higher maximum bulk resistivity at 4.2 K, with gains persisting to at least 80 K."
- **Location:** abstract; p.7 ("At 4.2 K, the maximum bulk resistivity increases by approximately a factor of four, while a gain of more than a factor of two persists at 60 K.")
- **Type:** quantity
- **Tier:** 2, new effect size
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4(b)
- **Depends on:** A-07, D-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-13, P-29, P-19

### D-03
- **Text (verbatim):** "Gate training increases the maximum bulk resistivity by approximately 300 % at 4.2 K, 120 % at 60 K, and 60 % at 80 K."
- **Location:** p.7 para 3; Fig. 4(b); p.10
- **Type:** quantity
- **Tier:** 2, new effect sizes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### D-04
- **Text (verbatim):** "Importantly, the extracted bulk gap energy remains approximately unchanged upon gate training and close to the calculated value of 39 meV (Fig. 4(c))."
- **Location:** p.7 para 3; Fig. 4(c); abstract ("despite an unchanged bulk gap")
- **Type:** comparison
- **Tier:** 1, Arrhenius extraction compared with a calculation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** A-03, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-24, P-27, P-19

### D-05
- **Text (verbatim):** "Corbino measurements thus directly establish improved bulk insulation persisting to elevated temperatures without a corresponding change in the extracted gap, consistent with suppressed disorder-assisted conduction."
- **Location:** p.7 para 3
- **Type:** interpretation
- **Tier:** 2, a mechanistic interpretation
- **Headline:** no
- **Evidence offered in the paper:** D-02, D-04
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Low-temperature hopping

### E-01
- **Text (verbatim):** "the temperature dependence is well described by two-dimensional Mott variable-range hopping … although Efros–Shklovskii (ES) hopping also provides acceptable fits over this limited temperature range [61]"
- **Location:** p.9 para 1; Fig. 5(a); S5
- **Type:** model
- **Tier:** 2, model choice over a narrow range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(a) (Mott fits only); S5 text
- **References cited for it:** [59], [60], [61]
- **Supplementary material:** partly needed, partly available (ES fits not supplied)
- **Checklist items:** P-24, P-26

### E-02
- **Text (verbatim):** "Compared with the untrained down-sweep (TM ≈ 97 K, ρ₀ ≈ 2.1 h/e²), gate training increases TM, reaching a maximum of approximately 166 K at Vg,min = −1 V. At this training voltage, ρ₀ also reaches its maximum of approximately 5.6 h/e²"
- **Location:** p.9 para 2; Fig. 5(b, c)
- **Type:** quantity
- **Tier:** 2, new fitted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b, c)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-25, P-27

### E-03
- **Text (verbatim):** "For ES hopping, assuming a given effective dielectric constant yields ξ ≈ 250–350 nm."
- **Location:** p.9 para 3 (refers to "see Supporting Information")
- **Type:** quantity
- **Tier:** 2, model-dependent derived values
- **Headline:** no
- **Evidence offered in the paper:** asserted; the ES calculation, the dielectric constant used and TES values are not in S5
- **References cited for it:** [63]
- **Depends on:** E-01
- **Supplementary material:** fully needed, not available (S5 has no ES estimate)
- **Checklist items:** P-4, P-15

### E-07
- **Text (verbatim):** "For Mott hopping, assuming that the density of localized states near the Fermi level is predominantly determined by gate screening yields ξ ≈ 300–400 nm (see Supporting Information)."
- **Location:** p.9 para 3; S5
- **Type:** quantity
- **Tier:** 2, model-dependent derived values
- **Headline:** no
- **Evidence offered in the paper:** S5 worked estimate (α ≈ 0.1, d = 120 nm, κ ≈ 17.4, TM = 130 K → ξ ≈ 350 nm)
- **References cited for it:** [60], [63], SI [7]
- **Depends on:** E-01, E-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-15

### E-04
- **Text (verbatim):** "they substantially exceed the characteristic decay length of a state in an intact gap, ħv/Δ ≈ 20–25 nm [36,62] … This comparison may favor a picture of charge-carrier hopping between extended electron and hole puddles separated by narrow tunnel barriers, as described in Ref. [36]"
- **Location:** p.9 para 3
- **Type:** interpretation
- **Tier:** 2, mechanistic interpretation
- **Headline:** no
- **Evidence offered in the paper:** E-03 vs decay length
- **References cited for it:** [36], [62]
- **Depends on:** E-03, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-05
- **Text (verbatim):** "the observed increase may reflect a reduction of the localization length and hence weaker tunnel coupling between localized states, provided that g and κ remain approximately unchanged upon training in the respective models."
- **Location:** p.9–10
- **Type:** interpretation
- **Tier:** 2, model-conditional inference
- **Headline:** no
- **Evidence offered in the paper:** E-02 and formulas from [60], [63]
- **References cited for it:** [60], [63]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-25

### E-06
- **Text (verbatim):** "Low-temperature data are consistent with variable-range hopping, whose training-dependent parameters suggest modified disorder-assisted conduction despite an unchanged bulk gap."
- **Location:** abstract; p.10 ("These observations are consistent with a rearrangement of trapped charges that modifies the electrostatic potential landscape")
- **Type:** interpretation
- **Tier:** 2, mechanistic synthesis
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Fig. 4(c)
- **Depends on:** E-01, E-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

## Group F: Cross-wafer comparison and significance

### F-01
- **Text (verbatim):** "The sample with the smaller calculated inverted gap of 30 meV exhibits a higher residual bulk resistivity than the sample with a 39 meV gap (Table S1, Supporting Information)."
- **Location:** p.11 para 1; S4; Table S1
- **Type:** comparison
- **Tier:** 2, a cross-wafer comparison
- **Headline:** yes
- **Evidence offered in the paper:** Table S1 (no uncertainties)
- **Depends on:** A-04, A-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12, P-13, P-28

### F-02
- **Text (verbatim):** "On the same wafer, the multiprobe analysis of the Hall bar agrees with the direct measurement on the Corbino disk, which supports the multiprobe extraction."
- **Location:** S4
- **Type:** comparison
- **Tier:** 1, a cross-check
- **Headline:** no
- **Evidence offered in the paper:** Table S1 (3.3 vs 2.9 MΩ/□)
- **Depends on:** A-04, A-07
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-13

### F-03
- **Text (verbatim):** "We demonstrate that dielectric engineering and electrostatic control provide complementary routes to simultaneously strengthen edge transport and bulk insulation in InAs/GaInSb/InAs trilayer quantum wells."
- **Location:** abstract; p.10 ("our results establish dielectric engineering and electrostatic gate training as complementary routes to simultaneously improving edge transport and bulk insulation in quantum spin Hall devices, even at elevated temperatures")
- **Type:** significance
- **Tier:** 2, synthesis of the paper's results
- **Headline:** yes
- **Evidence offered in the paper:** B-05, B-06, D-02
- **Depends on:** B-05, B-06, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-04
- **Text (verbatim):** "These findings highlight two approaches to optimizing quantum spin Hall transport beyond band-gap engineering, offering a promising route toward robust operation at 77 K and above."
- **Location:** abstract; p.11 ("offer a promising route towards robust and reproducible QSH device operation at 77 K and above in this material system")
- **Type:** significance
- **Tier:** 2, forward-looking significance
- **Headline:** yes
- **Evidence offered in the paper:** D-03 (60 % at 80 K); no edge data above 4.2 K
- **Depends on:** F-03, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### F-05
- **Text (verbatim):** "Taken together, the improvements in edge transport and bulk insulation suggest that electrostatic disorder plays an important role in limiting both transport channels in quantum spin Hall insulators"
- **Location:** p.10 para 1
- **Type:** interpretation
- **Tier:** 2, a general mechanistic inference
- **Headline:** no
- **Evidence offered in the paper:** B-08, D-05, E-06
- **Depends on:** B-08, D-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-06
- **Text (verbatim):** "While the gap energy still is important to maximize for higher-temperature operation, the main limiting factor to at least achieve the quantum spin Hall effect reproducibly around the temperature of liquid nitrogen (T = 77 K) is the material quality in these systems."
- **Location:** S4
- **Type:** interpretation
- **Tier:** 2, a general conclusion from four devices
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Depends on:** F-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-28

### F-07
- **Text (verbatim):** "convincing transport demonstrations approaching liquid-nitrogen temperatures remain rare [9,12]."
- **Location:** p.2 para 1
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** refs
- **References cited for it:** [9], [12]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Residual bulk conduction and finite edge backscattering lengths limit…" | F-07 (background framing; not a result) |
| Abstract 2: "We demonstrate that dielectric engineering and electrostatic control…" | F-03 |
| Abstract 3: "Replacing SiO₂/Si₃N₄ with HfO₂ as the gate dielectric yields…" | B-06, C-01 |
| Abstract 4: "Gate training increases these lengths by about 100 %…" | B-03, B-04, B-05 |
| Abstract 5: "Its benefits extend beyond edge transport: Corbino measurements…" | D-01, D-02, D-03 |
| Abstract 6: "Low-temperature data are consistent with variable-range hopping…" | E-01, E-02, E-06, D-04 |
| Abstract 7: "These findings highlight two approaches…" | F-04 |
| Conclusion p.10 para 2: "In conclusion, our results establish dielectric engineering…" | F-03 |
| Conclusion p.10 para 2: "Hall-bar measurements show substantially longer edge backscattering lengths…" | B-06 |
| Conclusion p.10 para 2: "Gate training increases the backscattering length by approximately 100 % and 77 %…" | B-03, B-05 |
| Conclusion p.10 para 2: "The training-induced improvement continues until pronounced gate-voltage hysteresis develops…" | B-07, B-09 |
| Conclusion p.10 para 3: "Beyond its established benefit for edge transport…" | D-01, D-02 |
| Conclusion p.10 para 3: "The maximum bulk resistivity increases by up to 300 % at 4.2 K…" | D-03 |
| Conclusion p.10 para 3: "This enhancement occurs at an approximately unchanged extracted bulk gap." | D-04 |
| Conclusion p.11: "The low-temperature resistivity is consistent with variable-range hopping…" | E-01, E-06 |
| Conclusion p.11: "The suppression of residual bulk conduction is particularly important…" | F-04 |
| Conclusion p.11 para 2: "The sample with the smaller calculated inverted gap of 30 meV…" | F-01 |
| Conclusion p.11 para 2: "Although this comparison does not isolate the influence of gap size…" | F-01, F-06 |
| Conclusion p.11 para 2: "Alongside continued improvements in material quality…" | F-04 |
| Conclusion p.11 para 2: "These approaches may also be applicable to other QSH…" | F-04 |
| p.10 para 1: "Taken together, the improvements in edge transport and bulk insulation…" | F-05 |

## Reading list for Phase 4

- [19] Benlemqwanssa et al., PR Applied 22, 064059 (2024): basis of the multiprobe method behind every λ (B-03 to B-06, A-04, A-05, F-01).
- [36] Huang et al., PRB 105, 054206 (2022): theoretical basis of the puddle picture and the decay length (E-04, C-02).
- [63] Aleiner & Shklovskii, PRB 49, 13721 (1994): source of the TES and g(0) formulas (E-03, E-05).
- [12] Meyer et al., Sci. Adv. 11, eadz2408 (2025): prior elevated-temperature QSH in this platform; benchmark for F-04 and F-07.
