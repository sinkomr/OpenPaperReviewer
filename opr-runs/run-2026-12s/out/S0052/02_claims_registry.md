# Phase 2: Claims registry

Letter-format experimental paper; 28 claims in five groups. Pages are PDF pages.

## Group A: Device, geometry and data processing

### A-01
- **Text (verbatim):** "The Co film, with a thickness of 60 nm and lateral dimensions of 4 × 4 mm2, was deposited by DC magnetron sputtering at a substrate temperature of 600 K under a base pressure of 3 × 10-7 Torr."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, a routine sputtering description
- **Headline:** no
- **Evidence offered in the paper:** asserted; no thickness or structure characterisation shown
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-02
- **Text (verbatim):** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm"
- **Location:** p. 3 (Fig. 1a labels 4.2 mm)
- **Type:** method
- **Tier:** 1, a geometry statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a micrograph (not dimensioned beyond "4.2 mm")
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### A-03
- **Text (verbatim):** "resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)"
- **Location:** p. 3; Fig. 1b
- **Type:** quantity
- **Tier:** 1, arithmetic from stated finger dimensions
- **Headline:** no
- **Evidence offered in the paper:** the stated finger width and spacing (4 μm); the harmonic spectrum of Fig. 1b
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-27

### A-04
- **Text (verbatim):** "The experiments were performed using a 128° Y-cut, X-propagating LiNbO3 substrate, chosen because of its high electromechanical coupling coefficient, low acoustic attenuation, and excellent efficiency for generating Rayleigh-type surface acoustic waves."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, standard substrate choice
- **Headline:** no
- **Evidence offered in the paper:** asserted; no reference
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-05
- **Text (verbatim):** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line."
- **Location:** p. 3
- **Type:** method
- **Tier:** 2, the isolation of the acoustic signal underlies every transmission result
- **Headline:** no
- **Evidence offered in the paper:** asserted; no time-domain trace shown
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-11, P-26

### A-06
- **Text (verbatim):** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer."
- **Location:** p. 7; Fig. 3c
- **Type:** method
- **Tier:** 1, a subtraction between two measurements
- **Headline:** no
- **Evidence offered in the paper:** the text on p. 6-7; Figs. 3a, 3b, 3c
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-9, P-10, P-19

## Group B: Independent FMR characterisation of the Co film

### B-01
- **Text (verbatim):** "A single, well-defined resonance peak is observed, indicating a homogeneous magnetic response with negligible evidence of secondary resonance modes."
- **Location:** p. 4; Fig. 2a
- **Type:** observation
- **Tier:** 1, routine FMR spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (one spectrum at 3.52 GHz)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### B-02
- **Text (verbatim):** "the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe, yielding an effective magnetization of 4πM eff = 6900 G [27-30]"
- **Location:** p. 5; Fig. 2b caption
- **Type:** quantity
- **Tier:** 1, a standard Kittel parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (five points and a curve, no uncertainties)
- **References cited for it:** [27]-[30]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17, P-29

### B-03
- **Text (verbatim):** "The excellent agreement between the experimental data and the theoretical fit confirms that the measured resonance corresponds to the uniform precessional mode of the Co film."
- **Location:** p. 5; Fig. 2b
- **Type:** interpretation
- **Tier:** 1, standard mode assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-29

### B-04
- **Text (verbatim):** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film"
- **Location:** p. 4-5
- **Type:** interpretation
- **Tier:** 1, a quality statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; no linewidth value, no structural data, no benchmark
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-28

### B-05
- **Text (verbatim):** "The Kittel dispersion constitutes the fundamental reference for the remainder of this work because it establishes the magnetic-field values at which the propagating surface acoustic waves are expected to resonantly excite magnetization dynamics."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2, extrapolation of a fitted curve to the frequencies of the other harmonics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (data from 3.5 to 8 GHz only)
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-29

## Group C: SAW transmission observations

### C-01
- **Text (verbatim):** "A pronounced magnetic-field-dependent modulation is observed near the resonance frequency"
- **Location:** p. 6; Fig. 3a
- **Type:** observation
- **Tier:** 1, a plain observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (3D surface)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### C-02
- **Text (verbatim):** "In contrast to the Co/LiNbO3 bilayer, no measurable magnetic-field dependence is observed over the investigated frequency range."
- **Location:** p. 6; Fig. 3b
- **Type:** observation
- **Tier:** 1, a null observation on a control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19

