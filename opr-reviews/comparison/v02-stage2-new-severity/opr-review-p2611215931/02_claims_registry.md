# Phase 2: Claims registry

Paper: arXiv:2611.21593v1. Page numbers are PDF pages (main text 1-5, End Matter 6-8, Supplemental Material 9-14). 40 claims in 8 groups.

## Group A: Measurement design

### A-01
- **Text (verbatim):** "such that the flux-dependent modulation is predominantly sensitive to the target junction"
- **Location:** p. 2, interferometer in the asymmetric regime
- **Type:** method
- **Tier:** 1, standard asymmetric-SQUID technique
- **Headline:** no
- **Evidence offered in the paper:** statement of the regime I_SW^R > I_SW^T; Fig. 2a,b modulation; no measured critical-current values for the reference junction
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-26

### A-02
- **Text (verbatim):** "Taking the difference removes the arbitrary common phase offset, allowing us to quantify the phase response without determining the absolute Josephson phase."
- **Location:** p. 2, definition of delta phi_0
- **Type:** method
- **Tier:** 1, arithmetic of a difference
- **Headline:** no
- **Evidence offered in the paper:** definition delta phi_0 = phi_0(-40 mT) - phi_0(40 mT) along the same sweep direction
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-20

## Group B: Magnetic-field response of the target junction (Fig. 1)

### B-01
- **Text (verbatim):** "exhibits a superconducting window extending approximately between µ0 H∥ = ±110 mT for both field-sweep directions"
- **Location:** p. 2, Fig. 1b,c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c (R vs I and H_par, both sweep directions)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-02
- **Text (verbatim):** "The corresponding voltage positions are consistent with multiple Andreev reflections, yielding a superconducting gap ∆ ≈ 110 µeV near zero field, roughly half the bulk Al gap"
- **Location:** p. 2; SM p. 10, Fig. S3
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 (peaks n = 2-5, fit Delta = 110 +- 3 ueV); Fig. S4 tunnelling device peaks at +-120 uV
- **References cited for it:** [45] (the SM)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-15

### B-03
- **Text (verbatim):** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 2, attribution of a reduced gap to magnetic proximity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c, Fig. S3; no comparison junction without EuS
- **References cited for it:** none
- **Depends on:** B-01, B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7

## Group C: Anomalous phase under axial-field sweeps (Fig. 2)

### C-01
- **Text (verbatim):** "with a period µ0 δH⊥ ≈ 460 µT, corresponding to one superconducting flux quantum through the interferometer loop"
- **Location:** p. 2, Fig. 2a,b
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b; loop area not stated (implied about 4.5 um^2)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-02
- **Text (verbatim):** "the phase offset evolves continuously between opposite saturated values [Fig. 2(c)]"
- **Location:** p. 2, Fig. 2c
- **Type:** observation
- **Tier:** 2, central observation of the paper
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, about 28 points per sweep; Fig. 2a,b examples; no error bars; phase unwrapping not described
- **References cited for it:** none
- **Depends on:** A-01, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-9, P-10, P-21

### C-03
- **Text (verbatim):** "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** reference [41]
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-04
- **Text (verbatim):** "we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps"
- **Location:** Abstract; p. 2, Fig. 2c
- **Type:** interpretation
- **Tier:** 2, attributing the interference-pattern shift to an anomalous phase of the target junction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-c; device 2 (Fig. S2a); cross-talk correction described in one sentence; no nonmagnetic control
- **References cited for it:** [12]-[16], [20], [41]
- **Depends on:** A-01, A-02, C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-5, P-6, P-7, P-22, P-23, P-24, P-25, P-26

### C-05
- **Text (verbatim):** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias."
- **Location:** p. 2, Fig. 2c (also Abstract: "A remanent phase bias persists at zero applied field")
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (branch separation about 0.78 pi at zero field, read from the plot); Fig. 5b; device 2 Fig. S2a
- **References cited for it:** none
- **Depends on:** C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-14, P-22

### C-06
- **Text (verbatim):** "exhibits a continuous, hysteretic evolution of φ0 under axial magnetic-field sweeps"
- **Location:** SM p. 10, Fig. S2a (device 2)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a (one pair of sweeps, no error bars)
- **References cited for it:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-18

## Group D: Programmable remanent phase bias (Fig. 5, End Matter A)

### D-01
- **Text (verbatim):** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery"
- **Location:** p. 2; End Matter A, p. 6, Fig. 5; Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a,b; one device, one gate setting; no retention-time or repeat-cycle data
- **References cited for it:** none
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-18, P-21

### D-02
- **Text (verbatim):** "The phase difference evolves continuously with the magnitude of the field excursion"
- **Location:** End Matter A, p. 6, Fig. 5b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b (eight points, error bars about +-0.03 pi, saturating near 0.4 pi)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14

### D-03
- **Text (verbatim):** "consistent with a gradual reconfiguration of the EuS magnetization and the exchange field"
- **Location:** End Matter A, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; no magnetometry of the EuS in this device
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### D-04
- **Text (verbatim):** "The magnetic-field excursion thus acts as a write operation, setting a remanent phase bias that persists after removal of the external field."
- **Location:** End Matter A, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (zero-field readout directly after each excursion); no time dependence
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-20

