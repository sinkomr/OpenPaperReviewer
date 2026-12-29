# Phase 2: Claims registry

## Group A: Model and foundations

### A-01
- **Text (verbatim):** "we also include the direct qubit-qubit coupling, the parasitic capacitive coupling of the drive lines to the coupler, and the parasitic capacitive coupling of each drive line to the victim qubit."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Eqs. 1–8, App. B
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Equation (17) shows that the dressed drive amplitude Θm is a coherent sum of three contributions … These contributions can therefore interfere constructively or destructively"
- **Location:** Sec. II C, p. 5
- **Type:** model
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 10–17, Apps. D, E
- **References cited for it:** [17]–[19]
- **Depends on:** A-01
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "the drive Vd1 on one floating qubit couples to both the coupler and the other qubit even when no direct stray capacitance connects them."
- **Location:** App. B, p. 13
- **Type:** model
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Eq. B25
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-04
- **Text (verbatim):** "The analytical and numerical results show very good agreement over the full coupler-frequency range."
- **Location:** App. K, p. 21
- **Type:** comparison
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 15
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-05
- **Text (verbatim):** "We estimate Jeff = 0 to occur at a coupler frequency of 3.665 GHz"
- **Location:** Sec. III, p. 6
- **Type:** quantity
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Eq. 22, Fig. 14
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-06
- **Text (verbatim):** "the couplings between pairs of the three elements are … gij ≈ −Ec,ij …"
- **Location:** Sec. II A, Eq. 7, p. 2
- **Type:** model
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Eq. 7, Table II
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group B: Measurements and comparison with the model

### B-01
- **Text (verbatim):** "We experimentally demonstrate suppression of crosstalk"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(b,d), 4
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### B-02
- **Text (verbatim):** "the observed suppression of the cross-Rabi frequency cannot be attributed to the cancellation of the effective qubit-qubit coupling alone."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b,d), Jeff = 3.665 GHz
- **References cited for it:** [20], [21]
- **Depends on:** A-05, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "but also is a result of interference between other coupling paths."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 10
- **Depends on:** A-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### B-04
- **Text (verbatim):** "Including both the parasitic drive-to-coupler and drive-to-victim capacitances yields excellent agreement with the measured self- and cross-Rabi frequencies, except for the data in Fig. 3(b)"
- **Location:** Sec. III, p. 6
- **Type:** comparison
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** A-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-11

### B-05
- **Text (verbatim):** "we additionally introduce an amplitude scaling factor, k, to account for variations in attenuation in the cryostat wiring"
- **Location:** Sec. III, p. 6
- **Type:** method
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### B-06
- **Text (verbatim):** "This agreement demonstrates that the frequency dependence of the crosstalk, including its pronounced suppression, can be quantitatively captured by the additional drive pathways included in our model."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-07
- **Text (verbatim):** "The observed discrepancy in Λ1,2 likely arises from additional microwave-crosstalk contributions not included in the present circuit model."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 16
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-08
- **Text (verbatim):** "Overall, the simulated and measured Rabi oscillations show excellent agreement."
- **Location:** App. L, p. 21
- **Type:** comparison
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 16
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-09
- **Text (verbatim):** "The quantities Λ2,1 and Λ1,2 correspond to crosstalk from XY1 to Q2 and from XY2 to Q1 , respectively."
- **Location:** Fig. 4 caption
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4, Eqs. 20, 21
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group C: Extracted capacitances and attribution

### C-01
- **Text (verbatim):** "The capacitance values, extracted from the fit, are summarized in Table I"
- **Location:** Sec. III, p. 6
- **Type:** quantity
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### C-02
- **Text (verbatim):** "deviations from the design values may be partially attributed to fabrication, although other effects, such as electromagnetic modes in the sample holder may also contribute."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "In contrast, excluding the additional drive pathways does not reproduce the observed frequency dependence"
- **Location:** Sec. III, p. 7
- **Type:** comparison
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10, App. F
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-04
- **Text (verbatim):** "This result demonstrates that the drive paths to the target qubit, coupler, and victim qubit are all required to capture the observed crosstalk."
- **Location:** App. F, p. 19
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10, Table V
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### C-05
- **Text (verbatim):** "The model in Sec. II, which incorporates parasitic drive capacitances, accurately predicts the experimental crosstalk observed in Sec. III."
- **Location:** Sec. IV, p. 7
- **Type:** significance
- **Tier:** 2, new result within established circuit theory
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** B-04, C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-15

