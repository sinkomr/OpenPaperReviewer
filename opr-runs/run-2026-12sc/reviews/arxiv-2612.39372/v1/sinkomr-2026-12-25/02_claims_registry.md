# Phase 2: Claims registry

## Group A: Context, design and fabrication

### A-01
- **Text (verbatim):** "The largest circuits demonstrated so far in SCE have about one million Josephson junctions (JJs) – active devices in SCE – per circuit at a device number density of about 1.3 × 10⁶ JJs/cm²"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, background statement
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [1], [2], [3]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "comprising 90 792 bits and 363 168 Josephson junctions (JJs) on 5 mm × 5 mm chips, with a circuit density of 4.17 × 10⁶ JJs/cm²"
- **Location:** Abstract; Sec. II.C; Sec. V
- **Type:** quantity
- **Tier:** 2, new demonstration within an established design family
- **Headline:** yes
- **Evidence offered in the paper:** Table I, Figs. 2, 3, 5
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### A-03
- **Text (verbatim):** "This is 3.1 times the circuit density"
- **Location:** Abstract; Sec. V
- **Type:** comparison
- **Tier:** 1, arithmetic on two layouts
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **References cited for it:** [16]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-04
- **Text (verbatim):** "and 3.3 times the number of JJs of the shift registers previously used for flux trapping characterization."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 1, arithmetic against a cited baseline
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **References cited for it:** [16]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-05
- **Text (verbatim):** "The circuits were fabricated using the MIT Lincoln Laboratory SC1 process with a 250-nm minimum linewidth of inductors and 300-nm interlayer vias."
- **Location:** Abstract; Sec. III
- **Type:** method
- **Tier:** 1, established foundry process
- **Headline:** no
- **Evidence offered in the paper:** stated; Sec. III
- **References cited for it:** [26], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-06
- **Text (verbatim):** "we implemented small rectangular openings in the superconducting ground planes below and above inductors and AC transformers inside the cells to increase the self- and mutual inductances, and also used 500-nm-wide slit-type moats placed periodically between the rows of cells for flux sequestration."
- **Location:** Abstract; Secs. II.C, III
- **Type:** method
- **Tier:** 1, layout description
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Table I
- **References cited for it:** [6], [10]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-07
- **Text (verbatim):** "the circuit density, defined as four JJs per area of the cell pitch, increased from 1.33 × 10⁶ JJs/cm² to 4.17 × 10⁶ JJs/cm², a factor of 3.1. This is more than the factor of ~2.6 expected from the linewidth scaling alone."
- **Location:** Sec. II.C
- **Type:** comparison
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-08
- **Text (verbatim):** "The slit-type 0.5-µm-wide moats run along the rows of cells on a 16-µm row pitch and are shared between four adjacent cells."
- **Location:** Sec. II.C, p. 3
- **Type:** method
- **Tier:** 1, layout description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Table I
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### A-09
- **Text (verbatim):** "Slit-type moats occupy less than 2% of the circuit area."
- **Location:** Sec. II.C; repeated in Sec. V
- **Type:** quantity
- **Tier:** 1, arithmetic on the layout
- **Headline:** no
- **Evidence offered in the paper:** asserted; Table I, Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### A-10
- **Text (verbatim):** "measurements of the register with resistively shunted JJs were not presented in [25]. They are presented in this work for the first time."
- **Location:** Sec. II.B
- **Type:** significance
- **Tier:** 2, novelty statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [25]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-11
- **Text (verbatim):** "Extensive electrical characterization of over 130 registers using repeated thermal cycling as well as direct visualization of magnetic flux expulsion into the moats of various configurations [27] have shown that narrow slit-type moats are highly efficient in sequestering flux"
- **Location:** Sec. II.B
- **Type:** citation
- **Tier:** 1, imported result
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [16], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group B: Operation and margins

### B-01
- **Text (verbatim):** "Two chips were tested, and both were fully operational."
- **Location:** Sec. IV.A
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted; data shown for one chip
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-02
- **Text (verbatim):** "It reaches the final output after 181 584 timesteps, as expected for 90 792 clock periods. The output swing is approximately 0.25 mV at every SFQ-to-DC converter."
- **Location:** Sec. IV.A; Fig. 5
- **Type:** observation
- **Tier:** 1, routine functional test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### B-03
- **Text (verbatim):** "The full register operated with clock margins of about ±35%."
- **Location:** Abstract; Sec. IV.B; Fig. 6
- **Type:** quantity
- **Tier:** 2, new result at this scale
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

### B-04
- **Text (verbatim):** "Operation of the full register shows that all 363168 JJs in its cells are functional."
- **Location:** Sec. IV.B
- **Type:** interpretation
- **Tier:** 1, follows from shift-register function
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "The lower margin did not depend on the bit length of the register"
- **Location:** Abstract; Sec. IV.B; Sec. V
- **Type:** observation
- **Tier:** 1, expected behaviour
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-06
- **Text (verbatim):** "the upper margin decreased by about 10% between 936 and 90 792 bits."
- **Location:** Abstract; Sec. IV.B; Sec. V
- **Type:** quantity
- **Tier:** 1, expected trend
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### B-07
- **Text (verbatim):** "The larger decrease at the last tap corresponds to the largest number of cells added between two consecutive taps, 36 972, and is roughly consistent with the increase in the number of cells."
- **Location:** Sec. IV.B
- **Type:** interpretation
- **Tier:** 1, explanation of a trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [1]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

