# Phase 2: Claims registry

## Group A: Apparatus and data

### A-01
- **Text (verbatim):** "we used a controllable mirror attached to a micro-electromechanical system (MEMS) to steer optical light with a 100 µm spot size over the backside of the cryogenic detector"
- **Location:** Abstract; Sec. II.B
- **Type:** method
- **Tier:** 1, established scanner
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Ref. [15]
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "The volume of niobium was decreased from 1.2×106 µm3 to 1.8×105 µm3"
- **Location:** Sec. II.A
- **Type:** quantity
- **Tier:** 1, design value
- **Headline:** no
- **Evidence offered in the paper:** asserted; Table II gives the Nb film area
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### A-03
- **Text (verbatim):** "our generator frequency was then tuned to be on resonance (f = fr ), and the LED was set to pulse at maximum voltage amplitude of 2.5 V for 12 µs pulse widths at a 20 Hz repetition rate"
- **Location:** Sec. III.B
- **Type:** method
- **Tier:** 1, procedure
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-04
- **Text (verbatim):** "all position- and temperature-dependence we report were consistent across both runs"
- **Location:** Sec. II.D
- **Type:** observation
- **Tier:** 2, replication statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20

## Group B: Position dependence

### B-01
- **Text (verbatim):** "we observe features of the detector housing and find that the signal is strongest when the LED is pointed directly at the KID"
- **Location:** Abstract; Figs. 1, 2
- **Type:** observation
- **Tier:** 1, expected and shown
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2, 15
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "The “off-KID” response is measured to be 34% of the “on-KID” response"
- **Location:** Abstract; Sec. III.B
- **Type:** quantity
- **Tier:** 2, new device measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, Eq. 3, Fig. 15
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-21

### B-03
- **Text (verbatim):** "is largely independent of direction"
- **Location:** Abstract; Fig. 2
- **Type:** observation
- **Tier:** 2, result of the scan
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 L- and V-scans
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19

### B-04
- **Text (verbatim):** "but instead see a remarkably isotropic response that decays only with distance from the center of the detector"
- **Location:** Sec. III.B
- **Type:** observation
- **Tier:** 2, used to rule out mount sinks
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 bottom
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18

### B-05
- **Text (verbatim):** "The weak divergence in the experimental relative peak height data between the vertical branch along the feedline and the horizontal branch away from the feedline suggests that loss to the feedline’s dead metal is subdominant but non-zero."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2, mechanism inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23

## Group C: Simulation and loss mechanism

### C-01
- **Text (verbatim):** "A qualitative convergence between data and simulation at R ≳ 2 mm from the KID center occurs when we introduce a position-independent source of phonon loss to the model."
- **Location:** Sec. III.C
- **Type:** model
- **Tier:** 2, simulation against data
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 11
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### C-02
- **Text (verbatim):** "if we only calculate ϵph (r) from phonons which do not undergo reflection before being absorbed, we obtain a curve in good agreement with the relative solid angle subtended by the Al inductor"
- **Location:** Sec. III.C
- **Type:** model
- **Tier:** 1, geometric check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The qualitative agreement between the simulated and experimental values of ϵph (r) is not unique to this set of loss mechanisms or probabilities."
- **Location:** Sec. III.C
- **Type:** model
- **Tier:** 1, stated limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "Our simulations show that, in any scenario, phonon energy losses at the mounting clamps and patterned films are not sufficient to describe the spatially uniform loss seen in the data."
- **Location:** Sec. III.C; Abstract
- **Type:** interpretation
- **Tier:** 2, headline mechanism claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 11, Table III
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

### C-05
- **Text (verbatim):** "we demonstrate that the current monolithic KIPM detector design is limited by unrecoverable phonon losses in the crystal, not dead metal losses"
- **Location:** Sec. I
- **Type:** interpretation
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 11
- **Depends on:** C-04, B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### C-06
- **Text (verbatim):** "we infer a loss probability of approximately 0.2%"
- **Location:** Sec. III.C; Fig. 3
- **Type:** quantity
- **Tier:** 2, derived from simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### C-07
- **Text (verbatim):** "at a given ploss , raising pabs primarily affects the absolute phonon collection efficiency and not the position dependence"
- **Location:** Sec. III.C; Fig. 3
- **Type:** model
- **Tier:** 1, simulation trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed

## Group D: Resonator temperature response

### D-01
- **Text (verbatim):** "We find that the MB fits are unable to account for the frequency shifts above 100 mK"
- **Location:** Sec. IV.A; Fig. 4
- **Type:** observation
- **Tier:** 1, fit quality
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-23

### D-02
- **Text (verbatim):** "Fitting Eqs. (D9) and (D10) jointly to the Run 2 data yields ∆0 = 196.1 ± 0.7 µeV and Γ = 2.17 ± 0.06 µeV"
- **Location:** App. D
- **Type:** quantity
- **Tier:** 1, standard fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-03
- **Text (verbatim):** "We attribute the need for gap smearing in our analysis to disorder in our thin Al films and imperfect magnetic field shielding."
- **Location:** Sec. IV.A
- **Type:** interpretation
- **Tier:** 2, physical cause
- **Headline:** no
- **Evidence offered in the paper:** asserted; Refs. [24], [25]
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Pulse amplitude against temperature and heat capacity

### E-01
- **Text (verbatim):** "Both on- and off-KID data in Fig. 5 Right show a precipitous rise in peak height at high temperatures: a factor of 100 in the on-KID data, and a factor of 10 in the off-KID data."
- **Location:** Sec. IV.B; Fig. 5
- **Type:** observation
- **Tier:** 2, previously reported effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 right
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-02
- **Text (verbatim):** "The discrepancy between the data and the constant-δnqp curves at low temperatures is evidence that the sensor is behaving in an unexpected way at low temperatures, where the peak ∆fr /fr is not proportional to the absorbed energy."
- **Location:** Sec. IV.B
- **Type:** interpretation
- **Tier:** 2, anomaly
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 right
- **Supplementary material:** not needed
- **Checklist items:** P-24

### E-03
- **Text (verbatim):** "that the KID response at low temperature can be best described as a constant temperature change across a large range of temperature"
- **Location:** Sec. V
- **Type:** interpretation
- **Tier:** 3, departs from standard KID behaviour
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-23

### E-04
- **Text (verbatim):** "The temperature dependence of ∆T above 150 mK, which remains constant between 150 mK and 280 mK then decreases with increasing temperature"
- **Location:** Sec. V.A
- **Type:** observation
- **Tier:** 2, input to the model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 left
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-05
- **Text (verbatim):** "We find C0 = 34 µJ/mol/K, equivalently 7.8 eV/ng/mK or 21 meV/µm3 /mK, with an uncertainty of 12%."
- **Location:** Sec. V.A
- **Type:** quantity
- **Tier:** 2, new fitted value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### E-06
- **Text (verbatim):** "Multiplying by the constant temperature rise of ∆T = 51 mK fitted at intermediate temperatures (T ≥ 145 mK) gives an absorbed energy Eabs = 12.8 ± 1.2 keV."
- **Location:** Sec. V.A
- **Type:** quantity
- **Tier:** 2, absolute energy from a model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### E-07
- **Text (verbatim):** "a population of TLS with a log uniform density of states in the TLS energy ET LS results in a heat capacity constant with temperature"
- **Location:** Sec. V.A; App. G
- **Type:** model
- **Tier:** 2, proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** App. G.2
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-27

### E-08
- **Text (verbatim):** "a Schottky anomalous heat capacity that dominates below 150 mK and fits all the data in that regime"
- **Location:** Sec. VI
- **Type:** model
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 21
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-09
- **Text (verbatim):** "We have also shown in the main text that the response is thermal, and thus this is just the film thermalization time, and not a quasiparticle lifetime."
- **Location:** App. F.5
- **Type:** interpretation
- **Tier:** 3, overturns the usual KID picture
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 19
- **Depends on:** E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-24

