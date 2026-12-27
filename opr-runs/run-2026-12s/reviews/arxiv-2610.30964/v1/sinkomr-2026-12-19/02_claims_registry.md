# Phase 2: Claims registry

Quotations follow the text extraction of the PDF (subscripts and superscripts appear as plain digits, e.g. "(BA)2 PbI4", "cm−3"). Page numbers as in `00_extraction.md`.

## Group A: Sample and linear characterization

### A-01
- **Text (verbatim):** "The thickness of our films was measured to be approximately 0.18 ± 0.01 µm"
- **Location:** p. 6; SI S1, Fig. S1
- **Type:** quantity
- **Tier:** 1, a routine profilometry result
- **Headline:** no
- **Evidence offered in the paper:** SI S1 and Fig. S1 (one 4 mm profilometer scan, 0.18 µm step; uncertainty from plateau standard deviations)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-20

### A-02
- **Text (verbatim):** "The thin-film XRD data presented in the inset of Figure 1b show excellent agreement with earlier reported diffraction patterns … strongly supporting the phase formation, crystallographic orientation, and structural quality of the prepared (BA)2 PbI4 thin films."
- **Location:** p. 6; Fig. 1b inset
- **Type:** observation
- **Tier:** 1, standard structural characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b inset (2θ 5–30°, reflections 002, 004, 006, 008 only)
- **References cited for it:** [34], [35]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "exhibits a sharp peak at 515 nm, corresponding to the 1s-excitonic transition"
- **Location:** p. 6; Fig. 1b
- **Type:** observation
- **Tier:** 1, matches many reports for the n = 1 compound
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **References cited for it:** [14], [36], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "the direct bandgap of the (BA)2 PbI4 film, obtained from the Tauc plot analysis of the absorption data, is 2.376 eV"
- **Location:** p. 6; SI S2, S3, Fig. S2b
- **Type:** quantity
- **Tier:** 1, a routine optical analysis
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S2b (Tauc plot, intercept 2.376 eV); Eq. 1–2
- **References cited for it:** [24]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17, P-31

### A-05
- **Text (verbatim):** "a continuous and densely-packed polycrystalline morphology with well-defined grains"
- **Location:** p. 6; Fig. 1c, Fig. S3
- **Type:** observation
- **Tier:** 1, routine SEM result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c (1 µm scale bar), Fig. S3 (500 nm scale bar)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-06
- **Text (verbatim):** "indicating the formation of a high-quality phase-pure film on the substrate"
- **Location:** p. 6; SI S2, S4
- **Type:** interpretation
- **Tier:** 1, a routine inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b inset (XRD), Fig. 1c (SEM), Fig. S2a (PL)
- **Depends on:** A-02, A-05, A-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-20

### A-07
- **Text (verbatim):** "the luminescence originates primarily from the direct free-exciton recombination rather than defect-mediated transitions"
- **Location:** SI p. 4, S2; Fig. S2a
- **Type:** interpretation
- **Tier:** 1, a routine inference from a PL spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a (one PL spectrum, peak 2.3 eV, λex = 400 nm)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-18

## Group B: Open-aperture Z-scan and nonlinear absorption

### B-01
- **Text (verbatim):** "The diameter of the beam waist is 31 µm, and the Rayleigh length (Z0 ) is calculated to be 3 mm, larger than the thickness of the (BA)2 PbI4"
- **Location:** p. 7 (also p. 18–19: "spot size of 31 µm")
- **Type:** method
- **Tier:** 1, routine beam parameters
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no beam profile)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-17

### B-02
- **Text (verbatim):** "we identify a critical intensity, IP ≈ 90 GW/cm2 , across which the variation of transmittance with the incident intensity almost doubles."
- **Location:** p. 6; Fig. 1d
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d (nine points, two straight lines S1 and S2)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21, P-22

