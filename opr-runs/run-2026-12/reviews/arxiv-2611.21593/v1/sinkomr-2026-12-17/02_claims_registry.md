# Phase 2: Claims registry

37 claims in six groups (A to F). Quotes are verbatim from `paper.pdf`; ellipses mark trimmed text. Headline claims are those the title, abstract and conclusion depend on. Extraction page numbers are PDF pages; SM pages are the Supplemental Material's own.


## Group A: Device, junction and baseline transport

### A-01
- **Text (verbatim):** "The target wire consists of a hexagonal InAs core, with epitaxial EuS (2 nm, 2 facets) and Al (20 nm, 3 facets) shells, overlapping on one facet."
- **Location:** Main text p. 1; SM p. 1
- **Type:** method
- **Tier:** 1, standard growth description of the authors' platform
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) schematic; SM Sample preparation and Fig. S1 (SEM of the wire after etching)
- **References cited for it:** [35]
- **Supplementary material:** partly needed; available (SM p. 1)
- **Checklist items:** P-2, P-5

### A-02
- **Text (verbatim):** "exhibits a superconducting window extending approximately between µ0 H∥ = ±110 mT for both field-sweep directions"
- **Location:** Main text p. 2; Figs. 1(b,c)
- **Type:** observation
- **Tier:** 1, direct reading of a transport map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,c)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "Within this window, hysteretic finite-resistance features appear above the switching current, ISW , exhibiting abrupt changes near µ0 H∥ = ±25 mT."
- **Location:** Main text p. 2; Figs. 1(b,c)
- **Type:** observation
- **Tier:** 1, direct reading of a transport map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,c)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "The corresponding voltage positions are consistent with multiple Andreev reflections, yielding a superconducting gap ∆ ≈ 110 µeV near zero field, roughly half the bulk Al gap"
- **Location:** Main text p. 2; SM Fig. S3, S4
- **Type:** quantity
- **Tier:** 1, standard MAR analysis, value modest
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S3 (peaks n = 2 to 5, fit Delta = 110 +- 3 ueV); SM Fig. S4 (tunnelling peaks near +-120 ueV)
- **References cited for it:** [SM 1-3]
- **Depends on:** A-02
- **Supplementary material:** fully needed for the analysis; available (SM pp. 2-3)
- **Checklist items:** P-3, P-15, P-17, P-30

### A-05
- **Text (verbatim):** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction."
- **Location:** Main text p. 2
- **Type:** interpretation
- **Tier:** 2, attribution of a reduced gap to EuS exchange
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b,c); SM Fig. S3; no nonmagnetic comparison gap shown
- **References cited for it:** [35], [36], [39], [40]
- **Depends on:** A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-15


## Group B: Interferometric phase shift versus axial field, remanence and programming

### B-01
- **Text (verbatim):** "we open the reference junction, … to an asymmetric regime, … such that the flux-dependent modulation is predominantly sensitive to the target junction."
- **Location:** Main text p. 2
- **Type:** method
- **Tier:** 1, standard asymmetric-SQUID technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b) modulation depth; I_SW^R and I_SW^T with reference open not shown
- **References cited for it:** [41], [21]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### B-02
- **Text (verbatim):** "Applying a perpendicular magnetic field produces periodic oscillations of the switching current, with a period µ0 δH⊥ ≈ 460 µT, corresponding to one superconducting flux quantum through the interferometer loop."
- **Location:** Main text p. 2; Fig. 2(a,b)
- **Type:** quantity
- **Tier:** 1, standard flux periodicity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b); loop area implied 4.5 um^2 against Fig. 1(a)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-03
- **Text (verbatim):** "Repeating these measurements at different axial magnetic fields reveals shifts of the interference pattern along the H⊥ axis"
- **Location:** Main text p. 2; Fig. 2(a,b)
- **Type:** observation
- **Tier:** 1, direct reading of two maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b) at 40 mT and -25 mT
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-19, P-24

### B-04
- **Text (verbatim):** "the phase offset evolves continuously between opposite saturated values [Fig. 2(c)], in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]."
- **Location:** Main text p. 2 (the sentence begins "As the axial field is reversed,"); Fig. 2(c)
- **Type:** observation
- **Tier:** 2, new result within the authors' framework; compared with ref. [41]
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c), about 40 points per branch; fit of each map to a sinusoid
- **References cited for it:** [41]
- **Depends on:** B-03
- **Supplementary material:** partly needed (device 2, SM Fig. S2(a)); available
- **Checklist items:** P-6, P-9, P-18, P-24, P-25, P-26, P-27

