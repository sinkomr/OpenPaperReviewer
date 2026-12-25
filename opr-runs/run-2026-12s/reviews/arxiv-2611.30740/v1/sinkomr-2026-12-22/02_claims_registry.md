# Phase 2: Claims registry

## Group A: Device and switching physics

### A-01
- **Text (verbatim):** "STT-MTJs fabricated on 12-inch wafers in a commercial foundry using a standard 40-nm MRAM process"
- **Location:** Sec. 2.1, p. 5
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, 2b; Methods
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "The MTJ adopts a perpendicular CoFeB/MgO/CoFeB stack with a synthetic antiferromagnetic (SAF) reference structure. The MTJ exhibits two stable resistance states"
- **Location:** Sec. 2.1, p. 5; Fig. 2b, 2c
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 2c; EDX in Supplementary Figure 1a
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "supports write pulses as short as 5 ns (Supplementary Figure 1)."
- **Location:** Sec. 2.1, p. 5
- **Type:** quantity
- **Tier:** 1, routine for STT-MRAM
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Figure 1
- **Supplementary material:** fully needed, not available

### A-04
- **Text (verbatim):** "Within a simplified thermally activated STT switching model, the effective barrier can be described as"
- **Location:** Sec. 2.1, Eqs. 1-2, p. 5
- **Type:** model
- **Tier:** 1, textbook form
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1-2; refs
- **References cited for it:** [32], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-05
- **Text (verbatim):** "positive fields (B > 0) promote P-to-AP switching and negative fields (B < 0) suppress it."
- **Location:** Sec. 2.1, pp. 5-6; Fig. 2f, 2g
- **Type:** observation
- **Tier:** 1, expected sign
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f, 2g
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "The P and AP read-current levels are well separated, allowing individual switching events to be distinguished (Supplementary Figure 2)."
- **Location:** Sec. 2.1, p. 6
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Figure 2
- **Supplementary material:** fully needed, not available

## Group B: Field sensing

### B-01
- **Text (verbatim):** "The P_sw(B, V_write) LUT covers a sensing range of ±40 mT"
- **Location:** Sec. 2.1, p. 6; Abstract; Fig. 2g
- **Type:** quantity
- **Tier:** 2, new performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-02
- **Text (verbatim):** "with an average sensitivity = 2.91%/mT within the P_sw = 0.2−0.8 operating region."
- **Location:** Sec. 2.1, p. 6; Abstract; Fig. 2g
- **Type:** quantity
- **Tier:** 1, ordinary magnitude
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### B-03
- **Text (verbatim):** "In our device, the sensing window is instead shifted directly by V_write."
- **Location:** Sec. 2.1, p. 7; Abstract
- **Type:** observation
- **Tier:** 1, follows from STT
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "This tunability alleviates the fixed sensitivity–range constraint of conventional tunneling magnetoresistance sensing"
- **Location:** Abstract; Sec. 1, p. 3
- **Type:** interpretation
- **Tier:** 2, comparative performance claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g; Table S1
- **References cited for it:** [34], [35]
- **Depends on:** B-01, B-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-23, P-24

### B-05
- **Text (verbatim):** "The LUT offers a favorable combination of sensing range and sensitivity compared with conventional magnetoresistive sensors (Table S1)."
- **Location:** Sec. 2.1, pp. 6-7
- **Type:** comparison
- **Tier:** 2, comparative
- **Headline:** no
- **Evidence offered in the paper:** Table S1
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-23

### B-06
- **Text (verbatim):** "As the number of sensing cycles N increases, the extracted magnetic field converges toward the applied value (Figure 3c)."
- **Location:** Sec. 2.2, p. 7; Fig. 3c
- **Type:** observation
- **Tier:** 1, counting statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-07
- **Text (verbatim):** "consistent readout is obtained by using 10^3, 10^4, and 10^5 sensing cycles, without observable drift (Figure 3d)."
- **Location:** Sec. 2.2, p. 7; Fig. 3d
- **Type:** observation
- **Tier:** 1, short stability test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-08
- **Text (verbatim):** "increasing N therefore improves the field resolution at the cost of a longer sensing time"
- **Location:** Sec. 2.2, p. 7
- **Type:** interpretation
- **Tier:** 1, binomial statistics
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3; Fig. 3e
- **References cited for it:** [36], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### B-09
- **Text (verbatim):** "Minimum detectable field B_min as a function of the number of sensing cycles N."
- **Location:** Fig. 3e and caption, p. 8
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e; Eq. 3; Supplementary Figure 4
- **References cited for it:** [37]
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-4, P-21

