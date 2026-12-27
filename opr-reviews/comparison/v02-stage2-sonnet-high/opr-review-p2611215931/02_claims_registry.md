# Phase 2: Claims registry

Claims are quoted verbatim (within the quote limit), trimmed with an ellipsis where a symbol could not be carried. Page numbers are PDF pages. Headline claims are the ones the title, abstract and conclusions depend on.


## Group A: Interferometer design and phase extraction

### A-01
- **Text (verbatim):** "we open the reference junction, tuning the interferometer to an asymmetric regime, with … such that the flux-dependent modulation is predominantly sensitive to the target junction"
- **Location:** p. 2, text before Fig. 2
- **Type:** method
- **Tier:** 1, standard SQUID practice, but the asymmetry ratio is not given
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b (modulation depth only); no ISW values for the reference
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### A-02
- **Text (verbatim):** "Applying a perpendicular magnetic field produces periodic oscillations of the switching current, with a period µ0 δH⊥ ≈ 460 µT, corresponding to one superconducting flux quantum through the interferometer loop."
- **Location:** p. 2; Fig. 2a,b
- **Type:** quantity
- **Tier:** 1, a flux-quantum period is routine; loop area is not stated
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b (peaks spaced about 0.46-0.47 mT)
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### A-03
- **Text (verbatim):** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0"
- **Location:** p. 2; Fig. 2a,b dashed fits
- **Type:** method
- **Tier:** 2, a sinusoidal fit measures φ0 only for sinusoidal CPR or a controlled ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b; no fit parameters, constraints or residuals given
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-25

### A-04
- **Text (verbatim):** "the perpendicular-field axis was corrected for geometric cross-talk arising from an approximately 1◦ out-of-plane misalignment between the chip and the vector-magnet coordinate system."
- **Location:** SM p. 9 (Measurements); main p. 2
- **Type:** method
- **Tier:** 2, the correction is of the same order as the measured shift at ±40 mT
- **Headline:** no
- **Evidence offered in the paper:** asserted; the angle's determination and uncertainty are not given
- **Supplementary material:** fully needed for the detail; available but brief
- **Checklist items:** P-5, P-26

### A-05
- **Text (verbatim):** "Taking the difference removes the arbitrary common phase offset, allowing us to quantify the phase response without determining the absolute Josephson phase."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, a difference of two phases removes a common offset
- **Headline:** no
- **Evidence offered in the paper:** definition of δφ0 on p. 2
- **Supplementary material:** not needed
- **Checklist items:** P-22

### A-06
- **Text (verbatim):** "compensating with the target junction gate to maintain an approximately constant switching-current ratio … and minimize changes in the interference response arising from junction asymmetry"
- **Location:** p. 2
- **Type:** method
- **Tier:** 2, needed for gate studies to isolate a gate effect from an asymmetry effect
- **Headline:** no
- **Evidence offered in the paper:** asserted; no compensation voltages or ratios given
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-28


## Group B: Magnetic and superconducting response of the target junction

### B-01
- **Text (verbatim):** "exhibits a superconducting window extending approximately between µ0 H∥ = ±110 mT for both field-sweep directions"
- **Location:** p. 2; Fig. 1b,c
- **Type:** observation
- **Tier:** 1, a direct reading of a resistance map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "Within this window, hysteretic finite-resistance features appear above the switching current, ISW , exhibiting abrupt changes near µ0 H∥ = ±25 mT."
- **Location:** p. 2; Fig. 1b,c
- **Type:** observation
- **Tier:** 1, direct reading of a resistance map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "yielding a superconducting gap ∆ ≈ 110 µeV near zero field, roughly half the bulk Al gap"
- **Location:** p. 2; SM Fig. S3
- **Type:** quantity
- **Tier:** 1, MAR analysis is a standard way to estimate a gap
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S3 (peaks n = 2-5, fit ∆ = 110 ± 3 µeV)
- **Supplementary material:** fully needed for the analysis; available
- **Checklist items:** P-3, P-18