### B-05
- **Text (verbatim):** "A remanent phase bias persists at zero applied field and depends on magnetic history."
- **Location:** Abstract; main text p. 2; Fig. 2(c); Fig. 5
- **Type:** observation
- **Tier:** 2, new result within the framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c) (branches separated at H = 0); Fig. 5 (End Matter A)
- **Depends on:** B-04
- **Supplementary material:** partly needed (device 2); available
- **Checklist items:** P-6, P-24, P-27

### B-06
- **Text (verbatim):** "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps."
- **Location:** Abstract; Fig. 2(c)
- **Type:** interpretation
- **Tier:** 2, identification of the pattern shift as an anomalous phase of the target junction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a-c); fit procedure p. 2; SM p. 2 (tilt correction); gate dependence Fig. 3
- **References cited for it:** [41], [21], [19]
- **Depends on:** B-03, B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-5, P-8, P-24, P-25, P-26, P-27, P-31

### B-07
- **Text (verbatim):** "Taking the difference removes the arbitrary common phase offset, allowing us to quantify the phase response without determining the absolute Josephson phase."
- **Location:** Main text p. 2
- **Type:** method
- **Tier:** 1, differencing removes a common offset
- **Headline:** no
- **Evidence offered in the paper:** definition dphi_0 = phi_0(-40 mT) - phi_0(40 mT); Fig. 2(c) shows +-40 mT are only approximately saturated
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### B-08
- **Text (verbatim):** "The phase difference evolves continuously with the magnitude of the field excursion, µ0 HD [Fig. 5(b)], consistent with a gradual reconfiguration of the EuS magnetization and the exchange field"
- **Location:** End Matter A, p. 6; Fig. 5(b)
- **Type:** observation
- **Tier:** 2, new result with an interpretive tail
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,b): about 9 points, error bars about 0.03 pi
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-16, P-23

### B-09
- **Text (verbatim):** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery"
- **Location:** Main text p. 2; End Matter A; Conclusion p. 4
- **Type:** significance
- **Tier:** 2, functional claim about a device operation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; no retention or cycling data
- **References cited for it:** [20]
- **Depends on:** B-05, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20


## Group C: Electrostatic control of the phase excursion

### C-01
- **Text (verbatim):** "We repeat the interferometer measurements at different gate voltages, compensating with the target junction gate to maintain an approximately … constant switching-current ratio"
- **Location:** Main text p. 2
- **Type:** method
- **Tier:** 1, standard compensation procedure
- **Headline:** no
- **Evidence offered in the paper:** none shown for the ratio; Fig. 3 insets show I_SW maps
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16, P-19

### C-02
- **Text (verbatim):** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V [Fig. 3(a)]."
- **Location:** Main text p. 2; Fig. 3(a)
- **Type:** observation
- **Tier:** 2, new result within the framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a): 8 gate points, error bars
- **Depends on:** B-06, C-01
- **Supplementary material:** partly needed (device 2, Fig. S2(b)); available
- **Checklist items:** P-3, P-4, P-6, P-11, P-20, P-23

### C-03
- **Text (verbatim):** "δφ0 ≈ 2π at VBG = 10 V"
- **Location:** Main text p. 2; Fig. 3(a); compare Fig. 2(c)
- **Type:** quantity
- **Tier:** 1, value read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a) (about 2.15 pi); Fig. 2(c) (about 2.5 to 2.6 pi read at the same stated gates)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### C-04
- **Text (verbatim):** "If we instead fix VBG to 10 V and decrease VPG , which predominantly tunes the target-wire leads from the side, we observe a weaker but systematic enhancement of the phase excursion [Fig. 3(b)]."
- **Location:** Main text p. 3; Fig. 3(b)
- **Type:** observation
- **Tier:** 2, new result within the framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b): 5 points, error bars about 0.03 to 0.07 pi, total change about 0.2 pi
- **Depends on:** C-02
- **Supplementary material:** partly needed (device 2, Fig. S2(c)); available
- **Checklist items:** P-3, P-20, P-21, P-23

