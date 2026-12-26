# Phase 2: Claims registry

## Group A: Design and simulated operation of the DAC

### A-01
- **Text (verbatim):** "α = √Φ0/2πJcR2 is the damping constant"
- **Location:** Sec. II, after Eq. 3
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** asserted formula
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "These three requirements are verified by WRSpice (WRS) simulation"
- **Location:** Sec. II
- **Type:** method
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** asserted; no simulation output shown
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "a drive current that only exceeds the soliton injection threshold by 1% can result in trapping of the soliton in the middle of the JTL"
- **Location:** Sec. II
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Monte Carlo asserted, not shown
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "our DACs did not show trapping, latching, or other hysteretic complications during test"
- **Location:** Sec. II
- **Type:** observation
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5a, 6
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-05
- **Text (verbatim):** "The soliton DACs that we fabricated had Icrit = 340µA, with a 6 pH input mutual."
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### A-06
- **Text (verbatim):** "the total flux δΦ thrown by the DAC results in a 90◦ phase"
- **Location:** Sec. IV
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** design values and IRB
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### A-07
- **Text (verbatim):** "R > 10 Ω bulk shunts introduce a negligible, picosecond delay between the input and output waveforms."
- **Location:** Sec. III
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** asserted; no waveform shown
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-08
- **Text (verbatim):** "The flux thrown by the DAC, however, decreases slowly as the drive amplitude increases above threshold."
- **Location:** Fig. 4 caption
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group B: Noise filtration and multiplexing

### B-01
- **Text (verbatim):** "The 10-spoke, 100 Ω shunted design shows -60 dB or better attenuation across 300 GHz of bandwidth."
- **Location:** Sec. III
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "Transmon f01 frequencies are typically 5-12 GHz, where the attenuation is better than -80 dB."
- **Location:** Sec. III
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "The resonances can be damped out by including 100 Ω shunts on every JJ in the middle of the DAC (green)."
- **Location:** Fig. 2 caption
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-04
- **Text (verbatim):** "We observed no measurable degradation of T ∗2 until the control noise amplitude, Inoise, exceeded the soliton injection threshold, Icrit."
- **Location:** Sec. III; abstract "filters control noise"; conclusion
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-5, P-9

### B-05
- **Text (verbatim):** "any noisy drive with a reasonable signal-to-noise ratio that’s greater than ∼ 10 would be capable of driving the DAC without degrading transmon T ∗2 ."
- **Location:** Sec. III
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** argued from threshold
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "we see complete T ∗2 degradation (when the qubit is not protected by the DAC) for even small Inoise ≪ Icrit"
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 red trace
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### B-07
- **Text (verbatim):** "demonstrated that a single noisy control line can be used to drive many DACs on a single chip without degradation in the passive T1 and T ∗2 times of the qubits they control"
- **Location:** Sec. I
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (T2* only)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-10

### B-08
- **Text (verbatim):** "The DAC rejected the input trapezoidal pulse when its amplitude was below the soliton injection threshold, resulting in zero measurable DAC-induced relaxation after 800 pulses"
- **Location:** Sec. IV
- **Type:** observation
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-09
- **Text (verbatim):** "We introduce a superconducting digital-to-analog converter (DAC) that filters control noise, provides native multiplexing"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 5a
- **References cited for it:** [20]
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Gate operation, excitation and relaxation

### C-01
- **Text (verbatim):** "Our initial demonstration shows that the DAC can successfully perform 5.6 ns S-gates on transmons."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [33], [34]
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-11, P-12

### C-02
- **Text (verbatim):** "Quantum simulations show qualitative agreement with the measured data"
- **Location:** Abstract; Sec. IV; Fig. 5
- **Type:** comparison
- **Tier:** 1, routine within known methods
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a,b
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-03
- **Text (verbatim):** "yielding an average excitation probability per gate of 0.05% over the first 100 gates at the peak (maximal destructive interference)"
- **Location:** Sec. IV; abstract
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-14

### C-04
- **Text (verbatim):** "the data in Fig. 5 demonstrates that the injected soliton is removed each time the DAC input drive is turned off."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-05
- **Text (verbatim):** "find that the DAC-induced relaxation rate from the qubit |1⟩ state is below the intrinsic T1 rate limit of the transmon."
- **Location:** Abstract; Sec. IV
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** asserted; no data shown
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2, P-7

### C-06
- **Text (verbatim):** "The DAC-induced excitation rate, γ↑, in Fig. 5a, was 36 times smaller than the DAC gate errors, so this was also a minor contribution."
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5a, 6a
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "the simulated excitation probability is lower, in part due to the fact that the physical layout contained 30 soliton DACs which are simultaneously triggered"
- **Location:** Fig. 5 caption
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** ancilla IRB
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

## Group D: Benchmarking errors and their origin

### D-01
- **Text (verbatim):** "reveal that, when scaling to many qubits, the DAC’s performance may be limited by a non-local, DAC-induced phase error of 1.6% per gate"
- **Location:** Abstract; Sec. IV; Fig. 6b
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b
- **References cited for it:** [33], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-11, P-12, P-13

### D-02
- **Text (verbatim):** "Compared to the DAC S-gate IRB infidelity of 1.9±0.4%"
- **Location:** Sec. IV; Fig. 6
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [33], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-11, P-12

