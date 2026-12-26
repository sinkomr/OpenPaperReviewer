# Phase 2: Claims registry

Page numbers are PDF pages. Tier 1 = routine, 2 = substantial, 3 = exceptional (rubric). No claim was judged tier 3: the paper reports an incremental result within an established framework (oxide RRAM, NeuroSim-style synapse modelling).

## Group A: Film characterization and oxygen vacancies

### A-01
- **Text (verbatim):** "confirms a predominantly face centred cubic (fcc) NiOx phase with broadened reflections centered at 2θ = 37.23◦, 43.28◦, and 62.84◦"
- **Location:** Sec. 3.1, p. 13; Fig. 1b
- **Type:** observation
- **Tier:** 1, routine powder-XRD phase identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; JCPDS 78-0643 cited by number only
- **References cited for it:** [33]–[35]
- **Supplementary material:** not needed
- **Checklist items:** P-32, P-16, P-18

### A-02
- **Text (verbatim):** "indicate a nanocrystalline film morphology and strain effects induced by the underlying Pt(111) bottom electrode"
- **Location:** Sec. 3.1, p. 13
- **Type:** interpretation
- **Tier:** 1, routine inference from peak widths
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b only; no grain-size or strain analysis
- **References cited for it:** [33]–[35]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-32, P-8

### A-03
- **Text (verbatim):** "Fitting using thickness value of ≈ 17 nm (black plot) for the NiOx layer matches with experimental measurement."
- **Location:** Sec. 3.1, p. 13; Fig. 1c
- **Type:** quantity
- **Tier:** 2, this thickness is the paper's proposed reason for forming-free behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (measured vs calculated reflectivity); fit parameters density 5.14 g/cm3 and roughness ≈ 0.1 nm; no uncertainty
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-18

### A-04
- **Text (verbatim):** "component (Vo) contributes to 8.02% of the net spectrum whereas lattice oxygen associated with Ni2+ and Ni3+ contribute to 24.71% and 37.40%"
- **Location:** Sec. 3.1, p. 15; Table 3; Fig. 1f
- **Type:** quantity
- **Tier:** 1, routine peak-area result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f, Table 3
- **References cited for it:** [42]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11, P-17, P-31

### A-05
- **Text (verbatim):** "we confirm the presence of oxygen vacancies in our materials stack using X-ray photo-electron spectroscopy (XPS)"
- **Location:** Abstract; Sec. 3.1, p. 15 ("This confirms the presence of oxygen vacancies")
- **Type:** interpretation
- **Tier:** 2, a defect-chemistry assignment that the paper uses as mechanistic evidence
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1e, f; Table 3; assignment by reference to [42]
- **References cited for it:** [39]–[47]
- **Depends on:** A-04
- **Supplementary material:** partly needed (C 1s scan said to be in Section S3 is not present)
- **Checklist items:** P-8, P-9, P-11, P-13, P-31

### A-06
- **Text (verbatim):** "These numbers show the extent of oxygen vacancies in the deposited thin film stack."
- **Location:** Sec. 3.1, p. 15
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the ratios Vo/Ni2+ = 0.325 and Vo/Ni3+ = 0.215 computed from Table 3
- **References cited for it:** none
- **Depends on:** A-04, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

## Group B: Binary switching

### B-01
- **Text (verbatim):** "we experimentally report forming-free binary switching between a high resistance state (HRS) and a low resistance state (LRS)"
- **Location:** Abstract; Sec. 1 p. 3–4; Sec. 3.2 p. 16–18; Conclusion p. 28; Fig. 2b
- **Type:** observation
- **Tier:** 2, a new result within an established framework; "forming-free" needs a virgin-device first sweep
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b (cycles 1 to 200 plotted, first cycle labelled), Fig. S3; no statement that the device was virgin, no compliance current
- **References cited for it:** [9], [10], [13], [18] (comparison)
- **Supplementary material:** partly needed (Fig. S3), available
- **Checklist items:** P-6, P-8, P-13, P-24, P-25

