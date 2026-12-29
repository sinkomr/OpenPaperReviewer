# Phase 2: Claims registry

## Group A: Piezo system, drive and lifetime premises

### A-01
- **Text (verbatim):** "Piezo actuators, critical to this system, require high-voltage (up to 100 V) and high-current (up to 1 A) driving signals for effective LFD compensation."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, standard driver specification
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "they are vulnerable to overvoltage, overcurrent, and overheating, and their protection is crucial since replacing damaged piezos in fully assembled modules is infeasible."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, established operating constraint
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [2]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-03
- **Text (verbatim):** "The excitation frequency is fixed at approximately 300 Hz, corresponding to the mechanical resonance frequency of the cavity."
- **Location:** Introduction, p. 1
- **Type:** method
- **Tier:** 1, standard setting
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4 shows the frequency dependence
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-04
- **Text (verbatim):** "An automated tuning procedure, based on this algorithm, has been implemented to achieve near-zero detuning during the RF flattop."
- **Location:** Introduction, p. 1
- **Type:** method
- **Tier:** 1, routine LFD compensation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-05
- **Text (verbatim):** "The effectiveness of this method is demonstrated in Fig. 1, which shows the detuning waveform with active piezo compensation."
- **Location:** Introduction, p. 1
- **Type:** observation
- **Tier:** 1, cross-reference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-06
- **Text (verbatim):** "Three sample single-period piezo pulses (A, B, and C) from the parameter search space."
- **Location:** Fig. 1 caption
- **Type:** method
- **Tier:** 1, illustration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### A-07
- **Text (verbatim):** "In the cryogenic environment of the EuXFEL, temperature and humidity can be assumed constant, leaving excitation voltage as the primary factor affecting long-term reliability."
- **Location:** Introduction, p. 1
- **Type:** interpretation
- **Tier:** 2, premise of the optimisation
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-08
- **Text (verbatim):** "As the lifetime of piezo actuators decreases exponentially with increasing operating voltage, minimizing the excitation voltage is essential for maximizing durability."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 2, law applied to a regime unlike usual lifetime tests
- **Headline:** no
- **Evidence offered in the paper:** asserted; references nearby
- **References cited for it:** [4], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-09
- **Text (verbatim):** "operational experience indicates that reducing the current slope at the onset of the piezo pulse helps to prevent localized inrush currents and reduces the risk of thermal runaway caused by positive electrothermal feedback mechanisms."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2, mechanism motivating the smoothing
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18

## Group B: Optimisation method

### B-01
- **Text (verbatim):** "we performed a systematic characterization of various piezo drive waveforms across all 32 cavities powered by a single RF station (A23.L3 at EuXFEL)."
- **Location:** Optimization, p. 2
- **Type:** method
- **Tier:** 1, sample statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 5; Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14

### B-02
- **Text (verbatim):** "the optimization was considered complete once the absolute values of all three detuning parameters fell below 10 Hz."
- **Location:** Optimization, p. 2
- **Type:** method
- **Tier:** 1, procedure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 defines the parameters
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-03
- **Text (verbatim):** "These requirements form nc = 7 constraints that require the use of nc − d = 4 interconnected splines, where d = 3 is the order of the polynomial."
- **Location:** Smoothing, p. 2
- **Type:** model
- **Tier:** 1, textbook spline counting
- **Headline:** no
- **Evidence offered in the paper:** requirements list
- **References cited for it:** [6]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-04
- **Text (verbatim):** "The optimized piezo voltage signal was considered a trade-off between transition time and maximum inrush value, and the weighting coefficient chosen to be w = 0.5."
- **Location:** Smoothing, p. 2
- **Type:** method
- **Tier:** 2, defines the deployed waveform
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2), Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

## Group C: Pulse-shape results

