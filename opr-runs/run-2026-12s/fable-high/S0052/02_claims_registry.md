# Phase 2: Claims registry

Thirty-nine claims in six groups. Claim texts are verbatim from arXiv:2609.27101v1; page numbers are PDF pages. The paper has no supplementary material, so no claim needs any.

## Group A: Device and SAW measurement

### A-01
- **Text (verbatim):** "The experiments were performed using a 128° Y-cut, X-propagating LiNbO3 substrate, chosen because of its high electromechanical coupling coefficient, low acoustic attenuation, and excellent efficiency for generating Rayleigh-type surface acoustic waves."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, a standard substrate choice
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-22

### A-02
- **Text (verbatim):** "These improvements result in narrower ferromagnetic resonance linewidths and more reproducible magnetization dynamics, which are essential for obtaining efficient magnetoelastic coupling during the SAW-driven experiments."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 1, a routine statement about film growth
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no structural data and no comparison film
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### A-03
- **Text (verbatim):** "The complete IDT periodicity defines the acoustic wavelength according to the electrode pitch, resulting in an effective surface acoustic wavelength of λSAW = 16 μm, determined by λ SAW = 2(w+g)."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, simple geometry
- **Headline:** no
- **Evidence offered in the paper:** the stated finger width and spacing; Fig. 1(b) for the resulting frequencies
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16, P-22

### A-04
- **Text (verbatim):** "The delay line length was 4.2 mm, with the Co film positioned at its center and separated from the nearest IDTs by approximately 1 mm"
- **Location:** p. 3; Fig. 1(a)
- **Type:** method
- **Tier:** 1, a device dimension
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a), label "4.2 mm"; film size stated on p. 3
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-05
- **Text (verbatim):** "A temporal gate centered at 145 ns with a width of 45 ns was employed to suppress unwanted electromagnetic crosstalk and isolate the acoustic signal propagating through the delay line."
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, standard practice for SAW delay lines; the crosstalk exclusion rests on it
- **Headline:** no
- **Evidence offered in the paper:** asserted; no time-domain trace shown
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-16, P-23

### A-06
- **Text (verbatim):** "The spectrum exhibits well-defined odd-order acoustic harmonics corresponding to the resonant modes supported by the IDTs."
- **Location:** p. 3; Fig. 1(b)
- **Type:** observation
- **Tier:** 1, a routine device spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b)
- **Depends on:** A-03, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-14, P-17, P-22

## Group B: Conventional FMR characterization

### B-01
- **Text (verbatim):** "A single, well-defined resonance peak is observed, indicating a homogeneous magnetic response with negligible evidence of secondary resonance modes."
- **Location:** p. 4; Fig. 2(a)
- **Type:** observation
- **Tier:** 1, a routine FMR spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-02
- **Text (verbatim):** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film"
- **Location:** pp. 4-5; Fig. 2(a)
- **Type:** interpretation
- **Tier:** 1, a routine quality statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a); no linewidth value given
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-28

### B-03
- **Text (verbatim):** "The experimental data are accurately described by the Kittel equation"
- **Location:** p. 5; Fig. 2(b)
- **Type:** comparison
- **Tier:** 1, a standard fit; the reference for every later comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b)
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-28

### B-04
- **Text (verbatim):** "the gyromagnetic ratio was fixed at γ = 2.8 GHz/kOe, yielding an effective magnetization of 4πM eff = 6900 G [27-30]."
- **Location:** p. 5; Fig. 2 caption, p. 6
- **Type:** quantity
- **Tier:** 1, a fitted material parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **References cited for it:** [27], [28], [29], [30]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-28

### B-05
- **Text (verbatim):** "The excellent agreement between the experimental data and the theoretical fit confirms that the measured resonance corresponds to the uniform precessional mode of the Co film."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, the standard reading of a Kittel-like dispersion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-28

## Group C: Transmission maps and the bilayer-to-substrate comparison (Fig. 3)

### C-01
- **Text (verbatim):** "A pronounced magnetic-field-dependent modulation is observed near the resonance frequency"
- **Location:** p. 6; Fig. 3(a)
- **Type:** observation
- **Tier:** 2, the primary new observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-02
- **Text (verbatim):** "The close agreement between the experimental transmission maximum and the calculated resonance curve demonstrates that the observed modulation is directly associated with resonant magnetization dynamics."
- **Location:** p. 6; Fig. 3(a)
- **Type:** interpretation
- **Tier:** 2, links the observation to FMR
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a) with the Kittel curve from Fig. 2(b)
- **Depends on:** B-03, B-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-26

### C-03
- **Text (verbatim):** "In contrast to the Co/LiNbO3 bilayer, no measurable magnetic-field dependence is observed over the investigated frequency range."
- **Location:** pp. 6-7; Fig. 3(b)
- **Type:** observation
- **Tier:** 1, a control measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-17

