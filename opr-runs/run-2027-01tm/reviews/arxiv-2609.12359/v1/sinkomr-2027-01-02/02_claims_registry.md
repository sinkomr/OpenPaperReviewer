# Phase 2: Claims registry

## Group A: Samples and static SHG

### A-01
- **Text (verbatim):** "crystals, which exhibit a resistivity peak near 136 K, consistent with previous reports"
- **Location:** p. 2
- **Type:** observation
- **Tier:** 1, routine sample characterization
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [29], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-20

### A-02
- **Text (verbatim):** "No static SHG signal is resolved above the noise floor, even after multiplying the trace by 500."
- **Location:** p. 2, Fig. 1b
- **Type:** observation
- **Tier:** 1, a null against a reference
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-28

### A-03
- **Text (verbatim):** "This comparison bounds the static second-order susceptibility of ZrTe5 near 800 nm to below 0.5 pm V−1."
- **Location:** p. 2
- **Type:** quantity
- **Tier:** 2, a new numerical bound
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b against ZnTe
- **References cited for it:** [31]
- **Depends on:** A-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-4, P-26

## Group B: Pump, phonons and spectrum

### B-01
- **Text (verbatim):** "The THz pulse spans approximately 0.4–2.2 THz"
- **Location:** p. 2, Fig. 1d
- **Type:** method
- **Tier:** 1, standard source spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-02
- **Text (verbatim):** "a THz field polarized along the a axis directly drives a single infrared-active phonon at 1.38 THz"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 1, consistent with known phonons
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d conductivity; DFT of ref. [40]
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-03
- **Text (verbatim):** "reveals four distinct sharp peaks at 1.2, 1.38, 2.76, and 3.96 THz"
- **Location:** p. 3, Fig. 1f
- **Type:** observation
- **Tier:** 1, direct spectral reading
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1e, 1f
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-19

### B-04
- **Text (verbatim):** "the lifetime of the oscillatory response is about 10 ps, much longer than the ∼ 1 ps duration of the THz pulse"
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, routine linewidth estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f widths; Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Heterodyne model

### C-01
- **Text (verbatim):** "without inversion-symmetry breaking, the driven phonon generates only the 2ΩIR response, not the fundamental ΩIR component"
- **Location:** p. 3, Fig. 2a
- **Type:** model
- **Tier:** 1, follows from Eq. (1)
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 2a
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-25

### C-02
- **Text (verbatim):** "which reflects a nonzero χ(2) and serves as the primary TFISH signature of inversion-symmetry breaking"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 3, identifies a hidden broken symmetry
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1f, 2b, 3a
- **Depends on:** C-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6, P-8, P-24, P-25

### C-03
- **Text (verbatim):** "A coherently driven infrared-active phonon acts as a local oscillator for the vanishingly weak second-order susceptibility χ(2)"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, heterodyne detection in a new setting
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (1), Figs. 2, 3a
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15

### C-04
- **Text (verbatim):** "Incorporating the 1.2 THz Raman-active phonon into the simulation reproduces the main features of the experimental spectra"
- **Location:** p. 3, Fig. 2c,d
- **Type:** comparison
- **Tier:** 1, qualitative model comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-9

### C-05
- **Text (verbatim):** "Mixing of this Raman-induced Fresnel modulation with the nonlinear response of the 1.38 THz infrared-active phonon produces components at ΩR and 2ΩIR + ΩR"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, mechanism assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; SI section S4.2
- **References cited for it:** [41]
- **Depends on:** B-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8

## Group D: Field dependence of IR peaks

### D-01
- **Text (verbatim):** "The IR(2Ω) component follows an approximately quadratic field dependence"
- **Location:** p. 3, Fig. 3a
- **Type:** observation
- **Tier:** 1, expected for Q^2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-02
- **Text (verbatim):** "the IR(Ω) amplitude scales linearly with the THz electric-field amplitude ETHz"
- **Location:** p. 3, Fig. 3a
- **Type:** observation
- **Tier:** 2, key diagnostic
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-23

### D-03
- **Text (verbatim):** "The observed linear scaling therefore demonstrates that the nonlinear susceptibility is pre-existing rather than generated by THz excitation."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, excludes field-induced origin
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### D-04
- **Text (verbatim):** "In the low-field regime, it is even stronger than the IR(2Ω) component"
- **Location:** p. 3, Fig. 3a
- **Type:** observation
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group E: Raman-related peaks

### E-01
- **Text (verbatim):** "Both peaks scale approximately as E3THz"
- **Location:** p. 3, Fig. 3b
- **Type:** quantity
- **Tier:** 2, input to mechanism argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b: exponents 2.8 and 2.5
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-22

### E-02
- **Text (verbatim):** "leaving a linear field dependence for the 1.2 THz Raman mode itself"
- **Location:** p. 3-4
- **Type:** interpretation
- **Tier:** 3, Raman mode linear in field in a crystal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b minus the IR(2Omega) factor
- **Depends on:** E-01, D-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-17, P-27

### E-03
- **Text (verbatim):** "other nonlinear mechanisms, including nonlinear phononics [44] and THz-field-induced tunneling [45], typically require substantially stronger fields"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 2, used to exclude alternatives
- **Headline:** no
- **Evidence offered in the paper:** asserted, with citations
- **References cited for it:** [44], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### E-04
- **Text (verbatim):** "implies that the nominally Raman-active mode carries a finite effective mode charge, allowing it to couple directly to the THz electric field"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 3, infers a polar Raman mode
- **Headline:** no
- **Evidence offered in the paper:** E-02 and exclusions
- **Depends on:** E-02, E-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-13, P-27