### B-10
- **Text (verbatim):** "In each reset–write–read cycle, the MTJ state is read by a pre-charge sense amplifier (PCSA)"
- **Location:** Sec. 2.2, p. 7; Fig. 3a
- **Type:** method
- **Tier:** 1, routine circuit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a schematic only
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Spike encoding

### C-01
- **Text (verbatim):** "such stochastic switching also directly transduces analog magnetic stimuli into neural spikes, integrating magnetic sensing, nonlinear rate encoding, and spike generation within the same device."
- **Location:** Abstract; Sec. 2.3; Sec. 2.5
- **Type:** interpretation
- **Tier:** 2, device-function claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2f, 3b, 4a
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-02
- **Text (verbatim):** "Because P_sw varies sigmoidally with the magnetic field, the spike rate also exhibits a sigmoidal response"
- **Location:** Sec. 2.3, p. 8; Fig. 4a
- **Type:** observation
- **Tier:** 1, expected
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** A-05
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "Its physical encoding capability is experimentally validated by reconstructing magnetic inputs from measured spike trains using the Neural Engineering Framework (NEF)."
- **Location:** Sec. 1, p. 4; Abstract
- **Type:** method
- **Tier:** 2, validation claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b; SI Section 5
- **References cited for it:** [40], [41]
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-7, P-9

### C-04
- **Text (verbatim):** "the NEF-decoding output B_decode agrees well with the input magnetic fields B_in, with a mean absolute error of 0.544 mT (1.36% FS) over the tested range from −20 to 20 mT."
- **Location:** Sec. 2.3, p. 9; Fig. 4b
- **Type:** quantity
- **Tier:** 1, small data set
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-05
- **Text (verbatim):** "Increasing this ratio from 5 to 50 reduces the encoding error by approximately 50%"
- **Location:** Sec. 2.3, p. 9; Fig. 4e
- **Type:** quantity
- **Tier:** 1, averaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d, 4e
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-17

### C-06
- **Text (verbatim):** "Increasing the number of MTJs per SSN from one to five reduces the encoding error by approximately 50%"
- **Location:** Sec. 2.3, p. 9; Fig. 4g
- **Type:** quantity
- **Tier:** 1, averaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f, 4g
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-17, P-22

### C-07
- **Text (verbatim):** "The NEF results verify that the SSN can serve as a compact stochastic-spike front end and provide a direct path toward downstream SNN processing."
- **Location:** Sec. 2.3, p. 9
- **Type:** interpretation
- **Tier:** 2, system-readiness claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-03, C-05, C-06
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-12, P-22

### C-08
- **Text (verbatim):** "Owing to the binary MTJ output and minimal peripheral circuitry, the SSN eliminates the need for separate multibit digitization and stochastic spike-generation stages."
- **Location:** Sec. 2.3, p. 9; Sec. 2.5
- **Type:** interpretation
- **Tier:** 2, circuit-level claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; Supplementary Figure 5
- **Depends on:** C-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-14

### C-09
- **Text (verbatim):** "The estimated transistor count is reduced by a factor of approximately 170 compared with a conventional digital sensor-to-spike chain (Supplementary Figure 5)."
- **Location:** Sec. 2.3, p. 9
- **Type:** quantity
- **Tier:** 2, comparative estimate
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Figure 5
- **Supplementary material:** fully needed, not available

## Group D: Array simulation

### D-01
- **Text (verbatim):** "With optimized encoding, a 10×10 SSN array achieves 90.7% accuracy for contactless magnetic trajectory recognition"
- **Location:** Abstract; Sec. 2.4; Fig. 5g
- **Type:** quantity
- **Tier:** 2, system result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Methods
- **Depends on:** C-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-25

