# Claims registry

## Group A: design and model

### A-01
- **Text (verbatim):** "The synthesis is based on the standard even/odd-mode formulation for quarter-wave coupled-line sections ... The resulting modal impedances are listed in Table I."
- **Location:** §II-A, p. 3, Eq. 2, Table I
- **Type:** model
- **Tier:** 1, textbook synthesis
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2, Table I
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

### A-02
- **Text (verbatim):** "targets of 0.5 dB amplitude imbalance and 5◦ phase imbalance were adopted for the IF hybrid, which correspond to a rejection of approximately 26 dB"
- **Location:** §II, p. 2
- **Type:** model
- **Tier:** 1, direct use of Eq. 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1, Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-03
- **Text (verbatim):** "Table II summarizes the extracted modal parameters of the unloaded coupled-line subsection"
- **Location:** §II-B, p. 4, Table II
- **Type:** quantity
- **Tier:** 1, routine FEM extraction
- **Headline:** no
- **Evidence offered in the paper:** Table II
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### A-04
- **Text (verbatim):** "the even-mode impedance is already at the desired value, while the oddmode impedance is too high"
- **Location:** §II-B, p. 4, Fig. 4c
- **Type:** model
- **Tier:** 1, comparison of two numbers
- **Headline:** no
- **Evidence offered in the paper:** Tables I, II, Fig. 4c
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-05
- **Text (verbatim):** "The coupling capacitances were then numerically optimized ... yielding: Z0e = 207.0 Ω, Z0o = 10.3 Ω."
- **Location:** §II-B, p. 4
- **Type:** model
- **Tier:** 1, circuit-model result
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 8–13, Fig. 4c
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-14

### A-06
- **Text (verbatim):** "superconducting niobium provides negligible RF resistance below the gap frequency"
- **Location:** §II-A, p. 3
- **Type:** interpretation
- **Tier:** 1, established superconductor property
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: cryogenic calibration

### B-01
- **Text (verbatim):** "the four cold-short standards exhibited an RMS residual of approximately 0.007–0.008 dB in magnitude and 0.05–0.06◦ in phase"
- **Location:** §IV-A, p. 5
- **Type:** method
- **Tier:** 2, sets the reader's trust in the S-parameters
- **Headline:** no
- **Evidence offered in the paper:** asserted; residuals not plotted
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-18

### B-02
- **Text (verbatim):** "the transmission and imbalance are shown for excitation at port 1 only, since the device is symmetric and the remaining ports exhibit comparable behavior"
- **Location:** §IV-A, p. 5
- **Type:** observation
- **Tier:** 2, extends the result to all ports
- **Headline:** no
- **Evidence offered in the paper:** error bars of Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### B-03
- **Text (verbatim):** "The discrepancies between measurement and simulation are attributed to fabrication sensitivity of the capacitive coupling geometry and to residual uncertainties in the cryogenic calibration"
- **Location:** §IV-A, p. 6
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: stand-alone hybrid performance

### C-01
- **Text (verbatim):** "the amplitude imbalance remains below 0.6 dB across the entire 4–20 GHz IF band"
- **Location:** §IV-A, p. 5; Abstract; §V
- **Type:** quantity
- **Tier:** 2, new device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15, P-16

### C-02
- **Text (verbatim):** "the phase imbalance remains within ±6◦"
- **Location:** §IV-A, p. 5; Abstract; §V
- **Type:** quantity
- **Tier:** 2, new device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15

### C-03
- **Text (verbatim):** "retaining a compact superconducting implementation with low loss and good quadrature balance"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-19

### C-04
- **Text (verbatim):** "avoiding the air-bridge interconnections required in Langecoupler layouts"
- **Location:** Abstract; §II-A
- **Type:** method
- **Tier:** 1, visible from the layout
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 5
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-05
- **Text (verbatim):** "The hybrid exhibits isolation and reflection levels of the order of -15 dB across most of the 4–20 GHz band"
- **Location:** §IV-A, p. 6
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-06
- **Text (verbatim):** "the matching remains suitable for use in the 2SB IF chain"
- **Location:** §IV-A, p. 6
- **Type:** interpretation
- **Tier:** 2, judgement on adequacy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Fig. 8
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-21

## Group D: receiver performance

### D-01
- **Text (verbatim):** "measured image rejection exceeds 10 dB over the full IF band"
- **Location:** §V, p. 7; §I; Table III
- **Type:** observation
- **Tier:** 2, system-level result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-16

