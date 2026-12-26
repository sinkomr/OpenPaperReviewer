# 02 Claims registry

## Group A: Premises and literature

### A-01
- **Text (verbatim):** "for optical pulses longer than a pixel’s electrical response, conventional peak-amplitude readout cannot reliably resolve photon number."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1, standard method or established expectation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Fig. 4(c); Fig. 5(b),(d)
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-02
- **Text (verbatim):** "for longer optical pulses (typically > 1 ns), such as those used in pulsed squeezed-light experiments [28–30], the electrical responses from individual pixels occur at different times"
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** asserted with citations
- **References cited for it:** [28], [29], [30]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The performance of these protocols depends on how reliably the detector distinguishes neighboring photon-number outcomes [12–14]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [12], [13], [14]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "achieved photon-number efficiencies close to the limits set by detection loss and pixel collisions for short optical pulses [26, 27]."
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "Each pixel has a dead time of approximately 15 ns [27]."
- **Location:** Sec. III.A
- **Type:** citation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [27]
- **Supplementary material:** not needed

## Group B: Calibration and synthetic model

### B-01
- **Text (verbatim):** "The calibrated photon flux predicted a count rate of 432±21 kHz after applying the nominal system detection efficiency of 90%, in close agreement with the measured 430 kHz."
- **Location:** Sec. III.A
- **Type:** quantity
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** text
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-02
- **Text (verbatim):** "The one-dimensional convolutional network is trained on synthetic waveforms generated from experimentally characterized detector responses and noise."
- **Location:** Abstract; Sec. III.B
- **Type:** method
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; App. A
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "This range covers the measured amplitude variations."
- **Location:** App. A 1
- **Type:** observation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-04
- **Text (verbatim):** "Compared with the measured Gaussian distribution, the uniform distribution provides more training samples with large amplitude deviations and is used to improve the robustness of the NN"
- **Location:** App. A 1
- **Type:** method
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "the AR(7) model reproduces the negative autocorrelation of the measured noise at lags 7–10 (2.2–3.1 ns), which is not captured by the AR(3) model."
- **Location:** App. A 1
- **Type:** observation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. A1
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "the dark-count probability per optical pulse is on the order of 10−6. We therefore neglect dark counts in the physical detector model."
- **Location:** Sec. II.A
- **Type:** quantity
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** text
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Synthetic classification

### C-01
- **Text (verbatim):** "The diagonal recall remains at least 0.978 for c ≤ 5 and decreases for the highest response classes. The macro-averaged recall over all nine classes is approximately 0.972."
- **Location:** Sec. III.B
- **Type:** quantity
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Table I; Fig. A4
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-02
- **Text (verbatim):** "Beyond that its accuracy almost saturates, staying between 97.20 % and 98.05 % for all larger data sets."
- **Location:** App. B 1
- **Type:** observation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. A3
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-03
- **Text (verbatim):** "The CNN achieved higher recall for every response class, with errors concentrated between adjacent classes at larger response numbers."
- **Location:** App. B 2
- **Type:** comparison
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. A4
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group D: Tomography and fidelity

### D-01
- **Text (verbatim):** "Coherent-state QDT therefore provides a direct experimental reconstruction of Π, against which the model prediction TC can be evaluated."
- **Location:** Sec. II.C
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Sec. III.C; Fig. 4
- **References cited for it:** [34]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-12

### D-02
- **Text (verbatim):** "The mean POVM fidelity is 95.1% for (SP, th), confirming that the short-pulse threshold response closely follows the nominal detector response."
- **Location:** Sec. III.C
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a),(b)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-03
- **Text (verbatim):** "neural-network readout increases the mean fidelity to the nominal detector response from 81.9% to 93.5% compared with peak-amplitude readout."
- **Location:** Abstract; Sec. III.C
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c),(d)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-11, P-12

### D-04
- **Text (verbatim):** "the NN to the same long-pulse waveforms increases the mean fidelity to 93.5%, recovering most of the agreement with the nominal response, particularly in the multiphoton regime."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-05
- **Text (verbatim):** "the NN extracts response-number information distributed across the temporal waveform, with the largest benefit appearing in the multiphoton regime where peak-amplitude thresholding progressively loses discrimination."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5, A5
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group E: Effective readout map

