# Phase 2: Claims registry

## Group A: Dry detector and calibration

### A-01
- **Text (verbatim):** "The detector, when dry, exhibits a sub-photon energy resolution of 0.622 eV, enabling a direct calibration to the photon energy absorbed into the silicon."
- **Location:** III B, p. 3; Fig. 4
- **Type:** quantity
- **Tier:** 2, basis of every ECE
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 inset
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### A-02
- **Text (verbatim):** "In the dry state, the measured ECE is 19.2%"
- **Location:** III B, p. 3
- **Type:** quantity
- **Tier:** 2, denominator of the suppression
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### A-03
- **Text (verbatim):** "in line with previous measurements of similar PPDs given additional losses into the mounting glue and additional inert metal [7]"
- **Location:** III B, p. 3
- **Type:** comparison
- **Tier:** 1, a consistency check
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [7]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-04
- **Text (verbatim):** "Sensor linearity was confirmed by stability of OF’s χ2 goodness-of-fit metric over the range of amplitudes."
- **Location:** III B, p. 3
- **Type:** method
- **Tier:** 1, routine check
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-05
- **Text (verbatim):** "We have developed calorimeters with energy resolutions as low as 253 meV [7, 8]."
- **Location:** I, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [7], [8]
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group B: Bias power and heat flow

### B-01
- **Text (verbatim):** "The device’s bias power in transition has a measured increase of 12 fW in the film state, with an additional 4 fW gained in the bulk state."
- **Location:** III A, p. 3; Figs. 2, 3
- **Type:** observation
- **Tier:** 1, direct electrical measurement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11

### B-02
- **Text (verbatim):** "Figure 3 also demonstrates that the change is due to the helium, and not a gradual trend in bias power over the course of the run."
- **Location:** IV A, p. 4
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-03
- **Text (verbatim):** "Since we have shown that the superfluid significantly hinders phonon collection, a corresponding reduction in this parasitic power is expected and may explain all of the measured change in bias power."
- **Location:** IV A, p. 4
- **Type:** interpretation
- **Tier:** 2, a mechanism for the bias-power change
- **Headline:** no
- **Evidence offered in the paper:** argument; App. A, Table I
- **References cited for it:** [28]-[30]
- **Depends on:** B-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### B-04
- **Text (verbatim):** "No trend in fits of Tc is observed, implying that the cooling is conductive."
- **Location:** App. A, p. 7
- **Type:** interpretation
- **Tier:** 2, inference from fits
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-05
- **Text (verbatim):** "However, the magnitude of increase in P0 is larger than would be expected from excess conductive cooling alone."
- **Location:** App. A, p. 7
- **Type:** model
- **Tier:** 2, needs a predicted size
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-06
- **Text (verbatim):** "The dry PPD is well-fit to Eq. B1 and consistent with β = 5."
- **Location:** App. B, p. 7; Fig. 7
- **Type:** quantity
- **Tier:** 1, routine thermal fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-07
- **Text (verbatim):** "implying that the superfluid either increases thermal conduction or removes a source of parasitic power"
- **Location:** V, p. 6
- **Type:** interpretation
- **Tier:** 1, a disjunction
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 6
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Wet phonon collection

### C-01
- **Text (verbatim):** "we compute ECEs of 0.164% and 0.158% for the film and bulk states respectively"
- **Location:** III B, p. 3; Fig. 4
- **Type:** quantity
- **Tier:** 2, transferred calibration
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15

### C-02
- **Text (verbatim):** "we show that the superfluid suppresses the collection of the phonon signal by over 99%"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, large but directly measured change
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-01, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8, P-9, P-15

### C-03
- **Text (verbatim):** "we measured resolutions of (69.8 ± 0.5) and (75.5 ± 0.6) eV for the film and bulk cases, considerably poorer than the dry analog of (0.622 ± 0.005) eV"
- **Location:** III B, p. 4
- **Type:** quantity
- **Tier:** 1, measured widths
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-04
- **Text (verbatim):** "the TES impulse response pulse shape is a weak function of the fill state, while energy arrives to the tungsten TES much faster on average when wet"
- **Location:** III B, p. 4; Fig. 5
- **Type:** observation
- **Tier:** 2, deconvolved shapes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

## Group D: Loss mechanism

### D-01
- **Text (verbatim):** "efficient transmission of athermal phonons into the superfluid is the only credible loss mechanism"
- **Location:** IV B, p. 4
- **Type:** interpretation
- **Tier:** 2, elimination argument
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5; [31]
- **References cited for it:** [31]
- **Depends on:** C-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-17

