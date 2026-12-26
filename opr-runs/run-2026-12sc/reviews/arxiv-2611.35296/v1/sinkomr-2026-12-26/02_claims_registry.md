# Phase 2: claims registry

## Group A: Array, hardware and components

### A-01
- **Text (verbatim):** "each with 6,348 dual-polarized pixels (12,696 detectors) split into 12 microwave networks for readout, yielding a total of 38,088 detectors."
- **Location:** Sec. 2.1, p. 3
- **Type:** quantity
- **Tier:** 1, design figures
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1 shows detectors
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "and the most detectors per wafer of any submm receiver to date."
- **Location:** Sec. 2.1, p. 3
- **Type:** significance
- **Tier:** 3, a record claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The 1,058 detectors per network are spread over 2 readout octaves between 0.2 GHz and 1.2 GHz"
- **Location:** Sec. 2.1, p. 3
- **Type:** quantity
- **Tier:** 1, design figure
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 7 designed-frequency axis
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### A-04
- **Text (verbatim):** "a geometric scaling factor x slightly greater than unity ( 1.001) provides a uniform fractional separation between adjacent channels."
- **Location:** Sec. 2.1, p. 3
- **Type:** method
- **Tier:** 1, design statement
- **Headline:** no
- **Evidence offered in the paper:** equation f_n = f0 x^n
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-05
- **Text (verbatim):** "The maximum number of individually addressable LEDs with 24 wires is 552, so some junctions are left open."
- **Location:** Sec. 3.1, pp. 4-5
- **Type:** method
- **Tier:** 1, standard combinatorics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "the charlieplexed network is split into two rectangles: one 23x10 and one 23x11 section."
- **Location:** Sec. 3.2, p. 6
- **Type:** method
- **Tier:** 1, layout detail
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### A-07
- **Text (verbatim):** "but LED luminance was observed to be well-distributed over multiple networks."
- **Location:** Sec. 3.1, p. 5
- **Type:** observation
- **Tier:** 1, bench observation
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4 shows three lit LEDs
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "The only commercially available standalone SMD LED size suitable for this application is the 0201 form factor."
- **Location:** Sec. 3.2, p. 6
- **Type:** method
- **Tier:** 1, component statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites "(Xinglight, 2026)", absent from the list
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "1 mm diameter holes are machined for each pixel, and MIC6 aluminum is used because of its high dimensional stability."
- **Location:** Sec. 3.4, p. 7
- **Type:** method
- **Tier:** 1, hardware detail
- **Headline:** no
- **Evidence offered in the paper:** stated twice, differently
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-10
- **Text (verbatim):** "The design accomodated the worst-case shift and the LED’s were mated directly into the collimator holes to minimize optical cross-talk."
- **Location:** Sec. 3.4, p. 7
- **Type:** method
- **Tier:** 1, mechanical design
- **Headline:** no
- **Evidence offered in the paper:** 0.4 mm estimate; Fig. 5 photographs
- **Supplementary material:** not needed

### A-11
- **Text (verbatim):** "The feedhorn-coupled architecture provides well-controlled beam profiles and minimizes optical crosstalk between neighboring pixels"
- **Location:** Sec. 2.2, p. 3
- **Type:** citation
- **Tier:** 1, established design property
- **Headline:** no
- **Evidence offered in the paper:** cites [17]
- **References cited for it:** [17]
- **Supplementary material:** not needed

### A-12
- **Text (verbatim):** "the black-anodized aluminum collimator effectively suppressed optical crosstalk."
- **Location:** Sec. 6, p. 13
- **Type:** observation
- **Tier:** 2, performance of the hardware
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 single example
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group B: Measurement and mapping method

### B-01
- **Text (verbatim):** "The frequency grid and per-point integration time are identical across all states, ensuring that inter-sweep differences reflect optical loading rather than instrumental drift."
- **Location:** Sec. 4.2, p. 8
- **Type:** method
- **Tier:** 1, measurement design
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 example pair
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-02
- **Text (verbatim):** "The frequency resolution oversamples the resonator linewidths, enabling robust localization of minima"
- **Location:** Sec. 4.2, p. 8
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Resonators that appear completely overlapped in the baseline zoff (f ) sweep, often appearing as a single or distorted dip, are identified when the corresponding LED stimulates a frequency shift."
- **Location:** Sec. 4.4, p. 9
- **Type:** method
- **Tier:** 2, capability of the procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted; no example shown
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Yield and robustness

