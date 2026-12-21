# Phase 2: Claims registry

Groups follow the paper's logic: A materials and building blocks; B thyristor switching characteristics and headline numbers; C avalanche mechanism; D gate and slew-rate control; E thermal behaviour; F optical triggering; G significance.

Headline flags: claims that the title and the abstract's results sentences depend on. Two abstract phrases ("ultralow holding voltage", "ultralow standby power, and adaptive logic") are registered as not headline: they are qualifiers and prospects; the title and the stated results (a PNPN 2D device with blocking, snapback, latching, gate/thermal/optical triggering) do not depend on them. The conclusion's comparison of n with conventional semiconductors (C-05) and the 160 °C stability (E-05) appear in the conclusions only and are registered as not headline for the same reason.

## Group A: Materials and building blocks

### A-01
- **Text (verbatim):** "an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy"
- **Location:** Abstract, p. 1; Fig. 1a, 1b; p. 3; Methods p. 11
- **Type:** method
- **Tier:** 2, multijunction lateral TMD growth by this route has been reported before (ref. 33); a four-domain PNPN device from it is new
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (optical micrograph), Fig. 1b (HAADF-STEM, SAED), Fig. 1d inset (device image)
- **References cited for it:** [33]
- **Supplementary material:** partly needed (Raman/PL maps mentioned in Methods), not available
- **Checklist items:** P-13, P-16

### A-02
- **Text (verbatim):** "confirms the formation of a sharp 1D lateral interface between MoSe2 and WSe2 domains, with clear Z-contrast distinguishing the darker MoSe2 and brighter WSe2 regions"
- **Location:** p. 3; Fig. 1b
- **Type:** observation
- **Tier:** 1, standard HAADF-STEM Z-contrast identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "This built-in potential was confirmed by Kelvin probe force microscopy, which revealed a surface potential difference of ~ 70mV between MoSe2 and WSe2."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, routine KPFM measurement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no KPFM data in the main text)
- **References cited for it:** [34] (for the preceding sentence on built-in potentials)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-3

### A-04
- **Text (verbatim):** "The FETs achieved an Ion/Ioff ratio of 106, confirming the electronic grade quality of the semiconducting domains."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, routine FET characterisation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (n-type MoSe2, p-type WSe2, linear output curves also asserted)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1

### A-05
- **Text (verbatim):** "The transfer characteristics across the MoSe2-WSe2 junction show rectification behavior, confirming the formation of the p-n junction diode."
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, lateral TMD diodes are established (ref. 33)
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts."
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 2, a new comparative result
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-20, P-22

## Group B: Thyristor switching characteristics

### B-01
- **Text (verbatim):** "this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback"
- **Location:** Abstract, p. 1; Fig. 1d, 1g, 2a, 3a, 4b
- **Type:** observation
- **Tier:** 2, S-shaped I–V in a new device
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1d, 1g, 2a, 2c, 2f, 2h, 2i, 3a, 4b; box plots Figs. 2d, 2e, 2g, 3e, 4c
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-20, P-25, P-29

### B-02
- **Text (verbatim):** "this multijunction architecture exhibits thyristor-like nonlinear switching, including ... bistability"
- **Location:** Abstract, p. 1; conclusion p. 10; Figs. 1d, 2i
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** S-shaped current-source I–V (Fig. 1d); "hysteresis" (Fig. 2i)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### B-03
- **Text (verbatim):** "this multijunction architecture exhibits thyristor-like nonlinear switching, including ... electrical latching"
- **Location:** Abstract, p. 1; p. 7; Fig. 2c, 2h
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (gate pulse removed, device "remains ON"), Fig. 2h (IL, IH)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-25

### B-04
- **Text (verbatim):** "The device exhibits a forward-blocking voltage of ~183 V ... a sharp forward-voltage drop of 175 V"
- **Location:** Abstract, p. 1; Fig. 1d; p. 4; conclusion p. 10
- **Type:** quantity
- **Tier:** 2, high for a 2D device, but a single-device value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d (one device); device statistics at CG = 0 V in Fig. 2d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-20, P-22, P-29

### B-05
- **Text (verbatim):** "a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1"
- **Location:** Abstract, p. 1; p. 5 ("ECritical=VBO/WDepletion ... ~ 1MV/cm")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** VBO from Fig. 1d; WDepletion ≈ 1 µm "From the KPFM measurement" (p. 5), data not shown
- **Depends on:** B-04, A-03
- **Supplementary material:** partly needed (KPFM), not available
- **Checklist items:** P-3, P-4, P-15, P-16, P-17

