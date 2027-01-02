# Phase 2: Claims registry

## Group A: Device, link and prior work

### A-01
- **Text (verbatim):** "Here we built demountable microwave links between multiqubit superconducting processors."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1, p.2
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "Each 52.5 cm cable can be disconnected and reconnected by hand."
- **Location:** Introduction, p.1
- **Type:** method
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d,e; no reconnection data
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-12

### A-03
- **Text (verbatim):** "The joints in this implementation contain normal-metal components, making the channel lossy."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d; T1,bus = 140 ns
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-04
- **Text (verbatim):** "Demountable links between multiqubit processors, with multiple communication channels available on each chip, remain to be demonstrated."
- **Location:** Introduction, p.1
- **Type:** significance
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Refs [11], [12]
- **References cited for it:** [11], [12]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "A detachable 7.3 cm cable link has achieved 99% SWAP transfer with a fast pump scheme [11]. A 13.5 cm plugand-play bosonic link has subsequently reached Q = 1.7 × 106 and 98.2% transfer [12]."
- **Location:** Introduction, p.1
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Refs [11], [12]
- **References cited for it:** [11], [12]
- **Supplementary material:** not needed

## Group B: Channel characterisation

### B-01
- **Text (verbatim):** "The measured frequency spacing between adjacent modes is approximately 213 MHz, consistent with the free spectral range expected for the coaxial line."
- **Location:** p.3, Fig. 2a
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-d
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "Representative measurements show strong coupling with g/2π = 20.8 MHz [Fig. 2(f)], near shutoff [Fig. 2(g)], and coupling with the opposite sign, g/2π = −2.8 MHz [Fig. 2(h)]."
- **Location:** p.3, Fig. 2e-h
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e-h; SM S1.4-S1.5
- **Supplementary material:** partly needed, available in the PDF

### B-03
- **Text (verbatim):** "Since g/(2πfFSR ) ≲ 0.1, we adopted a single-mode approximation for the qubit-mode interaction [21]."
- **Location:** p.3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** g and FSR
- **References cited for it:** [21]
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "Fits to the relaxation and Ramsey data in Figs. 2(i) and 2(j) give T1,bus = 140 ns ∗ and T2,bus = 235 ns, respectively."
- **Location:** p.3, Fig. 2i,j
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i,j; SM S1.1
- **Supplementary material:** partly needed, available in the PDF

### B-05
- **Text (verbatim):** "The mode lifetime is considerably shorter than that reported by Zhong et al. [9], possibly because of the normalmetal joints."
- **Location:** p.3
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Ref [9]
- **References cited for it:** [9]
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "corresponding to a one-pass energy loss of 1 − e−πn/Q ≈ 1.6%, which is similar to the value reported in Ref. [7]."
- **Location:** p.3
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Q and n
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-07
- **Text (verbatim):** "relaxation of the selected bus mode, which occurs tens of times faster than qubit relaxation"
- **Location:** Introduction, p.2
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** partly needed, available in the PDF

### B-08
- **Text (verbatim):** "The measurements show that relaxation of the selected bus mode, which occurs tens of times faster than qubit relaxation, dominates the transfer loss."
- **Location:** Introduction, p.2
- **Type:** interpretation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** SM S2.1 (dephasing neglected); SM S3
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-10

## Group C: Transfer protocols

### C-01
- **Text (verbatim):** "The receiver population PR reaches its first maximum of 53% at ton,a = 24 ns."
- **Location:** p.3, Fig. 2k
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2k
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "As shown in Fig. 2(l), the hybrid protocol achieves a maximum transfer efficiency of approximately 66%, compared with 53% for the double swap."
- **Location:** p.3, Fig. 2k,l
- **Type:** comparison
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2k,l
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The higher efficiency of hybrid transfer can be understood from its shorter gate and lower average bus occupation in the ideal protocol model"
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** SM S2 matched-coupling model
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "The resulting PR map in Fig. 3(a) displays a V-shaped transfer band over |∆|/2π ≤ 48 MHz."
- **Location:** p.4, Fig. 3a
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "Detuning both qubits from the bus reduces its occupation and increases the maximum transfer efficiency relative to resonant hybrid operation, at the cost of a longer gate."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d; 78.8% at +24 MHz vs 73.5%
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-2, P-9

