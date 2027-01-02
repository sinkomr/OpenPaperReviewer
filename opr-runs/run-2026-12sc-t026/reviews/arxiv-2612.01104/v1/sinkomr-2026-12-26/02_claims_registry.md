# Phase 2: Claims registry

## Group A: Architecture and circuit model

### A-01
- **Text (verbatim):** "conventional AC-coupled readout introduces an additional electrical memory timescale, which can substantially exceed the intrinsic recovery time of the SNSPD"
- **Location:** Abstract; Sec. 1
- **Type:** citation
- **Tier:** 1, textbook RC behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; refs
- **References cited for it:** [18], [20]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "the MCR architecture reshapes the conventional quasi-unipolar readout pulse into a bipolar response with a pronounced negative-area component"
- **Location:** Abstract; Figs. 2c, 3a
- **Type:** observation
- **Tier:** 1, expected high-pass behaviour
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (simulation), Fig. 3a (measurement)
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### A-03
- **Text (verbatim):** "For the parameters considered here, the critical coupling capacitance is approximately 0.8 nF."
- **Location:** Sec. 2, Eq. (1)
- **Type:** model
- **Tier:** 1, series RLC result
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1)
- **Supplementary material:** partly needed; not available, derivation reproduced here
- **Checklist items:** P-10

### A-04
- **Text (verbatim):** "the RL parameters can be designed (R_RL = R_L and L_RL = C_tot R_L^2) to achieve monotonic bias-current recovery without overshoot."
- **Location:** Sec. 4; Eqs. (2)-(3)
- **Type:** model
- **Tier:** 1, constant-resistance network
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (2)-(3), Fig. 2d
- **Supplementary material:** partly needed; not available, derivation reproduced here
- **Checklist items:** P-10

### A-05
- **Text (verbatim):** "The readout pulse amplitude is also maintained at a comparable level."
- **Location:** Sec. 2, Fig. 2c
- **Type:** model
- **Tier:** 1, ideal-circuit simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group B: Low-count-rate behaviour

### B-01
- **Text (verbatim):** "The measured MCR pulse amplitude is approximately 81% of that obtained with the conventional readout"
- **Location:** Sec. 3.1, Fig. 3a
- **Type:** quantity
- **Tier:** 1, direct waveform reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-02
- **Text (verbatim):** "This discrepancy is mainly attributed to the insertion loss introduced by the practical RL branch in the experimental circuit"
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 2, untested circuit diagnosis
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### B-03
- **Text (verbatim):** "The SDE and DCR curves obtained with the MCR readout are nearly identical to those obtained with the conventional readout."
- **Location:** Sec. 3.1, Fig. 3b
- **Type:** observation
- **Tier:** 1, routine comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### B-04
- **Text (verbatim):** "The MCR readout exhibits a timing jitter of 19.5 ps, which is nearly identical to that of the conventional readout."
- **Location:** Sec. 3.1, Fig. 3c
- **Type:** quantity
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; Fig. 5 low-rate points
- **Supplementary material:** partly needed (fit and setup); not available
- **Checklist items:** P-2

### B-05
- **Text (verbatim):** "its shortened electrical memory modifies the low-frequency response of the readout chain and suppresses low-frequency noise contributions."
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 2, noise statement without a noise measurement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-06
- **Text (verbatim):** "the detector maintains a smooth and monotonic bias-current recovery without observable ringing or overshoot."
- **Location:** Sec. 3.1, Fig. 3d
- **Type:** interpretation
- **Tier:** 2, inferred from autocorrelation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-16

### B-07
- **Text (verbatim):** "the SNSPD experiences a larger effective load resistance during its bias-current recovery, resulting in a somewhat shorter effective recovery time."
- **Location:** Sec. 3.1, Fig. 3d
- **Type:** interpretation
- **Tier:** 2, quantitative circuit explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d; 51 ohm vs 47 ohm
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16

### B-08
- **Text (verbatim):** "maintaining nearly unchanged timing performance at low count rates"
- **Location:** Abstract; Secs. 3.1, 4; Figs. 3, 5
- **Type:** comparison
- **Tier:** 1, routine comparison
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3c, 5
- **Depends on:** B-04
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-12

## Group C: High-count-rate operation and timing

