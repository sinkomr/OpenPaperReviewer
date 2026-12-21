# Phase 2: Claims registry

Paper: "Two-dimensional Thyristor", arXiv:2611.30748v1. Abstract sentences are numbered as printed in the PDF (eight sentences); the abstract is quoted in full in `00_extraction.md`. The supplementary files the paper mentions were not available, so every "not available" below refers to them.

## Group A: Material, junctions and device building blocks

### A-01
- **Text (verbatim):** "The bilayer multijunction LHSs were directly grown by chemical vapor deposition (CVD) strategy on CMOS-compatible Si/SiO2 substrates, exhibiting alternative MoSe2 and WSe2 lateral domains (Fig. 1a)."
- **Location:** p. 3; Fig. 1a; Methods p. 11
- **Type:** method
- **Tier:** 1, an established growth route applied to a new layer number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a; Methods
- **References cited for it:** [33]
- **Supplementary material:** partly needed (Raman, PL and thickness data are not in the main text); not available
- **Checklist items:** P-2, P-16

### A-02
- **Text (verbatim):** "… confirms the formation of a sharp 1D lateral interface between MoSe2 and WSe2 domains, with clear Z-contrast distinguishing the darker MoSe2 and brighter WSe2 regions arising from their atomic number difference."
- **Location:** p. 3; Fig. 1b
- **Type:** observation
- **Tier:** 1, standard imaging of a lateral interface
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### A-03
- **Text (verbatim):** "The diffraction pattern of the selected area (Fig. 1b inset) displays well-defined diffraction spots, validating lattice coherence and high crystallinity across the heterojunction …"
- **Location:** p. 3; Fig. 1b inset
- **Type:** observation
- **Tier:** 1, routine structural characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b inset
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "… across an active-material thickness of ~1.2 nm …"
- **Location:** Abstract 4 (PDF only); p. 2 "1.2nm channel"; p. 9 "sub-nm regime"
- **Type:** quantity
- **Tier:** 1, a routine thickness value
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-16

### A-05
- **Text (verbatim):** "This built-in potential was confirmed by Kelvin probe force microscopy, which revealed a surface potential difference of ~ 70mV between MoSe2 and WSe2."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, routine surface-potential measurement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no KPFM data in the main text)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-5

### A-06
- **Text (verbatim):** "From the KPFM measurement, the depletion region width at J2 is estimated to be ~ 1µm."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2, a derived length that the critical field rests on
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no KPFM data in the main text)
- **Depends on:** A-05
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-5, P-29

### A-07
- **Text (verbatim):** "The transfer characteristics (Ids-Vgs) for the MoSe2 domain with Ni/Au contact in FET configuration exhibited n-type characteristics, while WSe2 with Pd/Au contacts demonstrated p-type behavior."
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, routine transistor characterisation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no transfer curves in the main text)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-10

### A-08
- **Text (verbatim):** "The FETs achieved an Ion/Ioff ratio of … confirming the electronic grade quality of the semiconducting domains."
- **Location:** p. 3 (the ratio is printed as 10 to the power 6)
- **Type:** quantity
- **Tier:** 1, routine transistor figure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-07
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-10

### A-09
- **Text (verbatim):** "The transfer characteristics across the MoSe2-WSe2 junction show rectification behavior, confirming the formation of the p-n junction diode."
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, routine diode characterisation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [33]
- **Depends on:** A-07
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-10

### A-10
- **Text (verbatim):** "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts."
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 2, a comparison across device types with no data shown
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-6, P-20

## Group B: Open-gate switching and the headline quantities

### B-01
- **Text (verbatim):** "… this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, …"
- **Location:** Abstract 3; p. 4; Fig. 1d
- **Type:** observation
- **Tier:** 2, a new device characteristic within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d; also Fig. 1g, 2a, 3a, 4b
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-18

### B-02
- **Text (verbatim):** "The device exhibits a forward-blocking voltage of ~183 V …"
- **Location:** Abstract 4; p. 4; Fig. 1d
- **Type:** quantity
- **Tier:** 2, a new device value; large for a bilayer channel
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d (one trace); Fig. 2d for the spread
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-20, P-22