### B-04
- **Text (verbatim):** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 2, attributes a reduced gap to magnetic proximity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c; SM Figs. S3, S4; no nonmagnetic comparison of the gap
- **Depends on:** B-01, B-02, B-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8

### B-05
- **Text (verbatim):** "The corresponding gap scale agrees approximately with the independent MAR estimate"
- **Location:** SM p. 11, Fig. S4
- **Type:** comparison
- **Tier:** 1, two rough gap estimates agreeing within about 10 percent
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S4(c) (peaks near ±120 µV) and Fig. S3
- **Depends on:** B-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-16


## Group C: Anomalous phase versus axial field

### C-01
- **Text (verbatim):** "Repeating these measurements at different axial magnetic fields reveals shifts of the interference pattern along the H⊥ axis"
- **Location:** p. 2; Fig. 2a,b
- **Type:** observation
- **Tier:** 1, direct reading of shifted interference patterns
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b (patterns at 40 mT and -25 mT)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-18

### C-02
- **Text (verbatim):** "As the axial field is reversed, the phase offset evolves continuously between opposite saturated values [Fig. 2(c)]"
- **Location:** p. 2; Fig. 2c
- **Type:** observation
- **Tier:** 2, the phase offset curve is the central measurement of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (about 26-28 points per sweep, steps of about 5 mT)
- **Depends on:** A-03, A-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-23

### C-03
- **Text (verbatim):** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias."
- **Location:** p. 2; Fig. 2c
- **Type:** observation
- **Tier:** 2, the two sweep branches differ by roughly 0.75π-0.8π at zero field
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c; Fig. 5; SM Fig. S2a (device 2)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-23

### C-04
- **Text (verbatim):** "we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps"
- **Location:** Abstract; p. 1; Fig. 2c
- **Type:** interpretation
- **Tier:** 2, identifies the interference-pattern shift with an anomalous phase of the target junction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; Fig. 6 (diode); no reference-only control, no test of stray-flux or cross-talk origin
- **References cited for it:** [12-21]
- **Depends on:** A-01, A-03, A-04, C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-24, P-26, P-27

### C-05
- **Text (verbatim):** "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]"
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 1, a statement about what an earlier paper reported
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c vs the cited work
- **References cited for it:** [41]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-06
- **Text (verbatim):** "Device 2 exhibits a continuous, hysteretic evolution of φ0 under axial magnetic-field sweeps"
- **Location:** SM p. 10; Fig. S2a
- **Type:** observation
- **Tier:** 2, a second device is the only replication
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S2a
- **Depends on:** C-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-20


## Group D: Remanent phase bias and the phase battery

### D-01
- **Text (verbatim):** "Varying the magnitude of these field excursions produces systematic displacements of the interference patterns along H⊥ [Fig. 5(a)]."
- **Location:** End Matter A, p. 6; Fig. 5a
- **Type:** observation
- **Tier:** 1, direct reading of a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "The phase difference evolves continuously with the magnitude of the field excursion, µ0 HD [Fig. 5(b)]"
- **Location:** End Matter A, p. 6; Fig. 5b
- **Type:** observation
- **Tier:** 2, a quantity extracted from fits; error bars drawn
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b (rise from about 0.05π to about 0.4π, saturating near 40-60 mT)
- **Depends on:** D-01, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-03
- **Text (verbatim):** "consistent with a gradual reconfiguration of the EuS magnetization and the exchange field experienced by the junction"
- **Location:** End Matter A, p. 6
- **Type:** interpretation
- **Tier:** 2, magnetisation reconfiguration is inferred, not measured
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b; no magnetometry
- **References cited for it:** [35, 41]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### D-04
- **Text (verbatim):** "The magnetic-field excursion thus acts as a write operation, setting a remanent phase bias that persists after removal of the external field. In this sense, the junction operates as a programmable Josephson phase battery."
- **Location:** End Matter A, p. 6; also p. 2 and conclusions
- **Type:** significance
- **Tier:** 2, an application-level characterisation resting on one device, no retention test
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Fig. 2c
- **References cited for it:** [20]
- **Depends on:** C-03, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20