### C-01
- **Text (verbatim):** "Out of 11,608 designed resonators across the 11 active networks, 11,576 candidates were successfully identified and mapped to physical pixels, representing a total yield of 99.7%."
- **Location:** Sec. 5.1, p. 10; Abstract
- **Type:** quantity
- **Tier:** 2, central result
- **Headline:** yes
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10

### C-02
- **Text (verbatim):** "the automated mapping methodology demonstrates high robustness, achieving a 99.7% tracking yield"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, characterises the method
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4.3-4.4
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### C-03
- **Text (verbatim):** "The mean number of measured resonators per network was 1052.6 ± 3.9, closely matching the design mean of 1055.3 ± 1.5"
- **Location:** Sec. 5.1, p. 10
- **Type:** quantity
- **Tier:** 1, summary statistic
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "While mapping of Network 9 was eventually achieved through targeted high-power sweeps and manual verification, it is omitted here to provide a representative view of nominal detector performance."
- **Location:** Sec. 5.1, p. 10
- **Type:** observation
- **Tier:** 1, side result
- **Headline:** no
- **Evidence offered in the paper:** no network 9 numbers; Fig. 8 appears fully filled
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-05
- **Text (verbatim):** "The mapping algorithm successfully resolved resonator-pixel coordinates, even under conditions of spectral overlap or localized LED failure, by leveraging optical spillover from adjacent pixels."
- **Location:** Abstract; Secs. 5.3, 6
- **Type:** method
- **Tier:** 2, central capability claim
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4.4, 5.3; Fig. 7
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-11

### C-06
- **Text (verbatim):** "The variability between designed and measured resonant frequencies in TiN has been substantially lower than in Aluminum (Al) in our testing"
- **Location:** Sec. 5.3, p. 11
- **Type:** comparison
- **Tier:** 2, material comparison
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group D: Frequency offsets and spatial patterns

### D-01
- **Text (verbatim):** "Frequency scatter has a mean value of 3.43 ± 0.92% across the full focal plane."
- **Location:** Sec. 5.2, p. 10; Abstract
- **Type:** quantity
- **Tier:** 2, central number
- **Headline:** yes
- **Evidence offered in the paper:** Table 1; Figs. 7, 8
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7, P-8

### D-02
- **Text (verbatim):** "This tight distribution indicates high fabrication fidelity, though localized variations are present."
- **Location:** Sec. 5.2, p. 10
- **Type:** interpretation
- **Tier:** 2, quality judgement
- **Headline:** no
- **Evidence offered in the paper:** D-01 number
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-03
- **Text (verbatim):** "Network 6 exhibited a higher scatter of 6.2%, contributing to the distribution’s tail."
- **Location:** Sec. 5.2, p. 11
- **Type:** observation
- **Tier:** 1, read from table
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "Spatial mapping of these fractional frequency offsets reveals coherent, large-scale geometric gradients across the focal plane tiles."
- **Location:** Sec. 5.2, p. 11; Abstract
- **Type:** observation
- **Tier:** 2, main spatial result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "This variation is driven by frequency-dependent geometric non-uniformities in the interdigital capacitors, where the finger and gap dimensions were deliberately varied during design optimization to balance performance across the band."
- **Location:** Sec. 5.2, p. 11
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 8
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-06
- **Text (verbatim):** "Conversely, the diagonal striping pattern is a fabrication artifact, likely resulting from subtle geometric inductance disparities between shorted and unshorted detectors."
- **Location:** Sec. 5.2, p. 11
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group E: Collisions and quality factors

### E-01
- **Text (verbatim):** "Across the 850 GHz array, we observed a mean dark (no loading) collision rate of 11.1 ± 2.6%."
- **Location:** Sec. 5.3, p. 11
- **Type:** quantity
- **Tier:** 2, sets usable yield
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-12