### B-02
- **Text (verbatim):** "Set transition (transition from HRS to LRS) is observed only under positive voltage sweep, while reset transition (transition from LRS to HRS) is observed only under negative voltage sweep as shown."
- **Location:** Sec. 3.2, p. 16; Fig. 2b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "Set and reset voltages are centered roughly around 0.5 V and -0.5 V respectively with very narrow dispersion."
- **Location:** Sec. 3.2, p. 17; Fig. 2c
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c (μ = 0.4398 V and σ/μ = 0.223 for set; μ = −0.4926 V and σ/μ = 0.1517 for reset; 1000 cycles; 0.1 V bins)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17, P-23

### B-04
- **Text (verbatim):** "The limited variation in these switching voltage values indicates low cycle-to-cycle variability, which is essential for reliable device operation."
- **Location:** Sec. 3.2, p. 17; Sec. 1 p. 3; Conclusion p. 28; Fig. 2c–e
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (the abstract does not mention cycle-to-cycle variability; settled in Phase 3 so that severity follows the headline rule)
- **Evidence offered in the paper:** Fig. 2c–e (1000 cycles, one device); Fig. 3d, e (about 10 cycles up to cycle 200); no benchmark for "low"
- **References cited for it:** none
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-21, P-22, P-23

### B-05
- **Text (verbatim):** "reported very low device-to-device variation"
- **Location:** Sec. 1, p. 4 (also p. 3 "demonstrated this switching across 15 devices"; Conclusion p. 28 "low cycle-to-cycle and device-to-device variation"); Fig. 2g
- **Type:** observation
- **Tier:** 2
- **Headline:** no (the abstract does not mention device-to-device variation; settled in Phase 3 so that severity follows the headline rule)
- **Evidence offered in the paper:** Fig. 2g (15 devices; σ/μ = 0.58452 for Gmax and 0.496 for Gmin) and the text p. 18, which calls the variations "noticeable"
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16, P-20, P-21

### B-06
- **Text (verbatim):** "the two distributions remain well separated with … negligible overlap and significant memory window, ensuring reliable distinction between the HRS and LRS states"
- **Location:** Sec. 3.2, p. 17–18; Fig. 2d, e
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, e (HRS μ = 2.57 mS, LRS μ = 66.9 mS at 0.2 V)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17, P-19

### B-07
- **Text (verbatim):** "HRS and LRS states are found to be stable at least up to 104 s under continuous read bias."
- **Location:** Sec. 3.2, p. 18; Fig. 2f; Table 1
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f (0–10^4 s, 0.2 V read); gives "Gmax/Gmin ≈ 10X"
- **References cited for it:** none
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18, P-26

### B-08
- **Text (verbatim):** "We do not require forming in our device probably because of the relatively lower thickness of the oxide layer in our device"
- **Location:** Sec. 3.2, p. 18
- **Type:** interpretation
- **Tier:** 1, hedged ("probably")
- **Headline:** no
- **Evidence offered in the paper:** thickness ≈ 17 nm vs 50 nm in [13], [18]; no thickness series
- **References cited for it:** none
- **Depends on:** A-03, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### B-09
- **Text (verbatim):** "LRS conductance is centered around roughly 0.07 S or 70 mS (≈ 23 times higher than mean HRS)"
- **Location:** Sec. 3.2, p. 17; Fig. 2d, e; Table 1
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, e histogram statistics
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-10
- **Text (verbatim):** "0.5 V being a relatively low voltage magnitude, this shows that our device is suitable for low voltage and low energy operation."
- **Location:** Sec. 3.2, p. 17
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** set/reset voltages only; no current, power or energy per operation given
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14, P-15

## Group C: Conduction mechanism

### C-01
- **Text (verbatim):** "confirmed that filaments of oxygen vacancies do contribute to this memristive behaviour [24–27]"
- **Location:** Sec. 1, p. 4; compare Sec. 3.1, p. 15 ("role of Ag+ ions (conductive bridge) in filament formation … cannot be ignored")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (the abstract states only the presence of vacancies; judged by A-05)
- **Evidence offered in the paper:** XPS of the as-deposited film (Fig. 1); cited compact-model papers [24]–[27]; no measurement on a switched device
- **References cited for it:** [24]–[27]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-25, P-31