### B-03
- **Text (verbatim):** "for I0 < IP , the normalized OA transmittance gradually increases as the sample approaches the focal point (i.e., Z = 0), indicating that saturable absorption (SA) is the dominating phenomenon"
- **Location:** p. 7; Fig. 2a (18, 36, 54 GW/cm²)
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-20, P-23, P-24

### B-04
- **Text (verbatim):** "For I0 > IP , the SA effect completely disappears, and only the RSA effect dominates the nonlinear optical response of the (BA)2 PbI4 film."
- **Location:** p. 7; Fig. 2a (100, 125 GW/cm²)
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-18, P-23

### B-05
- **Text (verbatim):** "We thus conclude that in the low-intensity regime, saturation of two-photon absorption leads to an SA-type response. In the high-intensity regime, however, the three-photon absorption causes a strong RSA-type response."
- **Location:** p. 8; Fig. 2b–c; SI S5, Eq. 3–9
- **Type:** interpretation
- **Tier:** 2, a new mechanism within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b (slope ~1.1 at 54 GW/cm²), Fig. 2c (slope ~2.2 at 125 GW/cm²), model fits in Fig. 2a, SI Table 1
- **References cited for it:** [38]
- **Depends on:** B-03, B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-9, P-11, P-23, P-27

### B-06
- **Text (verbatim):** "the (BA)2 PbI4 film shows an exceptionally high two-photon absorption coefficient reaching values of −6.29 × 106 cm/GW at I0 = 90 GW/cm2"
- **Location:** p. 8; SI Table 1; also p. 5 and p. 13
- **Type:** quantity
- **Tier:** 3, exceeds other reported values by orders of magnitude
- **Headline:** yes
- **Evidence offered in the paper:** SI Table 1 (fit values, no uncertainties), SI Eq. 8–9, Fig. 2a fits
- **References cited for it:** [24]
- **Depends on:** B-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-15, P-17, P-27

### B-07
- **Text (verbatim):** "we obtain a two-photon absorption coefficient of ≈ −6.29 × 106 cm/GW, which is higher than that of several 2D materials, such as graphene, TMDCs, and other perovskites."
- **Location:** p. 5; SI S8, Table 3
- **Type:** comparison
- **Tier:** 2, a comparison with benchmarks
- **Headline:** no
- **Evidence offered in the paper:** SI Table 3 (14 rows, this work included, with different wavelengths, pulse widths and materials)
- **References cited for it:** [7], [24]; SI refs 9–17
- **Depends on:** B-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15, P-16

### B-08
- **Text (verbatim):** "the 1030 nm pump is resonant with the two-photon excitonic transition in (BA)2 PbI4 , resulting in an efficient carrier generation via two-photon absorption in the low-pump-intensity regime"
- **Location:** p. 8; Abstract; p. 7
- **Type:** interpretation
- **Tier:** 2, central premise of the experiment
- **Headline:** no
- **Evidence offered in the paper:** energy coincidence: 2 × 1.204 eV = 2.407 eV ≈ 515 nm peak (Fig. 1b); no two-photon excitation spectrum
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30

### B-09
- **Text (verbatim):** "The wavelength-dependent switching of nonlinear absorption, i.e., from saturable to reverse-saturable absorption in (BA)2 PbI4 film has been demonstrated in the visible region of the spectrum"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1, taken from a published report
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [24]
- **Supplementary material:** not needed

## Group C: Closed-aperture Z-scan and nonlinear refraction