## Group E: Gate dependence of the phase response (Fig. 3, Fig. S2)

### E-01
- **Text (verbatim):** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]."
- **Location:** p. 2, Fig. 3a
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (eight gate values, error bars); insets showing I_SW maps; compensation by target-junction gate
- **References cited for it:** none
- **Depends on:** A-02, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-14, P-19, P-24

### E-02
- **Text (verbatim):** "we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]"
- **Location:** p. 3, Fig. 3b
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (five points, 2.13 pi to 2.34 pi, error bars about +-0.03 to 0.05 pi)
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-19

### E-03
- **Text (verbatim):** "Decreasing VBG from 10 to −7 V reduces δφ0 [Fig. S2(b)], consistent with the back-gate response of device 1."
- **Location:** SM p. 10, Fig. S2b (device 2)
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2b: two points (about 0.91 pi and 1.13 pi), error bars at most symbol size, dashed line is a guide to the eye
- **References cited for it:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-18, P-19

### E-04
- **Text (verbatim):** "Thus, both devices exhibit electrostatic control of the anomalous phase, although their plunger-gate responses differ."
- **Location:** SM p. 10
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2b,c (two points each)
- **References cited for it:** none
- **Depends on:** E-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-18, P-19

### E-05
- **Text (verbatim):** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the … facets relative to the gates"
- **Location:** SM p. 10, Figs. S1, S2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** orientation inferred from micrographs (Fig. S1b inset); qualitative argument; no calculation for device 2
- **References cited for it:** none
- **Depends on:** E-04
- **Supplementary material:** fully needed; available
- **Checklist items:** P-7, P-32

### E-06
- **Text (verbatim):** "revealing its sensitivity to the transverse electronic structure of the nanowire"
- **Location:** Abstract; Conclusion, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. 4, Fig. 7c; argument on p. 3
- **References cited for it:** none
- **Depends on:** E-01, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-30

### E-07
- **Text (verbatim):** "suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution of electronic states within the nanowire"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** contrast between Fig. 3a and Fig. 3b; Fig. 4 simulations; no density measurement
- **References cited for it:** none
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-30

## Group F: Zero-field Josephson diode (Fig. 6, End Matter B)

### F-01
- **Text (verbatim):** "we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of −21%"
- **Location:** p. 3; End Matter B, p. 6, Fig. 6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b (repeated sweeps, histograms); eta = (-21 +- 2)%; offset correction "following the procedure described in Ref. [44]"
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-27, P-28

### F-02
- **Text (verbatim):** "it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence … for intrinsic symmetry breaking"
- **Location:** p. 3; Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6 (measured with the reference junction depleted); [47]
- **References cited for it:** [47]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-28

### F-03
- **Text (verbatim):** "The persistence of nonreciprocity in the isolated target junction supports an intrinsic Josephson diode effect, consistent with broken inversion symmetry of the hybrid structure and time-reversal symmetry breaking by the remanent EuS magnetization."
- **Location:** End Matter B, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 only; no magnetisation reversal, no nonmagnetic control, no gate dependence
- **References cited for it:** none
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-28

### F-04
- **Text (verbatim):** "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [21], [46]
- **References cited for it:** [21], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-29

## Group G: Simulations and mechanism (Fig. 4, Fig. 7, SM)

### G-01
- **Text (verbatim):** "Microscopically, transverse Rashba spin–orbit coupling mixes spin-polarized subbands, making the Fermi velocity spin-dependent. An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, established theory
- **Headline:** no
- **Evidence offered in the paper:** [14]
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### G-02
- **Text (verbatim):** "The calculated α exhibits contrasting responses to the two gate geometries: decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it [Fig. 4(a)]."
- **Location:** p. 4, Fig. 4a, Fig. S5c
- **Type:** model
- **Tier:** 1, output of a published method on a stated geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (alpha 6-12 meV nm; marked values 7.1, 8.5, 10.3); Fig. S5c; method in SM
- **References cited for it:** [30], [33], [37]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-32, P-34

### G-03
- **Text (verbatim):** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α."
- **Location:** p. 4, Fig. 4b,c
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c LDOS maps
- **References cited for it:** none
- **Depends on:** G-02
- **Supplementary material:** not needed
- **Checklist items:** P-30, P-32

### G-04
- **Text (verbatim):** "Conversely, decreasing the plunger-gate voltage concentrates the states near the corner where InAs, EuS, and Al meet [Figs. 4(c) and 4(d)]."
- **Location:** p. 4, Fig. 4c,d
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d LDOS maps
- **References cited for it:** none
- **Depends on:** G-02
- **Supplementary material:** not needed
- **Checklist items:** P-30, P-32