### C-05
- **Text (verbatim):** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire."
- **Location:** Abstract; main text p. 3; Conclusion
- **Type:** interpretation
- **Tier:** 2, inference from two gate geometries
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a,b); SM Fig. S2; Fig. 4
- **References cited for it:** [27]-[30]
- **Depends on:** C-02, C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13, P-14

### C-06
- **Text (verbatim):** "Device 2 exhibits a continuous, hysteretic evolution of φ0 under axial magnetic-field sweeps [Fig. S2(a)]."
- **Location:** SM p. 2; Fig. S2(a)
- **Type:** observation
- **Tier:** 2, replication
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S2(a)
- **Depends on:** B-04
- **Supplementary material:** fully needed; available (SM p. 2)
- **Checklist items:** P-20

### C-07
- **Text (verbatim):** "Thus, both devices exhibit electrostatic control of the anomalous phase, although their plunger-gate responses differ."
- **Location:** SM p. 2; Fig. S2(b,c)
- **Type:** observation
- **Tier:** 2, replication of a gate trend
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S2(b,c): two points per panel, no error bars
- **Depends on:** C-02, C-04, C-06
- **Supplementary material:** fully needed; available (SM p. 2)
- **Checklist items:** P-3, P-20, P-21

### C-08
- **Text (verbatim):** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the … facets relative to the gates, despite the nominally identical lithographic design."
- **Location:** SM p. 2
- **Type:** interpretation
- **Tier:** 2, post hoc explanation
- **Headline:** no
- **Evidence offered in the paper:** inset of Fig. S2(a); qualitative argument; no simulation for device 2
- **Depends on:** C-07, E-01
- **Supplementary material:** fully needed; available (SM p. 2)
- **Checklist items:** P-8, P-32


## Group D: Josephson diode effect

### D-01
- **Text (verbatim):** "At zero applied magnetic field, we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of −21%"
- **Location:** Main text p. 3; End Matter B; Fig. 6
- **Type:** quantity
- **Tier:** 2, field-free diode effect in a single junction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a,b); eta = (-21 +- 2)%
- **References cited for it:** [44]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-17, P-28

### D-02
- **Text (verbatim):** "Since the nonreciprocity is observed in the isolated target junction, it cannot arise from interference between two individually reciprocal junctions [47], providing independent evidence … for intrinsic symmetry breaking."
- **Location:** Main text p. 3; End Matter B; Conclusion
- **Type:** interpretation
- **Tier:** 2, inference of symmetry breaking from a diode effect
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6; reference junction depleted; no control
- **References cited for it:** [47], [44]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-28, P-29

### D-03
- **Text (verbatim):** "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]."
- **Location:** Main text p. 3
- **Type:** citation
- **Tier:** 1, statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** by citation only
- **References cited for it:** [21], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-25


## Group E: Simulations and mechanism

### E-01
- **Text (verbatim):** "Combining the visible morphology with the known facet coverage during growth, we infer the cross-sectional orientation of the target wire relative to the back and plunger gates"
- **Location:** SM p. 2; Fig. S1
- **Type:** method
- **Tier:** 1, inference from SEM images
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1(a,b) and its inset; no uncertainty on the orientation
- **Supplementary material:** fully needed; available (SM pp. 1-2)
- **Checklist items:** P-3, P-32

### E-02
- **Text (verbatim):** "The calculated α exhibits contrasting responses to the two gate geometries: decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it [Fig. 4(a)]."
- **Location:** Main text p. 4; Fig. 4(a); SM Fig. S5(c)
- **Type:** model
- **Tier:** 1, direct reading of a simulation map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a), SM Fig. S5(c)
- **References cited for it:** [30], [33], [37]
- **Depends on:** E-01
- **Supplementary material:** fully needed (parameters); available (SM pp. 3-5)
- **Checklist items:** P-3, P-32

### E-03
- **Text (verbatim):** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α. Conversely, decreasing the plunger-gate voltage concentrates the states near the corner where InAs, EuS, and Al meet"
- **Location:** Main text p. 4; Fig. 4(b-d)
- **Type:** model
- **Tier:** 2, explanation of a simulated trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b-d) LDOS maps; Eq. S3
- **References cited for it:** [33]
- **Depends on:** E-02
- **Supplementary material:** fully needed (parameters); available
- **Checklist items:** P-8, P-32