### C-01
- **Text (verbatim):** "the CA Z-scan data (see Figure 3a) show highly symmetric peak-valley (or a valley-peak) profiles over the entire excitation intensity range"
- **Location:** p. 9; Fig. 3a
- **Type:** observation
- **Tier:** 1, a routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### C-02
- **Text (verbatim):** "The absence of such asymmetry in our measurements, therefore, rules out any significant thermal contribution."
- **Location:** p. 9; Fig. 3a
- **Type:** interpretation
- **Tier:** 2, a necessary check in a 100 kHz experiment
- **Headline:** yes
- **Evidence offered in the paper:** symmetry of Fig. 3a; ΔZp−v = 4.9 against 1.7 Z0 = 5.1 (p. 9)
- **References cited for it:** [40], [41]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### C-03
- **Text (verbatim):** "our (BA)2 PbI4 films show negative n2 or self-defocusing type of nonlinear refraction for intensities I0 < IP . For I0 > IP , we observe a transition of n2 to … values"
- **Location:** p. 9–10; Fig. 3a, 3b; Abstract; p. 5
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (CA traces), Fig. 3b (n2 vs I0, ten points)
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-20, P-24, P-25

### C-04
- **Text (verbatim):** "the extracted nonlinear refractive index (n2 ) varies linearly with the incident laser intensity"
- **Location:** p. 11; Fig. 3b (red line)
- **Type:** observation
- **Tier:** 1, a plot reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-23

### C-05
- **Text (verbatim):** "The observed linear scaling of n2 , therefore, further confirms the electronic origin of the measured nonlinearity."
- **Location:** p. 11
- **Type:** interpretation
- **Tier:** 2, an inference from scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; the statement that thermal effects scale quadratically or higher (no reference)
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### C-06
- **Text (verbatim):** "the excitonic bleaching produces the observed negative nonlinear refractive index (self-defocusing) in the low-intensity regime"
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2, a mechanism within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Kramers–Kronig argument, no measurement
- **References cited for it:** [14], [42]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "The combined effects of exciton bleaching, Coulomb screening, bandgap renormalization, and free-carrier refraction alter the dispersive response sufficiently to reverse the sign"
- **Location:** p. 10–11
- **Type:** interpretation
- **Tier:** 3, would establish a many-body mechanism for the sign reversal
- **Headline:** no
- **Evidence offered in the paper:** asserted; no calculation or spectral measurement
- **References cited for it:** [43], [44]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### C-08
- **Text (verbatim):** "Variation of the nonlinear optical refractive index (n2 ) at 1030 nm with the on-axis pump intensity (I0 )."
- **Location:** Fig. 3b caption, p. 16; SI S6, Eq. 10–16
- **Type:** quantity
- **Tier:** 2, extracted values for a new measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; Eq. 16 (small-phase formula)
- **References cited for it:** [40]
- **Depends on:** B-01, C-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-15, P-17, P-25

## Group D: Transient absorption

### D-01
- **Text (verbatim):** "The fast component (with a time constant t1 ) is attributed to the relaxation of the hot electrons, which remains nearly unchanged as a function of pump intensity."
- **Location:** p. 11; Fig. 4b; SI Table 2
- **Type:** interpretation
- **Tier:** 1, a routine assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, SI Table 2 (t1 = 0.16–0.21 ps)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-5, P-33

### D-02
- **Text (verbatim):** "the slow component (with a time constant t2 ) exhibits a pronounced increase from a few tens of picoseconds to several hundreds of picoseconds as the pump intensity is tuned across IP"
- **Location:** p. 11–12; Fig. 4b; SI Table 2
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; SI Table 2 (five intensities)
- **Depends on:** D-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-11, P-20, P-33

### D-03
- **Text (verbatim):** "the peak absorption amplitude of the transient absorption bleach signal, i.e., |∆A|, is linearly dependent on the incident pump intensity"
- **Location:** p. 12; Fig. 4a inset
- **Type:** observation
- **Tier:** 1, a plot reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a inset (five points with error bars)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-04
- **Text (verbatim):** "the linear dependence further corroborates third-order nonlinearity and a very high two-photon absorption coefficient"
- **Location:** p. 12; Fig. 4a caption
- **Type:** interpretation
- **Tier:** 2, an inference from scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a inset
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### D-05
- **Text (verbatim):** "This would lead to a suppression of the non-radiative recombination channels, leading to a long-lived population of free charge carriers with an increased t2 ."
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 3, a mechanism for a lifetime change that runs against the usual density dependence
- **Headline:** no
- **Evidence offered in the paper:** asserted; the author-contribution statement says time-resolved luminescence was measured, but none is shown
- **References cited for it:** [47], [48] (for the >1 ns component only)
- **Depends on:** D-02, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### D-06
- **Text (verbatim):** "the amplitude A2 corresponding to the slow exponential decay, as shown in Figure 4c, changes sign in the optically-induced dense electron-hole plasma phase as compared to the excitonic insulator phase"
- **Location:** p. 12; Fig. 4c; SI Table 2
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; SI Table 2 (A2 = +0.55, +0.39, −0.47, −3.78, −6.91 × 10⁻³)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-11, P-33