### G-05
- **Text (verbatim):** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response"
- **Location:** Abstract; p. 4; Conclusion
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a vs Fig. 3; Fig. S5; "not intended to match experiment quantitatively"
- **References cited for it:** [30], [37]
- **Depends on:** G-02, E-01, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14, P-30, P-31, P-34

### G-06
- **Text (verbatim):** "Increasing VBG reduces the calculated hex [Fig. S5(a)], opposite to the measured trend in δφ0 . In contrast, the effective Rashba coupling increases [Fig. S5(c)], supporting its central role in the observed gate dependence of the anomalous phase."
- **Location:** SM p. 12, Fig. S5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5a,c; Delta (Fig. S5b) trend not discussed
- **References cited for it:** none
- **Depends on:** G-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-30, P-31

### G-07
- **Text (verbatim):** "suggest that electrostatically controlled spin–orbit coupling plays a central role in the anomalous Josephson phase response"
- **Location:** Abstract; p. 4; Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 7c; Fig. S5
- **References cited for it:** [14]
- **Depends on:** G-05, G-11, E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-30, P-31, P-33

### G-08
- **Text (verbatim):** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift."
- **Location:** End Matter C, p. 7
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** model statement; no figure for the angle dependence
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-33

### G-09
- **Text (verbatim):** "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]."
- **Location:** End Matter C, p. 7
- **Type:** citation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** [43], [44]; no characterisation of the EuS texture in this device
- **References cited for it:** [43], [44]
- **Depends on:** G-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-33

### G-10
- **Text (verbatim):** "The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link, consistent with the gate-tuned lead simulations in Fig. 4."
- **Location:** End Matter C, pp. 7-8, Fig. 7
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the single comparison mu_S = mu_N vs mu_S = 10 meV (phi_0 from -0.12 pi to -0.02 pi); Fig. 7a,b
- **References cited for it:** none
- **Depends on:** G-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-30, P-31, P-32

### G-11
- **Text (verbatim):** "the magnitude of φ0 increases systematically with both Rashba coupling and nanowire width [Fig. 7(c)], demonstrating the sensitivity of the anomalous Josephson phase to spin–orbit coupling and transverse confinement"
- **Location:** End Matter C, p. 8, Fig. 7c
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c (five widths, alpha 5-25 meV nm, log axis); SM p. 14 details
- **References cited for it:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-31, P-33

### G-12
- **Text (verbatim):** "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing"
- **Location:** p. 3; SM p. 11
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SM p. 11-12: Poisson equation with Thomas-Fermi mobile charge, then BdG
- **References cited for it:** [30], [37]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-34

## Group H: Novelty and significance

### H-01
- **Text (verbatim):** "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions."
- **Location:** p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c; contrast with [41]; [20] cited only among general phi_0 observations
- **References cited for it:** [20], [41]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### H-02
- **Text (verbatim):** "Together, these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases."
- **Location:** p. 1; Conclusion, p. 4
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** all of the above
- **References cited for it:** none
- **Depends on:** C-04, D-01, E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-12, P-18

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report phase-sensitive measurements of Josephson junctions…" | A-01, A-02, C-01 |
| Abstract 2: "Using a superconducting interferometer, we observe a continuous, hysteretic…" | C-02, C-04, C-06 |
| Abstract 3: "A remanent phase bias persists at zero applied field…" | C-05, D-01, D-02, D-04 |
| Abstract 4: "Electrostatic gating strongly modifies the magnitude…" | E-01, E-02, E-03, E-06 |
| Abstract 5: "Self-consistent electrostatic simulations show that the effective Rashba…" | G-02, G-05, G-06, G-07 |
| Conclusion 1: "we demonstrate a continuously evolving anomalous Josephson phase…" | C-02, C-04, H-01 |
| Conclusion 2: "The phase response is hysteretic under axial magnetic-field sweeps and retains a programmable remanent bias…" | C-05, D-01, D-04 |
| Conclusion 3: "Electrostatic gating strongly modifies the phase excursion…" | E-01, E-02, E-06 |
| Conclusion 4: "The independent observation of a field-free Josephson diode effect…" | F-01, F-02, F-03 |
| Conclusion 5: "Self-consistent electrostatic simulations reveal a correspondence…supported by complementary Josephson calculations." | G-05, G-07, G-10, G-11 |
| Conclusion 6: "Together, these results establish ferromagnetic hybrid nanowires as a platform…" | H-02 |
| Introduction: "Here, we go beyond discrete 0–π switching…" | H-01 |
| p. 3: "Microscopically, transverse Rashba spin–orbit coupling mixes…" | G-01, G-08, G-09 |

## Reading list for Phase 4

[14] (theoretical basis of the mechanism, G-01, G-07); [41] (sole support for C-03, basis of H-01); [44] (method source for F-01, support for G-09); [21] and [46] (support for F-04, independent-evidence argument for F-02); [47] (F-02); [37], [30] and [33] (basis of the simulation method, G-02, G-05, G-12); [35] (stray-field alternative to C-04); [43] (G-09); [20] (context for H-01 and for the trapped-flux control in C-04). Not read: [19], [48], [39], [40], [42], [36], [38].
