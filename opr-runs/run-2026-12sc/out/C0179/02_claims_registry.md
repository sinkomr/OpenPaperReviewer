# Phase 2: Claims registry

## Group A: Architecture and theory

### A-01
- **Text (verbatim):** "We experimentally demonstrate a balanced architecture that ... by spatially separating the amplified signal from the output pump and generated idler"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new hardware result within an established idea
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5, 7
- **References cited for it:** [16]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### A-02
- **Text (verbatim):** "doubles the instantaneous image-rejected bandwidth available to a 3WM TWPA"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, quantitative gain over a single TWPA
- **Headline:** yes
- **Evidence offered in the paper:** inferred from Eqs. 16-17 and Fig. 4; no single-TWPA comparison
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "Thus, while the amplified signal fields remain in phase between the two TWPAs, both the pump and the generated idler are in anti-phase."
- **Location:** Sec. 2.2
- **Type:** model
- **Tier:** 1, textbook 3WM phase matching
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 6-13
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-04
- **Text (verbatim):** "so that the gain measured at the signal port is, ideally, equal to the gain of either constituent TWPA"
- **Location:** Sec. 2.2
- **Type:** model
- **Tier:** 1, linear-network algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 18-20
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-05
- **Text (verbatim):** "the same expression applies to the in-phase component after interchanging the desired and isolated output ports"
- **Location:** Sec. 2.3, Eqs. 21-25
- **Type:** model
- **Tier:** 1, first-order error analysis
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 21-25
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-06
- **Text (verbatim):** "this results in an expected 𝑅𝑖 = 1 (0 dB) at 𝜔 𝑑 = 𝜔 𝑝 /2, exactly as is seen in our experimental results in Figure 7"
- **Location:** App. 6.4
- **Type:** comparison
- **Tier:** 1, expected behaviour at degeneracy
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 37-45, Figs. 4, 7
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group B: Components and calibration

### B-01
- **Text (verbatim):** "These devices individually show approximately 17 dB of gain, with at least 15 dB gain spanning an octave from 1.5–3.2 GHz"
- **Location:** Sec. 3.1, Fig. 2
- **Type:** quantity
- **Tier:** 1, routine gain measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### B-02
- **Text (verbatim):** "with a nearly identical gain profile for the two devices excluding variations in the standing-wave ripple"
- **Location:** Sec. 3.1
- **Type:** observation
- **Tier:** 1, direct comparison of two traces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "we therefore define the working range for this balanced TWPA from 1.8–3.2 GHz"
- **Location:** Sec. 3.2, Fig. 3
- **Type:** method
- **Tier:** 1, choice of analysis band
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "Therefore, we do not anticipate the image or pump rejection ratio to exceed this level even with a pair of perfectly identical TWPAs"
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 1, estimate from a reference measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 blue trace
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12

### B-05
- **Text (verbatim):** "we can estimate that the phase imbalance in the two TWPAs is below 35◦ at these frequencies"
- **Location:** Sec. 3.3
- **Type:** quantity
- **Tier:** 1, bound from measured leakage
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, App. 6.2
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-06
- **Text (verbatim):** "This translates to about 0.05% difference in electrical length between the two TWPAs used in this experiment."
- **Location:** App. 6.2
- **Type:** quantity
- **Tier:** 1, one-step derived number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, Eq. 35
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-07
- **Text (verbatim):** "we estimate that the average normal-state sheet resistance of the superconducting film varied by about 0.05% between the two TWPAs"
- **Location:** Sec. 4.1
- **Type:** interpretation
- **Tier:** 2, attributes the imbalance to one film parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, Eqs. 35-36
- **References cited for it:** [33]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

## Group C: Balanced performance

### C-01
- **Text (verbatim):** "we demonstrate approximately 20 dB of signal gain across nearly an octave of bandwidth"
- **Location:** Abstract; Sec. 3.3; Sec. 5
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### C-02
- **Text (verbatim):** "together with pump rejection below –20 dB"
- **Location:** Abstract; Sec. 3.3, Fig. 5
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### C-03
- **Text (verbatim):** "and an average image rejection of approximately –15 dB over the operating band"
- **Location:** Abstract; Secs. 3.3, 5; Fig. 4
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-11

### C-04
- **Text (verbatim):** "We see that the idler rejection ratio averages at the –15 dB level, closely corresponding to the imbalance measured in the bare back-to-back hybrid configuration shown in Figure 3"
- **Location:** Sec. 3.3
- **Type:** comparison
- **Tier:** 1, reading of two plots
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-05
- **Text (verbatim):** "resulting in the imbalance shown in Figure 3 and limiting our image rejection ratio to the –15 dB level"
- **Location:** Sec. 4.1
- **Type:** interpretation
- **Tier:** 2, causal attribution that guides the improvement route
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 6
- **References cited for it:** [33]
- **Depends on:** B-07, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12

### C-06
- **Text (verbatim):** "This is an expected result corresponding to the point where the 3WM signal and idler are at the same frequency"
- **Location:** Sec. 3.3
- **Type:** interpretation
- **Tier:** 1, follows from energy conservation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4, App. 6.4
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-07
- **Text (verbatim):** "The leaked pump power to the signal output port is thus well below the saturation power of a typical cryogenic HEMT"
- **Location:** Sec. 3.3
- **Type:** interpretation
- **Tier:** 1, compatibility statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 and an unexplained 25 dB offset
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group D: Gain ripple