### C-01
- **Text (verbatim):** "the MCR readout maintains a nearly constant maximum applicable bias current as the count rate increases"
- **Location:** Sec. 4; Sec. 3.2, Fig. 4a
- **Type:** observation
- **Tier:** 2, new measurement in a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-02
- **Text (verbatim):** "The maximum applicable bias current therefore decreases with increasing count rate"
- **Location:** Sec. 3.2, Fig. 4b
- **Type:** observation
- **Tier:** 1, known AC-coupling effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-03
- **Text (verbatim):** "The resulting charge accumulation in the coupling capacitor produces a count-rate-dependent baseline shift, which perturbs the effective bias condition of the SNSPD."
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 1, established mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **References cited for it:** [18], [20]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-04
- **Text (verbatim):** "By configuring the readout memory time to be comparable to the electrical recovery time of the nanowire, the MCR architecture ... suppressing charge accumulation and the associated baseline and bias-point drift at high count rates."
- **Location:** Abstract; Secs. 3.2, 4
- **Type:** interpretation
- **Tier:** 2, causal claim on the mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 4
- **Depends on:** A-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-8

### C-05
- **Text (verbatim):** "Experimentally, the MCR architecture reduces the timing jitter from approximately 45 ps to 29 ps at 10 Mcps"
- **Location:** Abstract; Fig. 5
- **Type:** quantity
- **Tier:** 2, new measured improvement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed (fit procedure); not available
- **Checklist items:** P-2, P-12, P-15

### C-06
- **Text (verbatim):** "By mitigating baseline shifts and fluctuations[18], the MCR readout helps maintain a more stable pulse-detection threshold, thereby reducing the associated timing degradation at high count rates."
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 2, causal mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; ref. [18]
- **References cited for it:** [18]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

## Group D: Maximum count rate

### D-01
- **Text (verbatim):** "the detector achieves a 3-dB count rate of 130 Mcps"
- **Location:** Sec. 3.3, Fig. 6; Sec. 4
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-6

### D-02
- **Text (verbatim):** "For a single SNSPD with a kinetic inductance of approximately 200 nH, the MCR readout enables a maximum measured count rate of 254 Mcps"
- **Location:** Abstract; Fig. 6
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** partly needed (raw waveforms); not available
- **Checklist items:** P-2, P-6

### D-03
- **Text (verbatim):** "at which the readout circuit is no longer the dominant limiting factor of the detector's count-rate capability."
- **Location:** Abstract; Secs. 3.3, 4
- **Type:** interpretation
- **Tier:** 2, claim about what limits the device
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6; comparison with 1/tau_e
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-8, P-9

## Group E: Novelty, literature and outlook

### E-01
- **Text (verbatim):** "Here, we introduce a memory-configurable readout (MCR) architecture that treats the electrical memory time of the AC-coupled readout circuit as an independently configurable design parameter."
- **Location:** Abstract; Secs. 1, 4
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** yes
- **Evidence offered in the paper:** Introduction survey
- **References cited for it:** [9], [20]-[28]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-02
- **Text (verbatim):** "parallel RL networks have also been employed to improve the transient response of high-speed SNSPD readout circuits[9, 24-28]."
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** references
- **References cited for it:** [9], [24]-[28]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-03
- **Text (verbatim):** "The reduced coupling capacitance shifts the lower cutoff frequency of the readout chain upward, relaxing the requirement for kHz-level low-frequency response"
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 1, follows from the high-pass
- **Headline:** no
- **Evidence offered in the paper:** circuit reasoning
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "High-throughput quantum-optical applications..." | background, no claim |
| Abstract 2-3: "However, conventional AC-coupled..." | A-01, C-03 |
| Abstract 4: "Here, we introduce..." | E-01 |
| Abstract 5: "By configuring the readout memory..." | A-02, C-04 |
| Abstract 6: "Experimentally, the MCR architecture..." | C-05, B-08 |
| Abstract 7: "For a single SNSPD..." | D-02, D-03 |
| Abstract 8: "These results establish..." | E-01 |
| Sec. 4 para 1: "In this work, we proposed..." | E-01, C-04 |
| Sec. 4 para 2: "Analytical analysis shows..." | A-04 |
| Sec. 4 para 3: "Experimental results demonstrate..." | B-03, B-08, C-01, C-02, C-05, D-01, D-02, D-03 |
| Sec. 4 para 4: "Beyond improving..." | E-03, E-01 |

## Reading list

[18], [25], [20], [14], [27], [9], [24], [21], [17].
