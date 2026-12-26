# Phase 2: Claims registry

## Group A: Design and operating principle

### A-01
- **Text (verbatim):** "For a short superconducting weak link, the critical current follows the Bardeen relation"
- **Location:** II, p. 2, Eq. 1
- **Type:** citation
- **Tier:** 1, textbook-level statement used as the calibration law
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-02
- **Text (verbatim):** "Knowledge of Tc and Ic (0) is sufficient to determine the device temperature from a measured Ic ."
- **Location:** II, p. 2
- **Type:** model
- **Tier:** 1, inversion of Eq. 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "the dependence of Ic on temperature is roughly linear between 0.55 × Tc and 0.95 × Tc , with the maximum at 1/ 2 × Tc ≈ 0.707 × Tc"
- **Location:** II, p. 3
- **Type:** model
- **Tier:** 1, property of Eq. 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-04
- **Text (verbatim):** "we are presenting a single bilayer composition with a 1/10 thickness ratio and a Tc of 166 mK."
- **Location:** II, p. 3; Fig. 2b inset
- **Type:** quantity
- **Tier:** 2, key calibration constant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b inset
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-5

### A-05
- **Text (verbatim):** "Previous tests with Titanium (Ti) thermometers yielded adequate results for a proof-of-concept, but the temperature sensitive area of the critical current was in the range of 150 mK to 400 mK"
- **Location:** II, p. 3
- **Type:** observation
- **Tier:** 1, motivating statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-1

### A-06
- **Text (verbatim):** "they are straightforward to fabricate, requiring only a single electron-beam lithography step and a single superconducting thin-film deposition."
- **Location:** I, p. 2
- **Type:** method
- **Tier:** 1, process description
- **Headline:** no
- **Evidence offered in the paper:** p. 3 process description
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-07
- **Text (verbatim):** "DBs are comparatively robust to subsequent fabrication processes."
- **Location:** I, p. 2
- **Type:** interpretation
- **Tier:** 1, qualitative engineering statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-08
- **Text (verbatim):** "at base temperature they are in the superconducting state, and thus do not risk being a parasitic channel for decoherence by introducing normal or lossy metals into the qubit device."
- **Location:** I, p. 2
- **Type:** interpretation
- **Tier:** 2, bears on compatibility with qubits
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Readout and calibration

### B-01
- **Text (verbatim):** "the bridge is embedded in a shunted measurement circuit and read out using a superconducting series array amplifier (SSAA)[24], which enables stable switching-current measurements"
- **Location:** II, p. 3
- **Type:** method
- **Tier:** 1, established readout
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, 2c
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "the critical current Ic is found by fitting linear regions in the superconducting and resistive branches and determining their intersection."
- **Location:** II, p. 3
- **Type:** method
- **Tier:** 1, processing step
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-21

### B-03
- **Text (verbatim):** "we can get an independent estimate of the temperature that does not rely on the temperature of the MXC when the thermometers are combined with and cooled down in the same package as the qubits."
- **Location:** II, p. 3
- **Type:** method
- **Tier:** 2, basis of the validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-22

## Group C: Thermometer performance

### C-01
- **Text (verbatim):** "the data points below ∼ 50 mK are showing a saturation and do not follow the predicted values for Ic ."
- **Location:** III, p. 4, Fig. 2b
- **Type:** observation
- **Tier:** 1, direct reading of the data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-02
- **Text (verbatim):** "This saturation implies that the electrons within the weak link decouple from the MXC stage and pool at an elevated thermal floor."
- **Location:** IV, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism that shapes the proposed fix
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23

### C-03
- **Text (verbatim):** "The extracted critical currents demonstrate excellent long-term stability and follow the predicted Bardeen relation down to approximately 50 mK"
- **Location:** V, p. 6
- **Type:** comparison
- **Tier:** 2, agreement of data with the calibration curve
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** A-01, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-14, P-17

### C-04
- **Text (verbatim):** "during that time, the measured curves show the same critical current with minimal deviation, confirming the stability and low variations in the measured quantity."
- **Location:** III, p. 4, Fig. 2c
- **Type:** observation
- **Tier:** 1, repeat readings at one setpoint
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14

### C-05
- **Text (verbatim):** "The extracted critical currents demonstrate excellent long-term stability"
- **Location:** V, p. 6
- **Type:** method
- **Tier:** 2, performance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-18

