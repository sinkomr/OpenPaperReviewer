# Phase 2: Claims registry

43 claims in 8 groups. Quotations are verbatim from the PDF text (page numbers as in `00_extraction.md`). "Ref" ids are the paper's reference numbers.

## Group A: Background and cited claims

### A-01
- **Text (verbatim):** "Such behavior has been observed in semiconductor quantum dots, topological insulators, and semiconductor–superconductor heterostructures [17–21]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, standard literature statement
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [17], [18], [19], [20], [21]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-02
- **Text (verbatim):** "Experiments have demonstrated spin-split superconducting states at zero applied magnetic field [39, 40], magnetic-domain-dependent superconductivity, including 0–π switching [41–43], and field-free Josephson diode behavior [44]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, summary of prior work
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [39]-[44]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-03
- **Text (verbatim):** "An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]."
- **Location:** p. 3, mechanism paragraph
- **Type:** citation
- **Tier:** 1, established theory, but applied to this geometry
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-31

### A-04
- **Text (verbatim):** "Orbital effects arising from stray magnetic fields may also contribute to the phase shift [35, 48]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, hedged statement
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [35], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### A-05
- **Text (verbatim):** "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [21], [46]
- **Supplementary material:** not needed
- **Checklist items:** none

## Group B: Device and basic transport

### B-01
- **Text (verbatim):** "Josephson junctions were defined by selectively removing approximately 100 nm of the Al shells, leaving the EuS intact in the target junction."
- **Location:** p. 1; SM Sample preparation, Fig. S1
- **Type:** method
- **Tier:** 1, standard fabrication step for this platform
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1(b) micrograph; etch parameters in SM; no direct structural check of EuS in the junction
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6

### B-02
- **Text (verbatim):** "exhibits a superconducting window extending approximately between µ0 H∥ = ±110 mT for both field-sweep directions"
- **Location:** p. 2, Fig. 1(b,c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### B-03
- **Text (verbatim):** "yielding a superconducting gap ∆ ≈ 110 µeV near zero field, roughly half the bulk Al gap [45]"
- **Location:** p. 2; Figs. S3, S4
- **Type:** quantity
- **Tier:** 1, routine gap extraction from multiple Andreev reflections
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 (MAR orders n = 2-5, fit Delta = 110 +/- 3 ueV), Fig. S4 (tunnelling device, peaks near +/-120 uV)
- **References cited for it:** [45] (the SM)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-16

### B-04
- **Text (verbatim):** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,c); Fig. S3
- **Depends on:** B-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7

## Group C: Magnetic-field dependence of the phase (interferometry)

### C-01
- **Text (verbatim):** "Applying a perpendicular magnetic field produces periodic oscillations of the switching current, with a period µ0 δH⊥ ≈ 460 µT, corresponding to one superconducting flux quantum through the interferometer loop."
- **Location:** p. 2, Fig. 2(a,b)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b); loop area not given
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-27

### C-02
- **Text (verbatim):** "such that the flux-dependent modulation is predominantly sensitive to the target junction"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2(a,b) show the oscillation; reference critical current not reported
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-23

### C-03
- **Text (verbatim):** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0"
- **Location:** p. 2, Fig. 2(a,b,c)
- **Type:** method
- **Tier:** 2, extraction of a phase from a switching-current pattern needs checks of shape and screening
- **Headline:** no
- **Evidence offered in the paper:** fit curves overlaid in Fig. 2(a,b); no goodness-of-fit, no screening estimate
- **Depends on:** C-02
- **Supplementary material:** partly needed; the cross-talk correction is not detailed
- **Checklist items:** P-3, P-8, P-10, P-23, P-24

### C-04
- **Text (verbatim):** "Repeating these measurements at different axial magnetic fields reveals shifts of the interference pattern along the H⊥ axis"
- **Location:** p. 2, Fig. 2(a,b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-05
- **Text (verbatim):** "the phase offset evolves continuously between opposite saturated values [Fig. 2(c)]"
- **Location:** p. 2, Fig. 2(c); Fig. S2(a)
- **Type:** observation
- **Tier:** 2, a new observation in an established measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c) (about 35 points per sweep); device 2, Fig. S2(a)
- **Depends on:** C-03, C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10, P-19, P-22