## Group E: Electrostatic control of the phase excursion

### E-01
- **Text (verbatim):** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]."
- **Location:** p. 2-3; Fig. 3a
- **Type:** observation
- **Tier:** 2, a gate dependence of a derived phase quantity, with junction-gate compensation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (8 points, error bars); insets
- **Depends on:** A-03, A-04, A-05, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-16, P-28

### E-02
- **Text (verbatim):** "we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]"
- **Location:** p. 3; Fig. 3b
- **Type:** observation
- **Tier:** 2, a small trend over a truncated axis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (5 points, error bars about 0.03π-0.08π)
- **Depends on:** A-06, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-28

### E-03
- **Text (verbatim):** "revealing its sensitivity to the transverse electronic structure of the nanowire"
- **Location:** Abstract; p. 4
- **Type:** interpretation
- **Tier:** 2, moves from a gate dependence to a claim about transverse structure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; Fig. 4; no direct probe of the transverse state distribution
- **Depends on:** E-01, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-28, P-33

### E-04
- **Text (verbatim):** "suggest that the anomalous phase depends not only on carrier density, but also on the spatial distribution of electronic states within the nanowire"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, inferred from contrasting back-gate and plunger-gate responses
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a vs 3b (opposite trends); Fig. 4
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### E-05
- **Text (verbatim):** "Thus, both devices exhibit electrostatic control of the anomalous phase, although their plunger-gate responses differ."
- **Location:** SM p. 10; Fig. S2b,c
- **Type:** observation
- **Tier:** 2, replication on one more device, with two points per gate trace
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S2b,c (two points each, no error bars)
- **Depends on:** C-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-20, P-21

### E-06
- **Text (verbatim):** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates, despite the nominally identical lithographic design."
- **Location:** SM p. 10
- **Type:** interpretation
- **Tier:** 2, a post hoc account of an opposite trend
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S1, S2a inset (orientation inferred from images); no simulation for device 2
- **Depends on:** E-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-33


## Group F: Josephson diode effect

### F-01
- **Text (verbatim):** "At zero applied magnetic field, we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of −21%"
- **Location:** p. 3; End Matter B, p. 6; Fig. 6
- **Type:** quantity
- **Tier:** 2, a large efficiency from a single measured configuration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b (η = -21 ± 2 percent)
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-29, P-30

### F-02
- **Text (verbatim):** "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence for intrinsic symmetry breaking."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, excludes one ordinary origin by a design argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (measured with the reference junction depleted)
- **References cited for it:** [47]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-31

### F-03
- **Text (verbatim):** "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, a statement taken from other work
- **Headline:** no
- **Evidence offered in the paper:** asserted; cited works
- **References cited for it:** [21, 46]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-04
- **Text (verbatim):** "The persistence of nonreciprocity in the isolated target junction supports an intrinsic Josephson diode effect, consistent with broken inversion symmetry of the hybrid structure and time-reversal symmetry breaking by the remanent EuS magnetization."
- **Location:** End Matter B, p. 7
- **Type:** interpretation
- **Tier:** 2, attributes a measured nonreciprocity to symmetry breaking
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6; no nonmagnetic control for this device
- **References cited for it:** [44]
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-29, P-30

### F-05
- **Text (verbatim):** "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking in the ferromagnetic hybrid junction."
- **Location:** p. 4 (conclusions)
- **Type:** interpretation
- **Tier:** 2, used as supporting evidence for the anomalous-phase picture
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6; p. 3
- **References cited for it:** [44, 47]
- **Depends on:** F-01, F-02, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14


## Group G: Simulations and the role of spin-orbit coupling

### G-01
- **Text (verbatim):** "The simulations solve the coupled Schrödinger–Poisson equations, explicitly including the semiconductor, ferromagnetic insulator, and superconductor on equal footing, following the methods described in Refs. [30, 37]."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, method description; the SM states a Thomas-Fermi treatment of the mobile charge
- **Headline:** no
- **Evidence offered in the paper:** SM pp. 11-12, Eqs. S1-S5, Table I
- **References cited for it:** [30, 37]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-2, P-34

