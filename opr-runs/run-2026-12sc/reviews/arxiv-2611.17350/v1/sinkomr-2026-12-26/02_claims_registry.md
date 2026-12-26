# Phase 2: Claims registry

## Group A: Devices and characterization

### A-01
- **Text (verbatim):** "Some of the devices on membranes (Fig 1a), TES MC, also had micro-cutouts next to the TES to prevent lateral phonon escape."
- **Location:** Sec. II, p. 2; Fig. 1
- **Type:** method
- **Tier:** 1, design description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-02
- **Text (verbatim):** "We see from Fig. 2 that the theoretical noise (Model Total, black curve) expressed as the sum of the thermal fluctuation noise, the Johnson noise and the readout noise … is in good agreement with the experimentally measured noise"
- **Location:** Sec. III A, p. 3; Fig. 2
- **Type:** comparison
- **Tier:** 2, basis of noise-limited resolution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Eqs. A8-A12
- **References cited for it:** [1]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10

### A-03
- **Text (verbatim):** "The calculated time constants using Equation A6 are comparable with the measured time constant (deviation of 4%, 4%, and 11% for the TES MC, TES M, and TES S devices respectively) as shown in TABLE I."
- **Location:** Supplement A1, p. 11; Sec. IV, p. 7
- **Type:** quantity
- **Tier:** 1, arithmetic check of parameters
- **Headline:** no
- **Evidence offered in the paper:** Table I, Eq. A6
- **References cited for it:** [1]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-9, P-6

### A-04
- **Text (verbatim):** "The values of n attained for the three device designs demonstrate that, as we increasingly isolate the device from the substrate, we move from an electron-phonon decoupling dominated system, to a Kapitza resistance dominated system."
- **Location:** Sec. III A, p. 3
- **Type:** interpretation
- **Tier:** 2, mechanism from a fitted exponent
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

## Group B: Measured energy resolution

### B-01
- **Text (verbatim):** "We achieve ∆E of 34 meV - 61 meV, with resolving power (R = E/∆E) of 24 - 43, in a band spanning 1550 nm - 471 nm."
- **Location:** Abstract; Figs. 5, 6
- **Type:** quantity
- **Tier:** 2, new performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### B-02
- **Text (verbatim):** "This analysis was also performed at 1550 nm for the TES M and TES S devices shown in Fig. 1b-c, giving a resolution of 40 ± 0.7 meV and 54 ± 0.8 meV respectively."
- **Location:** Sec. III B, p. 4; Table I
- **Type:** quantity
- **Tier:** 2, comparison data for design claims
- **Headline:** no
- **Evidence offered in the paper:** Table I; histograms not shown
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### B-03
- **Text (verbatim):** "Figure 3a demonstrates that our low Tc optical TES can absorb ∼ 5 photons at 1550 nm before saturation."
- **Location:** Sec. III B, p. 4; Fig. 3
- **Type:** observation
- **Tier:** 1, direct histogram
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-04
- **Text (verbatim):** "The fraction of pulses at risk of being ‘miscounted’ (i.e. binned into a histogram peak corresponding to the wrong photon number) is less than 1/1000."
- **Location:** Fig. 3 caption
- **Type:** quantity
- **Tier:** 2, performance figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-05
- **Text (verbatim):** "The resolution difference between Figs. 3 & 4 demonstrates that if the detector is biased low in the transition to achieve the full dynamic range of the device, we degrade the resolution by ∼ 6 meV"
- **Location:** Sec. III B, p. 4
- **Type:** interpretation
- **Tier:** 1, bias dependence
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### B-06
- **Text (verbatim):** "The broader FWHM of the 471 nm peak (and to a lesser extent the 800 nm peak) and apparent R saturation in Fig. 6 is due to the photon energy exceeding the linear regime of the TES."
- **Location:** Sec. III B, p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Emax estimate, Fig. 8b
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11

## Group C: Noise-limited resolution and phonon modelling

### C-01
- **Text (verbatim):** "If all the energy were captured in the electron system with no athermal phonon escape then this noise-limited energy resolution should match the measured energy resolution"
- **Location:** Sec. III A, p. 4; Table I (∆E_noise)
- **Type:** model
- **Tier:** 2, premise of the phonon inference
- **Headline:** no
- **Evidence offered in the paper:** Eq. A7, Table I
- **References cited for it:** [20]
- **Depends on:** A-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-8, P-10

### C-02
- **Text (verbatim):** "in the absence of phonon-related resolution degradation, the predicted resolution (∆E_full trapping) is nearly equal for all three device schemes."
- **Location:** Sec. IV, p. 7; Table I
- **Type:** model
- **Tier:** 2, model result
- **Headline:** no
- **Evidence offered in the paper:** Table I, Eq. 1
- **References cited for it:** [1]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-03
- **Text (verbatim):** "This indicates that phonon loss is likely the primary noise source for our W TES devices."
- **Location:** Sec. IV, p. 7
- **Type:** interpretation
- **Tier:** 2, central physical inference
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### C-04
- **Text (verbatim):** "Based on a simple model of electrical, thermal, and phonon escape noise sources, we estimate a phonon trapping factor approaching 90% for our best performing TES architecture."
- **Location:** Abstract; Sec. IV; Fig. 7
- **Type:** model
- **Tier:** 2, headline model result
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 1, Fig. 7
- **References cited for it:** [15], [16]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11