### D-02
- **Text (verbatim):** "With an encoding ratio of 5 and one MTJ per SSN, the SNN achieves a test accuracy of 87.2% after 60 epochs (Figure 5g)."
- **Location:** Sec. 2.4, p. 11
- **Type:** model
- **Tier:** 1, simulation output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5g
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "the optimized SNN also reaches the same accuracy with approximately 53% fewer training epochs."
- **Location:** Sec. 2.4, p. 11
- **Type:** comparison
- **Tier:** 1, simulation output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5g
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-25

### D-04
- **Text (verbatim):** "a direct-encoding software SNN achieves a test accuracy of 92.1% on the same task. These results show that the SSN-generated spikes can support SNN-based processing with classification performance comparable to software-based reference models."
- **Location:** Sec. 2.4, p. 11
- **Type:** comparison
- **Tier:** 1, simulation comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5g
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "The magnetic field of the moving source was modeled using a simplified spatial profile,[43,44] with a maximum out-of-plane magnetic field of B_max = 20 mT directly beneath the source."
- **Location:** Methods, p. 14; Eq. 4; Fig. 5a
- **Type:** model
- **Tier:** 1, modelling choice
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4-5
- **References cited for it:** [43], [44]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### D-06
- **Text (verbatim):** "System-level validation further demonstrates accurate contactless magnetic-trajectory recognition with strong robustness to device variation."
- **Location:** Sec. 2.5, p. 12
- **Type:** significance
- **Tier:** 2, robustness claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-01
- **Supplementary material:** not needed (no supplementary item is pointed to)
- **Checklist items:** P-14, P-22

## Group E: Context, novelty and implications

### E-01
- **Text (verbatim):** "we introduce a stochastic magnetic sensing paradigm that exploits the thermally activated switching of STT-MTJs to directly encode magnetic stimuli into neural-compatible spikes."
- **Location:** Sec. 1, p. 3; Sec. 2.5 ("establish stochastic switching as a new paradigm")
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** whole paper
- **References cited for it:** [25], [26], [27]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "direct transduction of magnetic stimuli into neural-compatible spikes through the sensing process itself and processing such device-native spike encoding for array-level neuromorphic computing remain largely unexplored."
- **Location:** Sec. 1, p. 3; Abstract sentence 2
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** survey of refs 25-28
- **References cited for it:** [25], [26], [27], [28]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "These results establish a scalable, MRAM-compatible route towards integrated sensing and neural processing for magnetic edge intelligence."
- **Location:** Abstract; Sec. 2.5
- **Type:** significance
- **Tier:** 2, implication
- **Headline:** yes
- **Evidence offered in the paper:** A-01; refs 45-50
- **Depends on:** C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20, P-22

### E-04
- **Text (verbatim):** "artificial sensory neurons have emerged in edge intelligence systems to directly encode physical stimuli into spike trains for downstream neuromorphic computing,[6,7]"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [6], [7]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "an STT-MTJ switches probabilistically between its magnetic states, a behavior previously exploited for Ising machines,[29] true random number generators (TRNGs),[30] and neuromorphic computing.[31]"
- **Location:** Sec. 1, p. 3
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [29], [30], [31]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "Magnetic fields enable non-contact sensing through nonmagnetic materials"
- **Location:** Abstract sentence 1
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** established physics; refs 15-19
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Magnetic fields enable..." | E-06 |
| Abstract 2: "Magnetic edge intelligence requires..." | E-02 |
| Abstract 3: "Here, we demonstrate..." | A-01, C-01 |
| Abstract 4: "With magnetic-field-modulated..." | A-05, B-03 |
| Abstract 5: "This tunability alleviates..." | B-04, B-01, B-02 |
| Abstract 6: "More importantly, such stochastic..." | C-01 |
| Abstract 7: "The sigmoidal spike-rate..." | C-02, C-03 |
| Abstract 8: "With optimized encoding..." | D-01, D-04 |
| Abstract 9: "These results establish..." | E-03 |
| Sec. 2.5: "We demonstrate an SSN..." | A-01, C-01 |
| Sec. 2.5: "Unlike conventional TMR..." | B-03, B-04 |
| Sec. 2.5: "The same switching process..." | C-01 |
| Sec. 2.5: "This unified sensing..." | C-08 |
| Sec. 2.5: "System-level validation..." | D-01, D-06 |
| Sec. 2.5: "These results establish..." | E-01, E-03 |

## Reading list

References 27, 25, 26, 37, 43, 44, 6, 7, 34, 35.