### B-03
- **Text (verbatim):** "… a sharp forward-voltage drop of 175 V …"
- **Location:** Abstract 5; p. 4; Fig. 1d
- **Type:** quantity
- **Tier:** 2, follows from the same trace as B-02
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### B-04
- **Text (verbatim):** "Such 2D LHS-based thyristors show VBO=183V and ΔV=175V under open-gate conditions."
- **Location:** Conclusion, p. 10
- **Type:** quantity
- **Tier:** 2, generalises one device to the device type
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d; Fig. 2d
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16, P-22

### B-05
- **Text (verbatim):** "The critical electric field (ECritical=VBO/WDepletion) is estimated to be ~ 1MV/cm (WDepletion: space charge region J2) for the device at CG=0V."
- **Location:** p. 5; Abstract 4
- **Type:** quantity
- **Tier:** 2, a derived figure of merit
- **Headline:** no: it is a figure derived from B-02 and A-06 on which no other statement in the paper depends; the abstract depends on the device and its 183 V, not on this quotient
- **Evidence offered in the paper:** unnumbered relation on p. 5; no figure
- **Depends on:** B-02, A-06
- **Supplementary material:** partly needed (the KPFM data); not available
- **Checklist items:** P-4, P-17, P-29

### B-06
- **Text (verbatim):** "… a pronounced current surge and ultralow holding voltage."
- **Location:** Abstract 5
- **Type:** comparison
- **Tier:** 2, a qualitative ranking with no benchmark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d, 2d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-27

## Group C: Mechanism: avalanche and regeneration

### C-01
- **Text (verbatim):** "The maximum photocurrent is localized at the reverse-biased junction J2."
- **Location:** Fig. 1e caption, p. 4
- **Type:** observation
- **Tier:** 1, routine photocurrent mapping
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-02
- **Text (verbatim):** "The avalanche multiplication of carriers across the junction J2 is evidenced from the exponential increase of IAK with photo-illumination."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, a mechanism inferred from a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### C-03
- **Text (verbatim):** "The avalanche breakdown under open-gate conditions is further verified by fitting the I-V data to the empirical model36, [ln(1-1/M) vs. ln (VDS)], yielding an ionization index of n=32 (Fig. 1f), …"
- **Location:** p. 5; Fig. 1f and caption; Abstract 5 (PDF only)
- **Type:** quantity
- **Tier:** 2, a fitted parameter several times larger than values quoted for other materials
- **Headline:** no: a fitted parameter that the arXiv listing of the abstract omits; the headline it serves is the avalanche mechanism, C-10
- **Evidence offered in the paper:** Fig. 1f
- **References cited for it:** [36]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-11, P-28

### C-04
- **Text (verbatim):** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors."
- **Location:** Conclusion, pp. 10 to 11
- **Type:** comparison
- **Tier:** 3, a claim to exceed established materials
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f; no comparison values in the main text
- **References cited for it:** [36]; [39] to [45] appear intended but are not cited
- **Depends on:** C-03
- **Supplementary material:** partly needed (the comparison); not available
- **Checklist items:** P-12, P-15

### C-05
- **Text (verbatim):** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, a cause proposed for a fitted value
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [36], [37]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-06
- **Text (verbatim):** "At CG=0V, with increasing temperature, the breakover (snapback) voltage (VBO) increases (Fig. 1g)."
- **Location:** p. 5; Fig. 1g
- **Type:** observation
- **Tier:** 1, a directly plotted trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-30

### C-07
- **Text (verbatim):** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication."
- **Location:** Fig. 1g caption, p. 4; p. 8
- **Type:** interpretation
- **Tier:** 2, a mechanism inferred from the sign of a trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30

### C-08
- **Text (verbatim):** "The switching from the high- to low-impedance (“OFF” to “ON” state) is driven by a regenerative process."
- **Location:** pp. 4 to 5
- **Type:** interpretation
- **Tier:** 2, the mechanism that defines a thyristor
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d; band diagram Fig. 2b
- **References cited for it:** [35]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-26

### C-09
- **Text (verbatim):** "After snapback, in the ON state, the n1 and p2 regions are heavily flooded with the injected electrons and holes … nearly eliminating the depletion region at J2. The device conduction is then sustained primarily through the two forward-biased junctions (i.e., J1, J3)."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, a statement about the on-state that the on-state voltage can test
- **Headline:** no
- **Evidence offered in the paper:** asserted; testable against Fig. 1d, 1g, 2a, 2d, 4b
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-27

