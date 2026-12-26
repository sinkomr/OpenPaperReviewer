# Phase 2: Claims registry

## Group A: Model formulation

### A-01
- **Text (verbatim):** "Closed-form expressions for the transmission coefficient S21 in two-port measurements are derived, enabling accurate determination of resonator frequency and coupling Q-factors."
- **Location:** Sec. V, p. 12
- **Type:** method
- **Tier:** 2, new formulation in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (1)-(31), Fig. 7, Table II
- **Depends on:** A-02, A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12, P-13

### A-02
- **Text (verbatim):** "The entries of the impedance matrix in (1) can be determined through even- and odd-mode analysis [17]:"
- **Location:** Sec. II-A, Eqs. (1)-(2), p. 3
- **Type:** model
- **Tier:** 2, basis of every model number
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2) with θ = βl_c
- **References cited for it:** [17]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-03
- **Text (verbatim):** "Similarly the partial capacitance Cd,m are computed by the following equations:"
- **Location:** Sec. II-A, Eq. (16), p. 5
- **Type:** model
- **Tier:** 1, textbook conformal mapping
- **Headline:** no
- **Evidence offered in the paper:** Eq. (16)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "The effective dielectric constant, εeff,r, and characteristic impedance, Zr, for the top-grounded CPW line can be calculated using conformal mapping techniques"
- **Location:** Sec. II-B, Eqs. (22)-(23), p. 5
- **Type:** model
- **Tier:** 1, textbook result
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (22)-(23)
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-05
- **Text (verbatim):** "an example that the feedline is connected to port 1 and port 2 of the coupler, while the short-end and open-end sections of the λ/4 resonator are connected to port 3 and port 4"
- **Location:** Sec. II-B, p. 5
- **Type:** model
- **Tier:** 1, bookkeeping of ports
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d), Eq. (2)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-06
- **Text (verbatim):** "by inserting (27) and (28) into (26), a general model for the transmission coefficient from port 1 to port 2, S'21, of the reduced two-port network is derived"
- **Location:** Sec. II-B, Eqs. (26)-(29), pp. 5-6
- **Type:** model
- **Tier:** 1, standard network reduction
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (24)-(29)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-07
- **Text (verbatim):** "This ending pad can be modeled as two microwave open-circuited stubs in parallel"
- **Location:** Sec. II-C, p. 6
- **Type:** method
- **Tier:** 2, new element of the model
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (30)-(31), Table II Res. 6-10
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-08
- **Text (verbatim):** "Placing interconnection components such as air bridges, indium bumps, and through-silicon vias (TSVs) on the side grounds of the CPW line can eliminate voltage differences, effectively suppressing spurious modes in the coupling section."
- **Location:** Sec. II-D, p. 6
- **Type:** interpretation
- **Tier:** 1, common design practice
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Cross-section validation

### B-01
- **Text (verbatim):** "the proposed conformal mapping method provides an estimation of the characteristic impedances with an error rate below 10 % relative to simulation results."
- **Location:** Sec. III-A, p. 7
- **Type:** comparison
- **Tier:** 1, standard validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a,b)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "when the simulation matches the model assumption of t = 0 nm, the agreement between the calculated and simulated Z0,e and Z0,o significantly improves, with an absolute error of less than 0.5 Ω."
- **Location:** Sec. III-A, p. 8
- **Type:** comparison
- **Tier:** 1, standard validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "The calculated values show an absolute error of less than 1.5 Ω from the simulation results under the condition t = 150 nm for both Z0,e and Z0,o."
- **Location:** Sec. III-A, p. 8
- **Type:** comparison
- **Tier:** 1, standard validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-04
- **Text (verbatim):** "This behavior arises because the conformal mapping technique assumes an infinitely thin conductor (t = 0 nm)."
- **Location:** Sec. III-A, p. 7
- **Type:** interpretation
- **Tier:** 2, attribution of model error
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c) t = 0 vs t = 150 nm
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Model against 3D simulation

