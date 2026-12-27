# Phase 2: Claims registry

## Group A: Framework: ensemble model

### A-01
- **Text (verbatim):** "For pure dephasing noise, a delta-like approximation of the selection window gives a straightforward inversion which maps the measured coherence of the sensor to the coupled noise"
- **Location:** p. 2, Eq. 1
- **Type:** method
- **Tier:** 1, standard
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1, SI I A
- **References cited for it:** [18]
- **Supplementary material:** partly
- **Checklist items:** P-11

### A-02
- **Text (verbatim):** "The measured quantity is the weighted sum of NV coherence across the distribution"
- **Location:** p. 2, Eq. 2
- **Type:** model
- **Tier:** 1, standard
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2, Eqs. S4-S5
- **Depends on:** A-01
- **Supplementary material:** partly

### A-03
- **Text (verbatim):** "sequence timing plays a dual role in ensemble noise spectroscopy, setting both the frequency selectivity and the weighted collection of signal across the ensemble"
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 1, follows from Eq. 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-d
- **Depends on:** A-02
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "in limit of short interaction times … The inversion … reconstructs the spectral shape of the source spectrum S′ with a coupling strength that is weighted by the expectation value of the depth scaling D(d)"
- **Location:** SI I B, Eq. S9
- **Type:** model
- **Tier:** 1, expansion
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S6-S9
- **Depends on:** A-02
- **Supplementary material:** fully needed, available

### A-05
- **Text (verbatim):** "the amplitude of S′ and the true scale (i.e. width) of P cannot be disentangled from ensemble noise spectra without a priori knowledge of either"
- **Location:** SI I C
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eq. S10, Fig. S1
- **Depends on:** A-02
- **Supplementary material:** fully needed, available

## Group B: Simulation tests of the method

### B-01
- **Text (verbatim):** "at a thickness of 7 nm the uninformed application of Eqn. 1 consistently underestimates S′ ∝ ω−0.8"
- **Location:** p. 3
- **Type:** model
- **Tier:** 2, new simulation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2e, Fig. S2
- **Depends on:** A-02
- **Supplementary material:** partly

### B-02
- **Text (verbatim):** "demonstrate how incorporation of the coupling distribution allows accurate parameter extraction of the noise"
- **Location:** abstract
- **Type:** method
- **Tier:** 2, new method
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2e, 3, 4, S2-S5
- **Depends on:** A-02, A-05
- **Supplementary material:** partly
- **Checklist items:** P-14

### B-03
- **Text (verbatim):** "the true noise profile is able to be extracted with high confidence. This remains true even in the presence of readout noise up to 2%"
- **Location:** p. 3
- **Type:** method
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, Fig. S2
- **Depends on:** B-02
- **Supplementary material:** partly
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "indicate that a lower fit residual corresponds to more accurate S′ reconstruction"
- **Location:** p. 4
- **Type:** model
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, Fig. S4
- **Depends on:** B-02
- **Supplementary material:** partly
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "accurate S′ reconstruction can be achieved by accurately constraining depth distribution width, even when the precise shape of the distribution is not known"
- **Location:** p. 4
- **Type:** method
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d, Figs. S3, S5
- **Depends on:** A-05
- **Supplementary material:** partly
- **Checklist items:** P-14

### B-06
- **Text (verbatim):** "Provided the coupling distribution is known with high confidence (i.e. capturing distribution width within 10%), our results suggest that accurate parameter extraction is possible even in the presence of realistic experimental noise up to 2%"
- **Location:** Sec. III
- **Type:** method
- **Tier:** 2, new result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2e, 3, S2, S4
- **Depends on:** B-03, B-05
- **Supplementary material:** partly
- **Checklist items:** P-8, P-14

### B-07
- **Text (verbatim):** "the residual comparison accurately identifies the true form of the noise spectrum when the cut-off lies well within the measured band. This remains true in the presence of noise up to 2% and with the insertion of an imperfect … depth distribution"
- **Location:** p. 5
- **Type:** method
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, Figs. S6, S7
- **Depends on:** A-02
- **Supplementary material:** partly

## Group C: Experiment: field and depth calibration

### C-01
- **Text (verbatim):** "Spin measurements were conducted under a bias field of approximately 70 mT aligned with one set of NV axes"
- **Location:** Methods B
- **Type:** method
- **Tier:** 1, setting
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-02
- **Text (verbatim):** "we determine the depth distribution using NV-based nuclear magnetic resonance (NMR) measurements"
- **Location:** p. 5, SI III A
- **Type:** method
- **Tier:** 2, new use on ensembles
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b, c, Fig. S8, Eqs. S22-S26
- **References cited for it:** [24], [19], [25]
- **Depends on:** A-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13

### C-03
- **Text (verbatim):** "dµ,2 = 5.09 nm and dµ,4 = 10.6 nm for the 2 keV and 4 keV distributions, respectively"
- **Location:** Fig. 5 caption
- **Type:** quantity
- **Tier:** 2, derived value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c, Fig. S8c
- **Depends on:** C-02
- **Supplementary material:** partly
- **Checklist items:** P-2

## Group D: Experiment: noise spectra

