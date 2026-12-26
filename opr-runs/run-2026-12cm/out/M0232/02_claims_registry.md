# Claims registry

## Group A: Definitions and background

### A-01
- **Text (verbatim):** "quantifying the ion-induced performance loss requires a method to approximate the PCE of the equivalent device without ions"
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 1, definitional
- **Headline:** no
- **Evidence offered in the paper:** asserted; definition of the quantity
- **References cited for it:** [3]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "In PSCs, 𝑉IF is not necessarily equal to the built-in voltage 𝑉BI , due to the electrostatic potential drop"
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, established electrostatics
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1d, 2b, 2c
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-03
- **Text (verbatim):** "Nor is it equivalent to the illuminated open-circuit voltage 𝑉OC applied in the dark, as often used in literature to approximate this condition."
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 1, follows from definitions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a; experiment Figs. 3e, 4a
- **References cited for it:** [4], [5], [6], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-04
- **Text (verbatim):** "The method previously reported identifies 𝑉IF , or 𝑉flat , from pulsed 𝐽–𝑉 curves by analysing their slope at open circuit"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, description of prior work
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [8], [9]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-05
- **Text (verbatim):** "since this approach relies on ionic modulation of surface recombination, it may not be equally reliable across different device architectures (such as well-passivated devices)"
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1, hedged argument from mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a and argument
- **References cited for it:** [8]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: Simulations validating the extraction

### B-01
- **Text (verbatim):** "Thus in practical PSCs with TLs, Eq. 1 and its differential form below (based on the slope of 𝐽initial ) yield only an apparent ionic conductivity 𝜎app"
- **Location:** p. 3
- **Type:** model
- **Tier:** 1, established series-capacitance electrostatics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1-2, Fig. 1e
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-22

### B-02
- **Text (verbatim):** "the extraction of 𝑉IF can be performed independently of the true 𝜎ion"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, property of the estimator
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1e, 2
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-03
- **Text (verbatim):** "The change of slope happens around 𝑉IF , beyond which the response is no longer linear."
- **Location:** p. 3
- **Type:** model
- **Tier:** 2, mechanism underlying the method
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1d, 1e
- **Supplementary material:** not needed
- **Checklist items:** P-26

### B-04
- **Text (verbatim):** "In such cases, 𝑉50% becomes less accurate to identify 𝑉IF , as seen in Fig. 1e."
- **Location:** p. 3
- **Type:** model
- **Tier:** 1, stated limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-05
- **Text (verbatim):** "Since the slope change arises from charge accumulation at the TL/PSK interface, it increases with the injection barrier height from the TL into the perovskite layer."
- **Location:** p. 4
- **Type:** model
- **Tier:** 2, mechanistic simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [8]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-26

### B-06
- **Text (verbatim):** "The 𝑉50% value is shown to remain relatively close to 𝑉IF"
- **Location:** p. 4
- **Type:** model
- **Tier:** 2, accuracy of the estimator used on devices
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2b, 2c
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-26

### B-07
- **Text (verbatim):** "For the random samples, 𝑉IF extracted through 𝑉50% remains within 100 mV of the true value for most cases, validating the extraction approach."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, main quantitative validation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d, Table S2
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-26

### B-08
- **Text (verbatim):** "This simple method yields comparable accuracy, with most samples within 100 mV of the true 𝑉IF"
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, alternative estimator
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-09
- **Text (verbatim):** "𝑉IF can be identified from the change in slope of the initial TIC signal as a function of preconditioning voltage, which marks the switch in polarity of the ionic accumulation, as demonstrated in drift-diffusion simulations."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new procedure within drift-diffusion theory
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2, S1
- **Depends on:** B-03, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-26

## Group C: TIC experiments and V_IF

### C-01
- **Text (verbatim):** "The preconditioning time was selected to maximize 𝐽initial (100 ms) while avoiding prolonged biasing"
- **Location:** p. 5
- **Type:** method
- **Tier:** 1, procedure statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-23

### C-02
- **Text (verbatim):** "Based on the observed TIC timescales this preconditioning duration should be sufficient for complete ion redistribution and field screening."
- **Location:** p. 5; restated p. 12
- **Type:** interpretation
- **Tier:** 2, every V_IF and quasi-steady-state value rests on it
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-23

### C-03
- **Text (verbatim):** "confirming that hysteresis was small and that preconditioning for 100 ms induced only minor changes in the device."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, quality control
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-21

### C-04
- **Text (verbatim):** "In agreement with the simulations, an obvious change of slope can be seen in experiment"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, first experimental observation used by the method
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3a-d, S4
- **Supplementary material:** not needed
- **Checklist items:** P-21

### C-05
- **Text (verbatim):** "indicative of the ionic accumulation polarity switch."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, assignment on which experimental V_IF rests
- **Headline:** no
- **Evidence offered in the paper:** analogy with simulations
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-22

### C-06
- **Text (verbatim):** "The linear intersection 𝑉pre (Fig. S5) yields comparable estimates for 𝑉IF ."
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 2, only cross-check of the experimental values
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-20

### C-07
- **Text (verbatim):** "The reference device provides the highest 𝑉IF ."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, ranking of stacks
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-19

### C-08
- **Text (verbatim):** "The device without the SAM shows a slight reduction in 𝑉IF"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, single-layer contact effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e, Fig. S4b
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-19

### C-09
- **Text (verbatim):** "which decreases further for the case without BCP"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, single-layer contact effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-19

### C-10
- **Text (verbatim):** "and drops remarkably when both interfacial layers are omitted"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, large contact effect
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21