### B-06
- **Text (verbatim):** "a pronounced current surge and ultralow holding voltage"
- **Location:** Abstract, p. 1
- **Type:** quantity
- **Tier:** 2
- **Headline:** no (qualifier; see note at top)
- **Evidence offered in the paper:** Fig. 1d (VH ≈ 5 V), Fig. 2d (VH statistics)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### B-07
- **Text (verbatim):** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching"
- **Location:** Abstract, p. 1; p. 3 ("unlike the single-junction diode, which allows unidirectional rectification")
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; no single-junction device I–V to comparable voltage shown
- **Depends on:** A-05, B-01
- **Supplementary material:** fully needed for the diode side, not available
- **Checklist items:** P-6, P-8

### B-08
- **Text (verbatim):** "As shown in Fig. 2h, the latching current exceeds the holding current, consistent with conventional thyristors."
- **Location:** p. 7; Fig. 2h (IL = 5 nA, IH = 3.2 nA)
- **Type:** observation
- **Tier:** 1, standard thyristor property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-25

### B-09
- **Text (verbatim):** "The dual (forward and then reverse)-sweep I-V hysteresis curves (Fig. 2i) further show that under CG>0V, as long as a positive gate voltage is applied, a reduction in the IAK below the holding current prevents the device from returning to its non-conducting or blocking state."
- **Location:** pp. 7–8; Fig. 2i
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-24

## Group C: Avalanche mechanism

### C-01
- **Text (verbatim):** "Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V"
- **Location:** Abstract, p. 1; pp. 5 ("initiating impact ionization and subsequent avalanche breakdown, which governs current conduction in the blocking regime")
- **Type:** interpretation
- **Tier:** 2, avalanche-triggered breakover is the textbook mechanism for an SCR, new for this device
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1e (photocurrent map), Fig. 1f (Miller fit), Fig. 1g (temperature dependence)
- **References cited for it:** [35], [36]
- **Depends on:** B-01, C-03, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-26, P-27, P-29

### C-02
- **Text (verbatim):** "The regenerative feedback underlying thyristor operation is triggered by an avalanche process localized at the high-field J2 junction, corroborated by spatially resolved photocurrent mapping (Fig. 1e)."
- **Location:** p. 5; Fig. 1e
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18

### C-03
- **Text (verbatim):** "The avalanche breakdown under open-gate conditions is further verified by fitting the I-V data to the empirical model36, [ln(1-1/M) vs. ln (VDS)], yielding an ionization index of n=32 (Fig. 1f)"
- **Location:** p. 5; Fig. 1f; abstract ("an impact-ionization index of n = 32")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1f
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-9, P-10, P-11, P-26

### C-04
- **Text (verbatim):** "showing the high impact ionization value n=32 for Fig. d"
- **Location:** Fig. 1f caption, p. 4
- **Type:** observation
- **Tier:** 1, a statement of which data were fitted
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f axes vs Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### C-05
- **Text (verbatim):** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors."
- **Location:** Conclusion, pp. 10–11; p. 5 ("indicative of highly efficient avalanche multiplication")
- **Type:** comparison
- **Tier:** 3, a claim of outperforming established semiconductors
- **Headline:** no (conclusion only; see note at top)
- **Evidence offered in the paper:** Fig. 1f; comparison with conventional semiconductors not shown (refs 39–44 uncited)
- **References cited for it:** [36], [37] (for the attribution on p. 5)
- **Depends on:** C-03
- **Supplementary material:** partly needed (comparison), not available
- **Checklist items:** P-12, P-26

### C-06
- **Text (verbatim):** "At CG=0V, with increasing temperature, the breakover (snapback) voltage (VBO) increases (Fig. 1g)."
- **Location:** p. 5; Fig. 1g; p. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-27

### C-07
- **Text (verbatim):** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication."
- **Location:** Fig. 1g caption, p. 4; abstract ("temperature-dependent measurements indicate avalanche-assisted thyristor operation"); p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1g
- **References cited for it:** none for the inference
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-27

### C-08
- **Text (verbatim):** "The avalanche multiplication of carriers across the junction J2 is evidenced from the exponential increase of IAK with photo-illumination."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure cited
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-8, P-18

### C-09
- **Text (verbatim):** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** refs [36], [37]
- **References cited for it:** [36], [37]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group D: Gate and slew-rate control

### D-01
- **Text (verbatim):** "Increasing CG (i) lowers the snapback voltage (VBO), (ii) leaves the snapback current unaffected, and (iii) decreases the holding voltage (VH)."
- **Location:** p. 6; Fig. 2a, 2e
- **Type:** observation
- **Tier:** 2
- **Headline:** yes (abstract: "Gate-pulse modulation ... indicate ... thyristor operation")
- **Evidence offered in the paper:** Fig. 2a (one device), Fig. 2e (VBO statistics)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20, P-23

