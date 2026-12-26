# Phase 2: claims registry

## Group A: Device and pulse shape

### A-01
- **Text (verbatim):** "The photon number is encoded in the pulse amplitude, which increases linearly with photon number."
- **Location:** Sec. III, p. 2; Figs. 1, 7a
- **Type:** observation
- **Tier:** 1, expected for a series detector
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, Fig. 7a
- **Supplementary material:** partly needed, available (Sec. V A)
- **Checklist items:** P-14

### A-02
- **Text (verbatim):** "Both rise and fall times stay nearly constant with a mean of 658 ps and 14.3 ns, respectively."
- **Location:** Sec. V A, p. 7; Fig. 7b,c
- **Type:** quantity
- **Tier:** 1, routine pulse property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b,c
- **Supplementary material:** partly needed, available (Sec. V A)
- **Checklist items:** P-3, P-12

### A-03
- **Text (verbatim):** "They confirm the linear increase of the pulse amplitude with n, while the time constants remain constant across n within measurement uncertainty"
- **Location:** Sec. IV, p. 6
- **Type:** observation
- **Tier:** 1, routine pulse property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c
- **Supplementary material:** partly needed, available (Sec. V A)
- **Checklist items:** P-12, P-14

### A-04
- **Text (verbatim):** "These time constants are independent of the number of pixels clicking, as the decay constant of the SND is defined by the total inductance of the device"
- **Location:** Sec. III, p. 2
- **Type:** interpretation
- **Tier:** 1, textbook circuit argument
- **Headline:** no
- **Evidence offered in the paper:** reference [11]; Sec. V A
- **References cited for it:** [11]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-05
- **Text (verbatim):** "We find that the amplifier causes an undershoot that scales with the maximum voltage transient amplitude. After approximately 140 ns, the signal returns to its baseline."
- **Location:** Sec. III, p. 2; Fig. 1
- **Type:** observation
- **Tier:** 1, routine readout behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-06
- **Text (verbatim):** "The PNR capabilities at this repetition rate are not compromised by the undershoot as the falling edge shape is preserved."
- **Location:** Sec. III, p. 2
- **Type:** interpretation
- **Tier:** 1, follows from the measured separation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Supplementary material:** not needed
- **Checklist items:** P-24

## Group B: Dual-trigger method and relation to earlier work

### B-01
- **Text (verbatim):** "we preserve the precise arrival time of the detection event while mapping the photon number onto the time interval between the rising and falling edges, allowing clear separation of the events."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, established readout idea applied here
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** [19]
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-25

### B-02
- **Text (verbatim):** "Since both timestamps are referenced to the same trigger pulse, computing their difference removes the common-mode jitter contribution from the sync signal itself."
- **Location:** Sec. III, p. 3
- **Type:** method
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** definition of Δt
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Consequently, the resulting time tag is defined by an effective constant fraction of 1 (i.e. 100 %) of the maximum amplitude, which is invariant to changes in the pulse amplitude."
- **Location:** Sec. III, p. 3
- **Type:** method
- **Tier:** 1, instrument behaviour
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-04
- **Text (verbatim):** "We identify three islands, which correspond to each photon level."
- **Location:** Sec. III, p. 3; Fig. 3
- **Type:** observation
- **Tier:** 1, visible in data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-05
- **Text (verbatim):** "This provides a higher certainty, compared to results from previous works18 which provided a probabilistic photon number distribution."
- **Location:** Sec. III, p. 3
- **Type:** comparison
- **Tier:** 2, comparative performance claim
- **Headline:** no
- **Evidence offered in the paper:** reference [18]
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-06
- **Text (verbatim):** "Most importantly, compared with previously shown techniques, once the boundaries are determined we can provide n on an event-by-event basis rather than a probability distribution."
- **Location:** Sec. IV, pp. 6–7
- **Type:** comparison
- **Tier:** 2, claims an advance over prior methods
- **Headline:** no
- **Evidence offered in the paper:** none
- **References cited for it:** none in the sentence ([19] is cited for time above threshold, p. 2)
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-07
- **Text (verbatim):** "Other works show an intrinsic photon-number-resolution by recording the events with two trigger levels on the rising edge17"
- **Location:** Sec. III, p. 2
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** reference [17]
- **References cited for it:** [17]
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group C: Photon-number assignment

### C-01
- **Text (verbatim):** "The result is depicted in Figure 4a and we find good agreement between the data and the model."
- **Location:** Sec. III, p. 4; Fig. 4a
- **Type:** model
- **Tier:** 1, standard fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **References cited for it:** [20], [23]
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-26

### C-02
- **Text (verbatim):** "From this we obtain a mean photon number at the detector of µdet = 0.15, which intrinsically accounts for all optical losses along the path"
- **Location:** Sec. III, p. 4; Eq. (1)
- **Type:** quantity
- **Tier:** 1, routine estimate
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-03
- **Text (verbatim):** "The mean photon number determined from the area ratios of the model yields a slightly lower value of µ = 0.12."
- **Location:** Sec. III, p. 5
- **Type:** quantity
- **Tier:** 2, used to bound the prior
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-04
- **Text (verbatim):** "Due to the free space illumination scheme, we most likely do not have an ideal click distribution of the three-pixel device, leading to an underestimation of the 2- and 3-photon events"
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2, untested explanation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-21