### C-10
- **Text (verbatim):** "Gate modulation, temperature-dependent transport, and spatial photocurrent mapping reveal field-driven carrier dynamics and validate the avalanche mechanism across atomically sharp 1D lateral junctions."
- **Location:** Conclusion, p. 10; Abstract 5 and 6
- **Type:** interpretation
- **Tier:** 2, the mechanism the abstract names
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1e, 1f, 1g, 2, 3
- **References cited for it:** [36]
- **Depends on:** C-02, C-03, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

## Group D: Gate control, sweep rate, latching and statistics

### D-01
- **Text (verbatim):** "Increasing CG (i) lowers the snapback voltage (VBO), …"
- **Location:** pp. 5 to 6; Fig. 2a, 2e
- **Type:** observation
- **Tier:** 2, the gate control the abstract relies on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, 2e
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### D-02
- **Text (verbatim):** "… (ii) leaves the snapback current unaffected, …"
- **Location:** p. 6; Fig. 2a
- **Type:** observation
- **Tier:** 1, read directly from one panel
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-03
- **Text (verbatim):** "… and (iii) decreases the holding voltage (VH)."
- **Location:** p. 6; Fig. 2a
- **Type:** observation
- **Tier:** 2, a trend carried by one panel
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-04
- **Text (verbatim):** "The observed independence of the snapback current with applied CG confirms the space-charge-modulation-induced snapback, wherein a threshold current density is required to collapse the J2 space-charge region, an intrinsic device property independent of CG."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, a mechanism inferred from one invariance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-05
- **Text (verbatim):** "In contrast, in a gate-triggered latched thyristor, VH remains independent of the CG once the trigger is removed, due to the restored band-bending at J3 (Fig. 2c)."
- **Location:** p. 7; Fig. 2c
- **Type:** observation
- **Tier:** 2, a pulsed measurement with an attached cause
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### D-06
- **Text (verbatim):** "The device remains ON even after removing the CG, establishing successful latching."
- **Location:** p. 7; Abstract 3, 6; Fig. 2c, 2h
- **Type:** observation
- **Tier:** 2, the defining behaviour of a thyristor
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c, 2h
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-13, P-25

### D-07
- **Text (verbatim):** "As shown in Fig. 2h, the latching current exceeds the holding current, consistent with conventional thyristors."
- **Location:** p. 7; Fig. 2h
- **Type:** comparison
- **Tier:** 2, two currents that need two separate measurements
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10, P-25

### D-08
- **Text (verbatim):** "The device exhibits canonical thyristor behavior, including sharp snapback switching and bistability, triggered by electrical gating, thermal excitation, and optical illumination."
- **Location:** Conclusion, p. 10; Abstract 3, 6
- **Type:** observation
- **Tier:** 2, bistability is named in the abstract
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d, 2a, 2i, 3a, 4b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-25

### D-09
- **Text (verbatim):** "The dual (forward and then reverse)-sweep I-V hysteresis curves (Fig. 2i) further show that under CG>0V, as long as a positive gate voltage is applied, a reduction in the IAK below the holding current prevents the device from returning to its non-conducting or blocking state."
- **Location:** p. 7; Fig. 2i
- **Type:** observation
- **Tier:** 2, a hysteresis statement resting on one panel
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### D-10
- **Text (verbatim):** "With the decreasing dt, the VBO decreases due to faster carrier injection."
- **Location:** Fig. 2g caption, p. 6; p. 7; Fig. 2f, 2g
- **Type:** observation
- **Tier:** 2, a sweep-rate dependence with statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f, 2g
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-30

### D-11
- **Text (verbatim):** "Consequently, a higher IAK injection rate accelerates the collapse of J2, and reduces the series resistance in the ON state, leading to smaller ΔV (inset Fig. 2f) and VH."
- **Location:** p. 7; Fig. 2f
- **Type:** observation
- **Tier:** 2, a trend carried by one panel
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f and inset
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-12
- **Text (verbatim):** "When dIAK/dt increases rapidly, the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, a dynamic mechanism with a testable time scale
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30