### D-02
- **Text (verbatim):** "average rejection values of about 18.5 dB for the USB and 21.9 dB for the LSB over IF band"
- **Location:** §IV-B, p. 7
- **Type:** quantity
- **Tier:** 2, system-level result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "The rejection remains above 11 dB for the USB and 15 dB for the LSB over nearly the entire band."
- **Location:** §IV-B, p. 7
- **Type:** observation
- **Tier:** 2, system-level result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "R1 = MU/ML · (ML − MDSB)/(MU − MDSB), R2 = ML/MU · (MU − MDSB)/(ML − MDSB)"
- **Location:** §IV-B, p. 7, Eqs. 16–17
- **Type:** method
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 16–17
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-22

### D-05
- **Text (verbatim):** "The LSB noise temperature is higher by 10 K on average"
- **Location:** §IV-B, p. 7
- **Type:** quantity
- **Tier:** 2, measured offset
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15

### D-06
- **Text (verbatim):** "The value of MDSB remains typically between approximately 0.85 and 1.05 over most of the band"
- **Location:** §IV-B, p. 7
- **Type:** observation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-07
- **Text (verbatim):** "The frequency-dependent structure of the IRR is consistent with residual mismatch and reflection-induced interference within the complete receiver signal path"
- **Location:** §IV-B, p. 7
- **Type:** interpretation
- **Tier:** 2, attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b, Fig. 7
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21

### D-08
- **Text (verbatim):** "these results are consistent with the standalone hybrid characterization and confirm that the IF hybrid does not dominate the observed IRR"
- **Location:** §V, p. 7
- **Type:** interpretation
- **Tier:** 2, causal attribution at system level
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6, 8
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-10, P-21

### D-09
- **Text (verbatim):** "this level of IF balance is consistent with the observed imagerejection performance in the 10–20 dB range, for the full receiver"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 1, summary of Fig. 8
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

## Group E: context and significance

### E-01
- **Text (verbatim):** "Prior superconducting IF hybrids for ALMA-class receivers based on Nb Lange-coupler implementations with integrated bias-T [12], [13] demonstrated the viability of cryogenic thin film hybrid integration"
- **Location:** §I, p. 1
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [12], [13]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "The ALMA Wideband Sensitivity Upgrade [10] explicitly targets octave-to-multi-octave IF signal chains, up to 4–20 GHz per sideband and polarization"
- **Location:** §I, p. 1
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "Earlier superconducting and cryogenic 2SB implementations typically operated over 4–8 GHz or 4–12 GHz IF bands, with receiver-level IRR values of approximately 10–15 dB or higher."
- **Location:** §IV-B, p. 7, Table III
- **Type:** comparison
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** Table III
- **References cited for it:** [12], [18], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "More recent wideband receiver have also demonstrated operation extending toward 4–20 GHz [42], although with some degradation of the usable rejection bandwidth near the band edges."
- **Location:** §IV-B, p. 7
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** citation, Table III
- **References cited for it:** [42]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "The five-section architecture ... enables multi-octave operation without the increased design and fabrication complexity of Lange implementations at very large bandwidth."
- **Location:** §V, p. 7
- **Type:** comparison
- **Tier:** 2, design comparison
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 6
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-06
- **Text (verbatim):** "making the proposed hybrid a practical building block for future wide-IF 2SB receiver upgrades"
- **Location:** §V, p. 7; Abstract
- **Type:** significance
- **Tier:** 2, applicability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6–8
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the design and cryogenic characterisation…" | C-01, C-02, D-01 |
| Abstract 2: "The hybrid is implemented in thin-film niobium…" | C-03, C-04, A-06 |
| Abstract 3: "Cryogenic measurements using Vector Network Analyser…" | C-01, C-02 |
| Abstract 4: "When used in a 2SB receiver…" | D-09, D-08 |
| Abstract 5: "The design supports the development…" | E-06 |
| §V 1: "We have designed, fabricated…" | C-01, C-02 |
| §V 2: "Standalone four-port measurements at 4 K…" | C-01, C-02 |
| §V 3: "The hybrid was further validated…" | D-01 |
| §V 4: "Although the receiver-level IRR reflects…" | D-08 |
| §V 5: "The five-section architecture…" | E-05 |
| §V 6: "The use of superconducting microstrip technology…" | C-03, E-06 |

## Reading list

[10], [12], [13], [18], [19], [20], [29], [30], [41], [42].
