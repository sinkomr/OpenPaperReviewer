# Phase 2: Claims registry

## Group A: Readout architecture and device

### A-01
- **Text (verbatim):** "The 32-channel detector is implemented using two 16-channel interleaved SNSPD arrays, each with a circular photosensitive area of 23 μm in diameter. The nanowire width and pitch are 80 and 140 nm, respectively."
- **Location:** Sec. 2.1, Fig. 1b
- **Type:** method
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, Sec. 2.1
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-02
- **Text (verbatim):** "the electrical memory of the readout is matched to the intrinsic recovery time of the nanowire, so that the charge deposited on the coupling capacitor by a detection event is cleared within the detector's own recovery."
- **Location:** Sec. 2.1 (also Abstract, Sec. 3)
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Component values (51 pF, 51 Ω, 127 nH); Fig. 2e
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7, P-13

### A-03
- **Text (verbatim):** "this architecture suppresses readout-induced timing degradation, preserves stable operation, and mitigates the trade-off between count rate and timing jitter."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** No measurement with a conventional readout on this array
- **References cited for it:** [39]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10

### A-04
- **Text (verbatim):** "the detector operating point remains stable under dynamically varying photon flux, without requiring bias-current readjustment as the count rate increases."
- **Location:** Sec. 2.1
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Asserted; Fig. 2g sweeps count rate at an unstated bias
- **References cited for it:** [39]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### A-05
- **Text (verbatim):** "the additional damping branch provides an anti-latching current path, enhancing the robustness of the SNSPD array against transient electromagnetic disturbances."
- **Location:** Sec. 2.1
- **Type:** interpretation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Asserted without evidence
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group B: Single-channel and efficiency performance

### B-01
- **Text (verbatim):** "indicating a detector dead time of 6-7 ns and a complete recovery time of approximately 10 ns."
- **Location:** Sec. 2.2, Fig. 2a
- **Type:** quantity
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-02
- **Text (verbatim):** "yielding mean values of 7.1 ns, 17.1 ps, 20.9 μA, and 2.4%, respectively."
- **Location:** Sec. 2.2, Fig. 2d
- **Type:** quantity
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-15

### B-03
- **Text (verbatim):** "The fabricated detector system with 32 nanowires achieves an average timing jitter of 17.1 ps at low count rates"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b, 2d
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11, P-17

### B-04
- **Text (verbatim):** "reaches a maximum SDE of 75.1%"
- **Location:** Abstract; Fig. 2f
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2f
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-18

### B-05
- **Text (verbatim):** "This relatively weak polarization dependence is attributed to the incorporation of the SiO dielectric layer, which mitigates polarization sensitivity in the multilayer detector structure"
- **Location:** Sec. 2.2, Fig. 2f
- **Type:** interpretation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f; ratio 1.2
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### B-06
- **Text (verbatim):** "the total DCR accounts for only approximately 0.03% of the intended operating count rate of 1 Gcps"
- **Location:** Sec. 2.2
- **Type:** quantity
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.2; Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-07
- **Text (verbatim):** "This background is primarily associated with blackbody radiation entering through the room-temperature end of the MMF."
- **Location:** Sec. 2.2
- **Type:** interpretation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

## Group C: Count rate

### C-01
- **Text (verbatim):** "The system achieves a 3-dB count rate of 2.2 Gcps"
- **Location:** Sec. 2.2, Fig. 2g
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-02
- **Text (verbatim):** "reaches a maximum SDE of 75.1% and aggregate count rate of 4.5 Gcps."
- **Location:** Abstract (count-rate part); Fig. 2g
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g; App. C
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-15

### C-03
- **Text (verbatim):** "The latter is in close agreement with the estimated maximum count rate of 4.36 Gcps calculated from the mean channel dead time and the 31 simultaneously operating channels."
- **Location:** Sec. 2.2
- **Type:** comparison
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** 31/7.1 ns
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-04
- **Text (verbatim):** "The count-rate dependence of the array efficiency up to the 3-dB point is thus described by the intrinsic recovery of the nanowire alone, leaving no observable count-rate-dependent loss from the readout network."
- **Location:** Sec. 2.2
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Non-paralyzable model: 0.77 vs measured 0.73 at 1 Gcps; 3 dB 2.18 vs 2.2 Gcps
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### C-05
- **Text (verbatim):** "an absolute system detection efficiency (SDE) of 54.8%"
- **Location:** Abstract; Sec. 2.2
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** 0.73 × 75.1%
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-18

## Group D: Timing jitter, time walk, crosstalk

### D-01
- **Text (verbatim):** "The resulting intrinsic SNSPD-system timing jitter, expressed in FW50%M, is 28, 40, and 79 ps, respectively."
- **Location:** Sec. 2.3, Fig. 3b
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

### D-02
- **Text (verbatim):** "The predicted timing jitter is substantially lower than that measured during parallel operation, indicating additional timing degradation associated with multichannel operation. Several factors contribute to this discrepancy."
- **Location:** Sec. 2.3, Fig. 3c
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; bias, crosstalk, misalignment discussed
- **References cited for it:** [8]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "no significant electrical crosstalk was observed in the present measurements."
- **Location:** Sec. 2.3; App. A
- **Type:** observation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Asserted; no data
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-04
- **Text (verbatim):** "All channels exhibit an improvement in timing jitter, although the degree of improvement varies among channels."
- **Location:** Sec. 2.3, Fig. 4b
- **Type:** observation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **References cited for it:** [37], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20

