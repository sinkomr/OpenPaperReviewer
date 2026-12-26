# Phase 2: Claims registry

## Group A: Device, circuit and coupler spectrum

### A-01
- **Text (verbatim):** "We experimentally realize a transmon-C-shunt-transmon (TCT) device in which a flux-tunable, three-junction capacitively shunted flux-qubit coupler connects two transmon data qubits."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new device within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1(b,c), 2(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "The C-shunt coupler provides a flux-tunable, positively anharmonic spectrum for tailoring the interactions between the data qubits."
- **Location:** Abstract
- **Type:** model
- **Tier:** 2, a design property the paper's argument rests on
- **Headline:** yes
- **Evidence offered in the paper:** Table I; Appendix C, D
- **References cited for it:** [39], [40]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "In the present device, this combination produces a flux-tunable mode with a large positive anharmonicity near idle."
- **Location:** Sec. II
- **Type:** model
- **Tier:** 2, specific property at the operating point
- **Headline:** no
- **Evidence offered in the paper:** asserted; Appendix D model
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "The fit gives a minimum coupler frequency near 4.00 GHz, qubit-coupler coupling strengths of g1c /2π ≃ 101 MHz and g2c /2π ≃ 105 MHz, and a direct qubit-qubit coupling strength of g12 /2π ≃ 7.5 MHz."
- **Location:** Sec. III A
- **Type:** quantity
- **Tier:** 1, routine spectroscopy fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b,c); Appendix D
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### A-05
- **Text (verbatim):** "whereas the coupler value αc /2π ≃ 703 MHz is derived from the circuit model fitted to the measured spectra"
- **Location:** Sec. III A; Table I
- **Type:** quantity
- **Tier:** 1, model evaluation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (D2), Table II
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### A-06
- **Text (verbatim):** "The qubit capacitance C1 is obtained by fitting the qubit spectroscopy data"
- **Location:** Appendix B, Table II (measured value 8.335 fF)
- **Type:** quantity
- **Tier:** 1, circuit parameter
- **Headline:** no
- **Evidence offered in the paper:** Table II
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### A-07
- **Text (verbatim):** "The quadratic and quartic coefficients are both positive for 1/8 < αJ < 1/2."
- **Location:** Appendix C 2, Eq. (C9)
- **Type:** model
- **Tier:** 1, textbook expansion
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (C8)–(C10)
- **Supplementary material:** not needed

## Group B: Idle point, ZZ and exchange

### B-01
- **Text (verbatim):** "Conditional Ramsey and swap measurements identify an idle region with near-zero residual ZZ interaction strength"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, central device result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(e,f)
- **Supplementary material:** not needed
- **Checklist items:** P-19

### B-02
- **Text (verbatim):** "identify an idle region with near-zero residual ZZ interaction strength and suppressed transverse exchange"
- **Location:** Abstract (the exchange part; also Sec. IV B, "where exchange is suppressed")
- **Type:** observation
- **Tier:** 2, central device result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(h,i)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### B-03
- **Text (verbatim):** "The extracted ζZZ /2π in Fig. 2(f) changes sign as the coupler flux is tuned."
- **Location:** Sec. III B
- **Type:** observation
- **Tier:** 2, tunability result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(f) and inset
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "The broad scan shows that ζZZ /2π can be varied from approximately −5.2 MHz to 10.5 MHz"
- **Location:** Sec. III B; repeated in Sec. VI
- **Type:** quantity
- **Tier:** 2, quoted tuning range
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(f)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-05
- **Text (verbatim):** "Fitting each fringe to a sinusoidal response gives the conditional phase difference"
- **Location:** Sec. III B, Eqs. (5), (6), Fig. 2(e)
- **Type:** method
- **Tier:** 1, standard conditional Ramsey
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d,e)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-14

### B-06
- **Text (verbatim):** "This point is used as the low-crosstalk idle region, where the direct and coupler-mediated contributions to the conditional frequency shift cancel."
- **Location:** Sec. III B; Fig. 2(f) curves
- **Type:** interpretation
- **Tier:** 2, mechanism of the idle point
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(f) curves; Appendix C 3
- **References cited for it:** [19]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

### B-07
- **Text (verbatim):** "The C-shunt anharmonicity provides an additional parameter for reconciling these conditions while retaining a gate bias with stronger interactions."
- **Location:** Sec. III B
- **Type:** interpretation
- **Tier:** 2, design argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d,f)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-08
- **Text (verbatim):** "At the higher coupler frequency ωc /2π = 6.5 GHz, a region of small |ζZZ | appears near exchange cancellation, with a numerical minimum of |ζZZ |/2π ≃ 56 kHz"
- **Location:** Sec. III B, Fig. 1(d)
- **Type:** model
- **Tier:** 1, design calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d,f)
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group C: Single-qubit gates

