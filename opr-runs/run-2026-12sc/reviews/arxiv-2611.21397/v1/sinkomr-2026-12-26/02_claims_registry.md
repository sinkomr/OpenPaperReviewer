# Claims registry

## Group A: Device, setup and theory

### A-01
- **Text (verbatim):** "The Rabi frequency of a two-level system is directly proportional to the electric field amplitude being incident on this system."
- **Location:** Abstract
- **Type:** model
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** asserted; SM Eq. B23
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Our superconducting circuit design includes three transmon qubits directly coupled to the central microwave feedline and three transmon qubits coupled dispersively via readout resonators to the feedline."
- **Location:** Abstract; Fig. 1
- **Type:** method
- **Tier:** 1, description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a)
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "We emphasize that we thoroughly checked that for the two measurement cases, the same power was obtained at the reference plane"
- **Location:** SM A
- **Type:** method
- **Tier:** 1, calibration statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. A1
- **Supplementary material:** fully needed (not available: no check data)
- **Checklist items:** P-4, P-12

### A-04
- **Text (verbatim):** "Furthermore, by considering strong coupling to the waveguide, we can neglect non-radiative terms, i.e., Γ1 ≈ Γ1D ."
- **Location:** SM B.3, p. S5
- **Type:** model
- **Tier:** 2, fixes the absolute power scale
- **Headline:** no
- **Evidence offered in the paper:** asserted; SM Eq. B22
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

## Group B: Sensing with directly coupled qubits

### B-01
- **Text (verbatim):** "For increasing incident microwave power of the signal-to-sense, the transmission at the qubit frequency approaches 1."
- **Location:** Fig. 2 caption
- **Type:** observation
- **Tier:** 1, expected saturation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a), (c)
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "produces an extinction ratio on resonance of 1 − |t|2 = 93.38 %."
- **Location:** p. 5, Fig. 2(b)
- **Type:** quantity
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "we obtain the characteristic rates of the LP2 qubit: Γ1 = (2.08 ± 0.04) MHz, Γ2 = (1.36 ± 0.03) MHz, and Γφ = (0.32 ± 0.03) MHz."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1, routine fit, but sets the power scale
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### B-04
- **Text (verbatim):** "The orange lines denote fits to the experimental data using Eq. B36."
- **Location:** SM Figs. B3 and B4 captions, pp. S9-S10; rates on pp. S7-S8
- **Type:** method
- **Tier:** 1, routine fits, set the power scale
- **Headline:** no
- **Evidence offered in the paper:** Figs. B3(c,d), B4(d-f)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14, P-15

### B-05
- **Text (verbatim):** "The result of the fit, with AL being the only fitting parameter, is shown in Fig. 2(c) with the top and bottom x-axes denoting PRT and Pfeed , respectively."
- **Location:** p. 5, Fig. 2(c)
- **Type:** method
- **Tier:** 1, figure description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-06
- **Text (verbatim):** "we obtain best estimates and uncertainties for the directly coupled transmons of (74.7 ± 0.2) dB"
- **Location:** Abstract; p. 11; Table 1
- **Type:** quantity
- **Tier:** 2, absolute calibration value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d), Table 1, Fig. 5(a)
- **References cited for it:** [18]
- **Depends on:** A-04, B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-5, P-10

### B-07
- **Text (verbatim):** "The LP qubits show good agreement among each other, which confirms previous work [18, 21]."
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 1, internal consistency
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **References cited for it:** [18], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19

### B-08
- **Text (verbatim):** "For the directly coupled transmon designs presented here, the accessible power at the feedline ranges from −155 dBm to −130 dBm."
- **Location:** Abstract; p. 5
- **Type:** quantity
- **Tier:** 2, operating range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c), B3, B4
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-09
- **Text (verbatim):** "Thus, in principle, these qubits enable power measurements at any frequency lying in the qubit tuning range."
- **Location:** p. 5
- **Type:** method
- **Tier:** 1, hedged extrapolation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(e); Table 1
- **Supplementary material:** not needed

### B-10
- **Text (verbatim):** "The extracted attenuation increases by approximately 1.0 dB upon increase of the frequency from 6.0 GHz to approximately 6.85 GHz."
- **Location:** pp. 9-11
- **Type:** observation
- **Tier:** 2, difference of calibrated values
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

## Group C: Sensing with dispersively coupled qubits

