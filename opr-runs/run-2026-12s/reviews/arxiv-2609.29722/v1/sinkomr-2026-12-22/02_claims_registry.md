# Claims registry

## Group A: Structures, method and isolated modes

### A-01
- **Text (verbatim):** "The interaction strength g between the cavity mode and the waveguide mode is then extracted directly from the frequency splitting at this anticrossing point"
- **Location:** Sec. II.C, Eq. (1)
- **Type:** method
- **Tier:** 1 standard anticrossing analysis
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 3, App. C
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### A-02
- **Text (verbatim):** "The largest cavity (L2) supports 23 localized modes, while the L1 and L0 designs support 14 and 7 modes, respectively."
- **Location:** Sec. III.A
- **Type:** model
- **Tier:** 1 eigenmode count
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-03
- **Text (verbatim):** "The effective masses range from approximately 17 to 169 fg, with zero-point motion amplitudes reaching approximately 13 fm."
- **Location:** App. B; Sec. III.A
- **Type:** quantity
- **Tier:** 1 routine derived values
- **Headline:** no
- **Evidence offered in the paper:** Table III, Eqs. (B1), (B2)
- **References cited for it:** [44], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-04
- **Text (verbatim):** "The SS branch exhibits the steepest dispersion for large wavenumbers (k approaching π/a), corresponding to the highest group velocity, which reaches approximately 4.5 km/s"
- **Location:** Sec. III.A, Fig. 2(c)
- **Type:** model
- **Tier:** 1 routine band calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b,c)
- **Supplementary material:** not needed

## Group B: Overlap scaling

### B-01
- **Text (verbatim):** "The values span two orders of magnitude, ranging from below 0.05 MHz to several MHz."
- **Location:** Sec. III.B
- **Type:** quantity
- **Tier:** 1 summary of Table I
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-01
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "The ratio 2gAA/2gAS therefore closely follows the ratio ηAA/ηAS."
- **Location:** Sec. III.B
- **Type:** comparison
- **Tier:** 1 arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-03
- **Text (verbatim):** "the group velocities and Bloch wavenumbers are comparable in this case"
- **Location:** Sec. III.B
- **Type:** comparison
- **Tier:** 1 reading of Table I
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-04
- **Text (verbatim):** "The ASA mode lies at the edge of the phononic band gap and is therefore strongly delocalized"
- **Location:** Sec. III.B
- **Type:** interpretation
- **Tier:** 1 field-profile reading
- **Headline:** no
- **Evidence offered in the paper:** Figs. 10(g), 11(g), Table III
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-05
- **Text (verbatim):** "exhibit strong linear correlations, with Pearson correlation coefficients of 0.93 and 0.99, respectively."
- **Location:** Sec. III.B, Fig. 4
- **Type:** quantity
- **Tier:** 2 new scaling result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Tables I, III
- **Depends on:** A-01, A-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-16

### B-06
- **Text (verbatim):** "We show that the coupling strength is primarily governed by the spatial overlap between the displacement fields of the corresponding isolated cavity and waveguide modes."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2 new design rule
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Table I
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-18

## Group C: Deviations from the scaling

