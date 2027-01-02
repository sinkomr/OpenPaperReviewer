# Phase 2: Claims registry

## Group A: Framework and baseline measurements

### A-01
- **Text (verbatim):** "The simultaneous increase of both HVT and LVT can be attributed to the accumulation of negative charge in oxide traps due to electron trapping, which increases the flat-band voltage"
- **Location:** Sec. 2.1, p.6, Fig. 3a
- **Type:** interpretation
- **Tier:** 1, standard device physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Sec. S1
- **References cited for it:** [19], [22]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-11

### A-02
- **Text (verbatim):** "Beyond the VT shifts, the curves reveal cycling-induced subthreshold swing (SS) degradation, consistent with increased electrically active trapping near the FeFET channel"
- **Location:** Sec. 2.1, p.6, Fig. 3b,c
- **Type:** observation
- **Tier:** 1, visible in curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,c; Sec. S3
- **References cited for it:** [23], [24], [25]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "Conversely, MW closure without corresponding SS degradation suggests that recoverable charge trapping or incomplete polarization switching, rather than irreversible trap generation, dominates the observed behavior."
- **Location:** Sec. 2.1, p.6
- **Type:** interpretation
- **Tier:** 2, diagnostic rule used later
- **Headline:** no
- **Evidence offered in the paper:** asserted; Sec. S3
- **References cited for it:** [23], [26]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14, P-18

### A-04
- **Text (verbatim):** "Each investigated measurement configuration was evaluated on at least three devices to verify reproducibility."
- **Location:** Sec. 4.1, p.21
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: Unipolar cycling

### B-01
- **Text (verbatim):** "the LVT shifts upward with cycling, consistent with accumulated electron trapping, while the HVT shifts downward, consistent with positive charge trapping"
- **Location:** Sec. 2.2, p.7, Fig. 4a-c
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a-c
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16

### B-02
- **Text (verbatim):** "At ~108 cycles, the threshold voltage measured following the program (PRG) routine exceeds that measured following the erase (ERS) routine which is opposite to the expected effect of ferroelectric polarization."
- **Location:** Sec. 2.2, p.7-8, Fig. 4c
- **Type:** observation
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [28]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-03
- **Text (verbatim):** "the shifts in Figure 4f,i are small because the bipolar readout begins with a pulse of opposite polarity to the cycling pulse, which promotes detrapping before the transfer characteristics are measured."
- **Location:** Sec. 2.2, p.9, Fig. 4d-i
- **Type:** interpretation
- **Tier:** 2, mechanism of readout effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d-o
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-04
- **Text (verbatim):** "the SS of the curve used for LVT extraction increases from 160 to 220 mV/dec between 10 and 108 cycles, while that of the HVT curve increases from 140 to 235 mV/dec."
- **Location:** Sec. 2.2, p.9, Fig. 4d,e
- **Type:** quantity
- **Tier:** 1, simple extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d,e
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-05
- **Text (verbatim):** "the first measured VT remains affected by accumulated charge. By contrast, the second state is measured after an intervening opposite-polarity pulse and is therefore less affected by the trapped charge."
- **Location:** Sec. 2.2, p.9, Fig. 4j-o
- **Type:** interpretation
- **Tier:** 1, follows from B-03
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4j-o
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group C: Readout scheme under bipolar cycling

### C-01
- **Text (verbatim):** "Unipolar readout exhibits rapid MW closure"
- **Location:** Sec. 2.2, p.9, Figs. 5a, S3a
- **Type:** observation
- **Tier:** 1, shown twice
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5a, S3a
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-12

### C-02
- **Text (verbatim):** "bipolar readout protocols that probe both low- and high-threshold-voltage states after each cycling interval can substantially inflate the apparent endurance when the parameters are not carefully optimized, yielding values exceeding 108 cycles."
- **Location:** Abstract, p.1; Figs. 5, S3
- **Type:** interpretation
- **Tier:** 2, central methodological result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6, S3, 8
- **References cited for it:** [18]
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-8, P-14

