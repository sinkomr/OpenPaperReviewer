# Claims registry

## Group A: Context and prior work

### A-01
- **Text (verbatim):** "The distribution of the qubit energy-relaxation time (T1) in a superconducting quantum processor affects its logical error rates."
- **Location:** Abstract, sentence 1
- **Type:** significance
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "reports on qubit fabrication quality focus on the median or best-case T1 from measurements that are not reproducible due to resonant coupling to two-level system (TLS) defects"
- **Location:** Abstract, sentence 2
- **Type:** citation
- **Tier:** 1, widely reported
- **Headline:** no
- **Evidence offered in the paper:** Introduction
- **References cited for it:** [5]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "This variability is due to two-level system (TLS) defects [6–8], whose spectral dynamics are driven by their mutual interactions [9–11] and which reshuffle across thermal cycles [12]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, established picture
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [6]–[12]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "These methods, however, require long measurement times per qubit"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, statement about prior methods
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [13], [17]–[20]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-05
- **Text (verbatim):** "and have focused on the frequency-averaged T1, drawn from distributions that are themselves not stationary"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, statement about prior methods
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [13], [17]–[20]
- **Supplementary material:** not needed
- **Checklist items:** P-27

## Group B: Measurement method

### B-01
- **Text (verbatim):** "Switching the fast flux off during energy relaxation reduces flux noise to the level set by the DC bias alone, giving the stability needed to probe the qubit T1 in fine frequency steps"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, circuit design argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **References cited for it:** [21]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-22

### B-02
- **Text (verbatim):** "The baseline falls as 1/f01, as predicted by the standard tunneling model [22] for a bath of TLS defects coupled through the electric field in the qubit capacitor gap"
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1, textbook scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a
- **References cited for it:** [17], [22], [23]
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "fitting that coherent oscillation with an exponential decay returns both a short T1 and a large reduced chi-squared (χ2r)"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, known behaviour
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1a, S2
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-04
- **Text (verbatim):** "retaining only fits with χ2r < 2 preferentially removes the low-Q points"
- **Location:** p. 2
- **Type:** observation
- **Tier:** 1, direct comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2, Table S1
- **Supplementary material:** fully needed, available
- **Checklist items:** P-15, P-24

## Group C: Bandwidth and repeatability

### C-01
- **Text (verbatim):** "Each experiment used 3,000 points and the same measurement time"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-23

### C-02
- **Text (verbatim):** "the broadband sweeps show a tighter overlap of their Q CDFs than the narrowband and single-frequency cases (Fig. 2b)"
- **Location:** p. 2
- **Type:** observation
- **Tier:** 2, central comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6

### C-03
- **Text (verbatim):** "medians of the eight repeats spread by 1.54 M (74%) for the single-frequency case, 0.63 M (37%) for the narrowband sweep and 0.07 M (6%) for the broadband sweep"
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 2, new measured values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20

### C-04
- **Text (verbatim):** "In contrast to repeated measurements at a single frequency, the medians of the broadband Q distributions spread by an order of magnitude less over 3 days."
- **Location:** Abstract, sentence 5
- **Type:** comparison
- **Tier:** 2, new result within known picture
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12

### C-05
- **Text (verbatim):** "the median KS distance is 0.57 for the single-frequency case, 0.17 for the narrowband sweep and 0.03 for the broadband sweep"
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 2, new measured values
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2b, S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-18

### C-06
- **Text (verbatim):** "The distance between the cumulative distributions of repeats comes close to its sampling floor only for the broadband sweeps."
- **Location:** Abstract, sentence 6
- **Type:** comparison
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S3
- **References cited for it:** [24]
- **Depends on:** C-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-26

### C-07
- **Text (verbatim):** "Sampling the broadband sweeps with a coarser frequency step raises that floor faster than it raises the median KS distance"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, subsampling
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3f
- **Depends on:** C-05
- **Supplementary material:** fully needed, available

### C-08
- **Text (verbatim):** "The broadband floor falls below it at 0.77 σ0, which indicates that Q varies more with frequency than between repeats"
- **Location:** p. 9 (S3)
- **Type:** interpretation
- **Tier:** 1, statistical reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3c
- **Supplementary material:** fully needed, available
- **Checklist items:** P-26

## Group D: Thermal cycles

### D-01
- **Text (verbatim):** "the cumulative distribution of Q pooled over the sweep is reproducible across four thermal cycles spanning 326 days, up to the reshuffling of strongly coupled TLSs"
- **Location:** Abstract, sentence 4
- **Type:** observation
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Table S2
- **Depends on:** D-03, D-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-11, P-16