### C-05
- **Text (verbatim):** "The boundaries are b12 = 6.48 ns and b23 = 9.53 ns and can be used for event-based assignment."
- **Location:** Sec. III, p. 5
- **Type:** quantity
- **Tier:** 1, follows from the fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### C-06
- **Text (verbatim):** "This shifts the prior toward lower click numbers but, owing to the clear separation of the peaks, does not move the boundaries."
- **Location:** Sec. III, p. 5
- **Type:** model
- **Tier:** 1, simple sensitivity check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-07
- **Text (verbatim):** "We find that even at T = 0.99, the leakage fraction remains below 0.01 % and that it remains unchanged for the area-ratio derived µ."
- **Location:** Sec. III, p. 5; Fig. 5
- **Type:** quantity
- **Tier:** 2, quantifies the method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-21

### C-08
- **Text (verbatim):** "Using this technique, we assign each detection event to n = 1, 2, or 3 photons with 99 % posterior confidence across all three classes."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### C-09
- **Text (verbatim):** "Consequently, the assignment confidence is expected to increase further for lower mean photon numbers."
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2, untested extrapolation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group D: Timing jitter and arrival time

### D-01
- **Text (verbatim):** "The timing jitter decreases as n increases"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, expected trend, headline
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### D-02
- **Text (verbatim):** "For the higher photon numbers n ≥ 2 we obtain timing jitter below 41 ps for all configurations."
- **Location:** Sec. III, p. 6; Abstract
- **Type:** quantity
- **Tier:** 2, headline value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### D-03
- **Text (verbatim):** "we find CFD yields lower jitter for single-photon events"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, headline comparison
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 6a
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-23

### D-04
- **Text (verbatim):** "Because of the working principle of the edge trigger, it allows only one threshold to be set for all photon levels. As a consequence, only an unoptimized threshold for the single-photon event can be used."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2, explains the main CFD advantage
- **Headline:** no
- **Evidence offered in the paper:** Sec. III, p. 4 reasoning; no threshold scan
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-05
- **Text (verbatim):** "In contrast to that, CFD mode eliminates this effect almost completely, and the mean tver stays nearly constant and varies by less than 110 ps."
- **Location:** Sec. III, p. 6; Fig. 6b
- **Type:** observation
- **Tier:** 1, expected CFD behaviour
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-06
- **Text (verbatim):** "The main advantage of timestamps acquired in CFD mode is that they are determined by the vertex of the pulse, which eliminates the threshold dependence and compensates for pulse amplitude variations."
- **Location:** Sec. IV, p. 6
- **Type:** method
- **Tier:** 2, general performance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-07
- **Text (verbatim):** "Additionally, a time-walk contribution of the timing jitter arises from variations in the pulse amplitude due to the amplifier’s undershoot behavior."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism not isolated
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### D-08
- **Text (verbatim):** "In particular, a variation of the shunt resistors of each branch can lead to a slight variation in the output voltage transient and influence the pulse height."
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2, untested mechanisms
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-09
- **Text (verbatim):** "Comparing these two trigger mechanisms, we consider the CFD mode to be advantageous for quantum applications."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2, recommendation from one setting
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 6
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-23

## Group E: Significance and outlook

### E-01
- **Text (verbatim):** "However, conventional single-channel edge-triggered readout struggles to resolve the photon number n in real time or to characterize how timing jitter depends on n."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, motivation
- **Headline:** no
- **Evidence offered in the paper:** Introduction
- **Supplementary material:** not needed
- **Checklist items:** P-25

### E-02
- **Text (verbatim):** "Altogether, our results establish dual-triggering as a robust, low-latency readout scheme for PNR detectors"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3–5
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-27

### E-03
- **Text (verbatim):** "It removes the need to split the signal into many channels for coincidence counting, which comes with the downside of requiring multiple coax lines and reduced amplitude"
- **Location:** Sec. IV, p. 7
- **Type:** comparison
- **Tier:** 1, design advantage
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "Moreover, this separation makes complex post-signal processing14 no longer necessary, allows for real-time signal processing, and enables the determination of n-dependent detector metrics."
- **Location:** Sec. IV, p. 7
- **Type:** significance
- **Tier:** 2, not demonstrated
- **Headline:** no
- **Evidence offered in the paper:** jitter only
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-27

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Photon-number-resolving (PNR) detectors are essential…" | E-01 (general motivation, not separately tested) |
| Abstract 2: "However, conventional single-channel…" | E-01 |
| Abstract 3: "In this work, we use a dual-trigger…" | B-01 |
| Abstract 4: "By doing so, we preserve…" | B-01 |
| Abstract 5: "Using this technique, we assign…" | C-08 |
| Abstract 6: "The timing jitter decreases…" | D-01, D-02 |
| Abstract 7: "Comparing edge-triggering…" | D-03, D-05 |
| Abstract 8: "Altogether, our results establish…" | E-02, D-01 |
| Sec. IV: n-dependent pulses, constants | A-01, A-02, A-03 |
| Sec. IV: dual-trigger and heatmap | B-01, B-04 |
| Sec. IV: CFD advantage | D-06 |
| Sec. IV: 99 % certainty, 0.01 % leakage | C-07, C-08 |
| Sec. IV: compared with previously shown techniques | B-06 |
| Sec. IV: jitter values | D-02, D-03 |
| Sec. IV: taken together, readout | E-03, E-04 |
| Sec. IV: CFD at higher rates, outlook | D-09 |

## Reading list

[19], [18], [17], [16], [24], [14], [23], [15] and, not cited by the paper, Sauer et al. (arXiv:2310.12472).
