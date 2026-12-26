# Claims registry

## Group A: Design and operating principles

### A-01
- **Text (verbatim):** "This technology stores persistent currents in superconducting loops on chip to be used to provide flux biasing for superconducting circuits, like qubits."
- **Location:** Abstract, p.1
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; Figs. 6-9
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-02
- **Text (verbatim):** "Each of the flux memory designs consume zero power when they are not being programmed, dissipate zero heat while storing flux"
- **Location:** Design and Methods, p.2
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** asserted; follows from a persistent current with heater off and no bias
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "provide DC flux to another superconducting device with steady bias for hours or longer"
- **Location:** Design and Methods, p.2
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b (SJJ only)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-15

### A-04
- **Text (verbatim):** "Higher 𝛽, leads to higher values for N, the number of stored flux quanta"
- **Location:** p.4, inequality N < β/2π
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** derivation from I < Ic
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "A tradeoff in storing more flux quanta is the depth of potential energy minima which get shallower in response to larger N approximated by the expression"
- **Location:** p.4, barrier expression
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** expression attributed to [Tinkham], not in the reference list
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-06
- **Text (verbatim):** "The range and step size of the flux output of one memory cell is determined by the following equation"
- **Location:** p.5, Eq. (1)
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1)
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "Bunyk et al [11] pioneered the concept of flux memory (Fig. 1a) by developing a flux digital-to-analog converter (DAC) to control flux qubits with zero static power dissipation."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [11]
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "digital control with a clear one-to-one correspondence between an input pulse and a single flux quantum loading event"
- **Location:** p.2-3, flux lock description
- **Type:** method
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 8c is the only pulse-count data (unloading)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-09
- **Text (verbatim):** "Compared to the SJJ it also requires less alpha-flux, and therefore less current or a smaller mutual inductor (and hence footprint)."
- **Location:** p.3
- **Type:** comparison
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-10
- **Text (verbatim):** "Two of them can be employed for fine and coarse load biases and they are less sensitive to parameter inaccuracies."
- **Location:** p.2
- **Type:** method
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-11
- **Text (verbatim):** "current compliance is limited by the superconducting loop, not the critical current of a Josephson junction, so all possible trapped flux states are accessible"
- **Location:** p.3, htron description
- **Type:** model
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** design argument; Fig. 9 spans about 14 quanta
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-12
- **Text (verbatim):** "it necessarily dissipates heat in the cold space for this mode of operation"
- **Location:** p.3
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** follows from resistive heater
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group B: Single-junction (SJJ) memory and transmon bias

### B-01
- **Text (verbatim):** "We use a SPICE simulation model to capture the behavior of the SJJ flux memory"
- **Location:** p.5
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### B-02
- **Text (verbatim):** "We observe the expected hysteretic behavior of a single memory cell by sweeping 𝛼 current in x-axis with the same sweep range and steps but in the opposite direction"
- **Location:** p.7, Fig. 5
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "we found that the detector measures 0.4 Φ0 at 0 mA 𝛼 current"
- **Location:** p.7
- **Type:** quantity
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-04
- **Text (verbatim):** "Our results agree with hysteretic behavior as a function of the 𝛼 current that our model predicts, as shown in Fig. 3."
- **Location:** p.7
- **Type:** comparison
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3 and 5
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### B-05
- **Text (verbatim):** "we used the SJJ flux memory circuit to provide DC bias to a flux tunable transmon with an upper sweet spot of 10.2 GHz"
- **Location:** p.8, Fig. 6
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "The flat region of the transmon frequency is when the SJJ circuit hits compliance set by the critical current of the junction and cannot provide more flux."
- **Location:** Fig. 6 caption, p.8
- **Type:** interpretation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-07
- **Text (verbatim):** "This readout scheme allowed us to see the discrete SFQ steps in Φdevice of the flux biased transmon device."
- **Location:** p.9
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-08
- **Text (verbatim):** "a single memory state step change shifting the transmon frequency by 30MHz"
- **Location:** Fig. 7a caption, p.8
- **Type:** quantity
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### B-09
- **Text (verbatim):** "The narrower steps are results of power leakage from the continuous wave (CW) microwave IQ mixing side band"
- **Location:** Fig. 7a caption, p.8-9
- **Type:** interpretation
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-10
- **Text (verbatim):** "We found the transmon remained biased with a constant flux bias for over 20 hours"
- **Location:** p.9, Fig. 7b
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-11
- **Text (verbatim):** "after which the transmon frequency returned to its zero-flux resonance frequency of 10.2 GHz, outside the range shown in Fig. 7b"
- **Location:** p.9
- **Type:** observation
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b (not shown)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-12
- **Text (verbatim):** "The flux memory state eventually experienced a flux event, likely due to thermal noise [16]."
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted, with [16]
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-13
- **Text (verbatim):** "SJJ flux memory can be used as a current source for biasing superconducting components on a time scale of the order of a day."
- **Location:** p.9
- **Type:** significance
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **Depends on:** B-10
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Flux lock

### C-01
- **Text (verbatim):** "We found we can step the output of a single flux lock cell by addressing its memory state via the two inputs"
- **Location:** p.10, Fig. 8
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a-c
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "until the flux stored in the Δ loop exceeded the stored current threshold of 86% of 2𝐼𝑐"
- **Location:** p.10
- **Type:** quantity
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "to confirm that we can control the resolution with the minimum designed memory step"
- **Location:** p.10
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a; Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-04
- **Text (verbatim):** "We found that we needed 13 pulses to reset the cell, as shown by the plateau in Fig. 8c."
- **Location:** p.10, Fig. 8c
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "so that we could measure its performance and compare it to simulations"
- **Location:** p.10
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** no flux-lock simulation is shown
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group D: Htron memory