### C-01
- **Text (verbatim):** "increases the corresponding ratio to (η/√vg)AA/(η/√vg)AS = 2.86, bringing it closer to the observed coupling ratio of 3.06."
- **Location:** Sec. III.C
- **Type:** quantity
- **Tier:** 1 arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-02
- **Text (verbatim):** "Deviations from this leading-order behavior are associated with ... variations in waveguide group velocity"
- **Location:** Abstract; Secs. III.C, V
- **Type:** interpretation
- **Tier:** 2 mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** AAA and SAA examples, Table I
- **Depends on:** C-01, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### C-03
- **Text (verbatim):** "the Bloch wavelength is much larger than the separation between the two successive islands (λB = 2π/k ≈ 32a), so that their Bloch phases remain nearly identical."
- **Location:** Sec. III.C
- **Type:** model
- **Tier:** 1 arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-04
- **Text (verbatim):** "the much shorter Bloch wavelength λB ≈ 3.5a produces a rapid phase variation and a nearly π-phase shift between the two islands in adjacent periods."
- **Location:** Sec. III.C
- **Type:** model
- **Tier:** 1 arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-05
- **Text (verbatim):** "The different Bloch-phase structure may therefore contribute to the significantly weaker coupling observed at the larger wavevector."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2 mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** SAA pair in Table I, Fig. 11
- **Depends on:** C-04, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "the two branches progressively exchange their spatial mode profiles, directly demonstrating the hybridization of the waveguide modes."
- **Location:** Sec. III.C, Fig. 5
- **Type:** observation
- **Tier:** 1 standard mode anticrossing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-07
- **Text (verbatim):** "intrinsic waveguide hybridization constitutes a distinct secondary mechanism that breaks the simple overlap scaling."
- **Location:** Sec. III.C
- **Type:** interpretation
- **Tier:** 2 mechanism attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, ASS rows of Table I
- **Depends on:** C-06, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Distance dependence and L1 cavity

### D-01
- **Text (verbatim):** "the observed dependence is well described by single-exponential fits of the form 2g(d) = A exp(−d/(aλ))"
- **Location:** Sec. III.D, Fig. 6(a)
- **Type:** model
- **Tier:** 2 new quantitative dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a), Table II
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14, P-17

### D-02
- **Text (verbatim):** "The extracted parameters A and λ show an overall inverse tendency."
- **Location:** Sec. III.D, Fig. 6(b); Sec. V
- **Type:** interpretation
- **Tier:** 2 new relation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b), Table II
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### D-03
- **Text (verbatim):** "multimode hybridization generally prevents the reliable extraction of individual coupling strengths from isolated avoided crossings."
- **Location:** Sec. V; Sec. III.E
- **Type:** observation
- **Tier:** 1 expected for dense spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a)
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "allowing reliable extraction of the coupling strength 2g ≈ 22 MHz. This value is substantially larger than the coupling extracted for the ASA mode of the smaller L0 cavity."
- **Location:** Sec. III.E
- **Type:** comparison
- **Tier:** 1 comparison of two values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b), Table I
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group E: Experiment

### E-01
- **Text (verbatim):** "These parameters yield phononic band gaps of approximately 361–605 MHz and 338–406 MHz for modes symmetric and antisymmetric with respect to σz"
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1 band calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8(a)
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "Since such a response is not observed experimentally, the contribution of AS modes is strongly suppressed."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1 symmetry argument
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 8(c)
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-03
- **Text (verbatim):** "the excitation predominantly addresses modes whose second symmetry label is S"
- **Location:** Sec. IV
- **Type:** method
- **Tier:** 1 symmetry selection
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [55]
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "observing a clear resonance in the spectral broadening of the photoluminescence emission from an embedded quantum dot"
- **Location:** Abstract; Sec. IV, Fig. 8(c,d)
- **Type:** observation
- **Tier:** 1 established QD strain sensing
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8(c,d)
- **References cited for it:** [50], [51], [54]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-15

### E-05
- **Text (verbatim):** "The resulting resonance curve yields a mechanical quality factor of Q = 620"
- **Location:** Sec. IV, Fig. 8(d)
- **Type:** quantity
- **Tier:** 1 resonance fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8(d), App. E
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-21

### E-06
- **Text (verbatim):** "consistent with literature values for similar GaAs phononic structures"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 1 order-of-magnitude comparison
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [56]
- **Depends on:** E-05
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "These control measurements confirm the suppression of mechanical-wave propagation through the surrounding PhC within the band gap"
- **Location:** Sec. IV; App. F, Fig. 12(c)
- **Type:** observation
- **Tier:** 1 expected band-gap behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12(c)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