### C-05
- **Text (verbatim):** "Plotting the measured E/∆E resolving power of the TES MC, TES M, and TES S device configurations on the energy resolution model curves of Fig. 7 demonstrates a trend of higher predicted phonon trapping with greater isolation of the TES from the substrate."
- **Location:** Sec. III C, p. 6; Fig. 7
- **Type:** interpretation
- **Tier:** 2, design conclusion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [16]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### C-06
- **Text (verbatim):** "As the device becomes increasingly isolated from the phonon system of the substrate, it appears that the theoretical and measured ∆E are in better agreement."
- **Location:** Sec. IV, p. 7
- **Type:** comparison
- **Tier:** 2, design conclusion
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### C-07
- **Text (verbatim):** "The increased resolution of the device scheme that is not suspended on membranes (TES S), compared to previous literature, is likely a result of acoustic mismatch between the W TES film and the SiNx substrate"
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2, untested mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [22], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### C-08
- **Text (verbatim):** "The trend of increased TES superconducting transition temperature (Tc) with increased device isolation via membranes and cutouts is thought to be a result of reduced film stress"
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2, untested mechanism
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

## Group D: Significance and comparisons

### D-01
- **Text (verbatim):** "We report significant enhancement of the single-photon energy resolution of tungsten (W) TESs by mitigation of athermal phonon loss during the photon-absorption energy down-conversion cascade."
- **Location:** Abstract; Sec. V
- **Type:** interpretation
- **Tier:** 2, headline attribution
- **Headline:** yes
- **Evidence offered in the paper:** Table I, Fig. 7
- **References cited for it:** [15], [17]
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### D-02
- **Text (verbatim):** "The results presented here represent a new energy-resolution record for optical TES detectors"
- **Location:** Sec. IV, p. 7; p. 2; Sec. V
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [6]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "The previous best for energy-resolving TESs was obtained by Hattori et al. in 2022 [6], demonstrating R ≤ 12 at 1550 nm."
- **Location:** Sec. IV, p. 7
- **Type:** citation
- **Tier:** 1, imported value
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [6]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-04
- **Text (verbatim):** "are comparable with the best results from energy-resolving Microwave Kinetic Inductance Detectors (MKIDs)"
- **Location:** Sec. IV, p. 7
- **Type:** comparison
- **Tier:** 2, cross-technology comparison
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [17], [24]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-05
- **Text (verbatim):** "We found that isolation of the TESs on thin membranes with micro-cutouts brings the resolution closer to theoretical predictions than prior devices fabricated on bare Si substrate"
- **Location:** Sec. V, p. 7
- **Type:** comparison
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Table I, Fig. 7
- **References cited for it:** [3], [16]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-06
- **Text (verbatim):** "fabrication of our devices on thin membranes has allowed for a higher energy resolution, without requiring a reduction of the active device area (20 µm × 18 µm)."
- **Location:** Sec. IV, p. 7
- **Type:** comparison
- **Tier:** 1, geometry comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, [6]
- **References cited for it:** [6]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-07
- **Text (verbatim):** "The VIS-NIR TESs presented here have demonstrated robust energy resolution spanning nearly the entire Habitable Worlds Observatory target band."
- **Location:** Sec. V, p. 7
- **Type:** significance
- **Tier:** 2, application claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [13], [27], [28]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-08
- **Text (verbatim):** "a resolving power of R > 100 at 760 nm … which we believe can be achieved with our further optimized W TESs"
- **Location:** Sec. V, p. 7
- **Type:** significance
- **Tier:** 2, forward-looking projection
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [13]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1-3: "Transition-edge sensors…", "A TES detector…", "The applicability…" | background, no claim of this paper |
| Abstract 4: "We report significant…" | D-01 |
| Abstract 5: "Implementing barriers…" | D-01, C-05 |
| Abstract 6: "We achieve ∆E…" | B-01 |
| Abstract 7: "All relevant electrical/thermal…" | A-02, C-01, C-04 |
| Abstract 8: "Based on a simple model…" | C-04 |
| Abstract 9: "These results bring…" | D-05, D-08 |
| Conclusion: "Strategies for mitigation…", "By fabricating our devices…" | D-01, B-01 |
| Conclusion: "This result represents a new record…" | D-02 |
| Conclusion: "Through characterization…", "We found that isolation…" | C-01, D-05 |
| Conclusion: "A combined model…" | C-04 |
| Conclusion: "Future work aims…", "Combined with the already proven…" | background / plans |
| Conclusion: "To properly characterize…" | D-08 |
| Conclusion: "The VIS-NIR TESs presented here…", "This progress…" | D-07 |

## Reading list

[6], [17], [15], [16] (high); [24], [23] (medium, main outside support of D-04 and C-08).
