# Claims registry

## Group A: architecture and significance

### A-01
- **Text (verbatim):** "physical experimentation also contains many tasks for which agentic reasoning provides little advantage and can reduce reliability."
- **Location:** Abstract; Sec. 1
- **Type:** citation
- **Tier:** 1, a widely held caution
- **Headline:** no
- **Evidence offered in the paper:** asserted, with references
- **References cited for it:** [40], [41], [42]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "Agentic components interpret scientific intent, construct task-dependent experimental representations, evaluate accumulated evidence, and select high-level actions, whereas deterministic algorithms perform numerical analysis, coordinate selection, validation, and physical execution."
- **Location:** Abstract; Sec. 2, 6.2
- **Type:** method
- **Tier:** 2, a design description
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2; Sec. 6.2; Tables S1, S10
- **Supplementary material:** partly needed (code not opened)
- **Checklist items:** P-2

### A-03
- **Text (verbatim):** "For these operations, an agent often adds only a superficial reasoning layer around a task that a dedicated algorithm can perform more reproducibly and efficiently."
- **Location:** Sec. 1
- **Type:** comparison
- **Tier:** 2, a comparative performance statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-04
- **Text (verbatim):** "These results demonstrate a route toward scientific autonomy in which agents determine what evidence is required while algorithms determine how that evidence is acquired reproducibly and within validated physical constraints."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** one autonomous run; repeatability studies
- **Depends on:** A-02, D-01
- **Supplementary material:** partly needed
- **Checklist items:** P-5, P-16, P-22

## Group B: image branch

### B-01
- **Text (verbatim):** "phase and amplitude were identified as the primary sources of domain-related information, height as the relevant morphological channel, and resonance-frequency contrast primarily as an indicator of contact or acquisition conditions."
- **Location:** Sec. 3.1
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-02
- **Text (verbatim):** "confidence decreased for tasks such as grain-boundary identification for which the available channels contained little explicit contrast"
- **Location:** Sec. 3.1; Fig. 3D
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D; Table S2
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "Across repeated analyses, the dominant semantic categories were domain state or response, domain-wall proximity, and contact- or stiffness-related variation"
- **Location:** Sec. 3.1; Table S3
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4B; Table S3
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-16

### B-04
- **Text (verbatim):** "The scientific concepts were more reproducible than their exact pixel-wise numerical realizations"
- **Location:** Sec. 3.1; S2.3
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4B, C; Table S4
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-05
- **Text (verbatim):** "The runs therefore agree on which regions to avoid, but not on the pixel-level ranking within the admissible region."
- **Location:** S2.3
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S4; Figs. S1, S2D
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group C: loop branch

### C-01
- **Text (verbatim):** "Repeated processing of the same file therefore returns an invariant numerical input to the subsequent interpretation step."
- **Location:** Sec. 3.2; S3.1
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S5
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "Agent confidence broadly followed the deterministic quality landscape defined by signal-to-noise ratio and quadrature residual"
- **Location:** Sec. 3.2; Fig. 6A
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6A, B; Tables S6, S7
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### C-03
- **Text (verbatim):** "Confidence had a standard deviation between 0.012 and 0.032 and a full range of at most 0.10 over ten repeats"
- **Location:** S3.3; Table S7
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Tables S5, S7
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "The repeated evaluations also showed consistent use of the underlying evidence"
- **Location:** Sec. 3.2; Fig. 6C, D; S3.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6C, D; Tables S8, S9
- **Supplementary material:** partly needed (keyword rules and generated texts)
- **Checklist items:** P-2, P-6, P-13

## Group D: autonomous run

### D-01
- **Text (verbatim):** "Starting from a broad scientific question concerning the relation between local domain structure and polarization switching, the system constructs spatial descriptors from multichannel imaging, selects and analyzes local hysteresis measurements"
- **Location:** Abstract; Sec. 3.4
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8; Tables S10, S11
- **Depends on:** A-02
- **Supplementary material:** partly needed
- **Checklist items:** P-22

### D-02
- **Text (verbatim):** "adapts the spectroscopy waveform"
- **Location:** Abstract; Sec. 3.4; Fig. 8B
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8B; Table S10
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "terminates the experiment when additional measurements cease to provide new evidence."
- **Location:** Abstract; Sec. 3.4, 3.5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8C; Note S1
- **Depends on:** D-04
- **Supplementary material:** partly needed
- **Checklist items:** P-18, P-21

