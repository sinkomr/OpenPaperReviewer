# Phase 2: Claims registry

## Group A: Sample, data and calibration assumption

### A-01
- **Text (verbatim):** "The free-standing CNT film was synthesized via floating catalyst chemical vapor deposition (FCCVD)"
- **Location:** Sec. 2.1, p. 2
- **Type:** method
- **Tier:** 1, routine synthesis
- **Headline:** no
- **Evidence offered in the paper:** description, refs. 19–22
- **References cited for it:** [19]–[22]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "The CNTs exhibit a broad diameter distribution, with both metallic and semiconducting nanotubes contributing to the film response."
- **Location:** Sec. 2.2, p. 2
- **Type:** citation
- **Tier:** 1, standard characterization
- **Headline:** no
- **Evidence offered in the paper:** deferred to ref. 23
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-03
- **Text (verbatim):** "As the CNT film is isotropic the thermal radiation is nonpolarized."
- **Location:** Sec. 3.1, p. 2
- **Type:** interpretation
- **Tier:** 1, expected for a random film, but assumed
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-04
- **Text (verbatim):** "Data for this article, including emission spectra of the CNT film are available at zenodo repository at https://doi.org/10.5281/zenodo.24694690."
- **Location:** Data availability, p. 4
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** repository
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Group B: Emission measurements and polarization

### B-01
- **Text (verbatim):** "we report on observation of THz emission from carbon nanotube film excited by visible range laser irradiation at room temperature."
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 1, laser-heated films emit THz radiation; an ordinary observation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1a, 1b
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-02
- **Text (verbatim):** "Emission spectra observed through the polarizer set at indicated angles in respect to polarization of 800 nm wavelength laser."
- **Location:** Fig. 1 caption, p. 3
- **Type:** method
- **Tier:** 1, labelling of the measurement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1, 2a, S2
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-03
- **Text (verbatim):** "The temperature was chosen so that the maximal emission intensity is the same as that in case of laser illuminated film."
- **Location:** Sec. 3.1, p. 3
- **Type:** method
- **Tier:** 1, simple matching condition
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b, 1c
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-04
- **Text (verbatim):** "we exclude the spectral contribution of the polarizer and the polarization sensitivity of the detector used in our spectrometer."
- **Location:** Sec. 3.1, p. 3
- **Type:** method
- **Tier:** 2, the result is a difference of a few per cent of raw signal
- **Headline:** no
- **Evidence offered in the paper:** S.2, Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11

### B-05
- **Text (verbatim):** "We observed partially polarized terahertz emission from a suspended carbon nanotube film under linearly polarized 800 nm excitation"
- **Location:** Conclusions, p. 3
- **Type:** observation
- **Tier:** 2, a new polarization result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10, P-11

### B-06
- **Text (verbatim):** "the optically pumped film exhibited an emission component correlated with the pump polarization."
- **Location:** Conclusions, p. 3
- **Type:** observation
- **Tier:** 2, direction of the polarization relative to the pump
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2a, S3
- **Depends on:** B-02, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

## Group C: Decomposition and derived quantities

### C-01
- **Text (verbatim):** "polarization of radiation emitted due to the interband transitions is partially polarized since it correlates with the direction of the CNT that hosts the upper and lower states"
- **Location:** Sec. 3.1, p. 2
- **Type:** model
- **Tier:** 1, standard antenna-effect reasoning
- **Headline:** no
- **Evidence offered in the paper:** S.2
- **References cited for it:** [9], [11]
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "The spectral density of the interband radiation emitted by the film IIB(ω) depends on both the frequency and the angle between the direction of the CNT and the laser electric field"
- **Location:** S.2, Eqs. S.7–S.8, p. 6
- **Type:** model
- **Tier:** 2, the model that converts anisotropy into a fraction
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S.6–S.14
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

### C-03
- **Text (verbatim):** "We see that the only polarization-sensitive term results from the interband transitions."
- **Location:** S.2, after Eq. S.11, p. 7
- **Type:** interpretation
- **Tier:** 3, excluding every other polarized channel is needed for the headline
- **Headline:** no
- **Evidence offered in the paper:** Eq. S.11
- **Depends on:** A-03, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### C-04
- **Text (verbatim):** "interband contribution signal spectrum compared to that of the optically stimulated emission"
- **Location:** Fig. 2b and caption, p. 3
- **Type:** quantity
- **Tier:** 2, central derived spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, Eq. S.14
- **Depends on:** C-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7, P-9

### C-05
- **Text (verbatim):** "significant fraction of the emission in the former case occurs due to interband transitions in quasimetallic carbon nanotubes stimulated by optical excitation of charge carriers."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 3, first observation claim of interband THz emission
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2
- **Depends on:** B-04, B-06, C-02, C-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-13

### C-06
- **Text (verbatim):** "This contribution is observed for frequencies up to 7 THz"
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 3, extends the headline effect over a band
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### C-07
- **Text (verbatim):** "We use the averaged value of 30 %."
- **Location:** Sec. 3, p. 3
- **Type:** method
- **Tier:** 1, input to the power calibration
- **Headline:** no
- **Evidence offered in the paper:** "see supplementary section"
- **Supplementary material:** fully needed; not present in the PDF or ancillary files
- **Checklist items:** P-1, P-8

