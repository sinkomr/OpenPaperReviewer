# Claims registry

## Group A: Platform

### A-01
- **Text (verbatim):** "we constructed a simple, easy-to-deploy automated experimentation platform that focuses not on full autonomy but on the reliable automation and quantitative recording of experimental processes."
- **Location:** Abstract; Sec. 5
- **Type:** method
- **Tier:** 2, a new system needs demonstrated performance
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2 and 3, Figs. 1-5, 8, 9
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### A-02
- **Text (verbatim):** "it automatically generates device control code according to the experimental objective (Figure 1(a))."
- **Location:** Sec. 2.1, p. 3
- **Type:** method
- **Tier:** 2, performance of a generator
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-03
- **Text (verbatim):** "Constraining the output of the LLM to a structured JSON format suppresses variability in generation and enables programmatic validation before execution [27]."
- **Location:** Sec. 2.1, p. 3
- **Type:** citation
- **Tier:** 1, established technique
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [27]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "the platform also supports voice input (Figure 2)."
- **Location:** Sec. 2.2
- **Type:** method
- **Tier:** 1, routine feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The environmental and motion data obtained from these sensors are recorded as time-series data with timestamps, which facilitates their association with each experimental operation and subsequent analysis."
- **Location:** Sec. 2.3, p. 4
- **Type:** method
- **Tier:** 1, routine logging
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-10

### A-06
- **Text (verbatim):** "the robot arms and electric pipettes are detected by YOLOv8 [28] fine-tuned on images of these devices, and the state of the experiment is recorded as image data (Figure 3(b))."
- **Location:** Sec. 2.3
- **Type:** method
- **Tier:** 1, routine detector
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** [28]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-07
- **Text (verbatim):** "The temperature of the hot-plate stirrers can be set from room temperature to 400 ◦ C."
- **Location:** Sec. 2.5, p. 6
- **Type:** method
- **Tier:** 1, instrument specification
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-08
- **Text (verbatim):** "One robot arm and one electric pipette are assigned to each of solutions 1 and 2, which prevents cross-contamination between the solutions."
- **Location:** Sec. 2.5, p. 6
- **Type:** method
- **Tier:** 1, design argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-09
- **Text (verbatim):** "The platform lowers the programming barrier through the automatic generation of control code by an AI agent, and the CAD-design barrier by sharing a design bank"
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 2, a claim about users
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-02
- **Supplementary material:** not needed

### A-10
- **Text (verbatim):** "All control code, CAD models, and documentation are made publicly available"
- **Location:** Abstract; Data and code availability
- **Type:** method
- **Tier:** 1, checkable statement
- **Headline:** yes
- **Evidence offered in the paper:** repository link
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group B: Synthesis and characterisation

### B-01
- **Text (verbatim):** "In ten repeated experiments, the dispensed masses of solutions 1 and 2 were measured to be 4.80 ± 0.14 g and 4.51 ± 0.12 g, respectively"
- **Location:** Sec. 3.1, p. 8
- **Type:** quantity
- **Tier:** 1, balance readings
- **Headline:** no
- **Evidence offered in the paper:** text only
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-19, P-24

### B-02
- **Text (verbatim):** "The difference between the mean dispensed masses of solutions 1 and 2 arises from the difference in the density between the two solutions"
- **Location:** Sec. 3.1, p. 8
- **Type:** interpretation
- **Tier:** 1, elementary
- **Headline:** no
- **Evidence offered in the paper:** text
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-03
- **Text (verbatim):** "A white suspension phase was observed in all synthesis experiments performed in this study."
- **Location:** Sec. 3.1; Abstract
- **Type:** observation
- **Tier:** 1, visual observation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6, 8
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "X-ray diffraction measurements confirmed that it was ZIF-8."
- **Location:** Abstract; Sec. 3.2; Fig. 9a
- **Type:** interpretation
- **Tier:** 1, standard phase identification
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9a
- **References cited for it:** [30]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-22

### B-05
- **Text (verbatim):** "The white suspension phase of ZIF-8 was concentrated in the lower part of the vial, with a supernatant above it. This distribution was also clearly captured in the depth profile"
- **Location:** Sec. 3.1, p. 8
- **Type:** observation
- **Tier:** 1, visual observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, d
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "because the present samples were white, no contrast difference due to the illumination color was observed (Figure 6(c))."
- **Location:** Sec. 3.1, p. 8
- **Type:** observation
- **Tier:** 1, visual observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c, d
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-07
- **Text (verbatim):** "comparing transmitted-light intensity profiles along the depth direction (Figure 6(d)) enable intuitive and quantitative evaluation of, for example, interface positions and concentration fluctuations."
- **Location:** Sec. 2.6, p. 7
- **Type:** method
- **Tier:** 2, measurement capability
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6d
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

## Group C: Dispensing-speed dependence

### C-01
- **Text (verbatim):** "nominal average dispensing speeds of approximately 1, 3.5, and 11 mL/s; for the 5 mL dispensed in this study, the estimated dispensing times are approximately 5, 1.5, and 0.5 s."
- **Location:** Sec. 3.2, p. 9
- **Type:** quantity
- **Tier:** 1, derived from a data sheet
- **Headline:** no
- **Evidence offered in the paper:** text
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### C-02
- **Text (verbatim):** "the position of the interface between the suspension phase and the supernatant depended strongly on the dispensing speed."
- **Location:** Sec. 3.2, p. 9; Fig. 8
- **Type:** observation
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-16

### C-03
- **Text (verbatim):** "the variation within each condition was much smaller than the differences between the conditions."
- **Location:** Sec. 3.2, p. 9
- **Type:** comparison
- **Tier:** 2, carries the repeatability argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17