### C-01
- **Text (verbatim):** "the difference is within 65 MHz (∆fr/fr,sim < 1%) across all variants"
- **Location:** Sec. III-B, pp. 8-9
- **Type:** comparison
- **Tier:** 2, central accuracy figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-02
- **Text (verbatim):** "the difference remains within 5 × 103 (∆Qc/Qc,sim < 20%), and the trend of Qc as ls increases is consistent between the simulation and the model."
- **Location:** Sec. III-B, p. 9
- **Type:** comparison
- **Tier:** 2, central accuracy figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-03
- **Text (verbatim):** "The discrepancies in the determined resonance frequencies and coupling Q-factors compared to simulations are within ∆f /fsim < 1 %"
- **Location:** Sec. V, p. 12
- **Type:** comparison
- **Tier:** 2, central accuracy figure
- **Headline:** yes
- **Evidence offered in the paper:** Table II, Fig. 7(a)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "and ∆Qc /Qc,sim < 20 %, respectively."
- **Location:** Sec. V, p. 12
- **Type:** comparison
- **Tier:** 2, central accuracy figure
- **Headline:** yes
- **Evidence offered in the paper:** Table II, Fig. 7(b)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-05
- **Text (verbatim):** "However, the shift is systematic in one direction and can therefore be adjusted with an empirical parameter."
- **Location:** Sec. III-B, p. 9
- **Type:** interpretation
- **Tier:** 1, practical remark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-06
- **Text (verbatim):** "the location of the coupling section has a limited impact on the resonance frequency with such a Qc magnitude. In contrast, the coupling quality factor Qc is more sensitive to this parameter."
- **Location:** Sec. III-B, p. 9
- **Type:** observation
- **Tier:** 2, design-relevant result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-07
- **Text (verbatim):** "The results suggest that capacitive coupling generally provides stronger coupling strength compared to inductive coupling."
- **Location:** Sec. III-B, p. 9
- **Type:** interpretation
- **Tier:** 2, design rule
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-08
- **Text (verbatim):** "Together, these factors account for the observed differences in Qc"
- **Location:** Sec. III-B, p. 9
- **Type:** interpretation
- **Tier:** 2, explanation of model error
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c); otherwise asserted
- **References cited for it:** [26], [27]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-09
- **Text (verbatim):** "This discrepancy falls within the same range as demonstrated in [15]"
- **Location:** Sec. III-B, p. 9
- **Type:** comparison
- **Tier:** 1, benchmark against literature
- **Headline:** no
- **Evidence offered in the paper:** text
- **References cited for it:** [15]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-10
- **Text (verbatim):** "This discrepancy arises because the effective dielectric constant modeled using the conformal mapping method in (22) is slightly higher than the simulated value."
- **Location:** Sec. III-B, p. 8
- **Type:** interpretation
- **Tier:** 1, explanation of a 1% offset
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: Test chip and measurement

### D-01
- **Text (verbatim):** "To validate the model, a test chip with λ/4 resonators of varying geometries is fabricated and measured in a cryogenic environment."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 8-10, Table II
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "Variants of the resonators, incorporating the four critical parameters mentioned above, are summarized in Table II."
- **Location:** Sec. IV, p. 9
- **Type:** method
- **Tier:** 1, design of the validation
- **Headline:** no
- **Evidence offered in the paper:** Table II
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### D-03
- **Text (verbatim):** "An additional dip occurs at approximately 7.6 GHz, which corresponds to an unwanted resonance attributed to impedance mismatch"
- **Location:** Sec. IV-B, p. 10
- **Type:** interpretation
- **Tier:** 2, identification of a spectral feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10(a)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "Comparisons with finite element method (FEM) simulations and experimental measurements confirm the model's accuracy, with resonance frequencies"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, central validation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 10-11, Table II
- **Depends on:** A-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-16