### C-08
- **Text (verbatim):** "The spectrum of the interband contribution intensity is shown in the figure 2c where it is compared to overall emission spectrum"
- **Location:** Sec. 3, p. 3
- **Type:** quantity
- **Tier:** 2, absolute power spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, Eqs. 2–3
- **Depends on:** C-04, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-9

### C-09
- **Text (verbatim):** "we get a rough estimation of the interband emission efficiency of ~10-6"
- **Location:** Sec. 3, p. 3; Conclusions
- **Type:** quantity
- **Tier:** 2, the efficiency figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, Eq. 1
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-10
- **Text (verbatim):** "The re-emitted energy (both as thermal and interband) accounts for ∼10−4 of the absorbed power"
- **Location:** Sec. 3, p. 3
- **Type:** quantity
- **Tier:** 1, simple energy ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### C-11
- **Text (verbatim):** "PIB/PAB ≲ 0.3%."
- **Location:** S.1, Eq. S.2, p. 5
- **Type:** model
- **Tier:** 1, energy-ratio bound
- **Headline:** no
- **Evidence offered in the paper:** Eq. S.1
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Heat balance

### D-01
- **Text (verbatim):** "the major fraction of the power absorbed by the CTN film is converted into heat due to strong electron-phonon coupling."
- **Location:** Sec. 3, p. 3
- **Type:** interpretation
- **Tier:** 1, expected for CNT films
- **Headline:** no
- **Evidence offered in the paper:** S.3
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "Heat-transport modelling indicates that most of the absorbed pump power is conducted to the film support."
- **Location:** Conclusions, p. 3
- **Type:** model
- **Tier:** 1, steady-state heat balance
- **Headline:** no
- **Evidence offered in the paper:** S.3, Fig. S4
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group E: Interpretation, context and significance

### E-01
- **Text (verbatim):** "the matrix element of dipole transitions in those 1D narrow-gap semiconductors has giant enhancement at the band edge and then decays quickly away from the band edge."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, established single-particle result
- **Headline:** no
- **Evidence offered in the paper:** ref. 11
- **References cited for it:** [11]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "excitonic transitions remain strongly polarized along the nanotume direction"
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, expected selection rule
- **Headline:** no
- **Evidence offered in the paper:** ref. 13
- **References cited for it:** [13]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "excitation occurs from the vicinity of the Fermi level, which lies deep within the valence band due to p-type doping induced by atmospheric oxygen."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, common for air-exposed films, but not measured here
- **Headline:** no
- **Evidence offered in the paper:** refs. 17, 18
- **References cited for it:** [17], [18]
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "Previous studies of optically excited CNT films have explored THz generation associated with transient photocurrents and exciton autoionization"
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1, description of prior work
- **Headline:** no
- **Evidence offered in the paper:** refs. 14–16
- **References cited for it:** [14]–[16]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "We find that the efficiency of this process is very high consistently with the prediction of the analytical model developed in the11."
- **Location:** Introduction, pp. 1–2
- **Type:** comparison
- **Tier:** 3, claims agreement of a measured efficiency with theory
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-06
- **Text (verbatim):** "is consistent to a giant enhancement of the probability of optical transitions near the band edges predicted in our recent work."
- **Location:** Abstract, p. 1
- **Type:** comparison
- **Tier:** 3, links the data to a theoretical enhancement
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-07
- **Text (verbatim):** "The polarization contrast supports the assignment of this component to interband recombination across the curvature-induced gaps of quasimetallic nanotubes."
- **Location:** Conclusions, pp. 3–4
- **Type:** interpretation
- **Tier:** 3, mechanism assignment
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-06, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### E-08
- **Text (verbatim):** "These results establish a basis for developing optically driven THz emitters from narrow-gap carbon nanotubes."
- **Location:** Conclusions, p. 4
- **Type:** significance
- **Tier:** 2, forward-looking implication
- **Headline:** no
- **Evidence offered in the paper:** the results above
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quasimetallic carbon nanotubes (CNTs)…" | background; E-01 |
| Abstract 2: "One of the possible directions…" | background motivation, no claim of this work |
| Abstract 3: "In this work we report…" | B-01 |
| Abstract 4: "Characteristics analysis…" | C-05, B-06 |
| Abstract 5: "This contribution is observed…" | C-06, E-06 |
| Conclusions 1: "We observed partially polarized…" | B-05 |
| Conclusions 2: "After correcting…" | B-04, B-06 |
| Conclusions 3: "The polarization contrast…" | E-07 |
| Conclusions 4: "The inferred interband contribution…" | C-05, C-06, E-06 |
| Conclusions 5: "The estimated ratio…" | C-09 |
| Conclusions 6: "Heat-transport modelling…" | D-02 |
| Conclusions 7: "Increasing the fraction…" | proposal for future work, not a claim of result |
| Conclusions 8: "These results establish…" | E-08 |

## Reading list

Refs. 11 (high), 12, 9, 13, 14, 16, 17, 18, 23; the deposited data file; Zhang et al. (2013) as an outside source for the alternative mechanism.