### C-02
- **Text (verbatim):** "In regime I, the slope is close to 1, indicating Ohmic conduction"
- **Location:** Sec. 3.2, p. 20; Fig. 3a, b
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, b (slopes 1.06 and 1)
- **References cited for it:** [14], [48]–[51]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### C-03
- **Text (verbatim):** "The linear dependence of ln(I) on V 1/2, as suggested by the linear fitting with minimal error, indicates the contribution of Schottky emission to charge transport in this regime"
- **Location:** Sec. 3.2, p. 20; Fig. 3c
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c (V^1/2 ≈ 0.35–0.62); no fit quality value, no temperature dependence
- **References cited for it:** [14], [49]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-27

### C-04
- **Text (verbatim):** "This behavior is consistent with trap-controlled space-charge-limited conduction (T-SCLC), where the injected carriers progressively occupy the available trap states, resulting in a rapid increase in current"
- **Location:** Sec. 3.2, p. 20; Fig. 3a, b, d, e
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** regime III slope ≈ 3 (set) and 2.8 (reset) in Fig. 3a, b; Fig. 3d, e show 1.9 to 4.0
- **References cited for it:** [49], [52]–[54]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-27

## Group D: Pulse-driven intermediate states

### D-01
- **Text (verbatim):** "pulse-driven modulation (long-term potentiation (LTP), long-term depression (LTD)) through 30 intermediate synaptic states between HRS and LRS"
- **Location:** Sec. 1, p. 4; Sec. 3.3, p. 21; Fig. 4a–c
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a–c (eight cycles of 30 LTP then 30 LTD pulses, +0.3 V / −0.3 V, 200 ns); Fig. S4
- **References cited for it:** none
- **Supplementary material:** partly needed (Fig. S4), available
- **Checklist items:** P-19, P-20, P-28, P-29

### D-02
- **Text (verbatim):** "without the requirement of a forming step, we demonstrate pulse-driven modulation"
- **Location:** Sec. 1, p. 4; abstract ("forming-free pulse-driven modulation"); Conclusion p. 28
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Sec. 3.3 says the pulse data are from "the same device in Figure 2(a)"; no pulse data on a virgin device
- **References cited for it:** none
- **Depends on:** D-01, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-24

### D-03
- **Text (verbatim):** "30 intermediate synaptic states between HRS and LRS (~ 5-bit synaptic weight resolution)"
- **Location:** Abstract; Sec. 1 p. 4, 6; Conclusion p. 28
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, b (30 LTP pulses); Fig. 4a gives min/mean/max over 8 cycles; no read-verify or distinguishability analysis
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-20, P-23, P-28

### D-04
- **Text (verbatim):** "The plot shows that … variation is minimal."
- **Location:** Sec. 3.3, p. 21; Fig. 4a, c
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (min/max bars) and 4c (heat map), 8 cycles, one device
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-23

### D-05
- **Text (verbatim):** "Many of these states are measured to be stable at least up to 103 seconds confirming their non-volatility"
- **Location:** Abstract; Sec. 3.3, p. 23; Fig. 4d
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d (15 of 30 states, 0 to 1000 s, 3D plot)
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-18, P-22, P-26

