# Phase 2: Claims registry

Groups: A samples and basic transport; B interferometer phase response and its magnetic history; C gate dependence; D diode effect; E simulations and mechanism; F novelty and significance.

## Group A: samples and basic transport

### A-01
- **Text (verbatim):** "The target wire consists of a hexagonal InAs core, with epitaxial EuS (2 nm, 2 facets) and Al (20 nm, 3 facets) shells, overlapping on one facet."
- **Location:** p. 1; Fig. 1a; SM p. 1 (Sample preparation)
- **Type:** method
- **Tier:** 1, a standard hybrid-nanowire architecture described by the authors' own earlier growth work
- **Headline:** no
- **Evidence offered in the paper:** growth description (SM p. 1); SEM only (Fig. 1a, S1); no cross-section image of this device
- **References cited for it:** none specific
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15, P-17

### A-02
- **Text (verbatim):** "Josephson junctions were defined by selectively removing approximately 100 nm of the Al shells, leaving the EuS intact in the target junction."
- **Location:** p. 1; Fig. S1b; SM p. 1
- **Type:** method
- **Tier:** 1, routine fabrication step
- **Headline:** no
- **Evidence offered in the paper:** SEM showing the etched region (Fig. S1b); process conditions "optimized to minimize the impact on the EuS layer" (SM p. 1)
- **References cited for it:** none
- **Depends on:** A-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-12

### A-03
- **Text (verbatim):** "exhibits a superconducting window extending approximately between µ0 H∥ = ±110 mT for both field-sweep directions"
- **Location:** p. 2; Fig. 1b,c
- **Type:** observation
- **Tier:** 1, a plain reading of a colour map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "The corresponding voltage positions are consistent with multiple Andreev reflections, yielding a superconducting gap ∆ ≈ 110 µeV near zero field, roughly half the bulk Al gap [45]."
- **Location:** p. 2; Fig. S3, S4 (SM pp. 2–3)
- **Type:** quantity
- **Tier:** 1, routine MAR analysis
- **Headline:** no
- **Evidence offered in the paper:** MAR peaks n = 2–5 fitted to 2Δ/(en), Δ = (110 ± 3) µeV (Fig. S3); tunnelling device peaks near ±120 µV (Fig. S4)
- **References cited for it:** [45] (the Supplement)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-16, P-34

### A-05
- **Text (verbatim):** "The reduced superconducting gap and hysteretic subgap structure highlight the influence of magnetic proximity on superconducting transport in the hybrid junction."
- **Location:** p. 2; Fig. 1b,c; Fig. S3
- **Type:** interpretation
- **Tier:** 2, attributes a reduced gap to a specific mechanism
- **Headline:** no
- **Evidence offered in the paper:** the reduced gap (110 µeV) and the hysteresis in Fig. 1b,c; no comparison with a nonmagnetic junction of the same Al thickness
- **References cited for it:** none
- **Depends on:** A-03, A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-14

## Group B: interferometer phase response and its magnetic history

### B-01
- **Text (verbatim):** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0"
- **Location:** p. 2; Fig. 2a,b
- **Type:** method
- **Tier:** 1, a standard fit, but its meaning rests on the current-phase relation being sinusoidal
- **Headline:** no
- **Evidence offered in the paper:** fitted curves overlaid in Fig. 2a,b; no residuals, no uncertainty procedure
- **References cited for it:** none
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-25, P-26

### B-02
- **Text (verbatim):** "Repeating these measurements at different axial magnetic fields reveals shifts of the interference pattern along the H⊥ axis"
- **Location:** p. 2; Fig. 2a,b
- **Type:** observation
- **Tier:** 1, a direct reading of two maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (40 mT) and 2b (−25 mT); H⊥ axis corrected for cross-talk (SM p. 1)
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** partly needed (the cross-talk correction); only two sentences supplied
- **Checklist items:** P-5, P-8, P-24

### B-03
- **Text (verbatim):** "the phase offset evolves continuously between opposite saturated values"
- **Location:** p. 2; Fig. 2c
- **Type:** observation
- **Tier:** 2, a new result whose shape depends on a correction and a phase-unwrapping choice
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, about 27 points per sweep branch at 5 mT spacing, no error bars; device 2 in Fig. S2a
- **References cited for it:** none
- **Depends on:** B-01, B-02
- **Supplementary material:** partly needed; available in part
- **Checklist items:** P-3, P-8, P-10, P-12, P-24

