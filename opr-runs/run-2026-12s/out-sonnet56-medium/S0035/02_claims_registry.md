# Phase 2: Claims registry

## Group A: Material and device

### A-01
- **Text (verbatim):** "The bilayer multijunction LHSs were directly grown by chemical vapor deposition (CVD) strategy on CMOS-compatible Si/SiO2 substrates, exhibiting alternative MoSe2 and WSe2 lateral domains (Fig. 1a)."
- **Location:** p.3, Fig. 1a; Methods p.11
- **Type:** observation
- **Tier:** 1, established growth route
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, Methods
- **References cited for it:** [33]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "Atomic-resolution high-angle annular dark-field scanning transmission electron microscopy imaging (HAADF STEM) (Fig. 1b) confirms the formation of a sharp 1D lateral interface between MoSe2 and WSe2 domains"
- **Location:** p.3, Fig. 1b
- **Type:** observation
- **Tier:** 1, routine for this growth method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b and SAED inset
- **References cited for it:** [33]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "The transfer characteristics (Ids-Vgs) for the MoSe2 domain with Ni/Au contact in FET configuration exhibited n-type characteristics, while WSe2 with Pd/Au contacts demonstrated p-type behavior."
- **Location:** p.3
- **Type:** observation
- **Tier:** 2, underpins the PNPN assignment
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure
- **Depends on:** A-01
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-3

### A-04
- **Text (verbatim):** "The in-plane laterally engineered 2D heterostructures architecture on CMOS-compatible substrates offers a promising pathway for seamless integration into 2D circuits."
- **Location:** Conclusion, p.11; p.3
- **Type:** significance
- **Tier:** 2, integration claim
- **Headline:** no
- **Evidence offered in the paper:** Si/SiO2 substrate
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-05
- **Text (verbatim):** "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts."
- **Location:** p.3
- **Type:** comparison
- **Tier:** 2, new device comparison
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-9

### A-06
- **Text (verbatim):** "This built-in potential was confirmed by Kelvin probe force microscopy, which revealed a surface potential difference of ~ 70mV between MoSe2 and WSe2."
- **Location:** p.3
- **Type:** quantity
- **Tier:** 2, device-specific value
- **Headline:** no
- **Evidence offered in the paper:** asserted; no map
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-2

## Group B: Open-gate switching values

### B-01
- **Text (verbatim):** "The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm"
- **Location:** Abstract; Fig. 1d; Conclusion
- **Type:** quantity
- **Tier:** 3, far above the paper's own typical values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d, one curve
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7, P-9

### B-02
- **Text (verbatim):** "Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V"
- **Location:** Abstract; Conclusion (quantity part; mechanism under C-03)
- **Type:** quantity
- **Tier:** 3, far above the device statistics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### B-03
- **Text (verbatim):** "this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback"
- **Location:** Abstract (observation part; mechanism under C-01)
- **Type:** observation
- **Tier:** 2, S-shaped characteristic in a 2D device
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1d, 1g, 2a, 3a, 4b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "and a pronounced current surge and ultralow holding voltage."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 3, a performance claim against thyristor practice
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1d, 2
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "The abrupt forward voltage drops (snapback behavior) and sharp anode current increase, as indicated in the I–V curve, mark the transition from blocking to conduction state"
- **Location:** p.5
- **Type:** observation
- **Tier:** 1, description of the curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-06
- **Text (verbatim):** "corresponding to a critical electric field of ~1 MV cm-1."
- **Location:** Abstract; p.5
- **Type:** quantity
- **Tier:** 2, derived field
- **Headline:** yes
- **Evidence offered in the paper:** p.5: V_BO / W, W about 1 um from KPFM
- **Depends on:** B-01, A-06
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2, P-8

### B-07
- **Text (verbatim):** "a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, geometry statement
- **Headline:** no
- **Evidence offered in the paper:** device geometry, Fig. 1c
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Mechanism

### C-01
- **Text (verbatim):** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching"
- **Location:** Abstract; Conclusion; title
- **Type:** interpretation
- **Tier:** 3, first lateral 2D PNPN thyristor
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-4; band cartoon Fig. 2b
- **References cited for it:** [35]
- **Depends on:** A-03, B-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-4, P-6, P-13

### C-02
- **Text (verbatim):** "Gate modulation, temperature-dependent transport, and spatial photocurrent mapping reveal field-driven carrier dynamics and validate the avalanche mechanism across atomically sharp 1D lateral junctions."
- **Location:** Conclusion; p.5; Abstract
- **Type:** interpretation
- **Tier:** 3, mechanism attribution
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1e-g, 2, 3
- **References cited for it:** [36], [37]
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-11