### C-06
- **Text (verbatim):** "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]"
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c) vs Ref. [41]
- **References cited for it:** [41]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-07
- **Text (verbatim):** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias."
- **Location:** p. 2, Fig. 2(c); Fig. S2(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); device 2, Fig. S2(a)
- **Depends on:** C-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-19, P-22

### C-08
- **Text (verbatim):** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery"
- **Location:** p. 2; End Matter App. A, Fig. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(a,b), one device
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-19, P-20

### C-09
- **Text (verbatim):** "demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions"
- **Location:** p. 1 (introduction), abstract, conclusion
- **Type:** interpretation
- **Tier:** 2, a new result within the established phi0 framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 6; device 2
- **Depends on:** C-03, C-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-12, P-23, P-24, P-25

## Group D: Gate dependence

### D-01
- **Text (verbatim):** "compensating with the target junction gate to maintain an approximately … and minimize changes in the interference response arising from junction asymmetry"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; insets of Fig. 3(a) show I_SW maps at two gate settings; the ratio and VTG values are not given
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-21, P-26

### D-02
- **Text (verbatim):** "to ≲ π/2 at VBG = −7 V [Fig. 3(a)]"
- **Location:** p. 2, Fig. 3(a)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a), lowest point
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### D-03
- **Text (verbatim):** "δφ0 ≈ 2π at VBG = 10 V"
- **Location:** p. 2, Figs. 2(c), 3(a), 3(b)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a), Fig. 3(b); also derivable from Fig. 2(c)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### D-04
- **Text (verbatim):** "we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]"
- **Location:** p. 3, Fig. 3(b)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b), 5 points with error bars
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-22

### D-05
- **Text (verbatim):** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire."
- **Location:** abstract; p. 4 (conclusion)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; Fig. S2(b,c) (device 2); simulations, Fig. 4
- **Depends on:** D-02, D-03, D-04, D-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-12, P-19

### D-06
- **Text (verbatim):** "suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution of electronic states within the nanowire"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 contrast between the two gates; no density measurement
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

## Group E: Josephson diode effect

### E-01
- **Text (verbatim):** "we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of −21%"
- **Location:** p. 3; End Matter App. B, Fig. 6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a,b)
- **References cited for it:** [44] (offset correction procedure)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-28, P-29

### E-02
- **Text (verbatim):** "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47]"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 with the reference junction "depleted"
- **References cited for it:** [47]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26, P-28

### E-03
- **Text (verbatim):** "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking in the ferromagnetic hybrid junction."
- **Location:** p. 4 (conclusion); App. B
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-28, P-29

## Group F: Simulations and mechanism

### F-01
- **Text (verbatim):** "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing"
- **Location:** p. 3; SM Eqs. S1-S5, Table I
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SM equations and Table I; Refs. [30, 37]
- **References cited for it:** [30], [37]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-2, P-30

### F-02
- **Text (verbatim):** "decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it [Fig. 4(a)]"
- **Location:** p. 4, Fig. 4(a), Fig. S5(c)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a), Fig. S5(c)
- **Depends on:** F-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-30

### F-03
- **Text (verbatim):** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α."
- **Location:** p. 4, Fig. 4(b-d)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** LDOS maps at three gate points
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-30

### F-04
- **Text (verbatim):** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response"
- **Location:** abstract; p. 1; p. 4 (conclusion)
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 vs Fig. 4(a); Fig. S5
- **Depends on:** D-02, D-04, F-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-13, P-30

### F-05
- **Text (verbatim):** "suggesting its central role in the electrostatic control of the anomalous Josephson phase"
- **Location:** abstract; p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Fig. S5, Fig. 7(c), App. C
- **Depends on:** F-04, F-06, F-07, F-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-12, P-13, P-31

### F-06
- **Text (verbatim):** "Complementary Josephson calculations using an effective multichannel Rashba nanowire model show that the anomalous phase shift increases in magnitude with both spin–orbit coupling and nanowire width"
- **Location:** p. 4; App. C, Fig. 7(c)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c); SM description of the calculation
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-30