### C-03
- **Text (verbatim):** "This disparity arises from unoptimized measurement conditions that do not allow trapped charge to fully relax between cycling pulses."
- **Location:** Sec. 2.2, p.9
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 8
- **References cited for it:** [18]
- **Depends on:** C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-17

### C-04
- **Text (verbatim):** "While both approaches capture endurance under optimized parameters, unoptimized conditions introduce a dependence on the chosen readout scheme."
- **Location:** Sec. 1, p.3-4
- **Type:** comparison
- **Tier:** 2, premise of the framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-05
- **Text (verbatim):** "The residual charge screens the gate field, such that the subsequent pulses (red) induce only partial polarization reversal. The bipolar readout pulses, however, still fully switch it."
- **Location:** Sec. 2.2, p.11, Fig. 6a
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (schematic)
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-14

### C-06
- **Text (verbatim):** "this memory-window closure does not itself indicate irreversible structural degradation, rather, it reveals that the cycling pulses no longer fully switch the ferroelectric."
- **Location:** Sec. 2.2, p.11
- **Type:** interpretation
- **Tier:** 2, core artifact/degradation separation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5b-e, S3
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-14

### C-07
- **Text (verbatim):** "d,e) Corresponding ID-VGS transfer characteristics measured using unipolar readout, showing only minor changes in SS over the same cycling range."
- **Location:** Fig. 5 caption, p.10
- **Type:** observation
- **Tier:** 1, checkable from the plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-08
- **Text (verbatim):** "Under the investigated conditions, no significant difference was observed between the two sequences"
- **Location:** Sec. 2.2, p.12, Fig. S4
- **Type:** comparison
- **Tier:** 1, routine control
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7, P-12

### C-09
- **Text (verbatim):** "Measurements performed under nonoptimized conditions similarly show prolonged apparent endurance for both PN and NP readout."
- **Location:** Sec. S5, p.30
- **Type:** observation
- **Tier:** 1, supporting statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Sampling metric

### D-01
- **Text (verbatim):** "at VGS=0V the current state separation appears to vanish after approximately 102 cycles, whereas for VGS=1.25 V it persists up to approximately 104 cycles."
- **Location:** Sec. 2.2, p.12, Fig. 7b
- **Type:** observation
- **Tier:** 1, follows from VT drift
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "VT-based MW evolution using the same bulk-device measurement shown in Figure 3."
- **Location:** Fig. 7 caption, p.12
- **Type:** method
- **Tier:** 1, checkable from plots
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 7, 10
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group E: Cycling delay, amplitude and edge time

### E-01
- **Text (verbatim):** "the extracted endurance depends strongly on the cycling conditions, readout scheme, and pulse parameters."
- **Location:** Abstract, p.1
- **Type:** observation
- **Tier:** 1, well supported
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 8, 9, S3, S5
- **References cited for it:** [18], [20]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3

### E-02
- **Text (verbatim):** "reducing the cycling inter-pulse delay by four orders of magnitude increases the apparent endurance by approximately four orders of magnitude"
- **Location:** Abstract, p.1; Fig. 8
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8a
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7, P-12

### E-03
- **Text (verbatim):** "Further evidence of the artificially extended endurance is provided by the LVT evolution in Figure 8a."
- **Location:** Sec. 2.3, p.13, Fig. 8a
- **Type:** interpretation
- **Tier:** 2, offered as independent evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a upper axis
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### E-04
- **Text (verbatim):** "In our measurement, the apparent artificial improvement in endurance originates from accumulated trapped charge, which cannot fully detrap when tD is too short."
- **Location:** Sec. 2.3, p.13
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 8
- **References cited for it:** [18], [21]
- **Depends on:** E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-14, P-17

### E-05
- **Text (verbatim):** "non-optimized conditions can either accelerate apparent memory-window closure or artificially extend the extracted endurance."
- **Location:** Abstract, p.1
- **Type:** interpretation
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 8, 9, S3
- **References cited for it:** [18]
- **Depends on:** C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-9