### D-02
- **Text (verbatim):** "The observed independence of the snapback current with applied CG confirms the space-charge-modulation-induced snapback, wherein a threshold current density is required to collapse the J2 space-charge region"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "In contrast, in a gate-triggered latched thyristor, VH remains independent of the CG once the trigger is removed, due to the restored band-bending at J3 (Fig. 2c)."
- **Location:** p. 7; Fig. 2c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-24

### D-04
- **Text (verbatim):** "The dependence of the DC I-V characteristics on the current slew rate (dIAK/dt) of the 2D thyristor reveals that both VBO and VH decrease with increasing dIAK/dt (Fig. 2f)."
- **Location:** p. 7; Fig. 2f, 2g
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f (one device), Fig. 2g (VBO statistics)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20

### D-05
- **Text (verbatim):** "When dIAK/dt increases rapidly, the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2f, 2g
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-06
- **Text (verbatim):** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)."
- **Location:** p. 7; Fig. 2f inset
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### D-07
- **Text (verbatim):** "Conversely, applying negative gate voltage (CG<0V) widens the depletion region at J2 and increases the potential barrier at J2 and J3, thereby raising VBO and VH. The enhanced photocurrent localized at J2 under CG<0V further supports this interpretation."
- **Location:** p. 7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1

## Group E: Thermal behaviour

### E-01
- **Text (verbatim):** "Linear and log scale plot of IAK as a function of VAK at various temperatures for a fixed CG bias of +2V."
- **Location:** Fig. 3a,b caption, p. 8
- **Type:** observation
- **Tier:** 1, a statement of measurement conditions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3b
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-19

### E-02
- **Text (verbatim):** "However, with CG> 0V, VBO decreases as the thermally induced anode leakage current increases."
- **Location:** p. 8; Fig. 3a, 3b, 3e
- **Type:** observation
- **Tier:** 2
- **Headline:** yes (abstract: "temperature-dependent measurements indicate ... thyristor operation"; conclusion: "triggered by ... thermal excitation")
- **Evidence offered in the paper:** Fig. 3a, 3b (one device), Fig. 3e (statistics)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20

### E-03
- **Text (verbatim):** "From device-to-device variability, we can see that forward ON state voltage (Fig. 3d) and VBO (Fig. 3e) decrease with an increase in temperature."
- **Location:** p. 9; Fig. 3d, 3e
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d, 3e
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### E-04
- **Text (verbatim):** "Variation of IAK with anode blocking voltage for different temperatures (as in panel a), exhibiting a linear behavior up to 40 °C, followed by nonlinear deviation at higher temperatures"
- **Location:** Fig. 3c caption, p. 8; p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-05
- **Text (verbatim):** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness."
- **Location:** Conclusion, p. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (conclusion only)
- **Evidence offered in the paper:** Fig. 3 (to 160 °C at CG = 2 V); Fig. 1g (to 120 °C at CG = 0)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-06
- **Text (verbatim):** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38."
- **Location:** p. 8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [38]
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1

## Group F: Optical triggering

### F-01
- **Text (verbatim):** "Laser illumination (λ=532 nm) at the reverse-bias junction J2 triggers thyristor switching under open-gate conditions (Fig. 4a). It is evidenced by snapback behavior and a significant reduction in the VBO compared to dark conditions"
- **Location:** p. 9; Fig. 4b, 4c
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b (one device), Fig. 4c (statistics)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-20, P-28

### F-02
- **Text (verbatim):** "Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching."
- **Location:** Abstract, p. 1; Fig. 4b, 4c
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b, 4c
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### F-03
- **Text (verbatim):** "Illumination at the reverse-bias junction (J2) with a 532 nm laser triggers the OFF-to-ON transition via avalanche photomultiplication."
- **Location:** p. 9; conclusion p. 11 ("optical triggering accelerates snapback transition by reducing the junction barrier height and suppressing avalanche strength through photocarrier generation")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b–d
- **Depends on:** F-01, C-01
- **Supplementary material:** partly needed (n vs power), not available
- **Checklist items:** P-8, P-28

### F-04
- **Text (verbatim):** "The forward ON-state voltage (V) also decreases with increasing optical power due to excess carrier injection and barrier screening (Fig. 4d)."
- **Location:** p. 9; Fig. 4d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4d
- **Supplementary material:** not needed
- **Checklist items:** P-28

### F-05
- **Text (verbatim):** "Additionally, a threefold decrease in the impact ionization coefficient is observed at 0.74µW optical power illumination at junction J2."
- **Location:** p. 9
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-26