### C-04
- **Text (verbatim):** "This result suggests that the observed differences among the suspensions originate mainly from the dispensing speed of solution 2 rather than from random run-to-run variability or temporal changes in the solutions."
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, alternating order
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8

### C-05
- **Text (verbatim):** "its particle size distribution depends strongly on the solution dispensing speed of the electric pipette"
- **Location:** Abstract; Sec. 3.2; Fig. 9b
- **Type:** interpretation
- **Tier:** 2, new result in a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9b
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-20

### C-06
- **Text (verbatim):** "This dependence was reproduced in repeated runs, confirming the repeatability of the automated synthesis."
- **Location:** Abstract; Sec. 3.2
- **Type:** interpretation
- **Tier:** 2, replication claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8; text on two syntheses
- **Depends on:** C-05, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-07
- **Text (verbatim):** "The apparent Scherrer crystallite size, estimated from Gaussian fits to the (011) reflection (K = 0.9) without correction for instrumental broadening, was 25–36 nm for all samples and showed no systematic dependence"
- **Location:** Sec. 3.2, p. 9-10
- **Type:** quantity
- **Tier:** 1, routine analysis
- **Headline:** no
- **Evidence offered in the paper:** text; Fig. 9a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

## Group D: Interpretation

### D-01
- **Text (verbatim):** "These results demonstrate that the dispensing speed of solution 2 is an important parameter governing the particle formation of ZIF-8."
- **Location:** Sec. 3.2, p. 10
- **Type:** interpretation
- **Tier:** 2, causal statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 8, 9
- **Depends on:** C-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-02
- **Text (verbatim):** "this tendency can be attributed to the effect of the dispensing speed on the balance between nucleation and crystal growth in the initial stage of the reaction [34–36]."
- **Location:** Sec. 4, p. 10
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [34], [35], [36]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "the apparent crystallite size was much smaller than the hydrodynamic size measured by DLS"
- **Location:** Sec. 4, p. 10
- **Type:** comparison
- **Tier:** 1, comparison of two numbers
- **Headline:** no
- **Evidence offered in the paper:** text, Fig. 9b
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-04
- **Text (verbatim):** "the observed dependence of the particle size on the dispensing speed mainly reflects the assembly or aggregation of crystallites rather than the growth of individual crystallites."
- **Location:** Sec. 4, p. 11
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Scherrer vs DLS
- **Depends on:** C-07, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### D-05
- **Text (verbatim):** "This tendency was reproduced in two independent syntheses for each condition and is consistent with the observations of the suspensions (Figure 8)."
- **Location:** Sec. 3.2, p. 10
- **Type:** comparison
- **Tier:** 2, cross-check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8; second synthesis not shown
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-23

### D-06
- **Text (verbatim):** "the opposite trend, smaller particles at longer addition times, has been reported for a surfactant-free aqueous synthesis with the reverse addition order [22]"
- **Location:** Sec. 4, p. 11
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [22]
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "both decreasing and increasing particle size with faster addition have been observed within a single automated study depending on the precursor concentration and addition order [21]."
- **Location:** Sec. 4, p. 11
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [21]
- **Supplementary material:** not needed

## Group E: Context and significance

### E-01
- **Text (verbatim):** "Full autonomy of materials experiments is anticipated, but its technical hurdles are high and its adoption remains limited."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, common view
- **Headline:** no
- **Evidence offered in the paper:** citation in Sec. 1
- **References cited for it:** [19]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "which is a parameter that is difficult to control or record in manual operation."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, common knowledge
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "In the previous report on ZIF-8 synthesis referenced in this study [32], the mixing operation is described as “solution 2 was slowly added to solution 1,” but no specific values are given"
- **Location:** Sec. 4, p. 11
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [32]
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "the control and recording of process parameters that are rarely quantified in manual work can govern the quality of materials data."
- **Location:** Abstract; Sec. 4
- **Type:** significance
- **Tier:** 2, general inference
- **Headline:** yes
- **Evidence offered in the paper:** speed result
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-05
- **Text (verbatim):** "It can also record, in an integrated manner, liquid-addition conditions, temperature, stirring conditions, mass changes, sensor data, and image data."
- **Location:** Sec. 4, p. 11
- **Type:** method
- **Tier:** 2, central capability
- **Headline:** no
- **Evidence offered in the paper:** asserted; only mass mean shown
- **Depends on:** A-05, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-10

### E-06
- **Text (verbatim):** "The automated experimentation platform presented in this study is simple yet highly versatile and reproducible, and can be deployed relatively easily."
- **Location:** Sec. 4, p. 11
- **Type:** significance
- **Tier:** 2, general capability
- **Headline:** no
- **Evidence offered in the paper:** one two-liquid demonstration
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "Data-driven materials development requires..." | background premise, covered with E-01 |
| Abstract 2: "Full autonomy..." | E-01 |
| Abstract 3: "In this study, we constructed..." | A-01 |
| Abstract 4: "Specifically, commercially available..." | A-01, A-02 |
| Abstract 5: "As a demonstration..." | A-01, B-04 |
| Abstract 6: "A white suspension phase..." | B-03, B-04 |
| Abstract 7: "We also found..." | C-05, E-02 |
| Abstract 8: "This dependence was reproduced..." | C-06 |
| Abstract 9: "This result is a good example..." | E-04 |
| Abstract 10: "All control code..." | A-10 |
| Impact statement | C-05, C-06, E-04 |
| Conclusion: platform consists of agent, monitoring, CAD bank | A-02, A-05, A-06, A-09 |
| Conclusion: size distribution depends strongly | C-05 |
| Conclusion: importance of recording; platform effective | E-04, E-05, A-01 |

## Reading list

[32] Missaoui, [22] Kim, [21] Smales, [29] Sartorius, [33] Wang, [27] Willard and Louf, [35] Cravillon.
