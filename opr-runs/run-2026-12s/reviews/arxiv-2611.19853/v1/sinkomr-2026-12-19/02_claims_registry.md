# Phase 2: Claims registry

34 claims in 6 groups. Page numbers are the paper's (PDF) pages. "Supplementary material: not needed" applies to every claim, because the paper has none.

Headline set: B-01, C-01, D-01, D-02, D-04, D-05, D-06, D-08. The Phase 0 list also named the abstract's "cannot be satisfactorily described by conventional models" (C-02) and "suitable probe" (E-02) as headline candidates. I settled both as not headline, for the reason given in the entry: each is a hedged extension (the body and Sec. VI state the narrower point themselves), and neither the title nor the measured results depend on it.

## Group A: Setup, calibration and the helium benchmark

### A-01
- **Text (verbatim):** "the capacitive load presented by the cable was determined to be C0 = 164.674 pF from the measured cross-talk signal"
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, a routine calibration of a measurement chain
- **Headline:** no
- **Evidence offered in the paper:** asserted (cross-talk signal and Cc = 1.932 pF are quoted; no uncertainty, no raw data)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-02
- **Text (verbatim):** "The agreement of the calculated response with the measured one is very good."
- **Location:** Sec. III, p. 3, Fig. 2(a)
- **Type:** observation
- **Tier:** 1, a benchmark on a well-understood system
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) (data, Bessel-series calculation, lumped-element curve)
- **References cited for it:** [19], [26], [20]
- **Checklist items:** P-17, P-23

### A-03
- **Text (verbatim):** "we obtain the electron density ns = 1.2 × 1012 m−2 , which is in good agreement with the earlier estimate from the electric-field screening"
- **Location:** Sec. III, p. 4, Fig. 2(b)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b); ns(screening) = 1.4e12 m^-2 (p. 3)
- **Depends on:** A-02
- **Checklist items:** P-3, P-16

### A-04
- **Text (verbatim):** "Using ns = 1.2 × 1012 m−2 found earlier, we obtain γ ≈ 0.29."
- **Location:** Sec. III, p. 4, Fig. 2(c)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** slope of the linear fit in Fig. 2(c)
- **Depends on:** A-03
- **Checklist items:** P-3, P-16, P-26

### A-05
- **Text (verbatim):** "the analysis based on the in-phase response of the electron system in our Sommer-Tanner setup can provide an adequate description of the dc transport of the surface electrons on liquid helium"
- **Location:** Sec. III, p. 4, Fig. 2(c)
- **Type:** method
- **Tier:** 2, a method validated on one system and then reused on another
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c): in-phase and phase-based R against inverse mobility for helium
- **Depends on:** A-02, A-03
- **Checklist items:** P-12, P-23

## Group B: Cross-talk and annealing

### B-01
- **Text (verbatim):** "the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing"
- **Location:** Abstract; Sec. IV, p. 5, Fig. 3
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a), 3(b), 3(c)
- **Checklist items:** P-17, P-25, P-28

### B-02
- **Text (verbatim):** "After 18 hours of annealing, the capacitance decreases by about 1.5% and continues to decrease at a progressively slower rate."
- **Location:** Sec. IV, p. 5, Fig. 3(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Checklist items:** P-16, P-17

### B-03
- **Text (verbatim):** "we conclude that sufficiently long annealing at high temperature removes the thermal-history effect almost completely"
- **Location:** Sec. IV, p. 5, Fig. 3(c)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c), traces 1 to 3, for one 1.23 mm sample annealed at 18.2 K
- **Depends on:** B-02
- **Checklist items:** P-19, P-25

### B-04
- **Text (verbatim):** "the measured capacitance Cc is found to vary by about ∆Cc /Cc ≈ 7 × 10−3 in the temperature range from 1.4 to 20 K, which is in reasonable agreement with the corresponding variation of the density ρ of solid neon"
- **Location:** Sec. IV, p. 5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) (4.75 to 18.2 K only); Delta rho/rho ≈ 3e-2 from [28]
- **References cited for it:** [28]
- **Depends on:** B-03
- **Checklist items:** P-3, P-16, P-17