### D-07
- **Text (verbatim):** "corroborating the variation of n2 in Figure 3b"
- **Location:** p. 12; Fig. 4c caption
- **Type:** interpretation
- **Tier:** 2, links two experiments
- **Headline:** no
- **Evidence offered in the paper:** a coincidence of two sign changes; no quantitative link
- **Depends on:** C-03, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-08
- **Text (verbatim):** "intensity-dependent transient absorption spectroscopy was performed under the same excitation intensities"
- **Location:** Abstract; p. 11; Methods p. 19
- **Type:** method
- **Tier:** 2, needed for the cross-technique argument
- **Headline:** yes
- **Evidence offered in the paper:** list of TA intensities (76.4–254.7 GW/cm²) against Z-scan intensities (18–125 GW/cm²); TA spot size and intensity definition not given
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-5, P-16, P-28

### D-09
- **Text (verbatim):** "This oscillation is attributed to the coherent Pb-I-Pb lattice vibration, which is directly captured in the transient absorption signal under high-pump-intensity excitation."
- **Location:** SI p. 11–12, S7; Fig. S4b–c
- **Type:** interpretation
- **Tier:** 1, a routine assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4b (about 5 ps of oscillation), Fig. S4c (FFT peak near 1.2 THz)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-11, P-18

## Group E: Mott-transition interpretation

### E-01
- **Text (verbatim):** "the estimated Mott density (i.e., I0 > IP ), which is roughly 9×1018 cm−3 for (BA)2 PbI4"
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 3, the key number of the interpretation
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [45], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17

### E-02
- **Text (verbatim):** "For pump intensities where the excited carrier density is above the estimated Mott density (i.e., I0 > IP )"
- **Location:** p. 12; Abstract
- **Type:** interpretation
- **Tier:** 3, equates a measured intensity with a carrier density
- **Headline:** yes
- **Evidence offered in the paper:** asserted; no carrier density is calculated or measured at any intensity
- **References cited for it:** [45], [46]
- **Depends on:** E-01, B-06, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12, P-17, P-28

### E-03
- **Text (verbatim):** "Our observations clearly reflect an intensity-driven Mott-like transition from an exciton-dominated regime to an optically-induced dense electron-hole plasma phase."
- **Location:** p. 13 (Conclusion); title; Abstract
- **Type:** interpretation
- **Tier:** 3, a phase transition claim that would change how the nonlinearity is understood
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 (SA→RSA), Fig. 3 (n2 sign change), Fig. 4 (t2 and A2)
- **Depends on:** B-03, B-04, B-05, C-03, D-02, D-06, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-13, P-14, P-29

### E-04
- **Text (verbatim):** "This reveals a long-lived charge carrier population above the estimated Mott density, reflecting a clear phase transition from an exciton-dominated regime to a dense electron-hole plasma regime."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, a phase transition claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b–c; SI Table 2
- **Depends on:** D-02, D-05, E-01, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-14, P-29

### E-05
- **Text (verbatim):** "a remarkable intensity-dependent switching of nonlinear refraction from … defocusing at low intensities to self-focusing at high intensities – a direct evidence of the intensity… Mott-like transition."
- **Location:** p. 5; Fig. 3
- **Type:** interpretation
- **Tier:** 3, claims the sign change is direct evidence of a phase transition
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a–b
- **References cited for it:** [14]
- **Depends on:** C-03, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-29