### F-06
- **Text (verbatim):** "Realizing a 2D opto-thyristor offers contactless, electrically isolated, fast switching."
- **Location:** Conclusion, p. 11; p. 10 ("low-power and high-speed optoelectronic switching")
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no time-domain data
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-07
- **Text (verbatim):** "schematic illustration of the opto-thyristor configuration with a 532nm laser excitation (spot size 0.1µm) focused at the junction J2"
- **Location:** Fig. 4a caption, p. 10; Methods p. 12 ("spot size ~ 1µm")
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** caption and Methods
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

## Group G: Significance

### G-01
- **Text (verbatim):** "yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor"
- **Location:** Title; abstract, p. 1; p. 2
- **Type:** significance
- **Tier:** 3, a priority claim
- **Headline:** yes
- **Evidence offered in the paper:** literature review in the introduction
- **References cited for it:** [22] (organic thyristor, discussed among conventional thyristors)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### G-02
- **Text (verbatim):** "The LHS-based 2D thyristor enables controlled avalanche-driven switching with regenerative feedback, exhibits bistability and high current-handling capability, and provides intrinsic ESD protection within a 1.2nm channel."
- **Location:** p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no (introduction summary; the abstract does not state ESD or current handling as results)
- **Evidence offered in the paper:** asserted; no ESD or pulsed high-current data
- **Depends on:** B-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-03
- **Text (verbatim):** "The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** no (prospect; see note at top)
- **Evidence offered in the paper:** blocking currents in Figs. 1d, 2, 3; no logic demonstration
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "A comparison of different material-based thyristor's performance metrics shows excellent forward blocking voltage with efficient avalanche mechanism at sub-nm regime."
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** not shown in main text; refs [39]–[45] listed but uncited
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-16

### G-05
- **Text (verbatim):** "We demonstrate a gate-tunable, optically responsive, atomically thin 2D thyristor, directly grown via edge-epitaxy in a scalable, reproducible CVD process"
- **Location:** Conclusion, p. 10
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** device statistics (Figs. 2d, 2e, 2g, 3e, 4c); no growth statistics or wafer-scale data
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional (2D) semiconductors offer a viable platform…" | G-01 |
| Abstract 2: "Here, we report an atomically thin reconfigurable…" | A-01, G-01 |
| Abstract 3: "Unlike single-junction 2D diodes…" | B-01, B-02, B-03, B-07 |
| Abstract 4: "The device exhibits a forward-blocking voltage of ~183 V…" | B-04, B-05 |
| Abstract 5: "Under open-gate conditions, avalanche-assisted…" | C-01, C-03, B-04, B-06 |
| Abstract 6: "Gate-pulse modulation and temperature-dependent measurements…" | D-01, E-02, C-07, B-02, B-03 |
| Abstract 7: "Notably, optical excitation reduces the turn-on voltage…" | F-01, F-02 |
| Abstract 8: "The 2D lateral heterostructure, beyond diode or transistor…" | G-03 |
| Conclusion 1: "We demonstrate a gate-tunable, optically responsive…" | G-05, A-01 |
| Conclusion 2: "The device exhibits canonical thyristor behavior…" | B-01, B-02, D-01, E-02, F-01 |
| Conclusion 3: "Gate modulation, temperature-dependent transport, and spatial photocurrent mapping…" | C-01, C-02, C-07 |
| Conclusion 4: "Such 2D LHS-based thyristors show VBO=183V…" | B-04 |
| Conclusion 5: "A high impact ionization index (n ≈ 32)…" | C-03, C-05 |
| Conclusion 6: "The 2D thyristor continues to operate stably up to 160 °C…" | E-05 |
| Conclusion 7: "Thermal triggering induces a clear snapback…" | E-02 |
| Conclusion 8: "Furthermore, optical triggering accelerates snapback…" | F-03 |
| Conclusion 9: "Realizing a 2D opto-thyristor offers contactless…" | F-06 |
| Conclusion 10: "The in-plane laterally engineered 2D heterostructures…" | G-05 |
| Conclusion 11: "These 2D thyristors at the atomic limit establish a viable platform…" | G-02, G-03 |
| Introduction summary p. 2: "The LHS-based 2D thyristor enables…" | G-02, C-01, B-02 |

## Reading list for Phase 4

- [36] Verma et al. 2025 (high priority; method behind C-03, C-05, C-09).
- [33] Sahoo et al. 2018 (A-01).
- [34] Vandoolaeghe et al. (sole support for the built-in-potential sentence, p. 3).
- [37] Rosati et al. 2025 (C-09).
- [38] Baliga 1981 (E-06).
- [22] Sawano et al. 2005 (cited among conventional thyristors; G-01 context; alternative mechanism for S-shaped I–V).
- Sources brought in by the review: C-002 Crowell & Sze 1966 and C-003 Avgitas et al. (temperature coefficient of avalanche breakdown, C-07).