### F-07
- **Text (verbatim):** "a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift"
- **Location:** p. 8, App. C
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the model Hamiltonian; B = (0.1, 0.1, 0) meV
- **References cited for it:** none (compare [14])
- **Supplementary material:** not needed
- **Checklist items:** P-31

### F-08
- **Text (verbatim):** "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]."
- **Location:** p. 8, App. C
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [43], [44]
- **Depends on:** F-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-31

### F-09
- **Text (verbatim):** "The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link, consistent with the gate-tuned lead simulations in Fig. 4."
- **Location:** p. 9, App. C
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** model: mu_S = mu_N reduces phi0 from about -0.12 pi to -0.02 pi
- **Depends on:** F-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-30

## Group G: Second device and shell orientation

### G-01
- **Text (verbatim):** "exhibits a continuous, hysteretic evolution of φ0 under axial magnetic-field sweeps [Fig. S2(a)]"
- **Location:** SM p. 10, Fig. S2(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(a)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-19

### G-02
- **Text (verbatim):** "Decreasing VBG from 10 to −7 V reduces δφ0 [Fig. S2(b)], consistent with the back-gate response of device 1."
- **Location:** SM p. 10, Fig. S2(b)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(b), two data points, no error bars
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-19, P-20

### G-03
- **Text (verbatim):** "Decreasing VPG from 5 to −5 V likewise reduces δφ0 [Fig. S2(c)], opposite to the trend observed in device 1."
- **Location:** SM p. 10, Fig. S2(c)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(c), two data points, no error bars
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-19

### G-04
- **Text (verbatim):** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates"
- **Location:** SM p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** qualitative argument; no simulation of device 2
- **Depends on:** G-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-7, P-30

### G-05
- **Text (verbatim):** "we infer the cross-sectional orientation of the target wire relative to the back and plunger gates"
- **Location:** SM p. 10, Fig. S1(b)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1; inference from tip profile and growth geometry; no uncertainty
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-5

## Group H: Novelty and significance

### H-01
- **Text (verbatim):** "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase"
- **Location:** p. 1; p. 4
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c); comparison with Ref. [41]
- **References cited for it:** [41]
- **Depends on:** C-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### H-02
- **Text (verbatim):** "Together, these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases."
- **Location:** p. 1; p. 4 (conclusion)
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** all of Figs. 2, 3, 5; Fig. S2
- **Depends on:** C-07, C-08, D-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-12, P-13, P-19

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report phase-sensitive measurements of Josephson junctions formed in InAs nanowires…" | B-01, C-03, C-09 |
| Abstract 2: "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift…" | C-04, C-05, C-07, C-09 |
| Abstract 3: "A remanent phase bias persists at zero applied field and depends on magnetic history." | C-07, C-08 |
| Abstract 4: "Electrostatic gating strongly modifies the magnitude of the phase response…" | D-02, D-03, D-04, D-05, D-06 |
| Abstract 5: "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows…" | F-01, F-02, F-03, F-04, F-05 |
| Conclusion 1: "In conclusion, we demonstrate a continuously evolving anomalous Josephson phase…" | C-05, C-09, H-01 |
| Conclusion 2: "The phase response is hysteretic under axial magnetic-field sweeps and retains a programmable remanent bias…" | C-07, C-08 |
| Conclusion 3: "Electrostatic gating strongly modifies the phase excursion…" | D-05 |
| Conclusion 4: "The independent observation of a field-free Josephson diode effect…" | E-01, E-02, E-03 |
| Conclusion 5: "Self-consistent electrostatic simulations reveal a correspondence…, supported by complementary Josephson calculations." | F-04, F-05, F-06, F-09 |
| Conclusion 6: "Together, these results establish ferromagnetic hybrid nanowires as a platform…" | H-02 |
| Introduction: "Here, we go beyond discrete 0–π switching…" | H-01, C-06 |
| Introduction: "Such behavior has been observed…" ; "Experiments have demonstrated…" | A-01, A-02 |

## Reading list for Phase 4

[14] (A-03, F-07, F-05), [41] (C-06, H-01), [44] (E-01, A-02), plus, because Phase 3 verdicts turn on them: [21] and [46] (A-05), [47] (E-02), [48] and [35] (A-04), [42] and [43] (A-02, F-08).
