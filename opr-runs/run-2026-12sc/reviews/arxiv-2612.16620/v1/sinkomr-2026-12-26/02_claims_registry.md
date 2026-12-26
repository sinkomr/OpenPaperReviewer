# Phase 2: Claims registry

## Group A: data and extraction

### A-01
- **Text (verbatim):** "Transitions up to the fifth excited state reveal smoothly evolving channel trajectories"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, resolving multiphoton lines is established practice
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a insets, Fig. S2a-b
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "As the gate voltage increases, the qubit frequency f01 evolves nonmonotonically, while the measured anharmonicities evolve from the low- to high-transmission limit"
- **Location:** p. 2, Fig. 2a-b
- **Type:** observation
- **Tier:** 1, known gatemon behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-b
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-03
- **Text (verbatim):** "Each peak is fitted independently with a Lorentzian line shape to determine its center frequency."
- **Location:** supp. p. 7, Fig. S2
- **Type:** method
- **Tier:** 1, standard procedure
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2b, d, e
- **Supplementary material:** fully needed; available
- **Checklist items:** P-7, P-17

### A-04
- **Text (verbatim):** "The relative uncertainty of the extracted transmission … decreases as additional transitions are included, illustrating the information gained from higher excited-state spectroscopy."
- **Location:** p. 2, Fig. 1e
- **Type:** model
- **Tier:** 1, a simple simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-05
- **Text (verbatim):** "Including higher-order transitions generally reduces the reconstruction error, indicating that these additional spectral features provide useful constraints on the channel transmissions"
- **Location:** supp. p. 8, Fig. S2f
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2f
- **Supplementary material:** fully needed; available
- **Checklist items:** P-9

## Group B: channel reconstruction

### B-01
- **Text (verbatim):** "We select EC/h = 200 MHz and ∆/h = 43 GHz, which minimize the mean fit RMSE."
- **Location:** p. 2; supp. p. 8, Fig. S3b
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3b
- **References cited for it:** [10] (device)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-8

### B-02
- **Text (verbatim):** "we first consider the low-frequency regime, where two dominant channels are sufficient to reproduce the measured spectrum."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c left, Fig. S3b left, Fig. S2c
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10, P-16

### B-03
- **Text (verbatim):** "The reconstruction reveals a strongly nonuniform opening of the weak link: one channel rapidly approaches unit transmission, while the second remains less transparent and evolves more gradually."
- **Location:** pp. 2-3, Fig. 2c left
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c left
- **Depends on:** B-01, B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-15, P-16

### B-04
- **Text (verbatim):** "The fits converge to consistent channel trajectories, without imposing explicit smoothness constraints across gate voltage."
- **Location:** supp. p. 8
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed; available
- **Checklist items:** P-2

### B-05
- **Text (verbatim):** "Four or five channels are sufficient at 93 gate voltages, while six-channel configurations are selected at the remaining 17 points."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c right, supp. p. 8
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-9

### B-06
- **Text (verbatim):** "we use multilevel spectroscopy of a qubit with a gate-tunable semiconductor weak link to reconstruct individual channel transmissions."
- **Location:** Abstract; Fig. 2c right (110 of 140 gate voltages)
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, supp. pp. 7-8
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-5, P-9, P-15

### B-07
- **Text (verbatim):** "reveal a predominantly sequential opening of the weak link: four channels are already appreciably transmitting at the beginning of this regime, followed by the increase of a fifth channel toward high transmission and the subsequent opening of a sixth."
- **Location:** p. 3; abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c right
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### B-08
- **Text (verbatim):** "Despite the variation of EC by about 10%, the extracted channel trajectories remain qualitatively unchanged. … the inferred number of active channels and their qualitative gate evolution are robust."
- **Location:** supp. p. 8, Fig. S3a; also p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Depends on:** B-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8

## Group C: perturbative power sums

### C-01
- **Text (verbatim):** "We further derive analytical relations between the qubit spectrum and the first three transmission power sums"
- **Location:** Abstract; Eqs. 3-9; supp. pp. 2-5
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** supp. derivation
- **References cited for it:** [4]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-12