### D-01
- **Text (verbatim):** "we can program the htron to output a wide range of flux bias currents to bias a superconducting load"
- **Location:** p.11, Fig. 9a
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-02
- **Text (verbatim):** "Our results show the expected linear dependence, given by 𝑁Φo = 𝐿𝑙𝑜𝑎𝑑 𝐼Δ"
- **Location:** p.11
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a,b
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-03
- **Text (verbatim):** "We verified that the fundamental step size of the htron memory cell was in units of flux quantum"
- **Location:** p.11, Fig. 9b
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9b
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-04
- **Text (verbatim):** "The step pattern confirms the minimum memory step size and verifies the design values of htron flux memory."
- **Location:** p.11
- **Type:** comparison
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9b; Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### D-05
- **Text (verbatim):** "The htron is capable of storing hundreds of flux quanta because it is only limited by the current of the traces"
- **Location:** p.11
- **Type:** quantity
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-06
- **Text (verbatim):** "The htron has the distinct advantage of being able to store more flux than the other two approaches."
- **Location:** Conclusion, p.12
- **Type:** comparison
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** design argument; no capacity measurement
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-07
- **Text (verbatim):** "𝐼α is then turned off to make the loop superconducting again, before which 𝐼Δ is turned off."
- **Location:** p.6
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### D-08
- **Text (verbatim):** "We tested the novel htron flux memory and compared the experimental results to simulations."
- **Location:** p.11
- **Type:** method
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** no htron simulation is shown
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: Step sizes and design targets

### E-01
- **Text (verbatim):** "achieve within 10% targeting goal for JJ based memory and 30% for cryotron-based design"
- **Location:** Table 1 caption, p.4
- **Type:** comparison
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2, P-4

### E-02
- **Text (verbatim):** "Single JJ 5.2 4.63"
- **Location:** Table 1, p.4
- **Type:** quantity
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table 1; no extraction method
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "Flux lock 22.5 20.8"
- **Location:** Table 1, p.4
- **Type:** quantity
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table 1; Fig. 8a,c
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### E-04
- **Text (verbatim):** "Htron 62.5 43.8"
- **Location:** Table 1, p.4
- **Type:** quantity
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table 1; Fig. 9b
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### E-05
- **Text (verbatim):** "Fabrication variation of the inductance in a given metal layer accounts for the differences."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group F: Architecture, abstract and conclusions

### F-01
- **Text (verbatim):** "We developed three types of flux memory and draw comparisons among them for circuit design. We demonstrate the utility of flux memory by using an in-situ flux detector and characterize each approach"
- **Location:** Abstract, p.1
- **Type:** method
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-9
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-02
- **Text (verbatim):** "once flux is set in a memory cell, benchtop DC control sources can be powered off, leaving the on-chip flux bias in place"
- **Location:** Abstract, p.1
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-03
- **Text (verbatim):** "We propose that flux memory can be arranged in a two-dimensional configuration to multiplex control signals and reduce how line counts scale"
- **Location:** Abstract, p.1
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-04
- **Text (verbatim):** "our experimental results pave the path to the proposed scalability"
- **Location:** Abstract, p.1
- **Type:** significance
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** single-cell data only
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "By selectively biasing the 𝛼 and Δ control lines, we can control any cell in the 2D grid"
- **Location:** p.3
- **Type:** method
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 schematic
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-06
- **Text (verbatim):** "All three of these circuit types can be programmed via two independent control signals"
- **Location:** Conclusion, p.12
- **Type:** method
- **Tier:** 2, new device result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; Figs. 5-9
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-07
- **Text (verbatim):** "The number of control lines scales linearly number of devices"
- **Location:** Conclusion, p.12
- **Type:** model
- **Tier:** 1, routine within established physics
- **Headline:** no
- **Evidence offered in the paper:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-08
- **Text (verbatim):** "We demonstrate the use of flux memory to flux bias a transmon qubit and show the tunability of the qubit state to a target frequency which remained stable on chip for 20 hours."
- **Location:** Abstract, p.1
- **Type:** observation
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6, 7
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

### F-09
- **Text (verbatim):** "We have also shown the stability of these non-volatile memory elements as function of time in the order of 20 hours which makes them suitable candidates for quantum information processing applications."
- **Location:** Conclusion, p.12
- **Type:** significance
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7b (SJJ only)
- **Depends on:** A-03, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the development of flux memory…" | F-01 |
| Abstract 2: "This technology stores persistent currents…" | A-01 |
| Abstract 3: "We developed three types…" | F-01 |
| Abstract 4: "We demonstrate the utility…" | F-01, F-02 |
| Abstract 5: "We propose that flux memory…" | F-03, F-04 |
| Abstract 6: "We demonstrate the use of flux memory…" | F-08, B-10 |
| Conclusion 1: "We have designed three types…" | F-01 |
| Conclusion 2: "The SJJ results verified…" | B-05, B-10, F-08 |
| Conclusion 3: "The flux lock approach shows increased tunability…" | C-01, C-04 ("increased tunability" is undefined; see methods) |
| Conclusion 4: "The htron has the distinct advantage…" | D-06 |
| Conclusion 5: "In addition to flux storage…" | A-01 |
| Conclusion 6: "All three of these circuit types…" | F-06, F-03, F-04 |
| Conclusion 7: "The number of control lines scales linearly…" | F-07, A-02 |
| Conclusion 8: "We have also shown the stability…" | F-09 |

## Reading list for Phase 4

[11] (high), [12] (high; htron prior work), [16] (medium; supports the thermal-noise attribution). Added by the review: Johnson et al. 2010 (A-07) and Hu et al. 2026 (F-08, F-09).