### C-01
- **Text (verbatim):** "we prefer not to use any approximation and fully simulate the Hamiltonian"
- **Location:** p. 7
- **Type:** method
- **Tier:** 1, method description
- **Headline:** no
- **Evidence offered in the paper:** Eq. 7; SM C.1, Fig. C1
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-02
- **Text (verbatim):** "we relate the rate Aqp to the voltage Vr at the open (capacitively coupled) end of the readout resonator."
- **Location:** p. 7, Eq. 8
- **Type:** model
- **Tier:** 1, circuit quantisation
- **Headline:** no
- **Evidence offered in the paper:** SM Eqs. C2-C9
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "In Fig. 4(b) we show the best estimates and the uncertainties of the line attenuation AL derived from measurements of all three HP qubits."
- **Location:** p. 8, Fig. 4(b), Table 1
- **Type:** quantity
- **Tier:** 2, absolute calibration values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b), C4, Table 1
- **Depends on:** C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-17, P-21

### C-04
- **Text (verbatim):** "We take the difference between these two simulation techniques as the uncertainty of Hr ."
- **Location:** p. 8; SM C.3
- **Type:** method
- **Tier:** 1, uncertainty recipe
- **Headline:** no
- **Evidence offered in the paper:** Fig. C3(b,d); Table 1
- **Depends on:** C-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-13

### C-05
- **Text (verbatim):** "Fitting the simulation to the experimental data allows us to calculate the line attenuation using AL = PRT /Pfeed ."
- **Location:** p. 8, Fig. 4(a)
- **Type:** method
- **Tier:** 1, fit description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a), C4, C5
- **Supplementary material:** not needed

### C-06
- **Text (verbatim):** "with respect to the output power of the instrument at RT, PRT , (lower x-axis) and the corresponding simulation with respect to Pfeed (upper x-axis)."
- **Location:** p. 8, Fig. 4(a)
- **Type:** method
- **Tier:** 1, figure description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-07
- **Text (verbatim):** "In practice, with the qubit design presented in this work, we can sense microwave powers at the feedline in the range −95 dBm to −55 dBm."
- **Location:** Abstract; p. 9
- **Type:** quantity
- **Tier:** 2, operating range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a), C4, C5
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-08
- **Text (verbatim):** "the method is off-resonant with the qubit, so even with fixed-frequency qubits, sensing at different microwave frequencies is possible."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, established property
- **Headline:** no
- **Evidence offered in the paper:** Sec. 4; Table 1
- **References cited for it:** [19], [20]
- **Supplementary material:** not needed

## Group D: Uncertainty budget and set means

### D-01
- **Text (verbatim):** "we describe the modeling behind each power-sensing method, including an uncertainty estimation based upon repeated measurements."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, method statement
- **Headline:** no
- **Evidence offered in the paper:** pp. 8, 10-11
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-16

### D-02
- **Text (verbatim):** "We emphasize that for our uncertainty estimations we have considered only the variability in repeated measurements, being referred to as Type A uncertainties."
- **Location:** p. 11
- **Type:** method
- **Tier:** 1, method statement
- **Headline:** no
- **Evidence offered in the paper:** p. 8, p. 11
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### D-03
- **Text (verbatim):** "The mean line attenuation derived from LP qubits is (74.7±0.2) dB at 6.0 GHz and (75.7±0.2) dB at their flux sweet spots."
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 1, arithmetic on Table 1
- **Headline:** no
- **Evidence offered in the paper:** Table 1; recipe pp. 10-11
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-04
- **Text (verbatim):** "For the HP qubits, the mean line attenuation is (75.4 ± 6.8) dB at 6.0 GHz and (63.4 ± 2.4) dB at 8.0 GHz."
- **Location:** Abstract; p. 11
- **Type:** quantity
- **Tier:** 2, headline value
- **Headline:** yes
- **Evidence offered in the paper:** Table 1; recipe pp. 10-11
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13, P-17

## Group E: Comparison and interpretation

### E-01
- **Text (verbatim):** "the directly coupled-qubit technique provides the least uncertainties."
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 2, central comparison
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The larger uncertainty of the dispersively coupled qubit measurements indicates that these qubits are less reliable for power sensing than the directly coupled qubits"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, central conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Fig. 5
- **Depends on:** C-03
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "most likely, due to the additional coupling resonator, whose transfer function is difficult to estimate accurately."
- **Location:** Abstract; p. 11
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. C3
- **Depends on:** C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-21