### D-02
- **Text (verbatim):** "the broadband Q distributions remain stable across TC#1, TC#2 and TC#3, their CDFs overlapping tightly at both high and low Q"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,c
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "The medians spread by 10% across TC#1 to TC#3, and TC#4 sits 0.21 M above TC#3, widening that spread to 24%, from 1.13 to 1.43 M"
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 2, new values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-04
- **Text (verbatim):** "Tightening the cut to χ2r < 2 discards the fits in the low-Q regions around the TLS resonances, reducing the spread to 12%"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 2, robustness test
- **Headline:** no
- **Evidence offered in the paper:** Tables S1, S2
- **Depends on:** B-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-15

### D-05
- **Text (verbatim):** "The stationarity of Fig. 3 is therefore not an artifact of the fit quality filter"
- **Location:** p. 8 (S2)
- **Type:** interpretation
- **Tier:** 2, robustness claim
- **Headline:** no
- **Evidence offered in the paper:** Table S2
- **Depends on:** D-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-15, P-24

### D-06
- **Text (verbatim):** "The disagreement is therefore confined to the neighborhood of the strongly coupled TLS, and away from it the Q baseline is unchanged across the two thermal cycles."
- **Location:** p. 9 (S4)
- **Type:** interpretation
- **Tier:** 2, attribution of the offset
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-9, P-15

## Group E: Die-to-die comparison

### E-01
- **Text (verbatim):** "The broadband Q distribution further resolves small coherence differences between identically designed qubits on two dies of the same wafer."
- **Location:** Abstract, sentence 7
- **Type:** interpretation
- **Tier:** 2, discrimination claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16, P-17, P-25

### E-02
- **Text (verbatim):** "the 1-day repeat moves each median by at most 6%"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "the two dies differ by 10% at a fixed qubit index"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2, basis of die comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-25

### E-04
- **Text (verbatim):** "The CDFs separate further in KS distance between dies than over the 1-day repeat."
- **Location:** Fig. 4 caption, p. 4
- **Type:** comparison
- **Tier:** 2, basis of die comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; KS values p. 3–4
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-25

### E-05
- **Text (verbatim):** "Therefore, one-time sweeps on several copies of a qubit resolve fabrication uniformity above the variation of repeated sweeps on one copy."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, proposed protocol
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group F: Conclusions and outlook

### F-01
- **Text (verbatim):** "These results establish the broadband Q distribution as a reproducible metric for qubit fabrication quality."
- **Location:** Abstract, last sentence
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** C-04, C-06, D-01, E-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-11, P-12

### F-02
- **Text (verbatim):** "we have established the Q distribution pooled from a single broadband Q spectrum as an energy-relaxation metric stationary within and across thermal cycles"
- **Location:** Conclusion, p. 4
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–3
- **Depends on:** D-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12

### F-03
- **Text (verbatim):** "broadband Q distributions resolved coherence differences that single-frequency or narrowband measurements would have masked"
- **Location:** Conclusion, p. 5
- **Type:** comparison
- **Tier:** 2, counterfactual comparison
- **Headline:** no
- **Evidence offered in the paper:** no single-frequency or narrowband data on the six qubits
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### F-04
- **Text (verbatim):** "our method trades the simplicity of a fixed-frequency transmon for a flux-tunable one and its flux control line. For qubits with longer T1 [30–32], each delay point will need a longer recycle time"
- **Location:** p. 5
- **Type:** method
- **Tier:** 1, evident trade-off
- **Headline:** no
- **Evidence offered in the paper:** reasoning
- **References cited for it:** [25]–[32]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "A device built for characterization could instead trade baseline T1 for speed, narrowing the capacitor gaps to increase the coupling to the TLS bath"
- **Location:** p. 5
- **Type:** model
- **Tier:** 1, proposal
- **Headline:** no
- **Evidence offered in the paper:** reasoning
- **References cited for it:** [11], [16], [33]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The distribution of…" | A-01 |
| Abstract 2: "However, reports on…" | A-02 |
| Introduction: "These methods, however…" | A-04, A-05 |
| Abstract 3: "Here, we sweep…" | B-01 (method) |
| Abstract 4: "We show that…" | D-01 |
| Abstract 5: "In contrast to…" | C-04 |
| Abstract 6: "The distance between…" | C-06 |
| Abstract 7: "The broadband Q distribution further…" | E-01 |
| Abstract 8: "These results establish…" | F-01 |
| Conclusion 1: "we have established…" | F-02 |
| Conclusion 2: "We applied the FFA…" | B-01 |
| Conclusion 3: "Pooling the Q spectrum…" | C-05, C-06 |
| Conclusion 4: "Only the broadband…" | C-06 |
| Conclusion 5: "Across thermal cycles…" | D-03, D-06 |
| Conclusion 6: "Between qubits on two dies…" | E-01, F-03 |
| Outlook: "Applied to materials development…" | F-04, F-05 |