### C-06
- **Text (verbatim):** "calibrate the Dayem bridge critical current as a function of temperature, and characterize its resolution and stability at cryogenic temperatures."
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, stated performance characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 2c
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### C-07
- **Text (verbatim):** "The two outliers correspond to a temperature of 72.93 mK compared to the baseline of 74.44 mK, a difference of 1.5 mK."
- **Location:** Fig. 2 caption, p. 4
- **Type:** quantity
- **Tier:** 1, recomputable conversion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-08
- **Text (verbatim):** "we obtain a local, quantitative measure of the chip temperature without the need for microwave calibration or qubit-specific control sequences."
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, the paper's main result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18, P-22

### C-09
- **Text (verbatim):** "we successfully depressed the sensor’s critical temperature Tc to shift its thermal sensitivity range directly into the sub-100 mK operating regime of transmon qubits."
- **Location:** V, p. 6
- **Type:** method
- **Tier:** 2, design goal claimed as met
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** A-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-19

## Group D: Validation against qubit and MXC thermometry

### D-01
- **Text (verbatim):** "We additionally perform simultaneous measurements of the Dayem bridge thermometer and qubit excited-state population"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, describes the validation design
- **Headline:** no
- **Evidence offered in the paper:** p. 3 procedure
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-02
- **Text (verbatim):** "show agreement over the relevant temperature range, validating the method against established qubit thermometry."
- **Location:** Abstract, p. 1
- **Type:** comparison
- **Tier:** 2, the validation result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [6], [10]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-18, P-25, P-26

### D-03
- **Text (verbatim):** "it can be seen that the DB thermometer also agrees with both the qubits and the MXC thermometer, showing that the DB thermometers indeed capture the correct temperature."
- **Location:** III, p. 4
- **Type:** interpretation
- **Tier:** 2, interpretation of Fig. 4
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "the selected qubits’ excited state temperature matches well with the MXC temperature, showing that the standard package used by Rigetti for these chips does well to thermalize the chip."
- **Location:** III, p. 4
- **Type:** interpretation
- **Tier:** 2, reference for the validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-25, P-26

### D-05
- **Text (verbatim):** "accurate estimation of Teff via the Boltzmann distribution demands high readout fidelity (> 75%) and substantial statistical sampling (10, 000 shots per point)"
- **Location:** IV, p. 5
- **Type:** method
- **Tier:** 1, motivational statement
- **Headline:** no
- **Evidence offered in the paper:** asserted from the protocol used
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-06
- **Text (verbatim):** "This can be attributed to a closer fit of the Ic (0) used in the conversion curve (Fig. 2b) to the actual Ic (0) of the device, and is plausible, as the room-temperature resistance of Thermometer 3 deviates"
- **Location:** Fig. 4 caption, p. 5
- **Type:** interpretation
- **Tier:** 2, explains the only agreeing device
- **Headline:** no
- **Evidence offered in the paper:** room-temperature resistances, p. 5
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-16

### D-07
- **Text (verbatim):** "the large (on the order of 10 mK) deviation between the nominally identical thermometers. These are likely caused by variations in Ic (0) or Tc between the devices"
- **Location:** IV, p. 5–6
- **Type:** interpretation
- **Tier:** 2, stated limitation and its cause
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

## Group E: Coherence and non-invasiveness

### E-01
- **Text (verbatim):** "From Fig. 3, it can be seen that both T1 and T2 Ramsey are affected by increased temperatures."
- **Location:** III, p. 4
- **Type:** observation
- **Tier:** 1, direct reading of Fig. 3
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-27

### E-02
- **Text (verbatim):** "T2 Ramsey, with a decrease from a median of 11.5 µs at 15 mK to a median of 1.8 µs at 150 mK."
- **Location:** III, p. 4
- **Type:** quantity
- **Tier:** 1, quoted medians
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-03
- **Text (verbatim):** "we correlate the independently measured chip temperature with qubit energy relaxation and dephasing times, demonstrating the utility of this approach for diagnosing temperature-dependent decoherence mechanisms."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, stated use of the method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18, P-27

### E-04
- **Text (verbatim):** "the temperature increase tracks the T2 Ramsey decrease, showing that the DB thermometers can indeed be used as a proxy for temperature dependent qubit coherence when tested inside the same package."
- **Location:** III, p. 4
- **Type:** interpretation
- **Tier:** 2, proposed screening use
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-27