### B-04
- **Text (verbatim):** "The evolution is hysteretic, with distinct phase branches persisting at zero applied field, revealing a remanent phase bias."
- **Location:** p. 2; Fig. 2c; Fig. 5b; Fig. S2a
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, two branches; Fig. 5; device 2 (Fig. S2a)
- **References cited for it:** none
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-23, P-24, P-27

### B-05
- **Text (verbatim):** "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps."
- **Location:** Abstract (p. 1); Fig. 2c
- **Type:** interpretation
- **Tier:** 2, new result in an established framework (φ0 junctions)
- **Headline:** yes
- **Evidence offered in the paper:** the pattern shifts of Fig. 2, read as a phase of the target junction
- **References cited for it:** [12–16] for φ0 in general
- **Depends on:** B-03, B-04
- **Supplementary material:** partly needed
- **Checklist items:** P-6, P-7, P-23, P-25, P-27

### B-06
- **Text (verbatim):** "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]"
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 2, compares with earlier work by the same community
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c shape against the description of [41]
- **References cited for it:** [41]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### B-07
- **Text (verbatim):** "The phase difference evolves continuously with the magnitude of the field excursion"
- **Location:** End Matter, Appendix A; Fig. 5b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b, about 8 points, error bars shown; the points rise from 0 at about 5 mT to about 0.4π at 30 mT and then flatten
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-22

### B-08
- **Text (verbatim):** "consistent with a gradual reconfiguration of the EuS magnetization and the exchange field"
- **Location:** End Matter, Appendix A
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no magnetometry of the EuS in these devices
- **References cited for it:** none
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### B-09
- **Text (verbatim):** "The magnetic-field excursion thus acts as a write operation, setting a remanent phase bias that persists after removal of the external field. In this sense, the junction operates as a programmable Josephson phase battery."
- **Location:** End Matter, Appendix A; p. 2; p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b (phase difference between two remanent states after excursions up to 60 mT)
- **References cited for it:** [20] for the phase-battery term (p. 1)
- **Depends on:** B-04, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### B-10
- **Text (verbatim):** "Taking the difference removes the arbitrary common phase offset, allowing us to quantify the phase response without determining the absolute Josephson phase."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the definition of δφ0 and the argument itself
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-25

### B-11
- **Text (verbatim):** "Orbital effects arising from stray magnetic fields may also contribute to the phase shift [35, 48]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, a hedged statement taken from other work
- **Headline:** no
- **Evidence offered in the paper:** no estimate and no measurement; [35] and [48] are cited
- **References cited for it:** [35], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-27

## Group C: gate dependence

### C-01
- **Text (verbatim):** "The phase excursion is strongly suppressed, from δφ0 ≈ 2π at VBG = 10 V to ≲ π/2 at VBG = −7 V"
- **Location:** p. 2–3; Fig. 3a
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a, eight points with small error bars; insets of two I_SW maps; device 2 (Fig. S2b, two points)
- **References cited for it:** none
- **Depends on:** B-01, B-03
- **Supplementary material:** partly needed (cross-talk correction)
- **Checklist items:** P-3, P-4, P-10, P-21, P-24, P-26

### C-02
- **Text (verbatim):** "If we instead fix VBG to 10 V and decrease VPG , which predominantly tunes the target-wire leads from the side, we observe a weaker but systematic enhancement of the phase excursion"
- **Location:** p. 3; Fig. 3b
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, five points, y-axis from 2π to 2.4π; error bars about ±0.03–0.04π; device 2 shows the opposite sign (Fig. S2c)
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** partly needed
- **Checklist items:** P-3, P-17, P-19, P-20

### C-03
- **Text (verbatim):** "compensating with the target junction gate to maintain an approximately constant switching-current ratio ... and minimize changes in the interference response arising from junction asymmetry"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; ratio values are not shown
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-26

### C-04
- **Text (verbatim):** "Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire."
- **Location:** Abstract; p. 3; p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; Fig. 4 and the End Matter model (Fig. 7); the contrasting back-gate and plunger-gate responses
- **References cited for it:** [27–30] for gate-redistribution of states in the Introduction
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed
- **Checklist items:** P-7, P-11, P-12, P-33

### C-05
- **Text (verbatim):** "Thus, both devices exhibit electrostatic control of the anomalous phase, although their plunger-gate responses differ."
- **Location:** SM p. 2; Fig. S2
- **Type:** observation
- **Tier:** 1, as a statement of reproducibility
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a (phase branches) and S2b,c (two points each, guide lines, no error bars)
- **References cited for it:** none
- **Depends on:** C-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-12, P-19, P-20