### D-01
- **Text (verbatim):** "The data spans frequencies from 1 to 10 MHz and constitutes six different XY8-N sequences"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### D-02
- **Text (verbatim):** "The data is lastly divided by the envelope to ensure consistent first-point normalisation in the presence of experiment noise"
- **Location:** SI III B
- **Type:** method
- **Tier:** 2, processing that sets Sbar
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6

### D-03
- **Text (verbatim):** "Despite pronounced curvature that may suggest a frequency cut-off when interpreting the spectrum directly, we find that the data for both ensembles is well fit by a power-law"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d, e
- **Depends on:** D-02, C-02
- **Supplementary material:** partly
- **Checklist items:** P-6, P-7, P-10

### D-04
- **Text (verbatim):** "the residual resulting from a Lorentzian fit is approximately a factor of two greater than for a power-law fit"
- **Location:** p. 6
- **Type:** quantity
- **Tier:** 1, ratio of residuals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5e, Fig. S10
- **Depends on:** D-03
- **Supplementary material:** partly

### D-05
- **Text (verbatim):** "This matches well with the scale of distinction factor predicted by Fig. 4b for ∼ 2% noise"
- **Location:** p. 6
- **Type:** comparison
- **Tier:** 2, model comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-04, B-07
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "the similar residual between the power-law and double-Lorentzian … is corroborated with a similarity between S′ spectra over the measurable range"
- **Location:** SI III C
- **Type:** comparison
- **Tier:** 2, robustness
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10a, b
- **Depends on:** D-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "The fitted exponents, α2 = 0.54(2) and α4 = 0.65(2) for the 2 and 4 keV ensembles respectively, are similar, reflecting the detection of a common surface noise profile"
- **Location:** p. 6
- **Type:** comparison
- **Tier:** 2, central experimental result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5f, Fig. S11
- **Depends on:** D-03
- **Supplementary material:** partly
- **Checklist items:** P-2, P-5

### D-08
- **Text (verbatim):** "show that consistent information about the spectral character of MHz-range surface noise can be obtained from two sensing ensembles featuring distinct depth distributions"
- **Location:** abstract
- **Type:** significance
- **Tier:** 2, central claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-07, C-02
- **Supplementary material:** partly
- **Checklist items:** P-4, P-8

### D-09
- **Text (verbatim):** "In this case the 4 keV fit implies more intense surface noise, with the difference possibly explained by a greater relative prevalence of bulk noise sources for the deeper implant"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, untested explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f, SI I D
- **Depends on:** D-07
- **Supplementary material:** partly
- **Checklist items:** P-4

### D-10
- **Text (verbatim):** "The agreement between the extracted noise spectra showcases the accuracy of the noise spectrum deconvolution method when the underlying distribution of coupling strengths is well characterised"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, validation claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f
- **Depends on:** D-07, D-09
- **Supplementary material:** partly
- **Checklist items:** P-4

### D-11
- **Text (verbatim):** "The recovery of a power-law noise spectrum deviates from single NV results which resolve Lorentzian spectra [16], and likely reflects the lateral distribution of noise sources across the diamond surface"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [16], [32]
- **Depends on:** D-03
- **Supplementary material:** not needed

### D-12
- **Text (verbatim):** "We chose to present the d−3 scaling in the main text for consistency with the rest of the text and since the extracted power law exponents for the 2 and 4 keV data sets align more closely"
- **Location:** SI III D
- **Type:** method
- **Tier:** 2, model choice behind D-07
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11
- **Supplementary material:** fully needed, available
- **Checklist items:** P-5, P-12

## Group E: Significance and generality

### E-01
- **Text (verbatim):** "These complications have to date precluded sensitivity gains from sensing ensembles being realised in systems where an unknown spectral response is of interest"
- **Location:** p. 1
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [9]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "a systematic error large enough to misidentify critical behaviour in magnetic systems"
- **Location:** p. 3
- **Type:** significance
- **Tier:** 1, literature based
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **References cited for it:** [10]
- **Depends on:** B-01
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "Our results pave the way for using large quantum sensor ensembles for quantitative, broadband noise spectroscopy, with straightforward extension to other solid-state and molecular sensing platforms"
- **Location:** abstract
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [33]
- **Depends on:** B-02
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Noise spectroscopy with quantum sensors is…" | background, no claim |
| Abstract 2: "While replacing single sensors with large…" | E-01, A-03 |
| Abstract 3: "In this work we present an analysis…" | B-02 |
| Abstract 4: "We show that sequence timing plays…" | A-03, B-02 |
| Abstract 5: "We apply this procedure to a model…" | D-08 |
| Abstract 6: "Our results pave the way…" | E-03 |
| Conclusion 1: "This work introduces a quantitative…" | B-02 |
| Conclusion 2: "We show that significant coupling distributions…" | A-03, B-01 |
| Conclusion 3: "Provided the coupling distribution is known…" | B-06 |
| Conclusion 4: "We demonstrate the framework experimentally…" | D-07, D-08 |
| Conclusion 5: "Beyond shallow NV ensembles…" | E-03 |
| Conclusion 6: "By dealing with interaction time effects…" | E-03 |
| Conclusion 7-8: "These benefits can help…", "Finally, an intriguing extension…" | E-03 (outlook) |

## Reading list for Phase 4

[16] Romach, [18] Szankowski, [24] Pham, [10] Potts, [19] Healey 2021, [32] Shehata; added source: Myers 2014 (depth scaling).