### D-05
- **Text (verbatim):** "and coupling Q-factors aligning closely across configurations."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, central validation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 11(b)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### D-06
- **Text (verbatim):** "The results show a frequency downshift of approximately ∆fr ≈ 60 MHz"
- **Location:** Sec. IV-B, p. 10
- **Type:** quantity
- **Tier:** 1, difference read from a fit
- **Headline:** no
- **Evidence offered in the paper:** Figs. 10(b,d), 11(a)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-07
- **Text (verbatim):** "the measurements show a downshift in the spectrum and align more closely with the proposed model. This behavior is typical for superconducting resonators, as the kinetic inductance is not accounted for the simulations."
- **Location:** Sec. IV-B, p. 10
- **Type:** interpretation
- **Tier:** 2, main reading of the experiment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11(a), Eqs. (39)-(40)
- **References cited for it:** [30]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-08
- **Text (verbatim):** "the magnetic penetration depth is estimated to be approximately λm ≈ 80 nm."
- **Location:** Sec. IV-B, p. 11
- **Type:** quantity
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-09
- **Text (verbatim):** "resulting in a ratio Lk_l/Lg_l ≈ 3.1 %, which agrees well to experimental characterizations."
- **Location:** Sec. IV-B, p. 11
- **Type:** comparison
- **Tier:** 1, supporting check
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-10
- **Text (verbatim):** "Therefore, an approximately 2% downshift for resonance frequencies determined by either the proposed model or the simulation should be added on."
- **Location:** Sec. IV-B, p. 11
- **Type:** quantity
- **Tier:** 1, simple arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Eq. (40)
- **Depends on:** D-09
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-11
- **Text (verbatim):** "These noticeable discrepancies can be attributed to the control over the chip spacing parameter (hs) during the fabrication process."
- **Location:** Sec. IV-B, p. 11
- **Type:** interpretation
- **Tier:** 2, explains away the Q_c disagreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15

### D-12
- **Text (verbatim):** "the hs values are found to vary within the range of 10.5 µm ± 1 µm, which is consistent with the tolerance range reported in [7]."
- **Location:** Sec. IV-B, p. 11
- **Type:** comparison
- **Tier:** 1, metrology and literature
- **Headline:** no
- **Evidence offered in the paper:** Figs. 8(d,e), 12(a)
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-13
- **Text (verbatim):** "the resonance frequency fr shows a maximum variation of approximately 150 MHz, while Qc is more sensitive to hs, with a maximum variation of about 8 × 103."
- **Location:** Sec. IV-B, p. 11
- **Type:** quantity
- **Tier:** 1, sensitivity analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-14
- **Text (verbatim):** "the overall trend of Qc among the different resonators aligns well with both the simulations and the model results."
- **Location:** Sec. IV-B, p. 11
- **Type:** observation
- **Tier:** 1, qualitative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11(b)
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group E: Scope, speed and prior work

### E-01
- **Text (verbatim):** "A key advantage of the proposed model is its ability to determine parameters with high speed and minimal computational resources, whereas full-wave EM simulations can take hours"
- **Location:** Sec. V, p. 12
- **Type:** significance
- **Tier:** 1, closed forms are expected to be fast
- **Headline:** yes
- **Evidence offered in the paper:** text; no timing of the model
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-02
- **Text (verbatim):** "this model requires additional curve-fitting steps. These steps rely on adequate 3D FEM simulations"
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-03
- **Text (verbatim):** "this model is specifically optimized for planar systems and does not account for the additional complexities introduced by the top metal layer"
- **Location:** Sec. I, pp. 1-2
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-04
- **Text (verbatim):** "Its versatility allows application to both planar and three-dimensional heterogeneous architectures"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, generality claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4-5, Eqs. (32)-(35); no validation outside the top-grounded edge-coupled case
- **References cited for it:** [22]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### E-05
- **Text (verbatim):** "The model leverages four-port microwave network analysis, integrating boundary conditions and conformal mapping techniques to compute even- and odd-mode impedances in edge-coupled coplanar waveguide (CPW) structures."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, description
- **Headline:** no
- **Evidence offered in the paper:** Sec. II
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting quantum chips commonly utilize…" | background, no paper claim |
| Abstract 2: "An analytical model for the accurate…" | A-01, C-03, C-04, D-04, D-05 |
| Abstract 3: "The model leverages four-port…" | E-05 |
| Abstract 4: "Its versatility allows…" | E-04 |
| Abstract 5: "To validate the model…" | D-01 |
| Abstract 6: "Comparisons with finite element…" | D-04, D-05 |
| Abstract 7: "This proposed model facilitates…" | A-01, E-01, E-04 |
| Conclusion 1-3: model, S21 expressions, extension | A-01, E-04 |
| Conclusion 4-6: validation, 1% and 20%, trends | C-03, C-04, D-14, D-01 |
| Conclusion 7-8: speed, scalable design | E-01 |

## Reading list

[15] Li, [14] Besedin, [7] Norris, [17] Jensen; [31]/[32] for λ; [23], [24], [27], [29] as sources of values and fit form.