### D-05
- **Text (verbatim):** "maintains 47 ps timing jitter at an aggregate count rate of 1 Gcps"
- **Location:** Abstract; Fig. 4c
- **Type:** quantity
- **Tier:** 3, exceeds or challenges established benchmarks or limits
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [37], [38]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9, P-10, P-16, P-17

### D-06
- **Text (verbatim):** "control measurements indicate that this residual asymmetry originates from the pulsed laser source rather than the SNSPD system."
- **Location:** Sec. 2.3
- **Type:** interpretation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Control measurements mentioned, not shown
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "the thermal crosstalk probability falls below 1% when the normalized bias current is set to 0.77"
- **Location:** App. A, Fig. A1b
- **Type:** quantity
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1a, A1b
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-08
- **Text (verbatim):** "delayed by approximately 2-5 ns, arises from false detection events triggered by thermal crosstalk"
- **Location:** App. A, Fig. A1a
- **Type:** observation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1a
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group E: Comparison, synthesis claims and significance

### E-01
- **Text (verbatim):** "This resolves the trade-off between count rate and timing jitter imposed by nanowire recovery dynamics and their interplay with readout circuitry."
- **Location:** Sec. 3
- **Type:** interpretation
- **Tier:** 3, exceeds or challenges established benchmarks or limits
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** [39]
- **Depends on:** A-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-02
- **Text (verbatim):** "so that the detector, not its electronics, sets the operating point, without the noise penalty of DC coupling."
- **Location:** Sec. 3
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **References cited for it:** [8], [32]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-03
- **Text (verbatim):** "we demonstrate a 32-channel SNSPD system that combines Gcps throughput with sub-50-ps timing jitter under simultaneous multichannel operation."
- **Location:** Sec. 1 (and title)
- **Type:** significance
- **Tier:** 3, exceeds or challenges established benchmarks or limits
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11, P-15

### E-04
- **Text (verbatim):** "the data plotted here correspond to measurements performed using a single 4 K amplifier, with the system-level performance extrapolated from individual-channel results"
- **Location:** Sec. 3
- **Type:** citation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [32]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-05
- **Text (verbatim):** "which has achieved a maximum count rate of 10 Gcps[23]"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-06
- **Text (verbatim):** "a 14-pixel superconducting nanowire single-photon detector (SNSPD) operating at 320 Mcps with a system detection efficiency of 64% and a timing jitter of 58 ps enabled a time-bin quantum key distribution system to achieve a secret key rate of 64 Mbps"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [5], [24]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "Its 64-pixel SNSPD receiver exhibited a timing jitter of approximately 157 ps at a detection rate of 500 Mcps"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [8]
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "This work demonstrates an advanced SNSPD system in terms of the combined performance of count rate, timing resolution, and experimentally demonstrated parallel-channel operation."
- **Location:** Sec. 3, Fig. 5
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [5], [8], [24], [32], [33], [42]
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-17

### E-09
- **Text (verbatim):** "These results open a new route to high-throughput, high-time-resolution single-photon detection for photonic sensing, communication, and quantum optical systems."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Overall results
- **References cited for it:** [39]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-10
- **Text (verbatim):** "the use of MMF coupling offers a practical approach to interfacing the detector with optical systems requiring flexible multimode optical connections."
- **Location:** Sec. 3
- **Type:** significance
- **Tier:** 1, routine statement or standard measurement
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.1
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "High-throughput single-photon detection…" (framing) | E-09 |
| Abstract 2: "Despite remarkable advances…" (framing) | E-01, E-09 |
| Abstract 3: "Here, we address this challenge…" | A-01, A-03 |
| Abstract 4: "By matching the electrical memory timescale…" | A-02, A-03 |
| Abstract 5: "The fabricated detector system…" | B-03, D-05, C-05, B-04, C-02 |
| Abstract 6: "These results open a new route…" | E-09 |
| Conclusion: "we demonstrate a high-throughput…" | E-03 |
| Conclusion: "The detector and its AC-coupled readout are co-designed…" | A-02 |
| Conclusion: "This resolves the trade-off…" | E-01 |
| Conclusion: "At a total count rate of 1 Gcps…" | C-05, D-05 |
| Conclusion: "At low count rates, the system exhibits…" | B-02, B-04 |
| Conclusion: "The detector channels have an average dead time…" | B-02, C-01, C-02 |
| Conclusion: "These results are obtained through simultaneous operation…" | E-03 |
| Conclusion: Fig. 5 comparison and "advanced SNSPD system" | E-02, E-04, E-08 |
| Conclusion: applications and MMF paragraph | E-09, E-10 |
| Conclusion: "Further development could…" (outlook, no claim) | E-09 |
| Conclusion, last sentence: "Overall, this work demonstrates a practical…" | E-03, E-10 |

## Reading list for Phase 4
[39], [32], [8], [5], [42], [33], [23], [34], [37]; also [24] and [36].