### C-02
- **Text (verbatim):** "For f01 > 3.8 GHz, we estimate EJ/EC ≳ 50, corresponding to an expansion parameter λ = √(EC/8EJ) ≲ 0.05."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; recomputable
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-03
- **Text (verbatim):** "The first moment, S1, is reproduced accurately in both scenarios. The higher moments exhibit larger deviations, particularly for collective opening at low qubit frequencies."
- **Location:** supp. p. 6, Fig. S1
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Supplementary material:** fully needed; available
- **Checklist items:** P-5

### C-04
- **Text (verbatim):** "allowing us to infer the microscopic channel structure without fitting individual transmissions."
- **Location:** Abstract; p. 3-4
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. S1
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14

### C-05
- **Text (verbatim):** "Although S3 exhibits larger deviations, its overall evolution is consistent with this picture and with the full-spectrum reconstruction in the right panel of Fig. 2(c)."
- **Location:** p. 4, Fig. 3c
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "In the low-frequency regime, S2 lies between these limits for two channels"
- **Location:** p. 4, Fig. 3b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-07
- **Text (verbatim):** "At higher frequencies, S2 approaches the sequential-opening trajectory, indicating a strongly nonuniform transmission distribution dominated by highly transmitting channels."
- **Location:** p. 4, Fig. 3b
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-08
- **Text (verbatim):** "low-order spectroscopic nonlinearities can distinguish different channel-opening scenarios without explicitly reconstructing the individual transmissions."
- **Location:** p. 4; conclusions
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

## Group D: additional devices

### D-01
- **Text (verbatim):** "Applying the same transmission power-sum analysis to three additional gatemon devices reveals distinct channel-opening patterns"
- **Location:** p. 4; supp. p. 11, Fig. S5
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Depends on:** C-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-11

### D-02
- **Text (verbatim):** "Q3 [Fig. S5(k)] follows the sequential-opening guide most closely, indicating that highly transmitting channels are added one by one as the gate is tuned, reaching approximately five active channels at the highest frequencies."
- **Location:** supp. p. 12
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5k
- **Depends on:** D-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-13

## Group E: junction length

### E-01
- **Text (verbatim):** "we obtain an effective coherence length ξeff ≃ 5.4 µm and Fermi velocity vF,eff = ∆ξeff/ℏ ≃ 1.5 × 106 m/s."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** fit values ℓ, EJ,scale
- **References cited for it:** [35]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-12

### E-02
- **Text (verbatim):** "This is comparable to the value reported for highly populated InAs nanowires36, but considerably larger than velocities considered in low-density regimes37."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [36], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-03
- **Text (verbatim):** "we include finite-length corrections, which do not change the qualitative channel evolution but modify the inferred transmission values."
- **Location:** Abstract; p. 5, Fig. 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Fig. S4
- **References cited for it:** [35]
- **Depends on:** B-06, B-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-9

### E-04
- **Text (verbatim):** "We attempted to account for this by allowing independent effective lengths for each channel, including gate-dependent values, but the additional parameters could not be reliably constrained"
- **Location:** p. 5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group F: significance

### F-01
- **Text (verbatim):** "However, the lowest transitions provide limited information about the underlying channel distribution."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d; Eqs. 3-6
- **Supplementary material:** not needed
- **Checklist items:** P-9

### F-02
- **Text (verbatim):** "These results establish multilevel gatemon spectroscopy as a probe of the microscopic properties of semiconductor–superconductor Josephson junctions, revealing gate-dependent Andreev transport beyond what is accessible from the lowest qubit transitions alone"
- **Location:** Conclusions, pp. 5-6
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** B-06, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The energy spectrum…" | background, F-01 |
| Abstract 2: "However, the lowest…" | F-01 |
| Abstract 3: "Here, we use…" | B-06 |
| Abstract 4: "Transitions up to…" | A-01, B-03, B-07 |
| Abstract 5: "We further derive…" | C-01, C-04 |
| Abstract 6: "Finally, we include…" | E-03 |
| Conclusions: "In summary…" | A-01, B-06 |
| Conclusions: "Fitting the full spectrum…" | B-03, B-05, B-07 |
| Conclusions: "Moreover, we derive…" | C-01, C-08 |
| Conclusions: "We further assess…" | E-03 |
| Conclusions: "The fit yields…" | E-01, E-03 |
| Conclusions: "Although the individual…" | E-03 |
| Conclusions: "These results establish…" | F-02 |

## Reading list

Refs 4, 10, 35 (high), 36 and 37.