### E-01
- **Text (verbatim):** "the mean diagonal probability increased from 53.3% for peak-amplitude thresholding to 80.6% for the NN readout, an increase of approximately 27.2 percentage points."
- **Location:** Introduction; Sec. III.C; Conclusion
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(d); Eq. (28)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-12

### E-02
- **Text (verbatim):** "The LP NN readout also gives higher diagonal probabilities than SP thresholding over c = 2, . . . , 6."
- **Location:** Sec. III.C
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### E-03
- **Text (verbatim):** "At c = 6, the NN still retains T66 = 0.608, whereas the LP threshold value has decreased to 0.105."
- **Location:** Sec. III.C
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-04
- **Text (verbatim):** "These differences should not be interpreted as changes in the intrinsic detection efficiency, since the effective readout maps are inferred relative to the same nominal physical detector response."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "The factorization residual Πfit − T(eff,r) Cref. fit is evaluated over the same range to assess the fit quality."
- **Location:** Sec. III.C
- **Type:** method
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** no residual reported
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-06
- **Text (verbatim):** "Both pixel recovery and afterpulsing may increase the probability of higher reported photon-number outcomes relative to the nominal detector model."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [27]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

## Group F: Photon-number-state selectivity

### F-01
- **Text (verbatim):** "at m = 2, F2 increases from 0.325 for LP threshold to 0.672 with the NN, compared with 0.433 for the SP threshold reference."
- **Location:** App. C; Sec. III.C
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. A5(a)
- **Supplementary material:** not needed
- **Checklist items:** P-2

### F-02
- **Text (verbatim):** "This construction characterizes the photon-number selectivity of each outcome independently of an assumed input photon-number distribution."
- **Location:** App. C
- **Type:** method
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** equations
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "For m = 2, the LP NN result more closely reproduces the oscillatory structure of the ideal two-photon Wigner function, including its negative region"
- **Location:** App. C
- **Type:** observation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Fig. A5(b)
- **Depends on:** F-01
- **Supplementary material:** not needed

## Group G: Conclusions and significance

### G-01
- **Text (verbatim):** "We demonstrated full-waveform neural-network readout of 15 ns optical pulses using a 28-pixel P-SNSPD."
- **Location:** Conclusion; Abstract
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3-5
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-02
- **Text (verbatim):** "The long-pulse threshold and NN results were obtained from the same measured waveforms, providing a controlled comparison of the two readout methods."
- **Location:** Conclusion
- **Type:** method
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** Sec. III.C
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### G-03
- **Text (verbatim):** "This improvement arises from the classical readout, while the intrinsic detector efficiency remains unchanged. The NN cannot reverse information loss caused by optical loss, finite pixel number, or pixel collisions."
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** same data, argument
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Real-time NN readout using a field-programmable gate array (FPGA) could further enable high-rate multiphoton heralding and feedforward operations"
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "The TC framework and full-waveform readout can be extended to other multiplexed detectors in which number-dependent information is distributed across overlapping temporal responses."
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 1, standard method or established expectation
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Photon-number-resolving (PNR) detection plays…" | A-03 |
| Abstract 2: "By combining the responses…" | A-04 |
| Abstract 3: "However, for optical pulses longer…" | A-01 |
| Abstract 4: "Here, we demonstrate…" | G-01, D-05 |
| Abstract 5: "The one-dimensional convolutional network…" | B-02 |
| Abstract 6: "To quantify the role…" | E-05, E-01 |
| Abstract 7: "By reconstructing the operational POVM…" | D-03 |
| Conclusion: "We demonstrated full-waveform…" | G-01 |
| Conclusion: "To describe the complete measurement… / This leads to… / The 1D-CNN implements…" | D-01, B-02, G-01 |
| Conclusion: "We reconstructed… / Using the fixed nominal response…" | D-01, E-01 |
| Conclusion: "The long-pulse threshold and NN results…" | G-02 |
| Conclusion: "Averaged over c = 0…7… / The difference was largest…" | E-01, D-05 |
| Conclusion: "This improvement arises… / The NN cannot reverse… / Instead, it retains…" | G-03, D-05 |
| Conclusion: "The improved photon-number resolution… / Real-time NN readout…" | G-04 |
| Conclusion: "The TC framework… / This requires characterizing… / Further development…" | G-05 |

## Reading list

[27], [34] (high); [26], [28], [29], [30], [13] (medium, on which a claim verdict depends).