### B-05
- **Text (verbatim):** "This particular sample was annealed at T = 20 K for 36 hours until the measured capacitance Cc reached a steady value to ensure a time-independent cross-talk signal at a fixed temperature in the range from 1.4 to 20 K."
- **Location:** Sec. V, p. 6
- **Type:** method
- **Tier:** 2: the electron signal at 16 to 20 K is below 1 µV against a cross-talk of about 1.2 mV, so this is a precision claim
- **Headline:** no (a method claim; the headline findings that lean on it are D-01 and D-02, which list it under Depends on)
- **Evidence offered in the paper:** asserted for this sample (Fig. 3 concerns a different sample, thickness and temperature)
- **Depends on:** B-03
- **Checklist items:** P-5, P-8, P-9, P-10, P-25

### B-06
- **Text (verbatim):** "such measurements do not provide any evidence that annealing improves morphology of the solid neon surface"
- **Location:** Sec. IV, p. 5
- **Type:** interpretation
- **Tier:** 1, a limitation stated by the paper
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (no morphological probe)
- **Checklist items:** P-28

## Group C: Response of electrons on solid neon

### C-01
- **Text (verbatim):** "an observed complex response of the electron system on solid neon significantly deviates from the model"
- **Location:** Sec. V, p. 6, Fig. 4 and inset
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 and its inset (lumped-element prediction with C = 0.42 pF)
- **Depends on:** C-05
- **Checklist items:** P-17, P-18, P-23

### C-02
- **Text (verbatim):** "cannot be satisfactorily described by conventional models"
- **Location:** Abstract; Sec. I, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no. The Phase 0 list marked it as a candidate. Only the lumped-element model is compared with the data (C-01); the Discussion (p. 8) says "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models", so the body itself carries the narrower point and the conclusions do not rest on the wider wording.
- **Evidence offered in the paper:** Fig. 4 inset (lumped model only)
- **References cited for it:** [17], [18], [19], [20]
- **Depends on:** C-01
- **Checklist items:** P-7, P-23

### C-03
- **Text (verbatim):** "Three different annealed samples of comparable thickness have been investigated and showed similar results."
- **Location:** Sec. V, p. 6, Fig. 4
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (open circles, open squares, filled triangles); ns and mu for the other two samples given in the text, p. 7
- **Checklist items:** P-15, P-18, P-19

### C-04
- **Text (verbatim):** "The expected electron density from the electric field screening is estimated to be ns = 2.7 × 1012 m−2 ."
- **Location:** Sec. V, p. 6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2) with d = 0.78 mm, eps = 1.244, V = 32 V
- **Checklist items:** P-16

### C-05
- **Text (verbatim):** "we estimate it using the earlier result for C = 0.214 pF for electrons on superfluid helium by taking into account the ratio between the dielectric constants of solid neon and liquid helium of about 1.18"
- **Location:** Sec. V, pp. 5 to 6
- **Type:** model
- **Tier:** 2
- **Headline:** no (a foundation for the headline quantities)
- **Evidence offered in the paper:** asserted by scaling; no independent determination of the electron-pool extent or C for neon
- **Depends on:** A-05
- **Checklist items:** P-4, P-10, P-26

## Group D: Resistance extraction, vapor scattering, density and mobility

### D-01
- **Text (verbatim):** "we managed to extract the resistance of the electron system from its in-phase response"
- **Location:** Abstract; Sec. V, p. 6, Eq. (5), Fig. 5
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (5); validation on helium only (Fig. 2c); for neon, R(T) in Fig. 5
- **Depends on:** A-05, B-05, C-01, C-05
- **Checklist items:** P-8, P-12, P-23, P-24

### D-02
- **Text (verbatim):** "In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism"
- **Location:** Abstract; Sec. V, p. 6, Fig. 5 and inset
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 (main and inset); Eqs. (6), (7)
- **References cited for it:** [14], [25], [29], [30]
- **Depends on:** D-01, B-05, D-09, D-10
- **Checklist items:** P-7, P-10, P-21, P-22, P-27

### D-03
- **Text (verbatim):** "From the linear fit to Eq. (7) shown by the solid line we determine Rs = 1.18 MΩ and ns /γ = 5.6 × 1010 m−2 ."
- **Location:** Sec. V, p. 6, Fig. 5 inset
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 inset; no uncertainty and no fit range given
- **Depends on:** D-01, D-02
- **Checklist items:** P-3, P-16, P-21

