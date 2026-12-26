# Phase 2: Claims registry

## Group A: Wafer-scale resistance targeting and aging

### A-01
- **Text (verbatim):** "a wafer-scale JJ resistance tuning precision of 𝜎 = 0.50 ± 0.05% can be achieved"
- **Location:** Abstract; Table II, Fig. 2(b)
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Table II, Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-14

### A-02
- **Text (verbatim):** "alongside a short-free component yield of 98.8% among screened chiplets"
- **Location:** Abstract; Sec. II
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II counts, Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### A-03
- **Text (verbatim):** "we project an upper bound of 188 short-free 9Q chiplets (> 1600 qubits), assuming every chiplet passes screening. Including the 61% screening pass rate observed on this wafer gives about 115 chiplets (about 1000 qubits)"
- **Location:** Sec. II; Conclusion
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** arithmetic from one-wafer yields
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-04
- **Text (verbatim):** "The probability of short per annealing pulse is ∼ 6 × 10−6"
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** 9 shorts in about 1.6 million steps
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-05
- **Text (verbatim):** "the pulse-level short ratio is relatively independent of tuning-distance and targeting factors"
- **Location:** Sec. II
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-06
- **Text (verbatim):** "By the week-14 post-operation, the wafer-level distribution exhibited a global aging offset of approximately 2%, and the 1-𝜎 spread widened from 0.4% to approximately 0.9%"
- **Location:** Sec. II, Fig. 1(b,d), Table I
- **Type:** observation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,d), Table I
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### A-07
- **Text (verbatim):** "This temporal broadening of the resistance spread constitutes a major source of error in the frequency-targeting workflow (see Section V)"
- **Location:** Sec. II
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** refers to Sec. V
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### A-08
- **Text (verbatim):** "the total wafer-level spread is approximately double the chip-level median spread. This discrepancy is primarily driven by the spatial variation in chip-to-chip offsets across the wafer substrate"
- **Location:** Sec. II, Fig. 1(d)
- **Type:** interpretation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d) chip points and wafer triangles
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-09
- **Text (verbatim):** "Longitudinal tracking of an ABAA-tuned wafer reveals reasonable temporal stability, with wafer-level spread degradation constrained to a factor of ∼ 2 for up to 14 weeks post-tuning"
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d), Table I
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Parallel ABAA

### B-01
- **Text (verbatim):** "At 9 parallel channels, the median throughput gain is ∼ 4.5 (approximately half the parallel channel count)"
- **Location:** Sec. III, Fig. 2(a)
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

### B-02
- **Text (verbatim):** "we project that 108 parallel channels for ABAA, which is equivalent to a 36Q QPU (36 qubits plus TCs and IMCs) in a single probe card touchdown, would still give an approximately 30-fold gain in throughput"
- **Location:** Sec. III; Conclusion
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** extrapolated boxes in Fig. 2(a)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### B-03
- **Text (verbatim):** "demonstrating that parallel and serial ABAA achieve equivalent targeting performance"
- **Location:** Sec. III, Table II
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table II, Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15

## Group C: Breakdown voltage, yield and process control

### C-01
- **Text (verbatim):** "we demonstrate a strong correlation between yield, tuning speed, and junction breakdown voltage"
- **Location:** Abstract; Sec. IV, Fig. 3
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

### C-02
- **Text (verbatim):** "establishing the latter as a vital process control parameter for meeting production goals"
- **Location:** Abstract; Sec. IV; Appendix B
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. S2
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### C-03
- **Text (verbatim):** "the ABAA short probability per annealing pulse decreases exponentially with increasing BDV at a constant annealing voltage, as well as when the annealing voltage amplitude is reduced"
- **Location:** Sec. IV, Fig. 3(a)
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "the 15% tuning time (wafer-median) exhibits exponential growth as a function of increasing BDV at a constant annealing voltage"
- **Location:** Sec. IV, Fig. 3(b)
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b) left
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-05
- **Text (verbatim):** "In controlled junction tests, raising the oxidation pressure, raising the oxidation temperature, or lowering the oxygen flow rate used to reach the set static oxidation pressure each increased the wafer median BDV and the wafer median RA product"
- **Location:** Sec. IV
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-10

### C-06
- **Text (verbatim):** "The positive correlation between the JJ BDV and the RA product is well-established [36, 37]"
- **Location:** Sec. IV
- **Type:** citation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** refs. [36, 37]
- **References cited for it:** [36], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-07
- **Text (verbatim):** "It demonstrates effective process control by adaptively selecting annealing voltages based on the measured BDV of incoming JJ devices, achieving the ABAA yield performance target of ≤ 2 × 10−5 /pulse while maintaining predictable process throughput"
- **Location:** Appendix B, Fig. S2(b)
- **Type:** method
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(b)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12

## Group D: Frequency targeting on the processor