### C-03
- **Text (verbatim):** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition."
- **Location:** p. 7; Fig. 3c
- **Type:** observation
- **Tier:** 2, the central observation of a new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c (3D surface, no colour scale)
- **Depends on:** A-05, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-19, P-21

### C-04
- **Text (verbatim):** "For the seventh harmonic, the differential transmission remains essentially constant throughout the investigated magnetic-field range. ... A similar behavior is observed for the ninth harmonic"
- **Location:** p. 8; Fig. 4
- **Type:** observation
- **Tier:** 1, flat traces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (orange and blue traces)
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-22, P-23

### C-05
- **Text (verbatim):** "the eleventh harmonic displays a pronounced and highly localized transmission enhancement centered at the magnetic field predicted by the Kittel dispersion."
- **Location:** p. 8; Fig. 4
- **Type:** observation
- **Tier:** 2, the central observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (red trace)
- **Depends on:** A-06, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-21

## Group D: Interpretation and mechanism

### D-01
- **Text (verbatim):** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling."
- **Location:** Abstract; p. 6-7, 10
- **Type:** interpretation
- **Tier:** 2, SAW-driven FMR is established in other metals; here it is asserted for this device without a direct signature
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **References cited for it:** none for this sentence ([1-5] in the introduction)
- **Depends on:** A-05, C-03, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24, P-25, P-26

### D-02
- **Text (verbatim):** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion"
- **Location:** Abstract; p. 6-9; Figs. 3c, 4
- **Type:** interpretation
- **Tier:** 3, "exclusively" asserts a null everywhere else
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3c and 4 (one 120 Oe window at 3.4-3.7 GHz; three narrow windows at three frequencies)
- **Depends on:** B-05, C-03, C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-22

### D-03
- **Text (verbatim):** "providing a direct experimental fingerprint of resonant magnon–phonon coupling"
- **Location:** Abstract; p. 7, 10
- **Type:** interpretation
- **Tier:** 3, "direct fingerprint" of a coupling not otherwise measured
- **Headline:** yes
- **Evidence offered in the paper:** coincidence of the Fig. 4 peak with the Kittel field; Fig. 2a/2b
- **Depends on:** B-02, B-03, C-05, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-24, P-28

### D-04
- **Text (verbatim):** "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession."
- **Location:** Abstract; p. 7, 10; Fig. 3
- **Type:** interpretation
- **Tier:** 3, "solely" excludes every other cause
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a, 3b, 3c
- **Depends on:** A-05, A-06, C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13

### D-05
- **Text (verbatim):** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon."
- **Location:** Abstract; p. 8-9; Fig. 4
- **Type:** interpretation
- **Tier:** 2, a selectivity test within a new result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** B-05, C-04, C-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-17, P-22

### D-06
- **Text (verbatim):** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition."
- **Location:** p. 9; Fig. 4
- **Type:** model
- **Tier:** 2, a model statement the selectivity claim rests on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, Fig. 4 (arrows); no figure shows the harmonics on the dispersion
- **Depends on:** B-02, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-18

### D-07
- **Text (verbatim):** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons"
- **Location:** Abstract; p. 10
- **Type:** interpretation
- **Tier:** 3, would be a new energy-conversion mechanism
- **Headline:** yes
- **Evidence offered in the paper:** the transmission differences of Figs. 3c and 4; no efficiency, energy or power balance
- **Depends on:** D-01, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-25

### D-08
- **Text (verbatim):** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate."
- **Location:** p. 7; Fig. 3
- **Type:** interpretation
- **Tier:** 2, an exclusion of ordinary alternatives
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (bare substrate), the time gate (A-05)
- **Depends on:** A-05, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-26

## Group E: Novelty and significance