## Group D: Design guidance

### D-01
- **Text (verbatim):** "we show that drive crosstalk can be suppressed with the right choice of parasitic capacitances"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within established circuit theory
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-15

### D-02
- **Text (verbatim):** "This behavior provides flexibility to bring the two frequencies to coincide to achieve complete cancellation of control crosstalk through suitable choices of drive-to-coupler capacitances."
- **Location:** Sec. IV A, p. 8
- **Type:** model
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "Achieving this control appears easier for floating qubits than for grounded ones."
- **Location:** Sec. V, p. 10
- **Type:** comparison
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Table IV
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-04
- **Text (verbatim):** "as ∆Cvictim increases in negative values, the dependence of the crosstalk-null frequency on ∆Cvictim becomes weaker, thus reducing the precision required in fabrication"
- **Location:** Sec. IV A, p. 9
- **Type:** model
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-05
- **Text (verbatim):** "In both cases, the population exhibits a pronounced minimum near the corresponding crosstalk-null frequency, where the unwanted excitation is suppressed by several orders of magnitude."
- **Location:** Sec. IV B, p. 10
- **Type:** model
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, Eqs. 25–30
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-06
- **Text (verbatim):** "the parasitic drive capacitances could, in principle, be engineered to suppress classical microwave crosstalk at a low-ZZ operating point."
- **Location:** Sec. V, p. 10
- **Type:** significance
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 13
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "a design-based approach to mitigating microwave crosstalk, which could complement or replace more cumbersome existing compensation techniques."
- **Location:** Sec. V, p. 10
- **Type:** significance
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [6]–[9]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group E: Background, significance, availability

### E-01
- **Text (verbatim):** "crosstalk can be mediated by the printed circuit board (PCB) hosting the processor [10, 13], electromagnetic box-modes in the sampleholder [12, 13], and even wirebonds [14]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** cited works
- **References cited for it:** [10], [12], [13], [14]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "parasitic capacitances, which are often neglected during the design of superconducting quantum processors, influence crosstalk and can be exploited to mitigate it."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 2, new result within established circuit theory
- **Headline:** no
- **Evidence offered in the paper:** Secs. III, IV
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-03
- **Text (verbatim):** "All relevant data and figures supporting the main conclusions of the document are available on Zenodo [24]."
- **Location:** Data availability, p. 10
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Zenodo deposit
- **References cited for it:** [24]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-1

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "As superconducting quantum processors scale…" | background, no separate claim of this work (E-01 context) |
| Abstract 2: "Here, we investigate the role of parasitic…" | A-01 |
| Abstract 3: "To account for the many different coupling paths…" | A-01, A-02 |
| Abstract 4: "We experimentally demonstrate suppression…" | B-01, B-02, B-03 |
| Abstract 5: "Building on these insights…" | D-01, E-02 |
| Abstract 6: "Our results provide practical guidance…" | D-01, D-07 |
| Conclusion: "Using a circuit model … derived analytical expressions" | A-01, A-02 |
| Conclusion: "Experimentally, we observed clear minima…" | B-01, C-05 |
| Conclusion: "We showed that the suppression … does not arise from…" | B-02, B-03 |
| Conclusion: "Remarkably, this interference can be controlled…" | D-01, D-02 |
| Conclusion: "Achieving this control appears easier…" | D-03 |
| Conclusion: "Based on our insights … low-ZZ" | D-06 |
| Conclusion: "Overall, our findings point toward…" | D-07 |

## Reading list

[22] (high), [10], [12], [20] (medium), and the uncited Zhao et al. arXiv:2206.03710. The Zenodo deposit [24] was read as part of the methods.