### D-13
- **Text (verbatim):** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 1, a statement the cited panel can check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-14
- **Text (verbatim):** "Device-to-device variations of VBO, VH, and forward voltage drop (ΔV) at CG = 0V are presented in Fig. 2d."
- **Location:** p. 7; Fig. 2d
- **Type:** observation
- **Tier:** 1, descriptive statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-23

## Group E: Temperature dependence at positive gate bias

### E-01
- **Text (verbatim):** "Statistical analysis of VBO as a function of temperature, revealing a consistent reduction."
- **Location:** Fig. 3e caption, p. 8; Fig. 3a
- **Type:** observation
- **Tier:** 1, a directly plotted trend with statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3b, 3e
- **Supplementary material:** not needed
- **Checklist items:** P-20

### E-02
- **Text (verbatim):** "However, with CG> 0V, VBO decreases as the thermally induced anode leakage current increases."
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, a cause attached to a trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a to 3c, 3e
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "Device-to-device statistics showing the variation in forward ‘ON’ state voltage with increasing temperature, demonstrating a decreasing trend."
- **Location:** Fig. 3d caption, p. 8; Fig. 3a
- **Type:** observation
- **Tier:** 2, a trend shown in two panels that can be compared
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3d
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-23

### E-04
- **Text (verbatim):** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38."
- **Location:** p. 8; Fig. 3c
- **Type:** interpretation
- **Tier:** 2, a named conduction mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-05
- **Text (verbatim):** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness."
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 2, a stability claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-30

### E-06
- **Text (verbatim):** "Notably, the VBO can be precisely tuned by temperature, making it suitable for temperature-dependent switching applications."
- **Location:** p. 9
- **Type:** significance
- **Tier:** 1, a qualitative application statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group F: Optical triggering

### F-01
- **Text (verbatim):** "Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching."
- **Location:** Abstract 7 (PDF only); Fig. 4b, 4c
- **Type:** quantity
- **Tier:** 2, a new optical effect on the device
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b, 4c
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-20

### F-02
- **Text (verbatim):** "Illumination at the reverse-bias junction (J2) with a 532 nm laser triggers the OFF-to-ON transition via avalanche photomultiplication."
- **Location:** p. 9
- **Type:** interpretation
- **Tier:** 2, a mechanism for the optical effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c
- **Depends on:** F-01, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### F-03
- **Text (verbatim):** "Additionally, a threefold decrease in the impact ionization coefficient is observed at 0.74µW optical power illumination at junction J2."
- **Location:** p. 9
- **Type:** quantity
- **Tier:** 2, a fitted change with no data shown
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-03
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-10

### F-04
- **Text (verbatim):** "The forward ON-state voltage (V) also decreases with increasing optical power due to excess carrier injection and barrier screening (Fig. 4d)."
- **Location:** p. 9; Fig. 4b, 4d
- **Type:** observation
- **Tier:** 1, a directly plotted trend with an attached cause
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4d
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### F-05
- **Text (verbatim):** "Realizing a 2D opto-thyristor offers contactless, electrically isolated, fast switching."
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 2, a speed and isolation claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group G: Identification, comparison, novelty and significance

### G-01
- **Text (verbatim):** "Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy."
- **Location:** Title; Abstract 2
- **Type:** interpretation
- **Tier:** 3, the first device of its kind is claimed; ordinary explanations of S-shaped switching must be excluded
- **Headline:** yes
- **Evidence offered in the paper:** all figures
- **References cited for it:** [33]
- **Depends on:** A-01, A-07, B-01, C-08, D-06, D-08
- **Supplementary material:** partly needed (polarity of the domains); not available
- **Checklist items:** P-6, P-12, P-13, P-25, P-26, P-27

### G-02
- **Text (verbatim):** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, …"
- **Location:** Abstract 3; p. 3
- **Type:** comparison
- **Tier:** 2, a contrast that needs a control device
- **Headline:** no: the contrast is stated in passing and no single-junction measurement is reported; the headline it serves is the identification, G-01
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-26