### E-10
- **Text (verbatim):** "Such additional heat capacities could be provided by populations of TLS with, respectively, a broad, log-uniform density of states and a narrow, peaked density of states."
- **Location:** Sec. VI
- **Type:** interpretation
- **Tier:** 3, unusual TLS distributions and numbers
- **Headline:** no
- **Evidence offered in the paper:** App. G
- **Depends on:** E-07, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-27

## Group F: Phonon dynamics against temperature

### F-01
- **Text (verbatim):** "show that the phonon dynamics are not temperature dependent"
- **Location:** Abstract; Sec. V.B
- **Type:** interpretation
- **Tier:** 2, headline claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 19, 20
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-14

### F-02
- **Text (verbatim):** "Fig. 7 shows ϵoff−KID for our data, which exhibit a flat temperature dependence."
- **Location:** Sec. V.B; Fig. 7
- **Type:** observation
- **Tier:** 2, derived estimator
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-23

### F-03
- **Text (verbatim):** "the temperature analysis leads to identical conclusions as the δfr /fr analysis, as described in Appendix E"
- **Location:** App. F
- **Type:** comparison
- **Tier:** 2, justifies the headline estimator
- **Headline:** no
- **Evidence offered in the paper:** App. E, Fig. 15
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group G: Implications and estimates

### G-01
- **Text (verbatim):** "the low surface coverage causes the detector to be particularly susceptible to loss mechanisms in the substrate and surface"
- **Location:** Sec. VI
- **Type:** interpretation
- **Tier:** 2, design conclusion
- **Headline:** no
- **Evidence offered in the paper:** App. B, C, Fig. 12
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "Film thickness for the primary absorber needs to be improved such that phonon absorption is maximized when the phonon encounters a sensor"
- **Location:** Sec. VI
- **Type:** interpretation
- **Tier:** 1, standard design argument
- **Headline:** no
- **Evidence offered in the paper:** App. B
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "it seems likely that operating these at elevated substrate temperature would provide resolution enhancements"
- **Location:** App. F.5
- **Type:** interpretation
- **Tier:** 2, forward projection
- **Headline:** no
- **Evidence offered in the paper:** response and bandwidth trends
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "we find that fprompt ∼ 3% in conjunction with the 0.2% loss from above"
- **Location:** App. B.3
- **Type:** quantity
- **Tier:** 1, illustrative estimate
- **Headline:** no
- **Evidence offered in the paper:** Eqs. B7, B9–B15
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report on..." | B-01, E-01, F-01 |
| Abstract 2: "To study position-dependence..." | A-01 |
| Abstract 3: "With both pulsed and continuous..." | B-01 |
| Abstract 4: "The off-KID response..." | B-02, B-03 |
| Abstract 5: "We model phonon propagation..." | C-01, C-04 |
| Abstract 6: "We furthermore utilize..." | E-01, F-01 |
| Abstract 7: "We fit the KID's response..." | E-05, E-09 |
| Abstract 8: "We show on- and off-KID..." | F-01, F-02 |
| Abstract 9: "We comment on the resulting implication..." | G-01, G-02, G-03 |
| Introduction: "we demonstrate that..." | C-05 |
| Discussion: two inefficiencies | G-01, E-09 |
| Discussion: uniform loss, not dead metal or clamps | C-04, C-05, B-04, C-06 |
| Discussion: not temperature dependent | F-01 |
| Discussion: thicker absorber | G-02 |
| Discussion: low-temperature suppression and TLS | E-08, E-10 |
| Discussion: monolithic design and flux trapping outlook | G-02 (outlook statements about work in preparation are not assessed) |

## Reading list

[9], [11], [22], [34] (high priority); [15], [28], [31], [43] (support for specific claims). Added during Phase 3: Yu and Carruzzo (arXiv:2101.02787), a source the review brings in for the TLS claims.