### D-04
- **Text (verbatim):** "As the trajectory progressed, the novelty of newly sampled locations in criterion space generally decreased, indicating progressive saturation of the accessible representation"
- **Location:** Sec. 3.4; Fig. 8C
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8C
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-14

### D-05
- **Text (verbatim):** "the acquired loops remained suitable for interpretation. 11 of 13 off-field loops were classified as good and two as noisy, with agent confidence broadly following the deterministic signal-quality measures"
- **Location:** Sec. 3.4; Fig. 8D, E
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8D, E; Table S11
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19, P-20

### D-06
- **Text (verbatim):** "Reimplementing the coordinate selector from the stored criterion and validity maps reproduced the recorded pixel exactly for 11/13 loop measurements"
- **Location:** Sec. 3.5; Fig. 9A
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9A
- **Supplementary material:** fully needed to check; not held
- **Checklist items:** P-1

### D-07
- **Text (verbatim):** "removing it while keeping the criterion and spacing terms unchanged altered 10/13 selected locations, and 6 of the relocated sites fell on pixels with validity below 1"
- **Location:** Sec. 3.5; Fig. 9B
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9B
- **Supplementary material:** partly needed

### D-08
- **Text (verbatim):** "Any plan violating a bound was rejected and returned for correction before reaching the instrument."
- **Location:** Sec. 6.1
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; code not supplied
- **Supplementary material:** fully needed; not held

### D-09
- **Text (verbatim):** "The full decision-making traces for the presented end-to-end experiment are provided in the Supplementary Information"
- **Location:** Sec. 3.5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Table S10
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group E: scientific inference

### E-01
- **Text (verbatim):** "No admissible pixel had both polarization-state and wall-proximity scores below 0.33, and the same combination remained absent when both thresholds were increased to 0.40 or 0.50."
- **Location:** Sec. 3.5; Fig. 9C
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9C
- **Supplementary material:** not needed
- **Checklist items:** P-10

### E-02
- **Text (verbatim):** "The autonomous trajectory also identifies a confounding relationship between polarization state and domain-wall proximity and recognizes that the requested contrast is not independently represented within the available field of view."
- **Location:** Abstract; Sec. 3.5, 5
- **Type:** interpretation
- **Tier:** 3, a claim that an autonomous system recognized a limit of its own experiment
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.5 narrative; Fig. 9C
- **Depends on:** E-01
- **Supplementary material:** fully needed (agent reasoning); not held
- **Checklist items:** P-7, P-11, P-12

### E-03
- **Text (verbatim):** "Wall proximity and local phase heterogeneity correlated at r = +0.64 over the admissible frame and at r = +0.91 over the 13 measured sites"
- **Location:** Sec. 3.5; Fig. 9F
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9F; Table S10
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-04
- **Text (verbatim):** "systematic variations of response offset with polarization state"
- **Location:** Sec. 3.5; Fig. 9D
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9D
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19

### E-05
- **Text (verbatim):** "and of loop width across wall-proximity regimes"
- **Location:** Sec. 3.5; Fig. 9E
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9E
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Rapid advances..." | background, no testable claim |
| Abstract 2: "However, physical..." | A-01 |
| Abstract 3: "Quantitative analysis..." | A-01, A-03 |
| Abstract 4: "Here, we introduce..." | A-02 |
| Abstract 5: "Agentic components..." | A-02 |
| Abstract 6: "We implement..." | D-01 |
| Abstract 7: "Starting from..." | D-01, D-02, D-03 |
| Abstract 8: "The autonomous trajectory..." | E-02, E-01 |
| Abstract 9: "These results..." | A-04 |
| Sec. 5: "We developed..." | A-02 |
| Sec. 5: "In an autonomous PFM experiment..." | D-01, D-02, D-03 |
| Sec. 5: "The experiment also exposed..." | E-02 |
| Sec. 5: "Autonomous experimentation therefore..." | D-03, E-02 |

## Reading list

References 23, 40, 41, 42, 49, 50, plus sources the review brings in (Vasudevan 2017, Balke 2015).
