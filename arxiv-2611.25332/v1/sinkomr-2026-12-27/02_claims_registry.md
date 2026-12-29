# Phase 2: Claims registry

## Group A: Background, device and processing

### A-01
- **Text (verbatim):** "Although gate-induced edge excitation has been reported to produce a signal approximately proportional to the input voltage16,17 , it can also exhibit a waveform resembling the first time derivative of the input voltage10,12–14,18 ."
- **Location:** introduction, p. 1
- **Type:** citation
- **Tier:** 1, a summary of earlier work
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [10], [12]–[14], [16]–[18]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-02
- **Text (verbatim):** "However, what determines whether gate excitation produces a waveform proportional to the input voltage or its time derivative remains unclear."
- **Location:** introduction, p. 1
- **Type:** significance
- **Tier:** 2, a statement of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "Ohmic excitation produces an excitation signal proportional to the input voltage8,9 , because the input voltage directly modulates the electrochemical potential of the edge through the ohmic contact."
- **Location:** introduction, p. 1; used again for Eq. (4), p. 3
- **Type:** citation
- **Tier:** 1, standard picture
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-04
- **Text (verbatim):** "The pinch-off voltage of the gates is approximately Vpinch-off = −0.15 V."
- **Location:** p. 1
- **Type:** quantity
- **Tier:** 1, device characterisation
- **Headline:** no
- **Evidence offered in the paper:** asserted; consistent with the jump between −0.1 and −0.2 V in Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-05
- **Text (verbatim):** "The data shown in Fig. 2(a)–(c) were obtained by subtracting the crosstalk-only signal, which was measured at negative magnetic fields, where the edge excitation does not reach the detection ohmic contact due to the chirality."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, standard subtraction
- **Headline:** no
- **Evidence offered in the paper:** description only; T_gate extrapolates to near zero at low frequency
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Raw transmission and waveforms

### B-01
- **Text (verbatim):** "After subtracting the crosstalk-only signal, the transmission for ohmic excitation decreases with increasing frequency."
- **Location:** p. 2, Fig. 2(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-02
- **Text (verbatim):** "This decrease is attributed to attenuation in the measurement system, including the wiring (cables, PCB, bonding wires, etc.), as well as dissipation during propagation along the edge."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1, ordinary losses
- **Headline:** no
- **Evidence offered in the paper:** argument and citations
- **References cited for it:** [15], [19]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### B-03
- **Text (verbatim):** "the transmission for Voff > Vpinch-off (= −0.15 V) is smaller than that for Voff < Vpinch-off , while variations within each regime are comparatively small."
- **Location:** p. 2, Fig. 2(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "This reduction is attributed to attenuation associated with screening by the excitation gate9,11 ."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1, established gate effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) and citations
- **References cited for it:** [9], [11]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "In the frequency domain, we observe that the frequency dependence of the gate excitation changes significantly as the offset voltage crosses the pinch-off voltage."
- **Location:** abstract; Fig. 2(b), (c)
- **Type:** observation
- **Tier:** 2, central new observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b), (c), Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### B-06
- **Text (verbatim):** "At Voff = +0.4 V, the signal shows a pulse-like response, whereas at Voff = −0.4 V, it resembles the first derivative of the input pulse."
- **Location:** p. 3, Fig. 2(d)
- **Type:** observation
- **Tier:** 1, qualitative shape
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-07
- **Text (verbatim):** "we observe that the excitation waveform changes from a first-derivative-like response to a response proportional to the input waveform in the time domain."
- **Location:** abstract; conclusion p. 4; Fig. 2(d)
- **Type:** observation
- **Tier:** 2, "proportional" is a quantitative statement about shape
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d), two offsets
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group C: Normalisation and model

### C-01
- **Text (verbatim):** "We therefore approximate the ratio of Tprop for ohmic and gate excitation as Tgate,prop / Tohmic,prop ≈ 1, allowing for a finite error in this approximation."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, stated approximation
- **Headline:** no
- **Evidence offered in the paper:** distances; Eq. (1)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-02
- **Text (verbatim):** "Also, we assume that Twiring is the same for ohmic and gate excitation."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, stated assumption
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "the deviation of the propagation-transmission ratio from unity is up to approximately 31.2 % at 50 MHz for Voff = −0.1 V, B = 5 T."
- **Location:** p. 3, Eq. (1)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1); the 5 T ohmic data are not shown
- **Supplementary material:** not needed; the 5 T transmission is not given anywhere
- **Checklist items:** P-2

### C-04
- **Text (verbatim):** "Since the excitation gate screens both the edge excitations generated by the ohmic contact and those generated by the gate itself, Tr is calculated using Tohmic and Tgate measured at the same Voff ."
- **Location:** p. 3, Eq. (2)
- **Type:** method
- **Tier:** 2, the fitted quantities depend on it
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-5