### D-06
- **Text (verbatim):** "we obtain: Ap = 0.3499, αp = 3.3725, Ad = 0.1413, αd = 5.6910"
- **Location:** Sec. 3.3, p. 22; Fig. 4b
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** fit of Eqs. (1), (2) to the 8th cycle only; no uncertainties; mapping table of [31], [32] not shown
- **References cited for it:** [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11

### D-07
- **Text (verbatim):** "Change in conductance is more sudden for LTP than LTD as also observed in Figure 4(a), (b). This explains lower … factor reported for LTP compared to LTD."
- **Location:** Sec. 3.3, p. 23; Fig. 4a, b
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, b; αp = 3.37 < αd = 5.69
- **References cited for it:** none
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-08
- **Text (verbatim):** "Experimental data presented in Figure 4(b), (d) show that the NiOx RRAM device in this work can store 4-5 bits of synaptic weight (16-32 intermediate states)."
- **Location:** Sec. 3.4, p. 27
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (one cycle), 4d (15 states)
- **References cited for it:** none
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-28

## Group E: Neural-network simulation

### E-01
- **Text (verbatim):** "we show successful data classification on MNIST and CIFAR-10 data sets using a multi-layer perceptron (MLP) model and a convolution neural network (CNN) model respectively"
- **Location:** Abstract; Sec. 3.4, p. 24–27; Fig. 6
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a, b (MNIST 93.6 % at 5 bits and 89.1 % at 4 bits; CIFAR-10 83.1 % at 5 bits and 67.9 % at 4 bits, at αp = 3.35); training accuracies 99.16 % and 92.23 %; no software test baseline
- **References cited for it:** [28]–[32]
- **Depends on:** D-03, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-17, P-21, P-30

### E-02
- **Text (verbatim):** "while a 4-bit device is sufficient to obtain high test accuracy for MNIST digits (since it’s a simpler classification task), at least a 5-bit device is needed to obtain reasonably high-test accuracy (above 80 %) for the CIFAR-10 data set"
- **Location:** Sec. 3.4, p. 27; Fig. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, b circled cells
- **References cited for it:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-30

### E-03
- **Text (verbatim):** "non-linearity factor of LTP (αP ) is approximately 3.35"
- **Location:** Sec. 3.4, p. 27
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b gives αp = 3.3725 (p. 22)
- **References cited for it:** none
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-04
- **Text (verbatim):** "We have simulated the MLP and the CNN in the on-chip inference mode [1–4], with the synaptic weights of these ANN models calibrated against our experimentally measured LTP-LTD characteristics"
- **Location:** Sec. 1, p. 9; Sec. 2.3; Sec. 3.4
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** description on p. 12, 23–25; no code
- **References cited for it:** [1]–[4], [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-30

## Group F: Comparison with prior work and significance

### F-01
- **Text (verbatim):** "most prior experimental reports (including reports both on solution-processing-based and sputtering-based RRAM devices) require forming to … exhibit non-volatility"
- **Location:** Abstract; Sec. 1, p. 3; Tables 1–2
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Tables 1 and 2 (nine prior NiOx stacks, six solution-processed and three sputtered; forming "Yes" in six rows, "Not clearly mentioned" in three)
- **References cited for it:** [9], [10], [13], [18]
- **Supplementary material:** partly needed (Tables ST1–ST3), available
- **Checklist items:** P-16, P-33

### F-02
- **Text (verbatim):** "Avoiding forming reduces variability, eliminates the need for high voltage pulses, and makes the crossbar array design simpler."
- **Location:** Abstract; Sec. 1, p. 3; Conclusion p. 28
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; the paper fabricates no crossbar array and does not compare formed with unformed devices
- **References cited for it:** [22], [23]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### F-03
- **Text (verbatim):** "very few non-volatile intermediate states (only about 2-3 states) with high retention time have been reported in both solution-processed and sputtered NiOx devices even after carrying out the electroforming step first"
- **Location:** Sec. 1, p. 6; Table 2
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 2 (3 to 4 states for Chu, Sarkar, Ma, Kannan)
- **References cited for it:** [9], [10], [15], [16], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-33

### F-04
- **Text (verbatim):** "If intermediate states are measured through the application of pulses before carrying out forming, the states are found to be volatile because of the formation of weak filaments that disintegrate [13,14]"
- **Location:** Sec. 1, p. 3; Table 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 2 (Li: decays in ≈ 400 s; Hadiyal: ≈ 100 s; Park: ≈ 250 s; Mondal: ≈ 10 s)
- **References cited for it:** [13], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### F-05
- **Text (verbatim):** "carrying out electro-forming first to operate RRAM devices as NVM synapses in a crossbar array requires complicated peripheral circuitry to apply a large forming voltage and handle device-to-device variations related to the forming voltage [22,23]"
- **Location:** Sec. 1, p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [22], [23] only
- **References cited for it:** [22], [23]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### F-06
- **Text (verbatim):** "this is one of the few reports of forming-free occurrence of non-volatile binary states (HRS, LRS) and non-volatile intermediate states in NiO RRAM devices"
- **Location:** Conclusion, p. 28
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Tables 1–2; hedged "to the best of our knowledge"
- **References cited for it:** [9], [10], [15], [16], [18]
- **Depends on:** B-01, D-02, D-05, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-33

### F-07
- **Text (verbatim):** "Programming devices in this manner requires very complicated peripheral circuitry, which isn’t the case in our work since we use the identical pulse scheme"
- **Location:** Sec. 1, p. 6; Conclusion p. 28
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; no circuit design or analysis
- **References cited for it:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-08
- **Text (verbatim):** "Comparison of previously reported NiOx RRAM devices and the device in our work in terms of their current vs voltage characteristics"
- **Location:** Table 1 caption, p. 4–6
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the table rows
- **References cited for it:** [9], [10], [13], [14], [16], [18]–[21]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-33

### F-09
- **Text (verbatim):** "implementing such ANNs on these crossbar arrays is much faster and energy-efficient [1–4]"
- **Location:** Sec. 1, p. 2; Abstract sentence 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [1]–[4], review articles
- **References cited for it:** [1]–[4]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### F-10
- **Text (verbatim):** "Solution-processed resistive random-access memory (RRAM) devices based on transition-metal oxides are suitable as such synaptic devices because of their cheap and easy fabrication method, stability, and suitable memristive properties."
- **Location:** Abstract, sentence 2
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** background; Sec. 1 cites [5]–[8], [13]–[18]
- **References cited for it:** [5]–[8]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Artificial neural networks (ANN) implemented on crossbar arrays…" | F-09 |
| Abstract 2: "Solution-processed resistive random-access memory (RRAM) devices…" | F-10 |
| Abstract 3: "Here, in NiO-based RRAM devices with Ti/Pt as the bottom electrode…" | B-01, D-01, D-02, D-03 |
| Abstract 4: "Many of these states are measured to be stable…" | D-05 |
| Abstract 5: "On the contrary, most prior experimental reports…" | F-01, F-03, F-04 |
| Abstract 6: "Avoiding forming reduces variability…" | F-02, F-05 |
| Abstract 7: "Further, we confirm the presence of oxygen vacancies…" | A-04, A-05, A-06 |
| Abstract 8: "Finally, we show successful data classification…" | E-01, E-02, E-04 |
| Conclusion 1: "Thus, in this article, we experimentally report … the occurrence of non-volatile states without the need for an electro-forming step." | B-01, D-02 |
| Conclusion 2: "Not only we demonstrate forming-free binary switching … with low cycle-to-cycle and device-to-device variation…" | B-01, B-04, B-05, B-06, D-01, D-03, D-05 |
| Conclusion 3: "We use an identical pulse scheme for LTP-LTD. Elimination of the forming step and use of this identical pulse scheme make peripheral circuit design … simple." | F-02, F-07, D-01 |
| Conclusion 4: "As evidenced by Table 1 and Table 2, … one of the few reports…" | F-06, F-08 |
| Intro p. 4: "From the binary switching characteristics … we identify different transport regimes" | C-02, C-03, C-04 |
| Intro p. 4: "We have also confirmed the presence of oxygen vacancies … confirmed that filaments of oxygen vacancies do contribute" | A-05, C-01 |
| Sec. 3.2 p. 17: "0.5 V being a relatively low voltage magnitude…" | B-10 |
| Sec. 3.2 p. 18: "We do not require forming … probably because of the relatively lower thickness" | B-08 |
| Sec. 3.3 p. 23: "Change in conductance is more sudden for LTP than LTD…" | D-07 |

## Reading list for Phase 4

[13], [18], [14] (comparison rows and "volatile before forming"); [16], [20] (rows of Tables 1–2); [22], [23] (sole support of F-05); [24]–[27] (cited for C-01); [42] (sole support of the Vo assignment behind A-05); [31], [32] (basis of the fits and the mapping); [39] (basis of the Ni 2p assignments). References [9], [10], [19], [21], [40], [41], [43]–[47] are paywalled or unreached at full-text level and are left to Appendix C (limits).