### E-05
- **Text (verbatim):** "These results establish integrated Dayem bridges as a simple, non-invasive, and scalable tool for cryogenic hardware development"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, headline conclusion; this entry judges 'non-invasive' and 'simple'
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-23

### E-06
- **Text (verbatim):** "our initial results show that the measurement of the thermometers does not significantly change the median T2 Ramsey of the qubit under test."
- **Location:** IV, p. 6, Fig. 5
- **Type:** observation
- **Tier:** 1, limited, stated as preliminary
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### E-07
- **Text (verbatim):** "they do not introduce any dissipative elements onto the chip"
- **Location:** IV, p. 5
- **Type:** interpretation
- **Tier:** 2, premise of non-invasiveness
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-23

## Group F: Context and significance

### F-01
- **Text (verbatim):** "one can imagine a thermometer next to every qubit on the chip, adding the much needed information of local temperature."
- **Location:** IV, p. 6; abstract 'scalable'
- **Type:** significance
- **Tier:** 2, headline conclusion 'scalable'
- **Headline:** yes
- **Evidence offered in the paper:** three bridges on one chip (Fig. 1b)
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### F-02
- **Text (verbatim):** "the measurement itself requires considerably less cryogenic hardware than qubit measurements."
- **Location:** IV, p. 5
- **Type:** comparison
- **Tier:** 1, qualitative comparison of setups
- **Headline:** no
- **Evidence offered in the paper:** setup description, p. 3
- **Supplementary material:** not needed
- **Checklist items:** P-19

### F-03
- **Text (verbatim):** "including Coulomb blockade thermometry (CBT), provide primary temperature measurements through the conductance characteristics of tunnel junction arrays and have demonstrated high accuracy in the millikelvin regime [11–13]."
- **Location:** I, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [11], [12], [13]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-04
- **Text (verbatim):** "in most of the previous DB thermometry works these pads were much larger, and therefore allowed better thermalization of the electrons in the metal to the substrate"
- **Location:** III, p. 4
- **Type:** citation
- **Tier:** 1, supports the proposed cause
- **Headline:** no
- **Evidence offered in the paper:** asserted, no citation at this sentence
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "direct thermometry at millikelvin temperatures remains challenging."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** introduction
- **References cited for it:** [6], [8], [11]–[13]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "shifting from continuous-wave current sweeps to nanosecond pulsed measurement architectures will drastically reduce the sensor duty cycle and mitigate self-heating."
- **Location:** V, p. 6
- **Type:** method
- **Tier:** 1, outlook based on an established technique
- **Headline:** no
- **Evidence offered in the paper:** cited technique
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-23

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Accurate knowledge of the on-chip…" | F-05 |
| Abstract 2: "While qubits themselves are sensitive…" | D-05 |
| Abstract 3: "Here we demonstrate a complementary…" | C-08 |
| Abstract 4: "By extracting the critical current…" | C-08 |
| Abstract 5: "To demonstrate the utility…" | B-03, C-06 |
| Abstract 6: "We additionally perform simultaneous…" | D-01, D-02 |
| Abstract 7: "Furthermore, we correlate…" | E-03 |
| Abstract 8: "These results establish integrated…" | E-05, F-01 |
| Conclusion 1: "We have demonstrated that Dayem bridges…" | C-08, F-02 |
| Conclusion 2: "By engineering a proximity-coupled…" | C-09 |
| Conclusion 3: "The extracted critical currents…" | C-03, C-05, D-03, E-04 |
| Conclusion 4: "Crucially, our preliminary cross-validation…" | E-05, E-06 |
| Conclusion 5: "Initial statistical analysis reveals…" | E-06 |
| Conclusion 6: "This operational compatibility…" | A-06, F-01, F-02 |
| Conclusion 7: "Future work will focus…" | F-06 |
| Conclusion 8: "To overcome the observed electron-phonon…" | C-02 |
| Conclusion 9: "Additionally, shifting from…" | F-06 |
| Conclusion 10: "This faster readout paradigm…" | F-06 |
| Conclusion 11: "By utilizing the Dayem bridges…" | F-06 |

## Reading list

[21] Bardeen 1962, [18] Zgirski et al. 2018, [6] Jin et al. 2015; also [13] (mismatch of subject) and the two outside sources on weak-link theory used for A-01.
