# Phase 2: Claims registry

## Group A: Setup and detection

### A-01
- **Text (verbatim):** "A gas of 1.6 × 105 atoms at a temperature of 100 nK is prepared by evaporative cooling in a crossed optical dipole trap"
- **Location:** §II, p. 1
- **Type:** method
- **Tier:** 1, standard preparation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **References cited for it:** [23], [24]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "This provides an ideal platform for studying light scattering without the complications arising from Raman coupling between internal sublevels and spin exchange collisions"
- **Location:** §II, p. 1
- **Type:** method
- **Tier:** 1, atomic-structure fact
- **Headline:** no
- **Evidence offered in the paper:** J = 0 ground state, zero nuclear spin
- **References cited for it:** [17], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-03
- **Text (verbatim):** "our interferometric scheme enhances the detection sensitivity to the scattering field, particularly for dense atomic clouds"
- **Location:** §I, p. 1
- **Type:** method
- **Tier:** 1, standard homodyne gain
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **References cited for it:** [20], [21], [22]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-04
- **Text (verbatim):** "The scattering is precisely encoded in the interference between the reference and scattered fields in the Fourier plane"
- **Location:** abstract
- **Type:** method
- **Tier:** 2, carries every scattering claim
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 2–4, Fig. 2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10

### A-05
- **Text (verbatim):** "the difference image between the interference and reference images, Idiff, has a clear fringe pattern, reflecting the photon scattering from atoms"
- **Location:** §II, p. 2
- **Type:** observation
- **Tier:** 1, direct image
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-06
- **Text (verbatim):** "the detection sensitivity is further improved by an adaptive intensity calibration"
- **Location:** abstract; Supp. I
- **Type:** method
- **Tier:** 1, standard reference-beam normalization
- **Headline:** yes
- **Evidence offered in the paper:** Supp. I, Fig. S1: RMS 1.43 → 0.06
- **References cited for it:** [26]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-5, P-8

### A-07
- **Text (verbatim):** "the system remains within the linear-response regime, as shown in Fig. S3"
- **Location:** Supp. II, p. 6
- **Type:** method
- **Tier:** 2, validity of every data point
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11, P-12

### A-08
- **Text (verbatim):** "atomic motion is negligible"
- **Location:** Supp. II, p. 6
- **Type:** method
- **Tier:** 1, short pulse compared with atomic motion
- **Headline:** no
- **Evidence offered in the paper:** stated with A-07; pulse duration 10 µs
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11

## Group B: Scattering model

### B-01
- **Text (verbatim):** "The scattering intensity Isc is proportional to the structure factor S(q)"
- **Location:** §III, p. 2
- **Type:** model
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-02
- **Text (verbatim):** "the scattered field can be expressed as Esc = √Isc in the forward scattering, yielding Esc ∝ √(1 + N g̃(2))"
- **Location:** §III, p. 3, Eq. 2
- **Type:** model
- **Tier:** 2, turns a mean field into a measure of fluctuations
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-03
- **Text (verbatim):** "This contrast is proportional to the scattering field per atom"
- **Location:** §III, p. 3
- **Type:** method
- **Tier:** 1, definition
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3, 4
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### B-04
- **Text (verbatim):** "C = (Apeak − Adip)/2 ∝ √(1/N + g̃(2))"
- **Location:** Eq. 4, p. 3
- **Type:** model
- **Tier:** 2, link from data to correlations
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 2, 3
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-05
- **Text (verbatim):** "the simulation is less sensitive to the wavefront at the atomic plane, and the uniform and Bessel beams yield similar results"
- **Location:** §III, p. 4
- **Type:** model
- **Tier:** 1, simulation robustness
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8

### B-06
- **Text (verbatim):** "limq→0 S(q) ≈ 1 + Dtot /8"
- **Location:** §III, p. 4; Eq. S4
- **Type:** model
- **Tier:** 1, textbook for a thermal trapped gas
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S3, S4
- **References cited for it:** [27]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8

## Group C: Contrast measurements

### C-01
- **Text (verbatim):** "The extracted scattering signal (circles) oscillates with angle due to phase modulation from the incident Bessel beam."
- **Location:** Fig. 2 caption
- **Type:** interpretation
- **Tier:** 1, expected for an annular reference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-02
- **Text (verbatim):** "The contrast C increases with decreasing temperature"
- **Location:** §III, p. 3, Fig. 3
- **Type:** observation
- **Tier:** 1, direct reading of data
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-03
- **Text (verbatim):** "the enhancement increases rapidly and becomes almost saturated when T /Tc approaches 0.6, where the condensate fraction is approximately 80%"
- **Location:** §III, p. 3
- **Type:** observation
- **Tier:** 1, direct reading of data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. S2
- **Depends on:** C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-8