### E-08
- **Text (verbatim):** "In the frequency regions corresponding to the PhC bands, no pronounced waveguide-related QD modulations are observed."
- **Location:** App. F
- **Type:** observation
- **Tier:** 1 reading of a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12(d)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-09
- **Text (verbatim):** "The linewidth-broadening features observed within the band gap occur in the frequency range supported by the SS guided mode and are therefore attributed to the waveguide response."
- **Location:** App. F
- **Type:** interpretation
- **Tier:** 1 assignment by symmetry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12(b,d)
- **Depends on:** E-03
- **Supplementary material:** not needed

### E-10
- **Text (verbatim):** "we provide experimental evidence for cavity–waveguide coupling in a GaAs phononic crystal membrane"
- **Location:** Abstract; Secs. IV, V
- **Type:** interpretation
- **Tier:** 2 new device demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 8, 12
- **Depends on:** E-04, E-07, E-09
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-9, P-10, P-20

### E-11
- **Text (verbatim):** "Among the cavity modes, the SSS mode is the only one located in the vicinity of the experimentally observed resonance at 398 MHz."
- **Location:** Sec. IV
- **Type:** model
- **Tier:** 1 mode list
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-12
- **Text (verbatim):** "The observed resonance at approximately 398 MHz is in good agreement with the corresponding cavity resonance near 395 MHz predicted by finite-element simulations."
- **Location:** Abstract; Secs. IV, V
- **Type:** comparison
- **Tier:** 1 frequency comparison
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 8(d), 9
- **Depends on:** E-04, E-11
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### E-13
- **Text (verbatim):** "the experimentally observed response is expected to be dominated by the SS branch."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1 follows from selectivity and splittings
- **Headline:** no
- **Evidence offered in the paper:** Figs. 8(b), 9
- **Depends on:** E-02, E-03
- **Supplementary material:** not needed

## Group F: Design implications

### F-01
- **Text (verbatim):** "Our results identify spatial mode overlap as a leading-order design parameter for cavity-waveguide coupling and provide practical guidelines"
- **Location:** Abstract; Sec. V
- **Type:** significance
- **Tier:** 2 design claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 6
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### F-02
- **Text (verbatim):** "two complementary strategies for obtaining well-defined cavity–waveguide coupling: reducing the number of available waveguide modes ... or reducing the interaction strength by increasing the cavity–waveguide separation."
- **Location:** Sec. V
- **Type:** significance
- **Tier:** 1 follows from mode density
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 7
- **Depends on:** D-03
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Phononic crystal platforms provide…" | background, no claim of this work |
| Abstract 2: "A key building block…" | background |
| Abstract 3: "However, a quantitative understanding…" | motivation |
| Abstract 4: "In this work, we investigate…" | scope (A-01, E-04) |
| Abstract 5: "We show that the coupling strength…" | B-06 |
| Abstract 6: "After accounting for the effective-mass…" | B-05 |
| Abstract 7: "Deviations from this leading-order…" | C-02, C-05, C-07 |
| Abstract 8: "Furthermore, we provide experimental…" | E-10, E-04 |
| Abstract 9: "The observed resonance…" | E-12 |
| Abstract 10: "Our results identify…" | F-01 |
| Sec. V: "We have investigated… The numerical analysis shows…" | B-05, B-06 |
| Sec. V: "Deviations from this leading-order…" | C-02, C-05, C-07 |
| Sec. V: "Analysis of the distance dependence…" | D-01, D-02 |
| Sec. V: "Extension of the analysis to the larger L1…" | D-03, D-04 |
| Sec. V: "Our results therefore highlight two…" | F-02 |
| Sec. V: "Finally, experimental measurements…" | E-10, E-04, E-12 |
| Sec. V: "These results demonstrate the practical feasibility…" | E-10 |
| Sec. V: "These insights provide practical guidelines…" | F-01 |

## Reading list

[43], [56] (high); [54], [51], [55] (method support for E-group claims); Roache 1997 (checklist benchmark).
