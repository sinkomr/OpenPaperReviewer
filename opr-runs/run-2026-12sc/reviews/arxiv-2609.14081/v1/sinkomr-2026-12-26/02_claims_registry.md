# Claims registry

## Group A: Filter design and response

### A-01
- **Text (verbatim):** "The filter employs two engineered notches—an intrinsic notch and a bandstop notch—to provide broadband Purcell protection"
- **Location:** Abstract; Sec. II, Fig. 1(c)
- **Type:** method
- **Tier:** 1, established filter technique
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c), Fig. 3
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "together with an additional reset stub that creates a reset mode below the protected band"
- **Location:** Abstract; Sec. II, Eq. (1), Figs. 1, 2
- **Type:** method
- **Tier:** 1, standard microwave design
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1(c), 2; Eq. (1)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "the two transmission zeros at ωint /2π = 5.6 GHz and ωbs /2π = 4.9 GHz correspond to the intrinsic and bandstop notches, respectively."
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, design values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "The extracted linewidths of the readout and reset bands are 300 MHz and 100 MHz, respectively."
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, design values
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### A-05
- **Text (verbatim):** "Adjusting the readout-node position together with the reset-stub length can increase the readout bandwidth to as much as 800 MHz"
- **Location:** Sec. II; App. B, Fig. 7(b)
- **Type:** model
- **Tier:** 2, design performance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-06
- **Text (verbatim):** "with compensation, the readout-mode frequency remains unchanged as the reset-mode frequency is varied from 3.8 to 4.5 GHz."
- **Location:** App. B, Fig. 7(b)
- **Type:** model
- **Tier:** 1, circuit calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b); Eqs. (B1)–(B8)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-07
- **Text (verbatim):** "Here we present a broadband Purcell filter that decouples the reset and readout paths, enabling both operations to be independently optimized without compromising qubit coherence."
- **Location:** Abstract; also Sec. I and V
- **Type:** interpretation
- **Tier:** 2, design claim within known methods
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 7; Secs. III, IV
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-4

## Group B: Purcell-limited T1

### B-01
- **Text (verbatim):** "The experimentally measured relaxation time T1 of Q1 in the protected band is approximately 35 µs"
- **Location:** Sec. III, Fig. 3, Table I
- **Type:** observation
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Table I
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### B-02
- **Text (verbatim):** "The extracted T1,P agrees well with the theoretical prediction."
- **Location:** Sec. III, Fig. 3
- **Type:** comparison
- **Tier:** 2, model–data comparison over several decades
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-03
- **Text (verbatim):** "The drive power P is then obtained from Eq. 3. Subsequently, we measure the Rabi strength through the readout port over a frequency range above the reset mode and extract the corresponding T1,P values."
- **Location:** Sec. III, Eq. (3)
- **Type:** method
- **Tier:** 2, all T1,P values rest on it
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [33], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-04
- **Text (verbatim):** "We experimentally demonstrate Purcell-limited relaxation times exceeding 1 ms across a 1.2 GHz bandwidth"
- **Location:** Abstract; Sec. III "4.7–5.9 GHz"; Sec. V
- **Type:** quantity
- **Tier:** 2, broadband filter performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### B-05
- **Text (verbatim):** "supporting multiplexed readout with a bandwidth exceeding 300 MHz"
- **Location:** Sec. I
- **Type:** method
- **Tier:** 2, capability claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c)
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "The oscillatory features exhibit a common modulation period of approximately 110 MHz for both ΩR /2π and T1 . Notably, this periodicity coincides with the free spectral range of a standing wave along the 90-cm-long coaxial drive line"
- **Location:** App. C, Fig. 8
- **Type:** quantity
- **Tier:** 1, routine diagnosis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-07
- **Text (verbatim):** "These results indicate that the intrinsic T1 of this sample is limited by the drive-line-induced loss."
- **Location:** App. C
- **Type:** interpretation
- **Tier:** 2, loss attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Reset and dephasing