### E-02
- **Text (verbatim):** "From characterization of a witness pixel we estimate the collided fraction on this array under expected loading conditions will be in the neighbourhood of 60%"
- **Location:** Sec. 5.3, p. 11
- **Type:** model
- **Tier:** 2, projection
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12

### E-03
- **Text (verbatim):** "For the next arrays, we expect the corrective trimming process to reduce the loaded collision rate to less than 10%."
- **Location:** Sec. 5.3, p. 11
- **Type:** model
- **Tier:** 2, forward-looking
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** E-02
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "Spatial variations in the coupling quality factor (Qc ) were also characterized, tracking an alternating-row pattern introduced by feedline routing asymmetries."
- **Location:** Abstract; Secs. 5.4, 6
- **Type:** observation
- **Tier:** 2, headline statement
- **Headline:** yes
- **Evidence offered in the paper:** none: no figure, table or value
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### E-05
- **Text (verbatim):** "Because the interdigital capacitor fingers are oriented along a top-and-bottom topology, and only one side was trimmed during the primary lithographic etching process, a systematic asymmetry in total finger length was introduced between the upper and lower halves of the structure."
- **Location:** Sec. 5.4, p. 12
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1 layout
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group F: Scope and significance

### F-01
- **Text (verbatim):** "This work presents the design, implementation, and characterization of a cryogenic, Charlieplexed LED mapping system developed as a fully engineered subsystem to systematically associate measured resonator frequencies with their physical positions on the array."
- **Location:** Abstract; Secs. 3-4
- **Type:** method
- **Tier:** 2, the contribution
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-8, Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-02
- **Text (verbatim):** "This includes a signal model for the detector response under illumination, a mapping algorithm for associating resonator shifts with LED positions, and a framework for quantifying mapping confidence and identifying failure modes."
- **Location:** Sec. 1, p. 2
- **Type:** method
- **Tier:** 2, scope claim
- **Headline:** no
- **Evidence offered in the paper:** Sec. 4
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-03
- **Text (verbatim):** "Finally, we integrate the resulting resonator-position map into a corrective trimming pipeline, in which the measured frequency deviations are used to design lithographic modifications to the resonator capacitors."
- **Location:** Sec. 1, p. 2
- **Type:** method
- **Tier:** 2, scope claim
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-04
- **Text (verbatim):** "These elements enable a more systematic evaluation of mapping performance than has been previously reported."
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-05
- **Text (verbatim):** "Previous implementations of LED mapping for KID arrays, including those developed for lower-frequency modules, have demonstrated the basic viability of this approach."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** cites [5]
- **References cited for it:** [5]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "These high-fidelity spatial-frequency maps provide the critical empirical baseline required for a post-fabrication lithographic capacitor trimming pipeline to eliminate frequency collisions and maximize final detector yield."
- **Location:** Abstract; Sec. 6
- **Type:** significance
- **Tier:** 2, headline implication
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Fig. 8; no trimming data
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The 850 GHz instrument module…" | A-01 (background) |
| Abstract 2: "However, fabrication-induced variations…" | background, no claim of this work |
| Abstract 3: "This work presents…" | F-01 |
| Abstract 4: "Tested at 100 mK…" | C-01, C-02 |
| Abstract 5: "The array exhibited…" | D-01, D-04 |
| Abstract 6: "The mapping algorithm…" | C-05 |
| Abstract 7: "Spatial variations…" | E-04 |
| Abstract 8: "These high-fidelity…" | F-06 |
| Conclusion: "We have designed…" | F-01 |
| Conclusion: "The Charlieplexed hardware architecture… collimator effectively suppressed optical crosstalk" | A-05, A-12 |
| Conclusion: "Cryogenic evaluation…" | C-01 |
| Conclusion: "The analysis revealed…" | D-01, D-04, D-06 |
| Conclusion: "Additionally, the spatial distribution…" | E-04 |
| Conclusion: "The differential mapping algorithm…" | C-05 |
| Conclusion: "The resulting high-fidelity…" | F-06 |

## Reading list

References 5 (high), 6, 8, 11, 17, and the uncited companion paper arXiv:2608.05072.