### C-03
- **Text (verbatim):** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication"
- **Location:** Conclusion; Abstract; Fig. 1f
- **Type:** quantity
- **Tier:** 3, several times silicon values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f
- **References cited for it:** [36]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8, P-11

### C-04
- **Text (verbatim):** "demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors."
- **Location:** Conclusion
- **Type:** comparison
- **Tier:** 3, claim of superiority
- **Headline:** no
- **Evidence offered in the paper:** n value; refs 39-44 listed but not cited
- **Depends on:** C-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6

### C-05
- **Text (verbatim):** "At CG=0V, with increasing temperature, the breakover (snapback) voltage (VBO) increases (Fig. 1g)."
- **Location:** p.5, Fig. 1g
- **Type:** observation
- **Tier:** 2, new device result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-06
- **Text (verbatim):** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication."
- **Location:** Fig. 1 caption
- **Type:** interpretation
- **Tier:** 2, standard signature used beyond its limits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-07
- **Text (verbatim):** "The maximum photocurrent is localized at the reverse-biased junction J2."
- **Location:** Fig. 1 caption, Fig. 1e
- **Type:** observation
- **Tier:** 1, usual junction photoresponse
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-08
- **Text (verbatim):** "The regenerative feedback underlying thyristor operation is triggered by an avalanche process localized at the high-field J2 junction, corroborated by spatially resolved photocurrent mapping (Fig. 1e)."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 3, mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Depends on:** C-07, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-09
- **Text (verbatim):** "After snapback, in the ON state, the n1 and p2 regions are heavily flooded with the injected electrons and holes, respectively, far exceeding their intrinsic doping concentrations"
- **Location:** p.5
- **Type:** model
- **Tier:** 2, textbook thyristor picture applied
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-10
- **Text (verbatim):** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2, physical explanation
- **Headline:** no
- **Evidence offered in the paper:** asserted with citations
- **References cited for it:** [36], [37]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group D: Gate control, latching and dynamics

### D-01
- **Text (verbatim):** "Increasing CG (i) lowers the snapback voltage (VBO)"
- **Location:** p.6, Figs. 2a, 2e
- **Type:** observation
- **Tier:** 2, gate control of switching
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2a, 2e
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### D-02
- **Text (verbatim):** "(ii) leaves the snapback current unaffected, and (iii) decreases the holding voltage (VH)."
- **Location:** p.6, Fig. 2a
- **Type:** observation
- **Tier:** 2, device behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "Increasing CG enhances the current gain of the equivalent n-p-n transistor segment."
- **Location:** p.6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** band cartoon Fig. 2b
- **Depends on:** D-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-04
- **Text (verbatim):** "The device remains ON even after removing the CG, establishing successful latching."
- **Location:** p.7; Fig. 2c; Abstract
- **Type:** observation
- **Tier:** 3, defining thyristor property
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c and pulse diagram
- **Depends on:** B-03, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### D-05
- **Text (verbatim):** "The dual (forward and then reverse)-sweep I-V hysteresis curves (Fig. 2i) further show that under CG>0V, as long as a positive gate voltage is applied, a reduction in the IAK below the holding current prevents the device from returning"
- **Location:** p.7, Fig. 2i; Abstract
- **Type:** observation
- **Tier:** 3, defining thyristor property
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2i
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-06
- **Text (verbatim):** "As shown in Fig. 2h, the latching current exceeds the holding current, consistent with conventional thyristors."
- **Location:** p.7, Fig. 2h
- **Type:** comparison
- **Tier:** 2, thyristor signature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### D-07
- **Text (verbatim):** "The dependence of the DC I-V characteristics on the current slew rate (dIAK/dt) of the 2D thyristor reveals that both VBO and VH decrease with increasing dIAK/dt (Fig. 2f)."
- **Location:** p.7, Figs. 2f, 2g
- **Type:** observation
- **Tier:** 2, device behaviour
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2f, 2g
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-08
- **Text (verbatim):** "When dIAK/dt increases rapidly, the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing."
- **Location:** p.7
- **Type:** interpretation
- **Tier:** 3, new mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### D-09
- **Text (verbatim):** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)."
- **Location:** p.7
- **Type:** interpretation
- **Tier:** 1, side remark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-10
- **Text (verbatim):** "Conversely, applying negative gate voltage (CG<0V) widens the depletion region at J2 and increases the potential barrier at J2 and J3, thereby raising VBO and VH."
- **Location:** p.7
- **Type:** observation
- **Tier:** 2, device behaviour
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-7