### E-01
- **Text (verbatim):** "We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer."
- **Location:** Abstract; p. 2
- **Type:** significance
- **Tier:** 3, a priority claim
- **Headline:** no (priority wording; the measured result it rests on is covered by D-02 and D-07)
- **Evidence offered in the paper:** the introduction (p. 1-2) and the results; no search of prior SAW-transmission work is shown
- **References cited for it:** [1-5], [12], [23-30]
- **Depends on:** D-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### E-02
- **Text (verbatim):** "direct experimental evidence demonstrating resonantly enhanced transport of propagating phonons mediated by magnetization dynamics remains elusive. In particular, the influence of SAW-driven ferromagnetic resonance on coherent phonon transport in ferromagnetic/piezoelectric heterostructures has not yet been experimentally established."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 2, a statement about the state of the literature
- **Headline:** no
- **Evidence offered in the paper:** asserted; [12] is in the list but is cited for a different statement
- **References cited for it:** none directly ([23-30] in the following sentence)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "This capability introduces a new paradigm for manipulating phononic energy flow through magnetization dynamics"
- **Location:** p. 10
- **Type:** significance
- **Tier:** 3, "new paradigm"
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-01, D-07, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### E-04
- **Text (verbatim):** "The ability to control propagating phonons through resonant magnetization dynamics may enable new functionalities in quantum acoustic technologies"
- **Location:** p. 10
- **Type:** significance
- **Tier:** 1, hedged application statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the first experimental observation…" | E-01, D-07 |
| Abstract 2: "Surface acoustic waves (SAWs) generated in…" | D-01, A-04 |
| Abstract 3: "The enhancement of the transmitted acoustic signal…" | D-02, D-03, C-03, C-05 |
| Abstract 4: "A systematic comparison between the Co/LiNbO3 bilayer…" | D-04, C-02 |
| Abstract 5: "Furthermore, measurements performed at different SAW harmonics…" | D-05, D-06, C-04 |
| Abstract 6: "These findings establish an efficient mechanism…" | D-07, E-03, E-04 |
| Intro p. 2: "Despite these remarkable advances…" and "In particular, the influence…" | E-02 |
| Intro p. 2: "In this Letter, we report the first experimental demonstration…" | E-01, A-01, A-04 |
| p. 3: "The aluminum interdigital transducers…" and "The delay line length was 4.2 mm…" | A-02, A-03 |
| p. 3: "A temporal gate centered at 145 ns…" | A-05 |
| p. 4-5: FMR spectrum, Kittel fit, "single, well-defined resonance peak" | B-01, B-02, B-03, B-04 |
| p. 5: "The Kittel dispersion constitutes the fundamental reference…" | B-05 |
| p. 6: "Fig. 3(a) presents the measured transmission map…" and Fig. 3b paragraph | C-01, C-02 |
| p. 7: "To isolate the contribution…" and "An important aspect revealed by the differential transmission map…" | A-06, C-03, D-04, D-08, D-03 |
| p. 8-9: harmonic comparison; "In contrast, the eleventh harmonic displays…"; "Within the experimentally accessible…" | C-04, C-05, D-05, D-06, D-02 |
| Conclusion 1 (p. 10): "In conclusion, we have experimentally demonstrated…" | D-01, D-02 |
| Conclusion 2: "By combining conventional ferromagnetic resonance measurements…" | C-05, B-02, D-03 |
| Conclusion 3: "A systematic comparison between the Co/LiNbO3 bilayer and the reference LiNbO3 substrate…" | D-04, C-02 |
| Conclusion 4: "Furthermore, the investigation of different SAW harmonics…" | D-05 |
| Conclusion 5: "These observations establish that efficient phonon transport enhancement requires resonance matching…" | D-05, D-07 |
| Conclusion 6: "Unlike previous studies, which primarily focused on spin pumping…" | E-02, E-01 |
| Conclusion 7: "This capability introduces a new paradigm…" | E-03 |
| Conclusion 8: "Beyond its fundamental significance…" and "The ability to control propagating phonons…" | E-03, E-04 |

## Reading list for Phase 4

- [12] Zhao et al. (Phys. Rev. Applied 13, 054032): the paper's own list; same device class; behind E-01, E-02, D-01, D-07, A-03, A-05.
- [2] Dreher et al. (Phys. Rev. B 86, 134415) and [4] Gowtham et al. (Phys. Rev. B 94, 014436): the cited theory of SAW-driven FMR, behind D-01, D-07.
- [28] Mosendz et al. and [23]/[29] Silva et al.: sources cited for the key number 4πMeff (B-02); [27] McCurrie and [30] Hoffmann: same, not reachable beyond the record.