### G-03
- **Text (verbatim):** "… yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms."
- **Location:** Abstract 1; p. 2
- **Type:** significance
- **Tier:** 2, a novelty claim
- **Headline:** no
- **Evidence offered in the paper:** asserted; no survey
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "The LHS-based 2D thyristor enables controlled avalanche-driven switching with regenerative feedback, exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel."
- **Location:** p. 2
- **Type:** significance
- **Tier:** 2, capability claims that need their own measurements
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d for current; no ESD measurement
- **References cited for it:** [17], [20]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-05
- **Text (verbatim):** "The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonics ICs."
- **Location:** Abstract 8
- **Type:** significance
- **Tier:** 2, an outlook that names measurable properties
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-06, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-06
- **Text (verbatim):** "We demonstrate a gate-tunable, optically responsive, atomically thin 2D thyristor, directly grown via edge-epitaxy in a scalable, reproducible CVD process, …"
- **Location:** Conclusion, p. 10
- **Type:** significance
- **Tier:** 2, scalability and reproducibility are claimed
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d for the spread; no yield or wafer data
- **References cited for it:** [33]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

### G-07
- **Text (verbatim):** "A comparison of different material-based thyristor’s performance metrics shows excellent forward blocking voltage with efficient avalanche mechanism at sub-nm regime."
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 2, a benchmark comparison with no data shown
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [39] to [45] appear intended but are not cited
- **Depends on:** B-02, C-03
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-15

### G-08
- **Text (verbatim):** "These 2D thyristors at the atomic limit establish a viable platform for bistable switching, compact circuit protection units, and low-to-moderate power controlling devices for reconfigurable electronic and photonics ICs."
- **Location:** Conclusion, p. 11
- **Type:** significance
- **Tier:** 2, an application outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-08, G-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional (2D) semiconductors offer…" | G-03 |
| Abstract 2: "Here, we report an atomically thin…" | G-01, A-01 |
| Abstract 3: "Unlike single-junction 2D diodes…" | G-02, B-01, D-08, D-06 |
| Abstract 4: "The device exhibits a forward-blocking voltage…" | B-02, A-04, B-05 |
| Abstract 5: "Under open-gate conditions, avalanche-assisted…" | C-10, C-08, B-03, C-03, B-06 |
| Abstract 6: "Gate-pulse modulation and temperature-dependent…" | D-01, C-07, C-10, D-08, D-06 |
| Abstract 7: "Notably, optical excitation reduces…" | F-01 |
| Abstract 8: "The 2D lateral heterostructure, beyond diode…" | G-05 |
| Conclusion 1: "We demonstrate a gate-tunable, optically responsive…" | G-06, G-01, D-01, F-01 |
| Conclusion 2: "The device exhibits canonical thyristor behavior…" | D-08 |
| Conclusion 3: "Gate modulation, temperature-dependent transport…" | C-10, A-02 |
| Conclusion 4: "Such 2D LHS-based thyristors show…" | B-04 |
| Conclusion 5: "A high impact ionization index (n ≈ 32)…" | C-04, C-03 |
| Conclusion 6: "The 2D thyristor continues to operate stably…" | E-05 |
| Conclusion 7: "Thermal triggering induces a clear snapback…" | E-01, E-02, C-06, C-07 |
| Conclusion 8: "Furthermore, optical triggering accelerates…" | F-02, F-03 |
| Conclusion 9: "Realizing a 2D opto-thyristor offers…" | F-05 |
| Conclusion 10: "The in-plane laterally engineered 2D heterostructures…" | G-06, A-01 |
| Conclusion 11: "These 2D thyristors at the atomic limit…" | G-08 |

Every sentence of the abstract and of the conclusion has at least one claim id.

## Reading list for Phase 4

- [33] Sahoo et al., Nature 553, 63 (2018): high priority in Phase 1; basis of the growth method behind G-01 and A-01.
- [36] Verma et al., npj 2D Mater. Appl. 9, 23 (2025): high priority in Phase 1; basis of the fit and of the reading of n behind C-03, C-04 and C-10.
- [22] Sawano et al., Nature 437, 522 (2005): bears on the alternatives for the headline identification G-01, and on how the paper cites it.
- [37] Rosati et al., Nano Lett. 25, 11319 (2025) and [34] Vandoolaeghe et al., arXiv:2509.24465: each the support for one interpretive statement (C-05; the sentence on thyristor functionality on p. 3).
- [38] Baliga, IEEE Trans. Electron Devices 28, 257 (1981): sole support for E-04.
- Brought in by this review, to be read because a Major finding may rest on it: Ilatikhameneh et al., arXiv:1704.05488 (depletion width of two-dimensional junctions), for B-05.