### E-06
- **Text (verbatim):** "the cycling-pulse amplitude likewise exerts a strong influence."
- **Location:** Abstract, p.1; Fig. 9
- **Type:** observation
- **Tier:** 1, shown
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9a
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-07
- **Text (verbatim):** "insufficient cycling pulse amplitude similarly suppresses full polarization switching,[36] reducing per-cycle FeFET fatigue and artificially extending apparent endurance."
- **Location:** Sec. 2.3, p.15, Fig. 9
- **Type:** interpretation
- **Tier:** 2, stated as general effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### E-08
- **Text (verbatim):** "For VN=-3.5 V, the MW closes within ~104 cycles via symmetric HVT and LVT convergence, accompanied by negligible SS degradation"
- **Location:** Sec. 2.3, p.15, Fig. 9a,d,e
- **Type:** observation
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a,d,e
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-09
- **Text (verbatim):** "the 50 ns condition exhibits a substantially longer apparent endurance than the 500 ns condition."
- **Location:** Sec. S6, p.31, Fig. S5a
- **Type:** observation
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5a
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7

### E-10
- **Text (verbatim):** "the longer 500 ns pulses provide a longer high-field interval, allowing more effective charge detrapping and polarization reversal during cycling, such that a larger fraction of the cycling pulses remains effective."
- **Location:** Sec. S6, p.31
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **References cited for it:** [21]
- **Depends on:** E-09
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6, P-14

## Group F: Benchmarking and conclusions

### F-01
- **Text (verbatim):** "Although the TW device appears to exhibit higher endurance, this apparent improvement is probably attributed to its longer charge detrapping time compared with the bulk device."
- **Location:** Sec. 2.4, p.17, Fig. 10
- **Type:** interpretation
- **Tier:** 2, benchmarking example
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **References cited for it:** [18]
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15, P-17

### F-02
- **Text (verbatim):** "the BW-UR scheme serves as an effective diagnostic benchmark, where rapid MW closure driven by simultaneous LVT elevation and HVT reduction indicates measurement artifacts from incompatible cycling parameters rather than device degradation."
- **Location:** Sec. 2.4, p.19
- **Type:** method
- **Tier:** 2, recommendation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, S3
- **Depends on:** C-06
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-14

### F-03
- **Text (verbatim):** "tracking the evolution of the full transfer characteristics, rather than relying on a single readout metric, enables a more reliable assessment of endurance by resolving both threshold-voltage shifts and subthreshold-swing degradation."
- **Location:** Abstract, p.1
- **Type:** method
- **Tier:** 1, good practice
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3-5, 7-10
- **Supplementary material:** not needed
- **Checklist items:** P-18

### F-04
- **Text (verbatim):** "this work provides an experimental framework for separating measurement artifacts from endurance degradation and for establishing reliable benchmarks for HfOₓ-based FeFETs."
- **Location:** Abstract, p.1
- **Type:** significance
- **Tier:** 2, overall claim
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Sec. 2.4
- **Depends on:** C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-1, P-5, P-9, P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Ferroelectric field-effect transistors..." | E-01 (background; no separate claim) |
| Abstract 2: "Meaningful comparison..." | F-04 |
| Abstract 3: "Here, we show..." | E-01 |
| Abstract 4: "In particular, bipolar readout..." | C-02 |
| Abstract 5: "For example, reducing..." | E-02, E-06 |
| Abstract 6: "These results show..." | E-05 |
| Abstract 7: "Moreover, tracking..." | F-03 |
| Abstract 8: "Overall, this work..." | F-04 |
| Conclusions 1: cross-study comparisons limited by scheme dependence | E-01 |
| Conclusions 2: tD and amplitude dictate detrapping and switching | C-03, E-04, E-06 |
| Conclusions 3: partial switching can inflate endurance | C-02, E-05, E-07 |
| Conclusions 4: bipolar read masks, unipolar diagnoses | C-02, C-05, C-06, F-02 |
| Conclusions 5: analyse ID-VGS curves | F-03, A-02 |
| Conclusions 6: conditions tailored to stack; standardized reporting | F-01, F-04 |

## Reading list for Phase 4

[18] (high). [20], [28], [22], [23], [26] (medium, cited for specific claims). [19], [21] recorded in the citations table.