### C-01
- **Text (verbatim):** "Different pulse configurations can significantly affect the required piezo pulse amplitude, with variations reaching several tens of percent."
- **Location:** Results, p. 2-3
- **Type:** observation
- **Tier:** 2, measured comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### C-02
- **Text (verbatim):** "While the optimal excitation frequency may vary depending on the pulse shape and timing, it shows minimal dependence on the specific characteristics of individual piezos."
- **Location:** Results, p. 3
- **Type:** observation
- **Tier:** 2, basis for one default for all cavities
- **Headline:** no
- **Evidence offered in the paper:** no per-cavity frequency data shown
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-03
- **Text (verbatim):** "a representative frequency of 275 Hz has been selected as the default excitation frequency."
- **Location:** Results, p. 3
- **Type:** method
- **Tier:** 1, reported setting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-04
- **Text (verbatim):** "Among the tested strategies, double-period sinusoidal pulses were found to be the most effective."
- **Location:** Results, p. 3
- **Type:** comparison
- **Tier:** 2, central result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15, P-16

### C-05
- **Text (verbatim):** "They enable a reduction in the required piezo amplitude by approximately a factor of two."
- **Location:** Results, p. 3
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-12

### C-06
- **Text (verbatim):** "Taking into account the doubled duration of the pulse, the net energy reduction is approximately a factor of two."
- **Location:** Results, p. 3; Conclusion
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** V² argument; Fig. 5
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-6, P-8, P-14

## Group D: Smoothing results

### D-01
- **Text (verbatim):** "substituting the default sine signal with the smooth signal caused a reduction of the inrush by about 80%, as listed in Table 1."
- **Location:** Results, p. 3; Conclusion
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Table 1
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-10, P-17

### D-02
- **Text (verbatim):** "Settling time and energy consumption are almost the same."
- **Location:** Results, p. 3
- **Type:** observation
- **Tier:** 1, direct table comparison
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: Conclusions and scope

### E-01
- **Text (verbatim):** "effectively lowering electrical stress and enhancing system stability and sustainability."
- **Location:** Conclusion, p. 3
- **Type:** interpretation
- **Tier:** 2, reliability and stability outcome
- **Headline:** yes
- **Evidence offered in the paper:** none beyond Figs. 4, 5 and Table 1
- **Depends on:** C-06, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-18

### E-02
- **Text (verbatim):** "Importantly, the change requires no hardware modification, no modification of the existing PI control parameters, and the closed-loop settling time remains unaffected."
- **Location:** Conclusion, p. 3
- **Type:** method
- **Tier:** 1, deployment statement
- **Headline:** no
- **Evidence offered in the paper:** Table 1 for settling time
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-03
- **Text (verbatim):** "This approach has already been successfully implemented at EuXFEL, where it demonstrated no negative impact on machine performance while halving the energy required for piezo excitation."
- **Location:** Conclusion, p. 3
- **Type:** observation
- **Tier:** 2, operational outcome
- **Headline:** no
- **Evidence offered in the paper:** no operational data shown
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-04
- **Text (verbatim):** "Optimizing piezo excitation—by reducing voltage, current, and current slope while ensuring effective LFD compensation—improves equally efficiency, reliability and machine stability."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, frames the paper's result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5; Table 1
- **References cited for it:** [4], [5]
- **Depends on:** A-08, C-06, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18

### E-05
- **Text (verbatim):** "detailing methods and results applicable to other facilities with superconducting cavities as well."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, modest scope statement
- **Headline:** no
- **Evidence offered in the paper:** one station
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting cavities with high Q-factor require…" | none: textbook background |
| Abstract 2: "At the European XFEL (EuXFEL) accelerator…" | none: description of the installation |
| Abstract 3: "Piezo actuators, critical to this system…" | A-01 |
| Abstract 4: "However, they are vulnerable…" | A-02 |
| Abstract 5: "Additionally, piezo-induced vibrations…" | E-01, E-04 (machine stability) |
| Abstract 6: "Optimizing piezo excitation…" | E-04 |
| Abstract 7: "This paper explores…" | E-05 |
| Conclusion 1: "Shifting from a conventional single sine…" | C-05, C-06, D-01 |
| Conclusion 2: "This transition cuts energy consumption by half…" | C-06, D-01, E-01 |
| Conclusion 3: "Importantly, the change requires no hardware…" | E-02 |
| Conclusion 4: "This approach has already been successfully…" | E-03 |
| Conclusion 5: "Additional smoothing of the inrush current…" | none: a plan |

## Reading list

[2] (main outside support for the system statements and the current estimate), [4] and [5] (support for the lifetime premise behind E-04).