### D-04
- **Text (verbatim):** "we find the electron mobility corresponding to the resistance RS to be µ = γ /(ens RS ) = 94 m2 /Vs"
- **Location:** Abstract ("high electron mobility"); Sec. V, p. 7
- **Type:** quantity
- **Tier:** 3: ten times the earlier values on solid noble-gas substrates, and an order of magnitude above what the authors' own method gives with the screening density
- **Headline:** yes
- **Evidence offered in the paper:** Rs = 1.18 MΩ, ns/gamma = 5.6e10 m^-2, gamma = 0.29 (Fig. 5); two other samples: 41 and 48 m²/Vs
- **Depends on:** C-05, D-01, D-03, D-06, D-09
- **Checklist items:** P-4, P-11, P-12, P-14

### D-05
- **Text (verbatim):** "This mobility is significantly larger than previously reported."
- **Location:** Sec. V, p. 7; Abstract; Sec. VI, p. 8
- **Type:** comparison
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** comparison with "did not exceed 10 m²/Vs" from [7, 14, 21, 22, 37] (p. 8)
- **References cited for it:** [7], [14], [21], [22], [37]
- **Depends on:** D-04, F-01
- **Checklist items:** P-11, P-14

### D-06
- **Text (verbatim):** "Surprisingly, this is significantly lower (more than two orders of magnitude) than the density expected from the electric field screening."
- **Location:** Abstract ("two orders of magnitude lower density than expected"); Sec. V, p. 6; Sec. VI, p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** ns/gamma = 5.6e10 m^-2 with gamma = 0.29 gives ns = 1.6e10 m^-2 (other samples 2.2e10 and 2.4e10) against 2.7e12 m^-2 from screening
- **Depends on:** C-04, C-05, D-01, D-03, D-09, D-10
- **Checklist items:** P-4, P-12, P-16, P-26, P-27

### D-07
- **Text (verbatim):** "At temperatures below about 10 K, the resistance is only weakly dependent on T , which indicates the scattering of electrons by the surface roughness"
- **Location:** Sec. V, p. 7, Fig. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 plateau at about 1.15 MΩ; [7, 14, 22]
- **References cited for it:** [7], [14], [22]
- **Depends on:** D-01, C-05
- **Checklist items:** P-7, P-12

### D-08
- **Text (verbatim):** "This points out a temperature-dependent contribution to the scattering of electrons by surface roughness."
- **Location:** Abstract ("consistent with temperature-dependent scattering by surface roughness"); Sec. V, p. 7, Fig. 5; Sec. VI, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** departure of the data from the dashed curve of Eq. (7) between 10 and 16 K in Fig. 5; theory of [23] (Eq. 8)
- **References cited for it:** [23], [34]
- **Depends on:** D-01, D-02
- **Checklist items:** P-7, P-10

### D-09
- **Text (verbatim):** "A = 4π a2s = 1.815 × 10−20 m2 is the cross-section of electron scattering by the neon atom (as = 0.38 Å is the scattering length [29])"
- **Location:** Sec. V, p. 6
- **Type:** citation
- **Tier:** 2: ns/gamma and the derived mobility scale as A/b
- **Headline:** no
- **Evidence offered in the paper:** a citation to [29] only; b = 1.9 nm given without a source
- **References cited for it:** [29]
- **Checklist items:** P-4, P-27

### D-10
- **Text (verbatim):** "the sublimation vapor pressure of neon P (in bar) can be calculated from the Antoine equation"
- **Location:** Sec. V, p. 6, Eq. (6)
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Antoine coefficients A = 3.7564, B = 95.599 K, C = -1.503 K from [30]; no range given
- **References cited for it:** [30]
- **Checklist items:** P-4, P-27

### D-11
- **Text (verbatim):** "the observed relationship between R and µ −1 is almost linear, allowing its slope to be reliably determined"
- **Location:** Sec. V, p. 6, Fig. 5 inset
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 inset; contrast with Sec. VI (p. 8): "A possible temperature-dependent contribution due to the surface scattering can not be excluded even at high temperatures up to 20 K"
- **Depends on:** D-02, D-08
- **Checklist items:** P-3, P-10, P-21, P-22

## Group E: Interpretation and significance

### E-01
- **Text (verbatim):** "This implies the formation of a localized charge inside the bulk solid neon due to incident electrons penetrating the surface barrier."
- **Location:** Sec. I, p. 2 (hedged to "A possible reason" in Sec. VI, p. 7)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** inference from the low density of D-06; no test
- **Depends on:** D-06
- **Checklist items:** P-7, P-29