### E-04
- **Text (verbatim):** "At 6.0 GHz, we obtain an overlap of error bars between the mean values of the LP and HP qubit measurements, supporting our modeling and analysis."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2, validation argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### E-05
- **Text (verbatim):** "Most importantly, our experimental results for both sensing schemes agree within their uncertainties at 6.0 GHz and we take this as a first step towards validation of quantum-based microwave power sensing"
- **Location:** p. 12; abstract
- **Type:** significance
- **Tier:** 2, main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Fig. 5
- **Depends on:** E-04, B-06, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### E-06
- **Text (verbatim):** "the reduced line attenuation obtained from the HP qubit at 8.0 GHz seems to be unrealistic, most likely, due to an inaccurate determination of the qubit-feedline transfer function Hr."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2, diagnosis
- **Headline:** no
- **Evidence offered in the paper:** Table 1, Fig. C3(d)
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### E-07
- **Text (verbatim):** "using a purely capacitive resonator-to-feedline coupling, in contrast to the combined inductive and capacitive coupling employed in our implementation, may allow for a more accurate determination"
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 2, design proposal
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** E-03
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "we provide an upper bound on capacitance uncertainty through measurement of transmon anharmonicity."
- **Location:** p. 8; SM C.2
- **Type:** method
- **Tier:** 2, sets a budget term
- **Headline:** no
- **Evidence offered in the paper:** SM C.2
- **Depends on:** C-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3

## Group F: Prior work, novelty and significance

### F-01
- **Text (verbatim):** "The disadvantage of directly coupled qubits is that the accessible microwave power is limited to the fW range (−140 dBm to −100 dBm) [17, 18]."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [17], [18]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "have been employed for qualitative but not quantitative sensing of microwave signals by detecting the induced AC Stark shift."
- **Location:** p. 2, about Refs. [19, 20]
- **Type:** citation
- **Tier:** 2, frames the novelty
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [19], [20]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "To the best of our knowledge, the quantitative power sensing formalism using dispersively coupled qubits and the detailed comparison between directly and dispersively coupled qubits has not been demonstrated yet."
- **Location:** p. 12
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** yes
- **Evidence offered in the paper:** none
- **References cited for it:** [19], [20]
- **Depends on:** F-02
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "the Y-factor power calibration [16], which uses a cryogenic calibrated noise source to generate a known noise power spectral density."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [16]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "Our work shows that this method requires precise knowledge of the equivalent circuit, in particular, of the qubit-feedline transfer function"
- **Location:** p. 13
- **Type:** significance
- **Tier:** 2, lesson drawn
- **Headline:** no
- **Evidence offered in the paper:** Table 1, Fig. C3
- **References cited for it:** [19], [20]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The dispersively coupled qubits are ubiquitous in circuits for superconducting quantum computing, constituting a cryogenic power-sensing method being highly applicable without specialized hardware."
- **Location:** p. 12
- **Type:** significance
- **Tier:** 2, outlook
- **Headline:** no
- **Evidence offered in the paper:** Secs. 4-5
- **Depends on:** C-03
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The Rabi frequency of a two-level system…" | A-01 |
| Abstract 2: "Taking advantage of this relationship…" | A-01, B-06 |
| Abstract 3: "Here, we apply this concept…" | B-06, C-03 |
| Abstract 4: "Our superconducting circuit design…" | A-02 |
| Abstract 5: "We compare both coupling schemes…" | E-01, E-02 |
| Abstract 6: "Further, we describe the modeling…" | D-01 |
| Abstract 7: "By combining dispersively coupled…" | B-08, C-07 |
| Abstract 8: "When determining the microwave-line attenuation…" | B-06, D-04 |
| Abstract 9: "The larger uncertainty…" | E-02, E-03 |
| Abstract 10: "Our results constitute the first step…" | E-05 |
| Abstract 11: "We believe such traceable…" | F-06 |
| Conclusions: "We have used directly and dispersively…" | B-06, C-03 |
| Conclusions: "To the best of our knowledge…" | F-03 |
| Conclusions: "Most importantly, our experimental results…" | E-05 |
| Conclusions: "However, considerably more work…" | E-05 |
| Conclusions: "This is mainly due to the large uncertainties…" | E-02 |
| Conclusions: "Moreover, the reduced line attenuation…" | E-06 |
| Conclusions: "Our simulations and data suggest…" | E-03 |
| Conclusions: "To reduce uncertainties and enhance accuracy…" | E-07 |
| Conclusions: "For example, using a purely capacitive…" | E-07 |
| Conclusions: "We believe that our results send…" | F-05, F-06 |
| Conclusions: "The dispersively coupled qubits are ubiquitous…" | F-06 |
| Conclusions: "Our work shows that this method requires…" | F-05 |
| Conclusions: "In the future, we plan…" | not a claim (plan) |

## Reading list
[18], [19], [20] (high); [17], [16], [21] (carry claim verdicts F-01, F-04, B-07).