### C-01
- **Text (verbatim):** "simultaneous single-qubit interleaved randomized benchmarking yields X-gate fidelities above 99.7%"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a,b)
- **References cited for it:** [47], [48], [49], [50]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-02
- **Text (verbatim):** "consistent with individual operation"
- **Location:** Abstract; Sec. IV A
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a–d)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "These estimates account for approximately 13% and 15% of the measured simultaneous gate errors."
- **Location:** Sec. IV C, Eq. (9)
- **Type:** quantity
- **Tier:** 1, textbook estimate
- **Headline:** no
- **Evidence offered in the paper:** Eq. (9), Table I
- **References cited for it:** [53], [54]
- **Supplementary material:** not needed

## Group D: CZ gate and error analysis

### D-01
- **Text (verbatim):** "A 45 ns nonadiabatic controlled-Z (CZ) gate achieves an interleaved randomized benchmarking fidelity estimate of 99.23(15)%."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(e), Eq. (8)
- **References cited for it:** [50]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-20, P-21

### D-02
- **Text (verbatim):** "Population-return and conditional-phase scans identify an operating region that combines return to the computational subspace with a phase near π."
- **Location:** Sec. IV B
- **Type:** observation
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** asserted; scans not shown
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-21

### D-03
- **Text (verbatim):** "Increasing T1,c from 0.5 µs to 5 µs raises the simulated fidelity from 99.5131(43)% to 99.7984(17)%."
- **Location:** Sec. IV C, Fig. 3(f)
- **Type:** model
- **Tier:** 1, Lindblad simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(f), Eqs. (10), (11)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-04
- **Text (verbatim):** "Numerical simulations identify coupler energy relaxation as an important limitation on CZ-gate fidelity and indicate that extending the coupler lifetime can improve gate performance."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(f)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22

## Group E: Scalability calculations

### E-01
- **Text (verbatim):** "Positive coupler anharmonicity shifts this collision below the fixed 5.55 GHz–6.10 GHz gate-control band"
- **Location:** Sec. V, Fig. 4(b); Sec. VI
- **Type:** model
- **Tier:** 2, design conclusion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### E-02
- **Text (verbatim):** "We use a transmon–transmon–transmon (TTT) coupler anharmonicity of −0.370 GHz reported by Xu et al. [22] and a model value of −0.140 GHz used by Stehlik et al. [26]."
- **Location:** Sec. V (trimmed)
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cited values
- **References cited for it:** [22], [26]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "These numerical results indicate that positive coupler anharmonicity can alleviate the frequency constraint imposed by this two-excitation collision."
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "The response is therefore concentrated near the activated cell."
- **Location:** Sec. V, Fig. 4(c); Sec. VI
- **Type:** model
- **Tier:** 1, locality in a nearest-neighbour model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group F: Literature framing and significance

### F-01
- **Text (verbatim):** "A capacitively shunted flux qubit (C-shunt) provides a tunable spectrum with large positive anharmonicity without a superinductor [39, 40]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [39], [40]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "Its use as a coupler for suppressing residual transmon interactions has been proposed theoretically [41]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [41]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "These results demonstrate the experimental feasibility of C-shunt flux-qubit couplers for combining low-interaction idling with fast entangling operations between transmon qubits."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **Depends on:** B-01, B-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Fast entangling gates and low-interaction idling…" | background, no claim of the paper's own |
| Abstract 2: "We experimentally realize…" | A-01 |
| Abstract 3: "The C-shunt coupler provides…" | A-02 |
| Abstract 4: "Conditional Ramsey and swap measurements…" | B-01, B-02 |
| Abstract 5: "At this bias, simultaneous…" | C-01, C-02 |
| Abstract 6: "A 45 ns nonadiabatic…" | D-01 |
| Abstract 7: "Numerical simulations identify…" | D-04 |
| Abstract 8: "These results demonstrate…" | F-03 |
| Conclusion: "three-junction C-shunt … mediates a CZ gate" | A-01, D-01 |
| Conclusion: "ζZZ /2π changes sign over a range…" | B-03, B-04, B-01, B-02 |
| Conclusion: "simultaneous single-qubit RB…" | C-01, C-02 |
| Conclusion: "A 45 ns flux pulse…" | D-01, D-02 |
| Conclusion: "relaxation-only simulations predict…" | D-03, D-04 |
| Conclusion: "positive coupler anharmonicity separates…" | E-01, E-03 |
| Conclusion: "gate-induced changes in ζZZ decrease…" | E-04 |
| Conclusion: "These results guide frequency allocation…" | E-03, E-04 |

## Reading list for Phase 4

[41], [39], [22], [26], [50], [19], [55].