### E-04
- **Text (verbatim):** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response, suggesting its central role in the electrostatic control of the anomalous Josephson phase."
- **Location:** Abstract; main text pp. 1, 4; SM p. 5
- **Type:** interpretation
- **Tier:** 2, causal attribution within the framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4 side by side; SM Fig. S5; SM Fig. S2; Fig. 7
- **References cited for it:** [14], [19], [31]-[33]
- **Depends on:** C-02, C-04, E-02, E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-13, P-14, P-31, P-32

### E-05
- **Text (verbatim):** "Complementary Josephson calculations using an effective multichannel Rashba nanowire model show that the anomalous phase shift increases in magnitude with both spin–orbit coupling and nanowire width"
- **Location:** Main text p. 4; Fig. 7(c)
- **Type:** model
- **Tier:** 1, direct reading of a calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c); SM p. 5
- **References cited for it:** [14]
- **Supplementary material:** partly needed; available (SM p. 5)
- **Checklist items:** P-3, P-31

### E-06
- **Text (verbatim):** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift. Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]."
- **Location:** End Matter C, p. 7
- **Type:** model
- **Tier:** 2, model statement plus a cited possibility
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 calculation; no calculation with the exchange field along the wire axis shown
- **References cited for it:** [14], [43], [44]
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-31

### E-07
- **Text (verbatim):** "Setting µS = µN reduces φ0 from approximately −0.12 π to −0.02 π. The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link"
- **Location:** End Matter C, pp. 7-8
- **Type:** model
- **Tier:** 1, direct result of a calculation
- **Headline:** no
- **Evidence offered in the paper:** text values; not plotted
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-31

### E-08
- **Text (verbatim):** "An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]."
- **Location:** Main text p. 3
- **Type:** citation
- **Tier:** 1, statement taken from ref. [14]
- **Headline:** no
- **Evidence offered in the paper:** by citation only
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-31


## Group F: Literature context and significance

### F-01
- **Text (verbatim):** "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions."
- **Location:** Main text p. 1
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 5
- **References cited for it:** [41], [20], [19]
- **Depends on:** B-04, B-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "Together, these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases."
- **Location:** Main text pp. 1, 4
- **Type:** significance
- **Tier:** 2, generality and utility claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 5; SM Fig. S2
- **References cited for it:** [20]
- **Depends on:** B-05, B-09, C-02, C-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-14, P-20