### C-05
- **Text (verbatim):** "The resulting Tr is approximately proportional to frequency for Voff < Vpinch-off , whereas it tends to saturate at high frequencies for Voff > Vpinch-off [Fig. 3(a)]."
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-06
- **Text (verbatim):** "The voltage transmission from the excitation gate to the edge Tex,gate , is given by Tex,gate = iωCg Z0 / (1 + iωCg Z0 ) ... Here, we assume that Cg is constant."
- **Location:** p. 3, Eq. (3)
- **Type:** model
- **Tier:** 2, the basis of all fitted capacitances
- **Headline:** no
- **Evidence offered in the paper:** circuit argument; "based on" the chiral distributed-element model
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Fitted quantities

### D-01
- **Text (verbatim):** "Fitting the data using Eq. (4) yields A = 0.96 ± 0.15 and Cg = (658 ± 108) fF, where the uncertainties represent standard deviations."
- **Location:** p. 3, Fig. 3(b), (c)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b), (c)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### D-02
- **Text (verbatim):** "In addition, we confirm that the effective capacitance obtained from the fitting of the model with the experimental data is consistent with the capacitance calculated from the device structure."
- **Location:** abstract; p. 4; conclusion
- **Type:** comparison
- **Tier:** 2, offered as validation of the model
- **Headline:** yes
- **Evidence offered in the paper:** C_g = 658 ± 108 fF against 732 fF
- **Depends on:** C-04, C-06, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-11

### D-03
- **Text (verbatim):** "Tr is approximately proportional to frequency [Fig. 3(d)]. This behavior is consistent with Tr = AωCg Z0 in the limit of ωCg Z0 ≪ 1."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "The slope of Tr increases with increasing magnetic field and exhibits plateau-like structures around B ≈2–3 T and 4– 5 T, corresponding approximately to the ν = 2 and ν = 1 quantum Hall regimes, respectively"
- **Location:** p. 4, Fig. 3(e)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-05
- **Text (verbatim):** "Divided by Z0 = Rxy , we obtain ACg = (55.8 ± 5.9) fF."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d), (e)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-06
- **Text (verbatim):** "Assuming that A is the same as that at Voff = +0.4 V, the effective capacitance is estimated to be Cg ≈ 58.1 fF, about an order of magnitude smaller than that at Voff = +0.4 V."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2, carries the "different capacitances" conclusion
- **Headline:** no
- **Evidence offered in the paper:** arithmetic with an assumed A
- **Depends on:** D-01, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

## Group E: Interpretation

### E-01
- **Text (verbatim):** "For Voff < Vpinch-off , the 2DEG beneath the gate is depleted, and the gate can couple capacitively to the 2DEG only in a limited region near the gate edge."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, electrostatics
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-02
- **Text (verbatim):** "In contrast, for Voff > Vpinch-off , the 2DEG remains beneath the gate, allowing capacitive coupling to the 2DEG beneath the entire gate area, resulting in a larger effective capacitance."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, in a quantum Hall state the bulk does not automatically respond
- **Headline:** no
- **Evidence offered in the paper:** argument; D-02
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-03
- **Text (verbatim):** "This difference of Cg explains the change in the frequency dependence as Voff crosses the pinch-off voltage [Fig. 3(a)] and the transition between first-derivative-like and proportional responses observed in the time-domain measurements [Fig. 2(d)]."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; no time-domain calculation
- **Depends on:** D-06, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-04
- **Text (verbatim):** "This behavior is considered to be because Cg changes significantly with the excitation voltage applied to the gate."
- **Location:** p. 4, on V_off = −0.1 V
- **Type:** interpretation
- **Tier:** 2, an untested mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-05
- **Text (verbatim):** "We show that these changes can be described by a single equivalent circuit model with different effective gate-2DEG capacitances on either side of the pinch-off voltage."
- **Location:** abstract; conclusion p. 4
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (3), (4); Fig. 3
- **Depends on:** C-04, C-06, D-01, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Edge excitations, which propagate…" | background motivation, no testable assertion of this paper |
| Abstract 2: "In this study, we investigate…" | statement of aim |
| Abstract 3: "By varying the offset voltage…" | B-06, B-07 |
| Abstract 4: "In the frequency domain…" | B-05 |
| Abstract 5: "We show that these changes…" | E-05 |
| Abstract 6: "In addition, we confirm…" | D-02 |
| Conclusion 1: "In this study, we investigated…" | statement of aim |
| Conclusion 2: "We observed that the excitation waveform…" | B-07 |
| Conclusion 3: "This behavior is described by…" | E-05, C-06 |
| Conclusion 4: "Furthermore, the value of Cg…" | D-02 |

## Reading list for Phase 4

High: refs 20, 9, 16, 17. Also read because claims cite them: refs 8, 10, 11, 12, 13, 14, 15, 18, 19.