### G-02
- **Text (verbatim):** "The calculated α exhibits contrasting responses to the two gate geometries: decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it [Fig. 4(a)]."
- **Location:** p. 4; Fig. 4a
- **Type:** model
- **Tier:** 2, a computed trend in a scaled-down geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, SM Fig. S5c
- **Depends on:** G-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-33, P-34

### G-03
- **Text (verbatim):** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α."
- **Location:** p. 4; Fig. 4b,c
- **Type:** model
- **Tier:** 2, a computed LDOS redistribution, qualitative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b-d
- **Depends on:** G-01, G-02
- **Supplementary material:** not needed
- **Checklist items:** P-34

### G-04
- **Text (verbatim):** "Increasing VBG reduces the calculated hex [Fig. S5(a)], opposite to the measured trend in δφ0 ."
- **Location:** SM p. 12; Fig. S5a
- **Type:** model
- **Tier:** 1, a computed trend, stated by the paper as opposite to experiment
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5a (97, 83, 79 µeV at the labelled points)
- **Depends on:** G-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-16, P-18

### G-05
- **Text (verbatim):** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response"
- **Location:** Abstract; p. 4; Fig. 3, 4a, S5c
- **Type:** comparison
- **Tier:** 2, a trend comparison between a model quantity and a measured quantity
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4a, S5c; Fig. S2 (device 2 opposite in plunger gate)
- **References cited for it:** [30, 33, 37]
- **Depends on:** E-01, E-02, G-02, G-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-33

### G-06
- **Text (verbatim):** "suggesting its central role in the electrostatic control of the anomalous Josephson phase"
- **Location:** Abstract; p. 4; SM p. 12
- **Type:** interpretation
- **Tier:** 3, asserts which microscopic quantity controls the effect, from trend agreement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 7; SM Fig. S5 (hex trend opposite)
- **References cited for it:** [14, 33]
- **Depends on:** G-05, G-07, G-08, E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-32, P-33

### G-07
- **Text (verbatim):** "Complementary Josephson calculations using an effective multichannel Rashba nanowire model show that the anomalous phase shift increases in magnitude with both spin–orbit coupling and nanowire width"
- **Location:** p. 4; End Matter C; Fig. 7c
- **Type:** model
- **Tier:** 1, a computed trend in a toy model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c; SM pp. 13-14
- **References cited for it:** [14]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-35

### G-08
- **Text (verbatim):** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift."
- **Location:** End Matter C, p. 7
- **Type:** model
- **Tier:** 1, a symmetry condition within the model, standard in the literature
- **Headline:** no
- **Evidence offered in the paper:** End Matter C (parameters B = (0.1, 0.1, 0) meV)
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-32, P-35

### G-09
- **Text (verbatim):** "Setting µS = µN reduces φ0 from approximately −0.12 π to −0.02 π. The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link"
- **Location:** End Matter C, p. 7-8
- **Type:** model
- **Tier:** 1, a computed sensitivity in a toy model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b; text on p. 7-8
- **Depends on:** G-07
- **Supplementary material:** not needed
- **Checklist items:** P-35


## Group H: Novelty and significance

### H-01
- **Text (verbatim):** "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions."
- **Location:** p. 1; conclusions
- **Type:** significance
- **Tier:** 2, a novelty claim resting on the identification and continuity claims
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c; Fig. S2a
- **References cited for it:** [20, 41]
- **Depends on:** C-02, C-04, C-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-14

### H-02
- **Text (verbatim):** "Together, these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases."
- **Location:** p. 1 and p. 4
- **Type:** significance
- **Tier:** 2, a platform-level conclusion from two devices
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 5; SM Fig. S2
- **Depends on:** D-04, E-01, E-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-13, P-14, P-20


## Group I: Claims imported from the literature