### F-03
- **Text (verbatim):** "Experiments have demonstrated spin-split superconducting states at zero applied magnetic field [39, 40], magnetic-domain-dependent superconductivity, including 0–π switching [41–43], and field-free Josephson diode behavior [44]."
- **Location:** Main text p. 1
- **Type:** citation
- **Tier:** 1, statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** by citation only
- **References cited for it:** [39]-[44]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "Orbital effects arising from stray magnetic fields may also contribute to the phase shift [35, 48]."
- **Location:** Main text p. 3
- **Type:** citation
- **Tier:** 1, statement taken from other works
- **Headline:** no
- **Evidence offered in the paper:** by citation only; not tested in the paper
- **References cited for it:** [35], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report phase-sensitive measurements of Josephson junctions formed in InAs nanowires..." | A-01, B-01, B-06 |
| Abstract 2: "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift..." | B-03, B-04, B-06 |
| Abstract 3: "A remanent phase bias persists at zero applied field..." | B-05, B-08 |
| Abstract 4: "Electrostatic gating strongly modifies the magnitude of the phase response..." | C-02, C-05, C-06, C-07 |
| Abstract 5: "Self-consistent electrostatic simulations show that the effective Rashba spin-orbit coupling follows..." | E-02, E-03, E-04 |
| Intro, p. 1: "Experiments have demonstrated spin-split superconducting states..." | F-03 |
| Intro, p. 1: "Here, we go beyond discrete 0-pi switching by demonstrating a continuously evolving anomalous Josephson phase..." | F-01, B-04, B-06 |
| Intro, p. 1: "We further observe a pronounced gate dependence of the anomalous phase shift..." | C-02, C-04, C-05 |
| Intro, p. 1: "Self-consistent electrostatic simulations reveal that the effective Rashba spin-orbit coupling follows the same gate-dependent trends..." | E-02, E-04 |
| Intro, p. 1: "Together, these results establish ferromagnetic hybrid nanowires as a platform..." | F-02 |
| Results p. 1: device description ("The target wire consists of a hexagonal InAs core...") | A-01 |
| Results p. 2: superconducting window, hysteretic features, gap ("We first characterize the magnetic-field response...") | A-02, A-03, A-04, A-05 |
| Results p. 2: asymmetric regime, flux period, pattern shifts ("To probe the anomalous phase shift...") | B-01, B-02, B-03 |
| Results p. 2: continuous evolution, hysteresis, remanence, programming ("As the axial field is reversed...") | B-04, B-05, B-09 |
| Results p. 2: gate protocol and definition of dphi_0 ("Having established the magnetic-history dependence...") | C-01, B-07 |
| Results pp. 2-3: back-gate and plunger-gate dependence ("Starting from the configuration used in Fig. 2...") | C-02, C-03, C-04 |
| Results p. 3: diode effect and independence from interference ("To further investigate the origin...") | D-01, D-02, D-03 |
| Results p. 3: "The contrasting responses to back-gate and plunger-gate tuning (Fig. 3) suggest..." | C-05 |
| Results p. 3: "Microscopically, transverse Rashba spin-orbit coupling mixes spin-polarized subbands..." | E-08 |
| Results p. 3: "Orbital effects arising from stray magnetic fields may also contribute..." | F-04 |
| Results pp. 3-4: simulation method and calculated alpha ("The simulations solve the coupled Schrodinger-Poisson equations...") | E-01, E-02 |
| Results p. 4: spatial distribution explanation ("To understand these trends...") | E-03 |
| Results p. 4: "Complementary Josephson calculations... Together, the calculated gate dependences of alpha..." | E-05, E-04 |
| Conclusion, p. 4, 1: "In conclusion, we demonstrate a continuously evolving anomalous Josephson phase..." | B-04, B-06, F-01 |
| Conclusion 2: "The phase response is hysteretic under axial magnetic-field sweeps and retains a programmable remanent bias..." | B-04, B-05, B-08, B-09 |
| Conclusion 3: "Electrostatic gating strongly modifies the phase excursion..." | C-02, C-05 |
| Conclusion 4: "The independent observation of a field-free Josephson diode effect provides additional evidence..." | D-01, D-02 |
| Conclusion 5: "Self-consistent electrostatic simulations reveal a correspondence..., supported by complementary Josephson calculations." | E-04, E-05, E-07 |
| Conclusion 6: "Together, these results establish ferromagnetic hybrid nanowires as a platform..." | F-02 |
| End Matter A: programmable remanent phase bias ("To investigate the magnetic programmability...") | B-08, B-09 |
| End Matter B: diode measurement and efficiency ("To characterize the nonreciprocal supercurrent response...") | D-01, D-02 |
| End Matter C: model assumptions and results ("To investigate the dependence of the anomalous Josephson phase...") | E-05, E-06, E-07 |
| SM: shell orientation ("We infer the orientation of the Al and EuS shells...") | E-01 |
| SM: device 2 ("To assess the reproducibility of the anomalous phase response...") | C-06, C-07, C-08 |
| SM: subgap transport and spectroscopy | A-04 |
| SM: self-consistent simulations ("The calculated gate dependences of h_ex, Delta, and alpha are presented in Fig. S5...") | E-04 |

All abstract and conclusion sentences map to at least one claim; none is uncovered.

## Reading list for Phase 4

High priority in Phase 1: [14] (theory basis, E-08, E-04, E-06), [41] (B-04, F-01, F-03), [44] (D-01, E-06, F-03), [47] (D-02), [21] (D-03, B-01). Main outside support for headline or tier-2 claims that rest on citation: [46] (D-03), [43] (E-06, F-03). Opened at abstract level as the benchmarks for novelty and electrostatic claims: [19] (B-06, E-04, F-01), [20] (B-09, F-01, F-02), [35] and [48] (F-04), [39] and [40] (F-03). Full text of [14], [21], [41], [43], [44], [46], [47] is read in Phase 4; [19], [20], [35], [39], [40], [48] reach abstract level only (their verdicts will say so).