### C-04
- **Text (verbatim):** "This result confirms that the piezoelectric substrate itself does not produce the transmission enhancement and demonstrates that the observed effect originates exclusively from the presence of the ferromagnetic layer."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, what the control is said to show
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(a) and 3(b)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### C-05
- **Text (verbatim):** "the differential transmission map shown in Fig. 3(c) was obtained by subtracting the linear transmission coefficients measured for the reference substrate from those measured for the Co/LiNbO₃ bilayer."
- **Location:** p. 7; also p. 6
- **Type:** method
- **Tier:** 1, a processing step
- **Headline:** no
- **Evidence offered in the paper:** the description on pp. 6-7; Figs. 3(c) and 4 show the result
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-9

### C-06
- **Text (verbatim):** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition."
- **Location:** p. 7; Fig. 3(c)
- **Type:** observation
- **Tier:** 2, the central result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c); Fig. 4
- **Depends on:** A-05, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17, P-18, P-21

### C-07
- **Text (verbatim):** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, exclusion of artefacts
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(a) and 3(b); the time gate (p. 3)
- **Depends on:** A-05, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-23

## Group D: Comparison of harmonics (Fig. 4)

### D-01
- **Text (verbatim):** "For the seventh harmonic, the differential transmission remains essentially constant throughout the investigated magnetic-field range."
- **Location:** p. 8; Fig. 4
- **Type:** observation
- **Tier:** 1, a null trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4, 7th harmonic
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20

### D-02
- **Text (verbatim):** "A similar behavior is observed for the ninth harmonic, where the transmission exhibits only small fluctuations associated with the experimental noise level but no localized resonance peak."
- **Location:** p. 8; Fig. 4
- **Type:** observation
- **Tier:** 1, a null trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4, 9th harmonic
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20

### D-03
- **Text (verbatim):** "In contrast, the eleventh harmonic displays a pronounced and highly localized transmission enhancement centered at the magnetic field predicted by the Kittel dispersion."
- **Location:** p. 8; Fig. 4
- **Type:** observation
- **Tier:** 2, the central result as a line trace
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, 11th harmonic
- **Depends on:** B-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-19, P-21, P-26

### D-04
- **Text (verbatim):** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition."
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 1, follows from the fitted Kittel relation by arithmetic
- **Headline:** no
- **Evidence offered in the paper:** asserted; no plot of the harmonics on the dispersion
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-27

### D-05
- **Text (verbatim):** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon."
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, frequency selectivity within the paper's framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-01, D-02, D-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20, P-27

### D-06
- **Text (verbatim):** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion"
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, the stated condition for the effect
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4
- **Depends on:** C-06, D-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-27

### D-07
- **Text (verbatim):** "This selective behavior demonstrates that the observed phenomenon cannot be attributed to a trivial magnetic-field dependence of the acoustic transmission."
- **Location:** p. 9
- **Type:** interpretation
- **Tier:** 2, exclusion of a non-resonant field dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-01, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-20

## Group E: Mechanism and interpretation

### E-01
- **Text (verbatim):** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling."
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 2, an established effect, applied to this device
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4
- **References cited for it:** [1], [2], [3], [4], [5]
- **Depends on:** A-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-25

### E-02
- **Text (verbatim):** "providing a direct experimental fingerprint of resonant magnon–phonon coupling."
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 3, a net resonant gain as a signature of coupling departs from the absorption reported in the cited work
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4 with Fig. 2(b)
- **Depends on:** C-02, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-25, P-26

### E-03
- **Text (verbatim):** "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession."
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 3, an exclusive attribution of a net gain
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(a) to 3(c)
- **Depends on:** C-04, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### E-04
- **Text (verbatim):** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 3, net energy flow from a passive film to the wave
- **Headline:** no
- **Evidence offered in the paper:** asserted; no power balance
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14, P-24

### E-05
- **Text (verbatim):** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons"
- **Location:** abstract, p. 1
- **Type:** interpretation
- **Tier:** 3, a new energy-transfer mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4; no efficiency value
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13, P-14, P-24

### E-06
- **Text (verbatim):** "These observations establish that efficient phonon transport enhancement requires resonance matching between the acoustic and magnetic subsystems, thereby identifying resonant magnon pumping as the physical mechanism responsible for the observed increase in phonon transmission."
- **Location:** conclusion, p. 10
- **Type:** interpretation
- **Tier:** 3, identification of a mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 and 4
- **Depends on:** D-05, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-13

### E-07
- **Text (verbatim):** "Such localization is a characteristic signature of resonant energy transfer and would not be expected from purely electromagnetic coupling or instrumental artifacts."
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, an argument against artefacts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