### I-01
- **Text (verbatim):** "Such behavior has been observed in semiconductor quantum dots, topological insulators, and semiconductor–superconductor heterostructures [17–21]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, standard background
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [17-21]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### I-02
- **Text (verbatim):** "Experiments have demonstrated spin-split superconducting states at zero applied magnetic field [39, 40], magnetic-domain-dependent superconductivity, including 0–π switching [41–43], and field-free Josephson diode behavior [44]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, standard background from the group's earlier work
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [39-44]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### I-03
- **Text (verbatim):** "Microscopically, transverse Rashba spin–orbit coupling mixes spin-polarized subbands, making the Fermi velocity spin-dependent. An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 2, the mechanism that the central-role claim relies on
- **Headline:** no
- **Evidence offered in the paper:** asserted with citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-32

### I-04
- **Text (verbatim):** "Orbital effects arising from stray magnetic fields may also contribute to the phase shift [35, 48]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, hedged background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted with citations
- **References cited for it:** [35, 48]
- **Supplementary material:** not needed
- **Checklist items:** P-27

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report phase-sensitive measurements of Josephson junctions…" | A-01, A-02, A-03 |
| Abstract 2: "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift…" | C-01, C-02, C-04, C-06 |
| Abstract 3: "A remanent phase bias persists at zero applied field…" | C-03, D-01, D-02 |
| Abstract 4: "Electrostatic gating strongly modifies the magnitude of the phase response…" | E-01, E-02, E-03, E-04, E-05 |
| Abstract 5: "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows…" | G-01, G-02, G-03, G-05 |
| Abstract 5 (end): "…suggesting its central role in the electrostatic control…" | G-06 |
| Conclusions 1: "In conclusion, we demonstrate a continuously evolving anomalous Josephson phase…" | C-02, C-04, C-05, H-01 |
| Conclusions 2: "The phase response is hysteretic under axial magnetic-field sweeps and retains a programmable remanent bias…" | C-03, D-01, D-02, D-03, D-04 |
| Conclusions 3: "Electrostatic gating strongly modifies the phase excursion, revealing its sensitivity…" | E-01, E-02, E-03, E-04 |
| Conclusions 4: "The independent observation of a field-free Josephson diode effect…" | F-01, F-02, F-04, F-05 |
| Conclusions 5: "Self-consistent electrostatic simulations reveal a correspondence…supported by complementary Josephson calculations." | G-05, G-06, G-07, G-08, G-09 |
| Conclusions 6: "Together, these results establish ferromagnetic hybrid nanowires as a platform…" | H-02 |
| Intro: "Here, we go beyond discrete 0–π switching…" | H-01 |
| Intro: "Such behavior has been observed in semiconductor quantum dots…" ; "Experiments have demonstrated spin-split superconducting states…" | I-01, I-02 |
| p. 2: "exhibits a superconducting window…" ; "Within this window, hysteretic finite-resistance features…" ; "yielding a superconducting gap…" ; "The reduced superconducting gap…" | B-01, B-02, B-03, B-04, B-05 |
| p. 3: "Microscopically, transverse Rashba spin–orbit coupling mixes…" ; "Orbital effects arising from stray magnetic fields…" | I-03, I-04 |
| p. 3: "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked…" ; "Since the nonreciprocity is observed in the isolated target junction…" | F-03, F-02 |
| End Matter A: "The magnetic-field excursion thus acts as a write operation…" | D-04 |
| SM: Shell orientation / Device 2 / MAR / simulations paragraphs | A-04, B-03, B-05, C-06, E-05, E-06, G-04 |

Every abstract sentence and every concluding sentence maps to at least one claim.

## Reading list

Fixed for Phase 4 from Phase 1 and this registry: [14] (theory basis of G-06, I-03), [41] (C-05, H-01 novelty contrast), [44] (F-01, F-04, F-05, I-02, offset-correction method), [47] (F-02, F-05), plus the main outside supports for headline claims F-05 and G-06: [21], [46] (F-03), [33] and [30] (G-05, G-06 method basis), and [35] and [20] (D-04, I-04). [19] was opened to cross-check the technique but is not on the list. [37], [36], [43] are not read.