### C-11
- **Text (verbatim):** "indicating a strongly reduced 𝑉BI ."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, inference from V_IF to V_BI
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Depends on:** C-10, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### C-12
- **Text (verbatim):** "This suggests that the unmodified metal contacts alone provide only a small WF difference, while the interfacial surface modifiers play a key role in establishing more favourable contact energetics"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, contact energetics claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **References cited for it:** [18]
- **Depends on:** C-11
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-13
- **Text (verbatim):** "the potential drop in PSK can far exceed the electrode WF difference, since it is set by the Fermi-level positions of the SAM-modified TLs."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1, imported result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-14
- **Text (verbatim):** "The small 𝑉BI provided by the bare metal contacts may also explain why efficient PSCs can be fabricated in both n-i-p and p-i-n architectures with the same electrode ordering on ITO glass substrates."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, speculative generalisation
- **Headline:** no
- **Evidence offered in the paper:** no n-i-p device; no V_BI measurement
- **Depends on:** C-12
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group D: Pulsed J-V and ionic PCE changes

### D-01
- **Text (verbatim):** "Equilibrating the device at 𝑉IF and measuring fast before ions can respond provides an experimental route to quantify ionic PCE losses, or gains, relative to the condition at which the net ionic space charge is minimised."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, central practical claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [3], [9]
- **Depends on:** B-09, C-02, C-05, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23, P-24

### D-02
- **Text (verbatim):** "Pulsed 𝐽𝑉 curves measured fast after stabilizing at different 𝑉pre are shown in Fig. 4a-d, for all devices."
- **Location:** p. 5; SI p. 16
- **Type:** method
- **Tier:** 2, premise of the ion-frozen reference
- **Headline:** no
- **Evidence offered in the paper:** SI: 5 ms pulse, 50 ms period
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### D-03
- **Text (verbatim):** "for the reference devices ionic losses are mostly negligible"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, result for the best stack
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-04
- **Text (verbatim):** "when the SAM is removed, the QSS PCE drops dramatically"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, expected contact effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-05
- **Text (verbatim):** "as the bare ITO/PSK contact likely introduces a high rate of surface recombination."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism without test
- **Headline:** no
- **Evidence offered in the paper:** none specific
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-06
- **Text (verbatim):** "The ionic loss in this case becomes considerably high, dominated by a strong short-circuit current density (𝐽SC ) loss relative to the 𝑉IF -precondition."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, mechanism of the largest effect
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4b, 4e
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-07
- **Text (verbatim):** "in this case only a small relative gain in PCE due to ionic accumulation can be observed"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, sign-opposite result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### D-08
- **Text (verbatim):** "dominated by the higher open-circuit voltage (𝑉OC ) provided by ionic field screening."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism of the gain
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-09
- **Text (verbatim):** "the PCE becomes extremely low, and similarly poor for both the QSS and 𝑉IF -preconditioned 𝐽𝑉s."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, descriptive
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4d, 4e
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-10
- **Text (verbatim):** "In most cases, the effect of ionic accumulation tends to reduce 𝐽SC but increase 𝑉OC ."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, general trend
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4a-d
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-11
- **Text (verbatim):** "The direction of ion-induced changes in PCE is governed by whether ion-induced current losses or photovoltage gains dominate"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, general mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [3]
- **Depends on:** D-08, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-12
- **Text (verbatim):** "In the devices studied here, removing the SAM or the BCP interfacial layer produced opposite trends in the ionic PCE change."
- **Location:** p. 7
- **Type:** observation
- **Tier:** 2, conclusion-level result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4e
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19

## Group E: Conclusions and significance

### E-01
- **Text (verbatim):** "As demonstrated here, precondition-dependent TIC measurements can provide 𝑉IF simply and reliably."
- **Location:** Conclusion, p. 7
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, S1, S4
- **Depends on:** B-07, B-09, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11, P-12

### E-02
- **Text (verbatim):** "The analysis also offers a straightforward way to compare contact properties across device modifications independently of recombination"
- **Location:** Conclusion, p. 7
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-06, C-08, C-11
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### E-03
- **Text (verbatim):** "The analysis is used to evaluate the influence of thin interfacial layers, such as self-assembled monolayers (SAMs) and bathocuproine (BCP), on the built-in potential and 𝑉IF of PSCs."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, headline application
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-08, C-09, C-10, C-11
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### E-04
- **Text (verbatim):** "ions can amplify or mitigate recombination losses and can thus be either detrimental or beneficial"
- **Location:** p. 6-7
- **Type:** interpretation
- **Tier:** 1, consistent with prior work
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e
- **References cited for it:** [3]
- **Depends on:** D-12
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Lead halide perovskites are mixed…" | A-01 |
| Abstract 2: "Ionic accumulation is often…" | A-01 (background) |
| Abstract 3: "However, quantifying the ion-induced…" | A-01 |
| Abstract 4: "Here it is shown how…" | B-09, C-05, E-01 |
| Abstract 5: "V_IF can be identified…" | B-09 |
| Abstract 6: "Equilibrating the device…" | D-01 |
| Abstract 7: "The analysis is used…" | E-03 |
| Abstract 8: "These findings advance…" | E-01, E-02 |
| Conclusion, p. 6-7: "To characterize the role…" | E-04 |
| Conclusion, p. 7: "In the devices studied here…" | D-12 |
| Conclusion, p. 7: "Quantifying ionic PCE losses or gains first requires…" | A-01, D-01 |
| Conclusion, p. 7: "As demonstrated here…" | E-01 |
| Conclusion, p. 7: "The analysis also offers…" | E-02 |

## Reading list

[3], [8], [9], [10], [12] (high); [18], [4], [17] (medium).