## Group F: Novelty, prior work and significance

### F-01
- **Text (verbatim):** "We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer."
- **Location:** abstract, p. 1
- **Type:** significance
- **Tier:** 3, a priority claim for a new effect
- **Headline:** yes
- **Evidence offered in the paper:** asserted; the introduction's account of prior work
- **Depends on:** C-06, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-02
- **Text (verbatim):** "In particular, the influence of SAW-driven ferromagnetic resonance on coherent phonon transport in ferromagnetic/piezoelectric heterostructures has not yet been experimentally established."
- **Location:** p. 2
- **Type:** significance
- **Tier:** 2, a statement about the state of the field
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-03
- **Text (verbatim):** "Unlike previous studies, which primarily focused on spin-current generation, spin pumping, or acoustic excitation of ferromagnetic resonance [23-30], the present work directly investigates how resonant magnetization dynamics modify the transport of propagating surface acoustic phonons."
- **Location:** p. 2
- **Type:** significance
- **Tier:** 2, a comparison with prior studies
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [23], [24], [25], [26], [27], [28], [29], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-04
- **Text (verbatim):** "In magnetic films, spin pumping reduces damping and enhances spin-wave propagation through spin–orbit interaction [13–15]."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [13], [14], [15]
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "Phonon angular momentum in magnetic crystals plays a key role in angular momentum conservation, as exemplified by the Einstein–de Haas effect [20]"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [20]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "This capability introduces a new paradigm for manipulating phononic energy flow through magnetization dynamics and provides direct experimental evidence of an efficient magnon-to-phonon energy conversion process in hybrid magnetoelastic systems."
- **Location:** conclusion, p. 10
- **Type:** significance
- **Tier:** 3, restates the energy-conversion claim as a new paradigm
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3 and 4
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-07
- **Text (verbatim):** "provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms."
- **Location:** abstract, p. 1
- **Type:** significance
- **Tier:** 2, an outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the first experimental observation…" | F-01, C-06, D-03 |
| Abstract 2: "Surface acoustic waves (SAWs) generated in…" | E-01, A-01 |
| Abstract 3: "The enhancement of the transmitted acoustic signal occurs exclusively…" | D-06, E-02 |
| Abstract 4: "A systematic comparison between the Co/LiNbO3 bilayer…" | E-03, C-03, C-04 |
| Abstract 5: "Furthermore, measurements performed at different SAW harmonics…" | D-05, D-01, D-02, D-03, D-04 |
| Abstract 6: "These findings establish an efficient mechanism…" | E-05, F-07 |
| Conclusion 1 (p. 10): "In conclusion, we have experimentally demonstrated…" | C-06, D-03, E-01 |
| Conclusion 2: "By combining conventional ferromagnetic resonance measurements…" | B-03, C-02, D-06 |
| Conclusion 3: "This agreement provides compelling experimental evidence…" | E-02, E-07 |
| Conclusion 4: "A systematic comparison between the Co/LiNbO3 bilayer and the reference…" | C-04, E-03 |
| Conclusion 5: "Furthermore, the investigation of different SAW harmonics…" | D-05, D-04 |
| Conclusion 6: "These observations establish that efficient phonon transport enhancement…" | E-06 |
| Conclusion 7 (p. 10): "Unlike previous studies, which primarily focused on spin pumping…" | F-03, F-02 |
| Conclusion 8: "This capability introduces a new paradigm…" | F-06, E-05 |
| Conclusion 9: "Beyond its fundamental significance for magnon–phonon physics…" | F-07 |
| Conclusion 10: "The ability to control propagating phonons…" | F-07 |

## Reading list for Phase 4

- [12] Zhao et al., Phys. Rev. Applied 13, 054032 (2020): high priority in Phase 1; the outside source that F-01, F-02 and F-03 are judged against, and the benchmark for A-03, A-05, D-04 and D-03.
- [1] Weiler et al., Phys. Rev. Lett. 106, 117601 (2011): high priority in Phase 1; basis of the method and benchmark for E-01, E-02, F-02.
- [2] Dreher et al., Phys. Rev. B 86, 134415 (2012): high priority in Phase 1; the energy balance that E-04, E-05 and E-06 are judged against.
- [16] Cunha et al., Appl. Phys. Lett. 106, 192403 (2015) and [27] to [30]: medium priority; cited for the Kittel equation and for 4πMeff (B-03, B-04). Read to the level needed for the citation check.
- [7] Weiler et al., Phys. Rev. Lett. 108, 176601 (2012): medium priority; SAW-driven FMR in a Co film, a benchmark for E-01 and A-05.
- [13] Kapelrud and Brataas (2013) and [20] Mendes et al. (2021): read to the level needed for F-04 and F-05.