### D-01
- **Text (verbatim):** "The directly transmitted signal scales as cos(𝛿/2), whereas the first reflected contribution scales as cos(3𝛿/2), the second as cos(5𝛿/2), and so on."
- **Location:** Sec. 4.2, Eqs. 26-34
- **Type:** model
- **Tier:** 1, geometric-series algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 26-34
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-02
- **Text (verbatim):** "even small imbalances in the relative phase of the two arms, 𝛿, would result in suppression of the gain ripple"
- **Location:** Sec. 4.2
- **Type:** model
- **Tier:** 2, proposed benefit
- **Headline:** no
- **Evidence offered in the paper:** Eq. 33
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-03
- **Text (verbatim):** "we see a reduction in gain ripple compared to the individual TWPA case in the 2.4–3 GHz regime"
- **Location:** Sec. 4.2
- **Type:** observation
- **Tier:** 1, comparison of two plots
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 4
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-04
- **Text (verbatim):** "This explains the results of Figure 4 ... This occurs primarily in the frequency range at which the imbalance of the two TWPAs starts to increase, as shown in Figure 3."
- **Location:** Sec. 4.2
- **Type:** interpretation
- **Tier:** 2, mechanism for an observed improvement
- **Headline:** no
- **Evidence offered in the paper:** Eq. 33, Figs. 3, 4
- **Depends on:** D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-14

### D-05
- **Text (verbatim):** "there is a possible trade-off between optimising for very high levels of idler rejection or, alternatively, leaving small imbalances and benefiting from the slightly reduced gain ripple"
- **Location:** Sec. 4.2; Sec. 5
- **Type:** interpretation
- **Tier:** 2, design recommendation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 33-34
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Conclusions and implications

### E-01
- **Text (verbatim):** "This provides a practical means of separating the signal from the idler and pump without sacrificing the original gain-bandwidth performance of TWPAs."
- **Location:** Sec. 5
- **Type:** comparison
- **Tier:** 2, performance comparison
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 4
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### E-02
- **Text (verbatim):** "These results establish balanced TWPAs as a practical approach to broadband parametric amplification"
- **Location:** Abstract; Sec. 5
- **Type:** significance
- **Tier:** 2, readiness statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **References cited for it:** [16]
- **Depends on:** A-01, C-01, C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-13

### E-03
- **Text (verbatim):** "These results establish the balanced TWPA as a practical route towards broadband, low-noise parametric amplification"
- **Location:** Sec. 5
- **Type:** significance
- **Tier:** 2, performance property not measured
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-04
- **Text (verbatim):** "enabling improved contamination free bandwidth and eliminating the need for complex filtering"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, practical benefit claimed
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-05
- **Text (verbatim):** "maintaining good pump and idler rejection levels across an approximately 2:1 bandwidth"
- **Location:** Sec. 4
- **Type:** observation
- **Tier:** 1, restatement of results
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Cited background and remedy

### F-01
- **Text (verbatim):** "TWPAs exploiting either the nonlinear inductance of a superconducting transmission line or the current response of Josephson junctions have demonstrated broad gain bandwidths"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** cited literature
- **References cited for it:** [4]-[8]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "The approach proposed in Ref. [16] places two nominally identical TWPAs in parallel between a pair of hybrid couplers"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, attribution of prior idea
- **Headline:** no
- **Evidence offered in the paper:** ref [16]
- **References cited for it:** [16], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-03
- **Text (verbatim):** "placing the two TWPAs immediately adjacent to one another on a wafer, ensuring that any variation in superconducting film properties is identical for the two devices"
- **Location:** Sec. 4.1
- **Type:** citation
- **Tier:** 2, proposed remedy
- **Headline:** no
- **Evidence offered in the paper:** ref [34]
- **References cited for it:** [34]
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting travelling-wave parametric amplifiers..." | F-01 |
| Abstract 2: "This is crucial for amplifying..." | F-01 (motivation) |
| Abstract 3: "In many cases, however..." | A-03, A-06 |
| Abstract 4: "For three-wave-mixing..." | A-03 |
| Abstract 5: "We experimentally demonstrate..." | A-01, A-02 |
| Abstract 6: "The architecture consists..." | A-01, F-02 |
| Abstract 7: "Using two kinetic-inductance TWPAs..." | C-01, C-02, C-03 |
| Abstract 8: "These results establish..." | E-02, E-04 |
| Sec. 5, first paragraph: "We have experimentally demonstrated..." | A-01, E-01 |
| Sec. 5: "In our initial implementation..." | C-01, C-02, C-03 |
| Sec. 5: "These results establish the balanced TWPA..." | E-02, E-03, D-05 |
| Sec. 5: "Such a capability is particularly attractive..." | E-02 |

## Reading list for Phase 4

[16], [31] (high). [1], [2], [3], [4], [14], [20], [29], [32], [34] (claims or attributions lean on them). [33] if a copy can be reached.