## Group E: Temperature

### E-01
- **Text (verbatim):** "From device-to-device variability, we can see that forward ON state voltage (Fig. 3d) and VBO (Fig. 3e) decrease with an increase in temperature."
- **Location:** p.9, Figs. 3a-e
- **Type:** observation
- **Tier:** 2, device result
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3a-e
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### E-02
- **Text (verbatim):** "The rise in thermally generated carrier multiplication increases leakage current and narrows the depletion width at the reverse-biased junction J2, triggering an early snapback of the thyristor."
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b,c
- **Depends on:** E-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-03
- **Text (verbatim):** "Variation of IAK with anode blocking voltage for different temperatures (as in panel a), exhibiting a linear behavior up to 40 °C, followed by nonlinear deviation at higher temperatures"
- **Location:** Fig. 3 caption, Fig. 3c
- **Type:** observation
- **Tier:** 1, plot description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-04
- **Text (verbatim):** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38."
- **Location:** p.8
- **Type:** interpretation
- **Tier:** 2, conduction mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **References cited for it:** [38]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-05
- **Text (verbatim):** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness."
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 2, robustness
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3a-e
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group F: Optical triggering

### F-01
- **Text (verbatim):** "Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching."
- **Location:** Abstract; Figs. 4b, 4c
- **Type:** quantity
- **Tier:** 2, expected photoresponse, new device
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4b, 4c
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### F-02
- **Text (verbatim):** "Illumination at the reverse-bias junction (J2) with a 532 nm laser triggers the OFF-to-ON transition via avalanche photomultiplication."
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 3, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** F-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12

### F-03
- **Text (verbatim):** "Additionally, a threefold decrease in the impact ionization coefficient is observed at 0.74µW optical power illumination at junction J2."
- **Location:** p.9
- **Type:** quantity
- **Tier:** 3, quantitative new result
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-03
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-5, P-11

## Group G: Significance

### G-01
- **Text (verbatim):** "yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-02
- **Text (verbatim):** "exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel."
- **Location:** p.3; Conclusion
- **Type:** significance
- **Tier:** 3, application claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-03
- **Text (verbatim):** "enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic"
- **Location:** Abstract; p.10
- **Type:** significance
- **Tier:** 3, application claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-04
- **Text (verbatim):** "directly grown via edge-epitaxy in a scalable, reproducible CVD process"
- **Location:** Conclusion
- **Type:** method
- **Tier:** 2, process claim
- **Headline:** no
- **Evidence offered in the paper:** device box plots
- **References cited for it:** [33]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### G-05
- **Text (verbatim):** "A comparison of different material-based thyristor’s performance metrics shows excellent forward blocking voltage with efficient avalanche mechanism at sub-nm regime."
- **Location:** p.9
- **Type:** comparison
- **Tier:** 3, claim of superiority
- **Headline:** no
- **Evidence offered in the paper:** not shown
- **Depends on:** B-01
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional (2D) semiconductors offer..." | G-01 |
| Abstract 2: "Here, we report..." | A-01, C-01 |
| Abstract 3: "Unlike single-junction..." | B-03, C-01, D-04, D-05 |
| Abstract 4: "The device exhibits..." | B-01, B-06, B-07 |
| Abstract 5: "Under open-gate..." | B-02, B-04, B-05, C-02, C-03 |
| Abstract 6: "Gate-pulse modulation..." | C-02, D-04, D-05 |
| Abstract 7: "Notably, optical..." | F-01 |
| Abstract 8: "The 2D lateral heterostructure..." | G-03 |
| Conclusion 1: "We demonstrate..." | A-01, G-04, C-01 |
| Conclusion 2: "The device exhibits canonical..." | C-01, D-05 |
| Conclusion 3: "Gate modulation..." | C-02 |
| Conclusion 4: "Such 2D LHS-based..." | B-01, B-02 |
| Conclusion 5: "A high impact..." | C-03, C-04 |
| Conclusion 6: "The 2D thyristor continues..." | E-05 |
| Conclusion 7: "Thermal triggering..." | E-01, E-02, C-05 |
| Conclusion 8: "Furthermore, optical..." | F-02, F-03 |
| Conclusion 9: "Realizing a 2D opto..." | F-01, G-03 |
| Conclusion 10: "The in-plane..." | A-04 |
| Conclusion 11: "These 2D thyristors..." | G-02, G-03 |

## Reading list
References 22, 33, 36, 37, 38, 34; outside: Rose 1955 (space-charge-limited currents), Wang 2020, Zhu 2023.