### E-05
- **Text (verbatim):** "Displacive excitation of coherent phonons (DECP) [41] is also unlikely given the low photon energy of the THz pulse"
- **Location:** p. 3-4
- **Type:** interpretation
- **Tier:** 2, excludes an alternative
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group F: Anisotropy and polar axis

### F-01
- **Text (verbatim):** "excitation along the c axis produces only the 2ΩIR component, while the fundamental-frequency response is clearly resolved for a-axis excitation"
- **Location:** p. 4, Fig. 3d,e
- **Type:** observation
- **Tier:** 2, anisotropy central to assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c-e
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-21, P-28

### F-02
- **Text (verbatim):** "This anisotropy indicates that the equilibrium χ(2) is associated with a polar distortion along the a axis."
- **Location:** p. 4; Abstract
- **Type:** interpretation
- **Tier:** 3, identifies a polar axis
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c-e, Fig. 4a-d
- **Depends on:** C-02, F-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-12, P-13, P-24, P-25

### F-03
- **Text (verbatim):** "persists to room temperature, while the c axis remains nonpolar"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, asserts absence of c polarity
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c,d
- **Depends on:** F-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-21, P-28

### F-04
- **Text (verbatim):** "a model incorporating these contributions consistently reproduces the angular dependences of all four peaks in both detection geometries when the principal polar axis is aligned along a"
- **Location:** p. 4, Fig. 4a-d
- **Type:** model
- **Tier:** 2, fit-based symmetry assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a-d; SI
- **References cited for it:** [28]
- **Depends on:** F-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-18, P-25

## Group G: Surface, temperature and origin

### G-01
- **Text (verbatim):** "previous scanning tunneling microscopy [14] and angle-resolved photoemission spectroscopy [7, 17, 49] indicate that the ac surface does not host topological surface states"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 2, supports exclusion of one surface source
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [7], [14], [17], [49]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-02
- **Text (verbatim):** "these observations favor a bulk polar distortion rather than a generic surface response"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 3, bulk versus surface
- **Headline:** yes
- **Evidence offered in the paper:** a/c anisotropy, normal incidence, SI analysis
- **Depends on:** F-02, G-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-24, P-25

### G-03
- **Text (verbatim):** "The IR(Ω) peak remains detectable up to room temperature"
- **Location:** p. 4, Fig. 4e
- **Type:** observation
- **Tier:** 3, robustness to 300 K
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4e
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-21

### G-04
- **Text (verbatim):** "and remains reproducible after thermal cycling"
- **Location:** p. 4-5
- **Type:** observation
- **Tier:** 2, reproducibility
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-20

### G-05
- **Text (verbatim):** "whose center frequency remains unchanged with THz field strength within our experimental resolution"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3

### G-06
- **Text (verbatim):** "Our measurements, however, favor a crystallographically correlated distortion over randomly oriented defect dipoles"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, limits microscopic origin
- **Headline:** no
- **Evidence offered in the paper:** anisotropy
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-07
- **Text (verbatim):** "indicates that the associated electric-dipole χ(2) is much smaller than that of conventional noncentrosymmetric materials"
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 2, size of the effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **References cited for it:** [31]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group H: Context and conclusions

### H-01
- **Text (verbatim):** "Recent transport experiments and first-principles calculations, however, have raised the possibility of inversion-symmetry breaking in ZrTe5"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [20]-[23]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### H-02
- **Text (verbatim):** "These measurements reveal important electronic consequences of inversion-asymmetric states but do not directly determine the underlying structural symmetry."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2, positions the work's novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [20]-[22]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### H-03
- **Text (verbatim):** "establishing equilibrium polarity as a previously overlooked structural variable in bulk ZrTe5"
- **Location:** p. 5
- **Type:** significance
- **Tier:** 2, novelty
- **Headline:** no
- **Evidence offered in the paper:** the present data
- **Depends on:** F-02, H-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### H-04
- **Text (verbatim):** "It also provides criteria for distinguishing pre-existing weak inversion-symmetry breaking from genuinely THz-induced polar responses"
- **Location:** p. 5
- **Type:** significance
- **Tier:** 2, method claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### H-05
- **Text (verbatim):** "These results provide direct optical evidence for equilibrium inversion-symmetry breaking in bulk ZrTe5"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-4
- **Depends on:** C-02, F-02, G-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-13, P-14, P-24

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "ZrTe5 is a sensitive..." | H-01 (background) |
| Abstract 2: "Its equilibrium crystal structure..." | H-01 |
| Abstract 3: "Here we probe..." | H-05 |
| Abstract 4: "Although conventional second-harmonic..." | A-02, C-02 |
| Abstract 5: "A coherently driven..." | C-03 |
| Abstract 6: "The field-linear scaling..." | D-02, D-03 |
| Abstract 7: "Polarization- and temperature-dependent..." | F-02, F-03, G-02, G-03 |
| Abstract 8: "These results provide..." | H-05 |
| Summary: weak polar distortion, static SHG below limit | A-02, F-02, G-03 |
| Summary: field scaling, polarization, temperature, anisotropy | D-02, F-02, G-02, G-03 |
| Summary: weak but finite polarity; structural constraint | G-07, H-03 |
| Summary: route and criteria | H-04 |

## Reading list
[46], [10], [20], [21], [40], [14], [49], [7], [17], [13], [45], [51], [23].