## Group C: Thermal-cycling measurements

### C-01
- **Text (verbatim):** "For a perpendicular field of this magnitude, about 4200 flux quanta thread the area of the register on each cooldown, that is, about one per 22 cells."
- **Location:** Sec. IV.C
- **Type:** quantity
- **Tier:** 1, estimate
- **Headline:** no
- **Evidence offered in the paper:** field measured by SQIF
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-02
- **Text (verbatim):** "These bits were fully operational in the same range of clock amplitudes in 174 out of 180 cooldowns (97%); the circuit was not operational in the other six cooldowns."
- **Location:** Abstract; Sec. IV.C; Figs. 7, 8
- **Type:** observation
- **Tier:** 2, main flux-trapping result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11, P-14

### C-03
- **Text (verbatim):** "At 4.25 mA, near the upper margin, both taps operated in 169 cycles."
- **Location:** Sec. IV.C; Figs. 7, 8
- **Type:** observation
- **Tier:** 1, count from data
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-04
- **Text (verbatim):** "the upper margin varied between cooldowns by about ±0.25 mA."
- **Location:** Sec. IV.C; Sec. V
- **Type:** quantity
- **Tier:** 2, statement about stability, a stated aim of the paper
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-05
- **Text (verbatim):** "Five of these six cycles fall within nine consecutive cooldowns, which has a probability below 10−4 for independent random events"
- **Location:** Sec. IV.C
- **Type:** quantity
- **Tier:** 1, elementary probability
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "points to a common external cause."
- **Location:** Sec. IV.C
- **Type:** interpretation
- **Tier:** 2, causal inference
- **Headline:** no
- **Evidence offered in the paper:** clustering
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-07
- **Text (verbatim):** "Excluding these six cycles, no flux-trapping-induced failures were detected in 174 cooldowns, which corresponds to an upper bound of 1.7% per cooldown at a 95% confidence level for the 3276 monitored cells."
- **Location:** Sec. IV.C
- **Type:** quantity
- **Tier:** 2, quantitative reliability statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12

### C-08
- **Text (verbatim):** "If the six cycles are instead counted as flux trapping events, the probability is 3.3% per cooldown, with a 95% confidence interval from 1.2% to 7.1%."
- **Location:** Sec. IV.C
- **Type:** quantity
- **Tier:** 1, standard statistics
- **Headline:** no
- **Evidence offered in the paper:** 6 of 180
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Flux-trapping interpretation and conclusions

### D-01
- **Text (verbatim):** "The results indicate that long slit-type moats used in the register effective sequester magnetic flux outside the active area of the register cells."
- **Location:** Sec. IV.C
- **Type:** interpretation
- **Tier:** 2, mechanism inferred from function
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **References cited for it:** [16], [27]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15

### D-02
- **Text (verbatim):** "Small changes in the upper margin from cooldown to cooldown can be probably attributed to flux trapping outside the moats because the simulated effect of flux sequestration in the moats on the margins is much smaller [13]."
- **Location:** Sec. IV.C
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [13]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

### D-03
- **Text (verbatim):** "flux trapping shifts the threshold of the correct →incorrect cells operation at large clock amplitudes while it does not affect the threshold for the incorrect →correct operation at low clock amplitudes."
- **Location:** Sec. IV.C
- **Type:** interpretation
- **Tier:** 2, new asymmetric behaviour
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### D-04
- **Text (verbatim):** "The circuit was not functional in the other six cooldowns, which we attribute to cryocooler issues."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, causal attribution that removes failures from the result
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12

### D-05
- **Text (verbatim):** "within the resolution of these measurements, neither the 0.5-μm-wide slit-type moats, occupying less than 2% of the circuit area, nor the small rectangular openings in the ground planes, used to increase the inductance of the stripline-type inductors and the mutual inductance of the AC clock transformers, compromised the operation of the monitored cells."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, main conclusion on flux immunity
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8
- **Depends on:** C-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the design..." | A-02 |
| Abstract 2: "This is 3.1 times..." | A-03, A-04 |
| Abstract 3: "The circuits were fabricated..." | A-05 |
| Abstract 4: "In the shift register bit-cells..." | A-06 |
| Abstract 5: "The full register operated..." | B-03 |
| Abstract 6: "The lower margin did not..." | B-05, B-06 |
| Abstract 7: "The circuit immunity..." | C-01, C-02 |
| Abstract 8: "These bits were fully..." | C-02 |
| Abstract 9: "The circuit design and..." | A-05, A-06, B-03, C-04 |
| Conclusion 1: "We have demonstrated..." | A-02 |
| Conclusion 2: "This is 3.1 times..." | A-03, A-04 |
| Conclusion 3: "The full register..." | B-03 |
| Conclusion 4: "The lower margin was..." | B-05, B-06 |
| Conclusion 5: "The effect of flux..." | C-01, C-02 |
| Conclusion 6: "These cells operated..." | C-02, C-04 |
| Conclusion 7: "The circuit was not..." | D-04 |
| Conclusion 8: "Hence, within..." | D-05, A-09 |
| Conclusion 9: "Extending the thermal..." | none: a statement of future work, not a claim |

## Reading list

[16], [1], [13] (high), [25], [27] (medium).