### D-03
- **Text (verbatim):** "most of the error associated with pulsing the DACs was observed to come from triggering DACs that are not directly connected to the measured qubit."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### D-04
- **Text (verbatim):** "showing that the gate errors were independent of the DAC hold time."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** S and T values
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### D-05
- **Text (verbatim):** "the data indicates that they are generated from the rising and falling edges of the DAC."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** S and T values, ancilla
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### D-06
- **Text (verbatim):** "we determined that phase noise dominated our gate errors."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6
- **Depends on:** C-03, C-05, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7, P-14

### D-07
- **Text (verbatim):** "we measured a DAC T-gate infidelity of 1.8±0.7%"
- **Location:** Sec. IV
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; no data
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### D-08
- **Text (verbatim):** "In simulation, we identified the likely culprit of this noise as JJ superconducting phase oscillations within the middle of the DACs."
- **Location:** Sec. V
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** no such simulation shown; Fig. 2 is a transfer function
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### D-10
- **Text (verbatim):** "As these non-local EMI are mitigated, the gate fidelity is expected to approach the simulated single-DAC fidelity."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 3, exceeds what is demonstrated by a wide margin
- **Headline:** no
- **Evidence offered in the paper:** simulation
- **Depends on:** D-08, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group E: Simulation, optimization and limits

### E-01
- **Text (verbatim):** "predict that the DAC excitation rate can be lowered 10 times further by overdamping the Josephson junction (JJ) in the DAC load loop."
- **Location:** Abstract; Fig. 8
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-02
- **Text (verbatim):** "the average soliton DAC-induced leakage error is minimized when the slew rate is 175 ps or slower"
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-03
- **Text (verbatim):** "the average gate infidelity is minimized for DAC slew rates in the range of 60-115 ps, to around 4 × 10−6"
- **Location:** Sec. IV; Fig. 8
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-04
- **Text (verbatim):** "This is well below the surface code threshold, before accounting for separate effects such as intrinsic qubit noise and non-local DAC-induced errors."
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** [1], [37]
- **Depends on:** E-03
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "During the quasiparticle relaxation process, lower, GHzfrequency photons can be emitted which directly drive qubit transitions[35]."
- **Location:** Sec. IV
- **Type:** citation
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [35]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-06
- **Text (verbatim):** "which would result in a lower bound for the S-gate phase error of approximately 0.1%."
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** arithmetic not shown
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-07
- **Text (verbatim):** "The device we designed had a simulated DAC slew rate of 10 ps and simulated DAC-induced excitation probability per gate of 5 × 10−5"
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Architecture and capability claims

### F-01
- **Text (verbatim):** "we demonstrate the design, test, and simulation of a proof-of-principle CMOS-controlled superconducting soliton DAC"
- **Location:** Sec. I; abstract "can be controlled by CMOS"
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** AWG drive
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "allowing the DAC to perform a fixed-time, high-fidelity gate that’s robust to fabrication variance or flux offsets in the quantum circuit."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** none; coupler not built
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### F-03
- **Text (verbatim):** "The analog flux output by the DAC can be easily controlled by varying the soliton hold time"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** tune-up described, not shown
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### F-04
- **Text (verbatim):** "This approach can be scaled to large numbers of individually-tunable quantum gates by including a DCbiased tunable coupler"
- **Location:** Sec. I
- **Type:** significance
- **Tier:** 3, exceeds what is demonstrated by a wide margin
- **Headline:** no
- **Evidence offered in the paper:** proposal
- **References cited for it:** [19], [20]
- **Depends on:** F-02, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "The three-shunt design had slightly higher gate fidelity"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 1, routine within known methods
- **Headline:** no
- **Evidence offered in the paper:** asserted; no data
- **Supplementary material:** not needed
- **Checklist items:** P-2

### F-06
- **Text (verbatim):** "this demonstrates that the DAC turns a noisy classical control pulse at its input into an analog-tunable, smooth, low-excitation, high signal-to-noise waveform"
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-04, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We introduce a superconducting" | B-04, B-09, C-01, F-01 |
| Abstract 2: "This is achieved by transducing" | A-04, A-06, C-04 |
| Abstract 3: "The analog flux output" | F-02, F-03 |
| Abstract 4: "Our initial demonstration" | C-01 |
| Abstract 5: "We measure the DAC-induced" | C-03, C-05 |
| Abstract 6: "Quantum simulations show" | C-02, E-01 |
| Abstract 7: "Interleaved Randomized Benchmarking" | D-01, D-02 |
| Abstract 8: "We discuss strategies" | D-08, D-10, F-02 (discussion statement, no separate result) |
| Conclusion: "We designed a chip" | C-01, D-02 |
| Conclusion: "By performing Ramsey" | D-06 |
| Conclusion: "Furthermore, nearly the same error" | D-01, D-03 |
| Conclusion: "In simulation, we identified" | D-08 |
| Conclusion: "Our simulations show that, by adding" | A-07, B-03 |
| Conclusion: "As these non-local EMI" | D-10 |
| Conclusion: "In simulation, the fidelity" | E-03 |
| Conclusion: "This is well below" | E-04 |
| Conclusion: "We have also demonstrated" | B-04 |
| Conclusion: "When a transmon was prepared" | B-04 |
| Conclusion: "On the other hand, when we applied" | B-06 |
| Conclusion: "Since Icrit is the drive" | F-06 |

## Reading list

[30], [33], [34], [35] (high priority); [32], [7], [20], [18] (medium); and the ad hoc benchmark of P-13.
