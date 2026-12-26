# Claims registry

## Group A: Background taken from the literature

### A-01
- **Text (verbatim):** "superconducting qubits above 20 GHz have recently been operated above 200 mK"
- **Location:** p. 1, introduction
- **Type:** citation
- **Tier:** 1, a published result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-02
- **Text (verbatim):** "A readout mode placed far above the qubit frequency can also suppress drive-induced unwanted state transitions that limit quantum-nondemolition fidelity"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, published result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [3], [4]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "Recent experiments have demonstrated resonator-based superconducting parametric amplification in the K band"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, published results
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10], [11], [12], [13]
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Device and linear spectrum

### B-01
- **Text (verbatim):** "The resonator supports multiple internal modes that provide the signal and idler modes required for nondegenerate operation."
- **Location:** p. 1–2, Fig. 1
- **Type:** observation
- **Tier:** 1, expected of a distributed resonator
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c,d)
- **Supplementary material:** not needed
- **Checklist items:** P-1

### B-02
- **Text (verbatim):** "A simultaneous fit to the resonance frequencies extracted from the mode-6, mode-7, and mode-8 spectroscopy data yields Lgeo = 28.9 pH, LJ0 = 23.5 pH, and the SNAIL junction-asymmetry parameter α = 0.091."
- **Location:** p. 2
- **Type:** quantity
- **Tier:** 1, routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c,d)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

## Group C: Gain and bandwidth

### C-01
- **Text (verbatim):** "enables 20 dB of gain continuously from 19.6 to 25.6 GHz"
- **Location:** abstract; p. 2; Fig. 2
- **Type:** observation
- **Tier:** 2, new device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a–c)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### C-02
- **Text (verbatim):** "with pump frequencies below 32.2 GHz"
- **Location:** abstract; p. 1
- **Type:** quantity
- **Tier:** 1, an instrument setting
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "At 20 dB gain, the 3-dB bandwidth ranges from 2.6 to 11.7 MHz"
- **Location:** abstract; Fig. 2(c)
- **Type:** quantity
- **Tier:** 1, direct measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

### C-04
- **Text (verbatim):** "A two-mode nondegenerate parametric amplification model describes the measured gain response"
- **Location:** abstract; Fig. 2 insets
- **Type:** model
- **Tier:** 1, textbook model
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 insets, supplement I
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5

### C-05
- **Text (verbatim):** "A two-mode nondegenerate parametric amplification model describes the measured … gain–bandwidth behavior"
- **Location:** abstract; Eq. (2); Fig. 2(c)
- **Type:** interpretation
- **Tier:** 2, a test of theory against data
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c)
- **Depends on:** C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "For our K-band device, internal loss constitutes a non-negligible fraction of the total signal-mode linewidth."
- **Location:** p. 2–3
- **Type:** quantity
- **Tier:** 1, a fit parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

## Group D: Compression

### D-01
- **Text (verbatim):** "the input-referred 1-dB compression power reaches −100.9 dBm"
- **Location:** abstract; p. 3; Fig. 3
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, supplement II
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-7, P-12

### D-02
- **Text (verbatim):** "P1dB = −100.91 ± 0.26 dBm at the SPA input plane, where the quoted uncertainty includes the propagated calibration terms and finite-power-step contribution."
- **Location:** p. 3
- **Type:** method
- **Tier:** 2, absolute cryogenic power calibration
- **Headline:** no
- **Evidence offered in the paper:** supplement II
- **Depends on:** D-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-3

### D-03
- **Text (verbatim):** "a multimode Kerr model captures the overall compression scale"
- **Location:** abstract; p. 4; Fig. 3
- **Type:** model
- **Tier:** 1, a loose order-of-scale statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, supplement II
- **Depends on:** B-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

## Group E: Added noise

### E-01
- **Text (verbatim):** "In the 20–22 GHz band, the average added noise is 0.73 quanta."
- **Location:** abstract; p. 4; Fig. 4(c)
- **Type:** quantity
- **Tier:** 2, near-quantum-limited noise
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, supplement III
- **Depends on:** E-03, E-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-7, P-11

### E-02
- **Text (verbatim):** "for signal mode 8 the corresponding average over 22–25 GHz is 1.83 ± 0.91 quanta"
- **Location:** p. 1, 4
- **Type:** quantity
- **Tier:** 2, noise measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** E-03, E-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-7

### E-03
- **Text (verbatim):** "The calibration of Nrest is obtained from temperature-dependent Johnson–Nyquist noise measurements of a 50 Ω source and referred to the SPA plane using the frequency-dependent insertion loss between the SPA and the 4-K HEMT."
- **Location:** p. 5; supplement III.A
- **Type:** method
- **Tier:** 2, sets the absolute noise scale
- **Headline:** no
- **Evidence offered in the paper:** supplement III (Eqs. S20, S21)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-1, P-3, P-11

### E-04
- **Text (verbatim):** "The inverse SNR improvement is fitted to 1/R = a/G + b, as shown in Fig. 4(a). The added noise is obtained from the coefficient b as Nadd = bNoff/Hoff − Nsig."
- **Location:** p. 4; Fig. 4(a)
- **Type:** method
- **Tier:** 1, established gain-sweep method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### E-05
- **Text (verbatim):** "near-quantum-limited added noise at selected operating points"
- **Location:** conclusion, p. 5
- **Type:** interpretation
- **Tier:** 2, noise statement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** E-03, E-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-11

## Group F: Significance

### F-01
- **Text (verbatim):** "Among recently reported resonator-based K-band parametric amplifiers, our device provides the broadest continuous frequency range at approximately 20 dB gain"
- **Location:** conclusion, p. 5
- **Type:** comparison
- **Tier:** 2, comparative priority
- **Headline:** yes
- **Evidence offered in the paper:** citations
- **References cited for it:** [10], [11], [12], [13]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-02
- **Text (verbatim):** "At the same time, it maintains a balanced combination of bandwidth, power handling, and added-noise performance."
- **Location:** conclusion, p. 5
- **Type:** significance
- **Tier:** 2, comparative
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-03, D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-03
- **Text (verbatim):** "Our amplifier provides a practical solution for implementing a state-of-the-art readout of superconducting qubits in the K-band."
- **Location:** abstract
- **Type:** significance
- **Tier:** 2, application claim
- **Headline:** yes
- **Evidence offered in the paper:** device figures of merit
- **Depends on:** C-01, C-03, D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### F-04
- **Text (verbatim):** "nondegenerate mixing of widely separated signal and idler modes as an effective strategy for extending resonant three-wave-mixing amplification into the K band"
- **Location:** conclusion, p. 5
- **Type:** significance
- **Tier:** 1, follows from the demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We demonstrate K-band nondegenerate…" | B-01, C-01 |
| Abstract 2: "Pairing K-band signal modes…" | C-01, C-02 |
| Abstract 3: "At 20 dB gain…" | C-03, D-01 |
| Abstract 4: "In the 20–22 GHz band…" | E-01 |
| Abstract 5: "A two-mode nondegenerate…" | C-04, C-05, D-03 |
| Abstract 6: "Our amplifier provides…" | F-03 |
| Conclusion: "In conclusion, we have demonstrated…" | C-01 |
| Conclusion: "The multimode structure…" | B-01, C-02 |
| Conclusion: "Our device combines two…" | C-01, E-05 |
| Conclusion: "Among recently reported…" | F-01 |
| Conclusion: "At the same time…" | F-02 |
| Conclusion: "These results establish…" | F-04 |

## Reading list

[10], [11], [12], [13], [15]; also [3] and [4] (to settle A-02).