### C-06
- **Text (verbatim):** "The contrasting plunger-gate responses can be understood in terms of the different orientation of the shell-covered facets relative to the gates, despite the nominally identical lithographic design."
- **Location:** SM p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a qualitative argument using an inferred orientation (Fig. S2a inset); no simulation of device 2
- **References cited for it:** none
- **Depends on:** C-05, E-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-7, P-31

## Group D: diode effect

### D-01
- **Text (verbatim):** "we observe nonreciprocal switching currents, yielding a superconducting diode efficiency of −21%"
- **Location:** p. 3; End Matter Appendix B; Fig. 6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6: I⁺ ≈ 5 nA, |I⁻| ≈ 8 nA, η = (−21 ± 2)% from histograms of repeated sweeps
- **References cited for it:** [44] for the offset-correction procedure
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-22, P-28

### D-02
- **Text (verbatim):** "it cannot arise from interference between two individually reciprocal junctions [47]"
- **Location:** p. 3
- **Type:** citation
- **Tier:** 2, applies a theorem from [47] to this device
- **Headline:** no
- **Evidence offered in the paper:** the reference junction is "depleted" during the measurement; no I_SW of the reference junction is given
- **References cited for it:** [47]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-29

### D-03
- **Text (verbatim):** "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking in the ferromagnetic hybrid junction."
- **Location:** p. 4 (conclusion); p. 3; End Matter Appendix B
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-01 and D-02
- **References cited for it:** [47]
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-29, P-30

### D-04
- **Text (verbatim):** "In spin–orbit-coupled Josephson junctions, such nonreciprocity is closely linked to anomalous phase shifts, with higher harmonics of the current–phase relation providing the additional ingredient required for the diode effect [21, 46]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, a statement taken from the cited works
- **Headline:** no
- **Evidence offered in the paper:** none beyond the citations
- **References cited for it:** [21], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-30

## Group E: simulations and mechanism

### E-01
- **Text (verbatim):** "The calculated α exhibits contrasting responses to the two gate geometries: decreasing the back-gate voltage suppresses α, whereas decreasing the plunger-gate voltage enhances it"
- **Location:** p. 4; Fig. 4a; Fig. S5c
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a colour map, α from 6 to 12 meV nm, three marked values (7.1, 8.5, 10.3 meV nm); Eq. (S1–S5)
- **References cited for it:** [30], [37] for the method; [33] for the Rashba formula
- **Depends on:** A-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-31, P-32

### E-02
- **Text (verbatim):** "Increasing the back-gate voltage shifts the states away from the Al shell and further into the semiconductor [Figs. 4(b) and 4(c)], where the reduced hybridization enhances the effective α."
- **Location:** p. 4; Fig. 4b–d
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** LDOS maps at three gate settings
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-31, P-32

### E-03
- **Text (verbatim):** "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response"
- **Location:** Abstract; p. 4; Fig. 3, Fig. 4a, Fig. S5
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the signs of the gate trends only: VBG down gives α down and δφ0 down; VPG down gives α up and δφ0 up (device 1); simulated and measured voltage scales do not match
- **References cited for it:** none
- **Depends on:** C-01, C-02, E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-16, P-31, P-33

### E-04
- **Text (verbatim):** "the calculated gate dependences of α and their correspondence with the measured trends in δφ0 suggest that electrostatically controlled spin–orbit coupling plays a central role in the anomalous Josephson phase response."
- **Location:** p. 4; abstract; SM p. 4
- **Type:** interpretation
- **Tier:** 2, a causal attribution that needs alternatives excluded; written as "suggest"
- **Headline:** yes
- **Evidence offered in the paper:** E-03 and E-05; the exchange field h_ex is stated to trend the opposite way (SM p. 4); no calculation of φ0 on the simulated cross-section
- **References cited for it:** [14]
- **Depends on:** E-03, E-05, E-06, B-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-32, P-33

### E-05
- **Text (verbatim):** "the anomalous phase shift increases in magnitude with both spin–orbit coupling and nanowire width"
- **Location:** p. 4; End Matter Appendix C; Fig. 7c
- **Type:** model
- **Tier:** 1, a trend from a standard model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c, |φ0|/π from about 10⁻⁴ to 0.1 for α = 5–25 meV nm and W = 20–100 nm
- **References cited for it:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-16, P-32

### E-06
- **Text (verbatim):** "In this model, a finite exchange-field component along y, parallel to the effective Rashba field associated with longitudinal motion, is required to generate an anomalous phase shift."
- **Location:** End Matter Appendix C, p. 7
- **Type:** model
- **Tier:** 1, a stated condition of the model
- **Headline:** no
- **Evidence offered in the paper:** the model, with B = (0.1, 0.1, 0) meV; the simulation Hamiltonian (S1) has the exchange along x only
- **References cited for it:** none
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-32