### C-06
- **Text (verbatim):** "The enhancement at finite detuning likewise arises from the reduced participation of the cavity mode in the excitation, quantified by the time-averaged population ⟨Pb ⟩."
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Eq. for <Pb>; Fig. 3h
- **References cited for it:** [11], [15], [16]
- **Depends on:** C-05
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-5, P-10, P-11

### C-07
- **Text (verbatim):** "In the lossless matched-coupling model (SM, Sec. S2 2), the cycle-averaged bus population"
- **Location:** p.4; SM S2.2
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S6)
- **Supplementary material:** partly needed, available in the PDF

## Group D: Model

### D-01
- **Text (verbatim):** "A three-state model reproduces the measured transfer maps"
- **Location:** Abstract
- **Type:** model
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,c; SM S3
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-6, P-10

### D-02
- **Text (verbatim):** "explains the competition between reduced bus-induced loss and the additional qubit relaxation accumulated during the longer gate."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. 4
- **Depends on:** C-06
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-7, P-10

### D-03
- **Text (verbatim):** "The time-averaged P ′ is also well described by a Lorentzian consistent with the detuning de2 2 pendence of ⟨Pb ⟩ = geff /(∆2 + 4geff ) [Fig. 3(h)]"
- **Location:** p.5, Fig. 3h
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3h; SM S3
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "At the shortest phase-matched gate, these two conditions are satisfied simultaneously only for odd integer values of r"
- **Location:** p.5; SM S4.1
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** SM S4.1
- **Supplementary material:** partly needed, available in the PDF

### D-05
- **Text (verbatim):** "In the relaxation-only limit, the model also determines the gain boundary, onset, and gate-time cost for detuning-enhanced transfer."
- **Location:** Abstract
- **Type:** model
- **Tier:** 1, routine
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; SM S4
- **Supplementary material:** partly needed, available in the PDF

### D-06
- **Text (verbatim):** "The exact relaxation-only model gives a gain boundary at γ1 /κ = 0.025, placing this parameter set within the gain region"
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-10

## Group E: Conclusions and availability

### E-01
- **Text (verbatim):** "These results establish the feasibility of demountable connectivity between multiqubit processors while clarifying the performance penalty imposed by the present joints."
- **Location:** Summary, p.6
- **Type:** significance
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### E-02
- **Text (verbatim):** "These results quantify the loss penalty of the present joints and provide experimentally grounded guidance for protocol selection in demountable and other loss-dominated quantum interconnects."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result or inference needing careful evidence
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** A-03, D-06
- **Supplementary material:** partly needed, available in the PDF
- **Checklist items:** P-4, P-7

### E-03
- **Text (verbatim):** "The data that support the findings of this study are openly available in [repository name] at [DOI]."
- **Location:** Data availability, p.6
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Placeholder
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "Demountable links could simplify..." | A-03, E-02 (motivation) |
| Abstract 2: "Understanding how to operate..." | E-02 (motivation) |
| Abstract 3: "Here we built..." | A-01 |
| Abstract 4: "The joints in this implementation..." | A-03 |
| Abstract 5: "We performed and compared..." | C-01, C-02, C-05 |
| Abstract 6: "Detuning both qubits..." | C-05, C-06 |
| Abstract 7: "A three-state model reproduces..." | D-01, D-02 |
| Abstract 8: "In the relaxation-only limit..." | D-05 |
| Abstract 9: "These results quantify..." | E-02 |
| Summary: constructed links between two 60-qubit processors | A-01 |
| Summary: normal metal makes link lossier; bus occupation central limitation | A-03, B-08 |
| Summary: protocol choice mitigates; detuning improves | C-02, C-05 |
| Summary: relaxation-only boundary | D-05 |
| Summary: "These results establish..." | E-01 |
| Summary: "Their practical use will require..." | recommendation, not a claim |
| Note on independent demonstration | A-04 |

## Reading list for Phase 4
Refs [7], [9], [11], [14], [16], [23]; [12] read for A-05.