### D-02
- **Text (verbatim):** "superfluid has been demonstrated not to perturb quasiparticle diffusion in aluminum films [31]"
- **Location:** IV B, p. 4
- **Type:** citation
- **Tier:** 2, removes a rival explanation
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-03
- **Text (verbatim):** "the faster energy arrival to the tungsten TES when wet are consistent with preferential collection of phonons that take a near straight-line path to an aluminum film"
- **Location:** IV B, p. 4
- **Type:** interpretation
- **Tier:** 2, qualitative consistency
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "the observed signal losses are too large to be explained by standard phonon-roton transmission as described in [32]"
- **Location:** IV B, p. 4
- **Type:** comparison
- **Tier:** 2, model comparison
- **Headline:** no
- **Evidence offered in the paper:** toy model
- **References cited for it:** [32]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-05
- **Text (verbatim):** "Our estimate of a 3× reduction in collection efficiency due to helium is therefore a worstcase scenario, and in substantial tension with our observations."
- **Location:** IV B, p. 5
- **Type:** model
- **Tier:** 2, toy model
- **Headline:** no
- **Evidence offered in the paper:** stated probabilities
- **References cited for it:** [32]-[34]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-06
- **Text (verbatim):** "If the loss indeed occurs from ballistic phonons, our results suggest that phonons with energies below 5 meV, including a substantial population greater than 1.49 meV [36], have transmission probabilities significantly greater than 1%."
- **Location:** IV B, p. 5
- **Type:** model
- **Tier:** 2, conditional inference
- **Headline:** no
- **Evidence offered in the paper:** toy model; [35]
- **References cited for it:** [35], [36]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-07
- **Text (verbatim):** "we expect the loss to manifest primarily through phonons with energies greater than 1.49 meV"
- **Location:** IV B, p. 5
- **Type:** interpretation
- **Tier:** 2, expectation, no spectroscopy
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [35]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-08
- **Text (verbatim):** "including a substantial population greater than 1.49 meV [36]"
- **Location:** IV B, p. 5
- **Type:** citation
- **Tier:** 2, supports the population
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group E: Priority

### E-01
- **Text (verbatim):** "Our measurement is the first probe of solid-to-superfluid phonon transmission at energies higher than those stably supportable by the superfluid."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, priority statement
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-02
- **Text (verbatim):** "to our knowledge, no experimental or theoretical studies have probed energies greater than 1.49 meV"
- **Location:** IV B, p. 5; also I, p. 2
- **Type:** significance
- **Tier:** 2, literature statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [20]-[22]
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group F: Implications

### F-01
- **Text (verbatim):** "We conclude that submerged sensors will not benefit TESSERACT’s superfluid helium dark matter target"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, design conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; IV C 1
- **References cited for it:** [2]-[5]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-02
- **Text (verbatim):** "superfluid helium may be useful to superconducting qubits as a sink for athermal phonons generated by radiation and other spontaneous sources"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, hedged proposal
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; IV C 2
- **References cited for it:** [41]
- **Depends on:** C-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-03
- **Text (verbatim):** "Based on our results, we believe that superconducting qubit chips may see as much as a 99% reduction of excess phonons caused by the impacts of ionizing radiation"
- **Location:** IV C 2, p. 6
- **Type:** significance
- **Tier:** 2, extrapolation to another device
- **Headline:** no
- **Evidence offered in the paper:** C-02 carried over
- **References cited for it:** [42]-[44]
- **Depends on:** C-02, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-04
- **Text (verbatim):** "Experiments that use a submerged array of detectors to sense downward-traveling ∼ 16 eV photons must either develop sensors less prone to phonon leakage, or pivot to relying on a non-wetted top array only [3]."
- **Location:** IV C 1, p. 5
- **Type:** significance
- **Tier:** 2, design implication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [3]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group G: Poisson calibration (Appendix C)

### G-01
- **Text (verbatim):** "The linear fits shown in Fig. 8 imply a resolution of (5.75 ± 0.09) eV in the film state and (2.80±0.05) eV in the bulk state, in substantial tension with the results of Sec. III B."
- **Location:** App. C, p. 8
- **Type:** observation
- **Tier:** 1, fit results
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** [45]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### G-02
- **Text (verbatim):** "We interpret this tension as resulting from the wet PPD’s unusually high position dependence and low phonon collection"
- **Location:** App. C, p. 8
- **Type:** interpretation
- **Tier:** 2, mechanism not measured
- **Headline:** no
- **Evidence offered in the paper:** [45]; no position measurement
- **References cited for it:** [45]
- **Depends on:** G-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### G-03
- **Text (verbatim):** "we measure δ = 9.2 ± 0.1 for the film state and δ = 20.3 ± 0.2 for the bulk state"
- **Location:** App. C, p. 8
- **Type:** quantity
- **Tier:** 2, derived systematic
- **Headline:** no
- **Evidence offered in the paper:** ratio of ECEs
- **References cited for it:** [45]
- **Depends on:** G-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11, P-16

### G-04
- **Text (verbatim):** "it serves as an unambiguous demonstration of the limits of Poisson-based calibration"
- **Location:** App. C, p. 8
- **Type:** significance
- **Tier:** 2, strong wording
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 8
- **Depends on:** G-02, G-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16

### G-05
- **Text (verbatim):** "This demonstration of increased position dependence is thus another potential advantage of immersing superconducting qubits in superfluid helium."
- **Location:** App. C, p. 8
- **Type:** significance
- **Tier:** 2, extrapolation
- **Headline:** no
- **Evidence offered in the paper:** G-02
- **References cited for it:** [50]
- **Depends on:** G-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We measure the performance…" | A-02, C-01 |
| Abstract 2: "Using a cryogenic photon calibration…" | C-02 |
| Abstract 3: "We conclude that submerged sensors…" | F-01, F-02 |
| Abstract 4: "Our measurement is the first probe…" | E-01 |
| Abstract 5: "We discuss thermal flow…" | B-03, B-04, G-01 |
| Conclusion 1: "We have demonstrated the performance…" | A-01, C-01 |
| Conclusion 2: "We find that the energy collection efficiency…" | C-02, D-01 |
| Conclusion 3: "We also find that the bias power…" | B-01, B-07 |
| Conclusion 4: "These measurements not only influence…" | F-01, F-02, F-04 |

## Reading list

[4], [7], [31], [32], [36], [45] (high priority), and [8], [33], [35], [41] where a claim turns on them. Sources brought in by the review: C-001, C-002.