### C-04
- **Text (verbatim):** "For thermal atoms T > Tc , C is small which is mainly attributed by the density effect and weak enhancement."
- **Location:** Fig. 3 caption
- **Type:** interpretation
- **Tier:** 2, attribution of a signal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. S6
- **References cited for it:** [17], [18]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-4

### C-05
- **Text (verbatim):** "The measurement agrees with a theoretical simulation (dashed line) based on the experimental parameters and accounting for the effect of the atomic density profile."
- **Location:** Fig. 3 caption; §I
- **Type:** comparison
- **Tier:** 2, the quantitative test of the interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. S6
- **References cited for it:** [28]
- **Depends on:** B-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "in both the thermal regime and the vicinity of the BEC transition, C2 exhibits a linear dependence on the total phase-space density"
- **Location:** §III, p. 4; Fig. 3 inset
- **Type:** observation
- **Tier:** 2, claimed scaling law
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 inset
- **Depends on:** B-04, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### C-07
- **Text (verbatim):** "The inset of Fig. 3 shows the squared contrast, which quantifies the enhancement of photon scattering and probes the normalized structure factor S(q)/N"
- **Location:** §III, p. 4
- **Type:** interpretation
- **Tier:** 2, measurement of a correlation function
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 inset, Eq. 4
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group D: Effective optical depth

### D-01
- **Text (verbatim):** "Both the measured contrast and effective optical depth exhibit similar trends in the enhancement and suppression of light scattering"
- **Location:** abstract
- **Type:** observation
- **Tier:** 1, comparison of two plots
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-02
- **Text (verbatim):** "resulting in an effective OD close to zero and indicating negligible enhancement of the effective scattering cross section"
- **Location:** §III, p. 4 (thermal atoms)
- **Type:** observation
- **Tier:** 1, direct reading after subtraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "the increasing thermal de Broglie wavelength leads to greater spatial overlap of the atomic wavefunctions, giving rise to enhanced bosonic scattering"
- **Location:** §III, p. 4 (effective OD)
- **Type:** interpretation
- **Tier:** 2, attribution of the OD rise
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-4

## Group E: Physical interpretation

### E-01
- **Text (verbatim):** "We observe enhanced scattering due to bosonic stimulation"
- **Location:** abstract; §IV
- **Type:** interpretation
- **Tier:** 2, known effect, new geometry
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** [14]–[19]
- **Depends on:** A-04, B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-4, P-6, P-10

### E-02
- **Text (verbatim):** "[enhanced scattering due to bosonic stimulation] and its suppression by repulsive atomic interactions"
- **Location:** abstract; §IV
- **Type:** interpretation
- **Tier:** 2, known effect, new geometry
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, S6
- **References cited for it:** [17], [18]
- **Depends on:** E-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-13

### E-03
- **Text (verbatim):** "As T → 0, scattering is reduced as q → 0 but is nonzero as a consequence of the fluctuation-dissipation theorem"
- **Location:** §III, p. 2
- **Type:** citation
- **Tier:** 1, textbook statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Significance

### F-01
- **Text (verbatim):** "forward scattering at small momentum transfers remains largely unexplored"
- **Location:** §I, p. 1
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [14]–[19]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "Our findings establish new opportunities for using forward scattering to probe correlations and characterize the properties of quantum many-body systems."
- **Location:** abstract; §IV
- **Type:** significance
- **Tier:** 2, implication of the method
- **Headline:** yes
- **Evidence offered in the paper:** the whole paper
- **Depends on:** A-04, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The interplay of light and atoms…" | background, no claim of this paper |
| Abstract 2: "Here, we investigate the forward light scattering…" | A-03, A-04 |
| Abstract 3: "The scattering is precisely encoded…" | A-04, A-06 |
| Abstract 4: "We observe enhanced scattering…" | E-01, E-02 |
| Abstract 5: "Both the measured contrast…" | D-01 |
| Abstract 6: "Our findings establish new opportunities…" | F-02 |
| Conclusion 1: "We have studied the forward scattering…" | C-02 |
| Conclusion 2: "We detect the scattering via interferometric detection…" | A-04, A-06 |
| Conclusion 3: "We have observed the enhancement…" | E-01, E-02 |
| Conclusion 4: "Our findings highlight the role…" | F-02 |

## Reading list

[14], [17], [18], [19], [27] from Phase 1. Brought in by the review: Ketterle et al. (cond-mat/9904034), Stamper-Kurn et al. (cond-mat/9906035), and Li et al. [23] for the 399 nm linewidth.