### E-07
- **Text (verbatim):** "Such a component could arise from local noncollinearity of the EuS magnetization [43, 44]."
- **Location:** End Matter Appendix C, p. 7
- **Type:** citation
- **Tier:** 2, supplies the missing ingredient by citation
- **Headline:** no
- **Evidence offered in the paper:** none beyond the citations
- **References cited for it:** [43], [44]
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-32

### E-08
- **Text (verbatim):** "The anomalous phase is therefore sensitive to the electronic structure of the superconducting leads, not only to that of the weak link, consistent with the gate-tuned lead simulations in Fig. 4."
- **Location:** End Matter, p. 8
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** one pair of values: φ0 = −0.12π for µS = 10 meV, µN = 2 meV; −0.02π for µS = µN
- **References cited for it:** none
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-31, P-32, P-33

### E-09
- **Text (verbatim):** "An exchange-field component along the spin–orbit axis then produces an electron–hole phase imbalance and hence an anomalous Josephson phase [14]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the citation
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-32

### E-10
- **Text (verbatim):** "The simulated geometry is scaled down for numerical efficiency, and the calculated gate-voltage scales are not intended to match experiment quantitatively."
- **Location:** p. 4; SM pp. 4–5; Table I
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table I (InAs 80 nm, Al 10 nm, EuS 4 nm against 100, 20 and 2 nm)
- **References cited for it:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15, P-31

## Group F: novelty and significance

### F-01
- **Text (verbatim):** "Here, we go beyond discrete 0–π switching by demonstrating a continuously evolving anomalous Josephson phase in spin–orbit-coupled ferromagnetic hybrid nanowire junctions."
- **Location:** p. 1; p. 4
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** B-03, B-04, B-05; the spin–orbit coupling is not measured
- **References cited for it:** [41–43]
- **Depends on:** B-03, B-05, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### F-02
- **Text (verbatim):** "Together, these results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases."
- **Location:** p. 1; p. 4
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** B-09, C-01, C-05
- **References cited for it:** none
- **Depends on:** B-09, C-01, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-19

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report phase-sensitive measurements of Josephson junctions…" | A-01, A-02, B-01 |
| Abstract 2: "Using a superconducting interferometer, we observe…" | B-02, B-03, B-04, B-05 |
| Abstract 3: "A remanent phase bias persists at zero applied field…" | B-04, B-07, B-09 |
| Abstract 4: "Electrostatic gating strongly modifies…" | C-01, C-02, C-04, C-05 |
| Abstract 5: "Self-consistent electrostatic simulations show…" | E-01, E-03, E-04 |
| p. 1 intro, last paragraph: "Here, we go beyond discrete 0–π switching…" | F-01, B-05 |
| p. 1: "Using a superconducting interferometer with a nonmagnetic reference junction…" | B-04, B-09, B-01 |
| p. 1: "Together, these results establish…" and p. 4 final sentence | F-02 |
| p. 3: "To further investigate the origin…" (diode paragraph) | D-01, D-02, D-04 |
| p. 3: "Orbital effects arising from stray magnetic fields…" | B-11 |
| p. 4: "In conclusion, we demonstrate a continuously evolving…" | F-01, B-03, B-05 |
| p. 4: "The phase response is hysteretic under axial…" | B-04, B-09 |
| p. 4: "Electrostatic gating strongly modifies the phase excursion…" | C-01, C-04 |
| p. 4: "The independent observation of a field-free Josephson diode effect…" | D-01, D-02, D-03 |
| p. 4: "Self-consistent electrostatic simulations reveal a correspondence…" | E-03, E-05, E-08 |
| p. 2: "exhibits a superconducting window…", Δ ≈ 110 µeV, "reduced superconducting gap" | A-03, A-04, A-05 |

## Reading list for Phase 4

High priority from Phase 1: [14] Yokoyama (E-09, E-04), [21] Reinhardt (D-04, B-05 method), [41] Razmadze (B-06, F-01), [43] Nandi and [44] Telkamp (E-07, D-01), [46] Maiani (D-04), [47] Seoane Souto (D-02, D-03). Added because a Major verdict may rest on them: [35] Liu (B-11, B-05 stray-field alternative) and [37] Escribano (E-01 method). Not on the list: [20], [19], [42], [48] (medium or low; read only if a verdict turns on them).