### D-01
- **Text (verbatim):** "the measured qubit-frequency targeting error is 132 ± 30 MHz relative to the design"
- **Location:** Abstract; Sec. V, Table III, Fig. S1
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c,d), Fig. S1, Table S1
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### D-02
- **Text (verbatim):** "to an ABAA-tuned distribution of 𝜇 ± 𝜎 = 9 ± 12 MHz"
- **Location:** Sec. V, Table III, Fig. S1(a)
- **Type:** model
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S1–S2, Fig. 4(b,c), Fig. S1(a)
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### D-03
- **Text (verbatim):** "ABAA tuning yields a ∼ 9-fold reduction in the predicted frequency spread"
- **Location:** Sec. V
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Table III, Fig. 4(d)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-04
- **Text (verbatim):** "The measured spread within chiplets is 20.0 MHz (1𝜎), comparable to the 18.4 MHz empirical precision of Ref. [28] obtained on the same basis"
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **References cited for it:** [28]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-05
- **Text (verbatim):** "For individual qubits, the predicted and measured errors are not correlated (Pearson correlation coefficient 𝑟 = 0.13; 95% confidence interval −0.16 to 0.45)"
- **Location:** Sec. V
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15, P-16

### D-06
- **Text (verbatim):** "is therefore dominated by a systematic offset common to all four chiplets, which we attribute to the charging energy of the assembled flip-chip device and to the calibration of the Ambegaokar–Baratoff coefficient"
- **Location:** Sec. V; Appendix A
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table S1, Appendix A, Appendix D
- **References cited for it:** [41]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-16

### D-07
- **Text (verbatim):** "This demonstrates that the relative frequencies between qubits are preserved, as common global offset errors in absolute 𝑓01max cancel out when deriving Δ𝑁𝑁"
- **Location:** Sec. V, Fig. 4(e)
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table III, Fig. 4(e)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-08
- **Text (verbatim):** "because all 9Q chiplets share the same level of global offset in 𝑓01max , we observe no significant difference in detuning targeting errors between the TC edges"
- **Location:** Sec. V
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** no test shown; Fig. 4(e)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-15

### D-09
- **Text (verbatim):** "Coupler targeting is therefore largely preserved through the QC ABAA process, with no significant aging over that period"
- **Location:** Appendix D, Fig. S4
- **Type:** observation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(a,c)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-10
- **Text (verbatim):** "their as-fabricated targeting error already meets the coupler frequency tolerance of our design [13]"
- **Location:** Appendix D
- **Type:** citation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** ref. [13], Fig. S4
- **References cited for it:** [13]
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group E: Gates, coherence and significance

### E-01
- **Text (verbatim):** "we demonstrate a successful implementation of ABAA tuning on a quad-module quantum processor (Rigetti Cepheus-1-36Q™) that achieved high median two-qubit gate fidelity"
- **Location:** Abstract; Sec. V
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(e); 99.5% median in Sec. V
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18

### E-02
- **Text (verbatim):** "We observe an association between detuning accuracy and the attainable ceiling of 2Q gate performance: the upper range of measured CZ fidelities decreases as the qubit-qubit (q-q) detuning deviates from the design value"
- **Location:** Introduction; Sec. V; Conclusion
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(e), Spearman and Mann–Whitney tests
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14, P-15, P-18

### E-03
- **Text (verbatim):** "These results confirm the efficacy and scalability of ABAA for high-precision Hamiltonian targeting"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II–V
- **Depends on:** A-01, D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-11

### E-04
- **Text (verbatim):** "This implementation achieved an empirical targeting precision of ∼ 30 MHz (1𝜎) relative to an optimized Hamiltonian design in both 𝑓01max and qubit-qubit detunings"
- **Location:** Conclusion
- **Type:** quantity
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Table III
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-05
- **Text (verbatim):** "All 36 qubits on the ABAA-tuned processor were operational, with median 𝑇1 = 25.6 𝜇s and median 𝑇2∗ = 14.2 𝜇s"
- **Location:** Sec. V, Fig. S3
- **Type:** observation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-06
- **Text (verbatim):** "implementation of ABAA within a foundry-scale wafer process flow, and on chiplet-based, scalable Quantum Processing Units (QPUs), has not been demonstrated"
- **Location:** Introduction
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-07
- **Text (verbatim):** "elucidating the microscopic mechanisms of defect healing and performance enhancement in Josephson-junction-based qubits [31, 32]"
- **Location:** Introduction
- **Type:** citation
- **Tier:** 1, routine value or observation
- **Headline:** no
- **Evidence offered in the paper:** refs. [31, 32]
- **References cited for it:** [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Recent advances in the alternating-bias…" | background; E-07 |
| Abstract 2: "This new technique enables…" | background; E-03 |
| Abstract 3: "However, it is critical…" | motivation, no claim |
| Abstract 4: "Here, we characterize ABAA…" | A-01, A-02, B-01 |
| Abstract 5: "Furthermore, we demonstrate a strong…" | C-01, C-02 |
| Abstract 6: "Finally, we demonstrate a successful…" | E-01, D-01 |
| Abstract 7: "These results confirm…" | E-03 |
| Conclusion 1: "In summary, we have demonstrated…" | E-03 |
| Conclusion 2: "By integrating industry-standard…" | A-01, B-03 |
| Conclusion 3: "Notably, we project a 30-fold…" | B-02 |
| Conclusion 4: "Longitudinal tracking…" | A-09 |
| Conclusion 5: "Furthermore, by demonstrating the exponential…" | C-01, C-02, C-03, C-04 |
| Conclusion 6: "Crucially, we achieved a 98.8%…" | A-02, A-03 |
| Conclusion 7: "Finally, we experimentally analyzed…" | D-06, E-04, E-01, E-02 |
| Conclusion 8: "Future work to continually improve…" | plans, no claim |

## Reading list

[28], [32], [36], [37], [13]; also [27], [20], [33] (medium or low, read because claims turn on them).