### C-01
- **Text (verbatim):** "To enable fast reset while suppressing filter-mediated interactions between qubits, we couple each qubit to a dedicated reset resonator."
- **Location:** Abstract; Sec. IV, V
- **Type:** interpretation
- **Tier:** 2, multi-qubit performance claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted; design argument
- **References cited for it:** [30], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### C-02
- **Text (verbatim):** "The decay envelope of the red curve is dominated by the reset-resonator linewidth, with a decay time constant of approximately 17.6 ns (corresponding to κrst /2π ≈ 18 MHz)."
- **Location:** Fig. 4 caption; Sec. I, IV
- **Type:** quantity
- **Tier:** 1, standard dissipative swap
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### C-03
- **Text (verbatim):** "Underdamped oscillations are observed because gq,rst > κrst /4."
- **Location:** Fig. 4 caption; Sec. IV
- **Type:** interpretation
- **Tier:** 1, textbook criterion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b), (c)
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "with κrst /2π ≈ 18 MHz, the qubit excitation decays to the baseline within 100 ns"
- **Location:** Sec. IV, Fig. 4(c)
- **Type:** observation
- **Tier:** 1, routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c), Fig. 10
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-05
- **Text (verbatim):** "the reset pulse can be shortened to approximately 20 ns by ending it at the first minimum of the qubit excited-state population"
- **Location:** Sec. IV, Fig. 4(c)
- **Type:** observation
- **Tier:** 2, speed claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c) green curve
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-06
- **Text (verbatim):** "100 ns reset with 99.6% efficiency"
- **Location:** Abstract; Sec. IV, V; Fig. 4(d)
- **Type:** quantity
- **Tier:** 2, competitive reset figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(d)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-11

### C-07
- **Text (verbatim):** "The residual population is primarily due to readout-induced state transitions and the finite thermal occupation of the reset resonator."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, error budget
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-08
- **Text (verbatim):** "Without these filters, the residual thermal population rises to 1.87% in a separate cool-down"
- **Location:** Sec. IV; App. E, Fig. 10
- **Type:** observation
- **Tier:** 2, causal attribution to hardware
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-09
- **Text (verbatim):** "suppresses photon-shot-noise-induced dephasing by a factor of 70 compared to the readout resonator"
- **Location:** Abstract; Sec. IV, V; Fig. 4(e)
- **Type:** quantity
- **Tier:** 2, comparative coherence claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(e)
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-2

### C-10
- **Text (verbatim):** "Even with finite thermal occupation, the intentional κ–χ mismatch ensures that residual photons do not induce significant dephasing."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1, established dispersive theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(e)
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-11
- **Text (verbatim):** "eliminating the need to wait for resonator photon depletion and opening a practical route to 10-ns-scale reset."
- **Location:** Sec. V
- **Type:** significance
- **Tier:** 2, timing claim not measured
- **Headline:** no
- **Evidence offered in the paper:** asserted from Fig. 4(e)
- **Depends on:** C-05, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

## Group D: Readout, comparisons and significance

### D-01
- **Text (verbatim):** "500 ns readout without a Josephson parametric amplifier"
- **Location:** Abstract; Sec. V; Fig. 4(d)
- **Type:** method
- **Tier:** 1, routine performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(d)
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-02
- **Text (verbatim):** "Our work provides a scalable hardware solution that resolves the traditional trade-off between fast qubit operations and qubit protection"
- **Location:** Abstract; Sec. V
- **Type:** significance
- **Tier:** 2, broad significance claim
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** A-07, B-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "The readout, protection, and reset bands are independently parameterizable, offering greater design flexibility than previous multi-mode filters [31]."
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 2, comparison with prior design
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, App. B
- **References cited for it:** [31]
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "In contrast to previous multi-purpose architectures that rely on direct qubit-filter coupling and suffer from stray interactions [30, 31]"
- **Location:** Sec. V; Sec. IV
- **Type:** citation
- **Tier:** 1, statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** refs [30], [31]
- **References cited for it:** [30], [31]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Rapid reset and readout…" (motivation, established background) | A-07 |
| Abstract 2: "Here we present…" | A-07 |
| Abstract 3: "The filter employs…" | A-01, A-02 |
| Abstract 4: "To enable fast reset…" | C-01 |
| Abstract 5: "We experimentally demonstrate…" | B-04, D-01, C-06 |
| Abstract 6: "The reset resonator is designed…" | C-09, C-10 |
| Abstract 7: "Our work provides…" | D-02 |
| Conclusion 1: "We have demonstrated…" | A-07, D-02 |
| Conclusion 2: "The readout, protection, and reset bands…" | D-03 |
| Conclusion 3: "The filter provides…" | B-04, D-01 |
| Conclusion 4: "In contrast to previous…" | D-04, C-01 |
| Conclusion 5: "These low-frequency reset resonators…" | C-06 |
| Conclusion 6: "An intentional κ–χ mismatch…" | C-09, C-11 |
| Conclusion 7: "These features make…" | D-02 |

## Reading list

[11]/[33], [39], [30], [31], [40].