### E-02
- **Text (verbatim):** "These results suggest surface electrons as a suitable probe for studying the morphology of the neon surface"
- **Location:** Abstract; Sec. VI, p. 8
- **Type:** significance
- **Tier:** 2
- **Headline:** no. The Phase 0 list marked it as a candidate. The abstract itself adds "but call for a better understanding of the experimental method", Sec. IV says the measurements give no evidence on morphology, and Sec. VI says other methods "are desirable towards demonstrating" the probe, so the paper states the limitation; no measured result depends on this sentence.
- **Evidence offered in the paper:** Fig. 5, Sec. VI; no independent morphology measurement
- **Depends on:** D-08, B-06
- **Checklist items:** P-7, P-12, P-13, P-28

### E-03
- **Text (verbatim):** "Electrons on solid neon are emerging as a promising platform for quantum information processing"
- **Location:** Sec. I, p. 1
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [1] to [3]
- **References cited for it:** [1], [2], [3]
- **Checklist items:** P-13

## Group F: Claims imported from the literature

### F-01
- **Text (verbatim):** "the electron mobility below 10 m2 /Vs was found for surface electrons on solid samples prepared from the liquid phase by cooling it below the triple point temperature"
- **Location:** Sec. I, p. 1; Sec. VI, p. 8
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [7, 14, 21, 22] (and [37] on p. 8)
- **References cited for it:** [7], [14], [21], [22], [37]
- **Checklist items:** P-14

### F-02
- **Text (verbatim):** "with a binding energy of about 17 meV, such electrons reside in an exceptionally clean environment"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [4], [5]
- **References cited for it:** [4], [5]
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "even at temperature far below the triple point, drastic structural changes of the noble-gas films"
- **Location:** Sec. VI, pp. 7 to 8
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations [10, 35, 36]
- **References cited for it:** [10], [35], [36]
- **Checklist items:** P-28

### F-04
- **Text (verbatim):** "it could be significantly enhanced by subsequent annealing of solid samples"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation [24] (solid hydrogen)
- **References cited for it:** [24]
- **Checklist items:** P-28

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We study the dc transport of electrons bound to the surface of solid neon…" | A-02, A-05, C-01 |
| Abstract 2: "First, we find that the capacitive cross-talk…" | B-01, B-02, B-03, B-04, B-06 |
| Abstract 3: "Second, we find that, even for the annealed samples…" | C-01, C-02, C-03 |
| Abstract 4: "Despite this, we managed to extract the resistance…" | D-01, D-03, B-05 |
| Abstract 5: "In a high-temperature range between 16 and 20 K…" | D-02, D-07, D-08, D-09, D-10, D-11 |
| Abstract 6: "Our analysis indicates a high electron mobility…" | D-04, D-05, D-06, C-04, C-05, E-01 |
| Abstract 7: "These results suggest surface electrons as a suitable probe…" | E-02 |
| Conclusion 1 (Sec. VI): "This work presents an experimental study of the electric dc transport…" | B-01, D-02 |
| Conclusion 2: "One of the important results of this work is a surprisingly low density…" | D-06, E-01 |
| Conclusion 3: "Another interesting finding is deviation of the electron resistance…" | D-08 |
| Conclusion 4: "The estimated value of the electron mobility at low temperatures is rather high." | D-04, D-05, F-01 |
| Conclusion 5: "We note that our analysis is based on the comparison of the experimental data…" | D-11, D-09, D-10 |
| Conclusion 6: "Thus, a complete theory of scattering by surface roughness requires…" and the closing paragraph | F-03, E-02, C-02 |
| Introduction: "Electrons on solid neon are emerging as a promising platform…", binding energy, mobility history, annealing on hydrogen | E-03, F-02, F-01, F-04 |
| Sec. II and III (helium benchmark and setup) | A-01 to A-05 |

## Reading list for Phase 4

High priority in Phase 1: [14], [7], [29], [30], [25]. Added because the main outside support for a headline claim or a tier-3 claim: [1] (support for F-01 and F-02, secondary), [10] and [35], [36] (F-03; [10] is the only one reachable). Reachable and opened in this run: [1] (full text), [10] (full text), [12] (full text, used for context). Not reachable (publisher hosts refused by the network policy, no open copy found): [7], [14], [25], [29], [30]; their Phase 4 files record access "none" or "metadata".