### E-06
- **Text (verbatim):** "With increasing pump intensity, a switch from saturable absorption to reverse saturable absorption emerges, suggesting an intensity-driven Mott-like transition."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, a hedged inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### E-07
- **Text (verbatim):** "strong dipolar screening and phase-space filling set in, leading to a renormalization (reduction) of the excitonic bandgap – a phenomenon that concomitantly drives the Mott-like transition to an optically-induced"
- **Location:** p. 8–9
- **Type:** citation
- **Tier:** 2, a mechanism taken from other work
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [14], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-08
- **Text (verbatim):** "This transition of nonlinear refractive index is characteristic of the Mott-like transition that has been reported earlier using wavelength tuning"
- **Location:** p. 10
- **Type:** citation
- **Tier:** 2, rests on one earlier work
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group F: Significance

### F-01
- **Text (verbatim):** "such an intensity-driven, high, and switchable nonlinear optical response, along with a Mott-like transition under infrared pulse excitation, makes the 2D (BA)2 PbI4 perovskites suitable for all-optical operation in the infrared regime."
- **Location:** Abstract; p. 13
- **Type:** significance
- **Tier:** 2, an application claim
- **Headline:** no
- **Evidence offered in the paper:** asserted; no switching contrast, speed, energy, reversibility or damage data
- **Depends on:** B-06, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-32

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Two-dimensional Ruddlesden-Popper-type halide perovskites have emerged…" | background statement, no new result (no claim registered) |
| Abstract 2: "In this work, we investigate the nonlinear optical properties…" | B-08, A-03 |
| Abstract 3: "Using a nonlinear femtosecond Z-scan measurement…" | B-03, B-04, C-03 |
| Abstract 4: "With increasing pump intensity, a switch from saturable absorption…" | B-03, B-04, E-06 |
| Abstract 5: "To elucidate the underlying carrier dynamics…" | D-08 |
| Abstract 6: "This reveals a long-lived charge carrier population…" | D-02, D-05, E-01, E-02, E-04 |
| Abstract 7: "Moreover, such an intensity-driven, high, and switchable…" | F-01 |
| Intro: "We identify a critical intensity IP, below which…" | B-02, B-05 |
| Intro: "From the open-aperture Z-scan measurements, we obtain a two-photon absorption coefficient…" | B-06, B-07 |
| Intro: "The closed-aperture Z-scan data show a remarkable…" | C-03, E-05 |
| Intro: "Intensity-dependent transient absorption experiments further reveal…" | D-02, D-06, E-04 |
| Conclusion 1: "In conclusion, we demonstrate that a 2D-(BA)2PbI4 … exhibits a remarkably strong…" | B-06, C-03 |
| Conclusion 2: "The material shows pronounced nonlinear absorption…" | B-03, B-04, C-03 |
| Conclusion 3: "Upon increasing the pump intensity, we observe a clear switching…" | B-03, B-04, C-03 |
| Conclusion 4: "Our observations clearly reflect an intensity-driven Mott-like transition…" | E-03 |
| Conclusion 5: "The temporal dynamics of the charge carriers hint at…" | D-02, D-05, E-04 |
| Conclusion 6: "Our findings suggest that (BA)2PbI4 exhibits a very high two-photon absorption coefficient…" | B-06, F-01 |

## Reading list for Phase 4

High priority in Phase 1, or main outside support of a headline or tier-3 claim: [14] (E-05, E-07, E-08), [24] (B-06, B-07, B-09), [46] and [45] (E-01, E-02), [7] (B-07), [26] (E-03), [39] (E-07), [22] and [23] (A-04, B-08), [44] (C-07), SI ref. 9 (B-07). [40] is on the list for C-02 and C-08.
