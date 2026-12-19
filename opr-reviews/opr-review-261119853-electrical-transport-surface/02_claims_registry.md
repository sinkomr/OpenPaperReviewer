# Phase 2: Claims registry

43 claims in six groups. Quotations are verbatim from the PDF; mathematical notation is transcribed in plain text (for example 10^12 for a superscript).

## Group A: Method and helium benchmark

### A-01
- **Text (verbatim):** "The value of Cc = 1.932 pF was measured directly at 1.2 K for an empty cell using a capacitance bridge. From this value, the capacitive load presented by the cable was determined to be C0 = 164.674 pF from the measured cross-talk signal."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, standard calibration of a capacitive setup
- **Headline:** no
- **Evidence offered in the paper:** asserted; procedure described in one sentence
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-02
- **Text (verbatim):** "The density of surface electrons estimated from the electric-field screening is ns = ε0εV/(ed) = 1.4 × 10^12 m^-2"
- **Location:** Sec. III, p. 3
- **Type:** quantity
- **Tier:** 1, textbook screening estimate
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2 with V = 32 V, d = 1.3 mm, eps = 1.056
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "The agreement of the calculated response with the measured one is very good."
- **Location:** Sec. III, p. 3; Fig. 2(a)
- **Type:** comparison
- **Tier:** 1, standard Bessel-series description of electrons on helium
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) solid line vs circles
- **References cited for it:** [19], [26], [20]
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-32

### A-04
- **Text (verbatim):** "From a linear-dependence fit to the data (dashed line in Fig. 2(c)), we obtain the electron density ns = 1.2 × 10^12 m^-2, which is in good agreement with the earlier estimate from the electric-field screening."
- **Location:** Sec. III, p. 4; Fig. 2(b)
- **Type:** comparison
- **Tier:** 1, helium benchmark of an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) dashed line
- **References cited for it:** [25]
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-05
- **Text (verbatim):** "we can estimate the capacitance C between the surface charge and Corbino disk according to C = C0(V0/Vin) = 0.214 pF."
- **Location:** Sec. III, p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic from stated values
- **Headline:** no
- **Evidence offered in the paper:** V0 = 13 uV matched to Fig. 2(a)
- **References cited for it:** [17]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-06
- **Text (verbatim):** "Our experimental result for R is in good agreement with the expected linear relationship between R = γ/(ensµ) and µ^-1."
- **Location:** Sec. III, p. 4; Fig. 2(c)
- **Type:** observation
- **Tier:** 1, standard check on helium
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c) circles and solid line
- **References cited for it:** [25]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-07
- **Text (verbatim):** "Using ns = 1.2 × 10^12 m^-2 found earlier, we obtain γ ≈ 0.29."
- **Location:** Sec. III, p. 4
- **Type:** quantity
- **Tier:** 1, derived from a fit on an established system
- **Headline:** no
- **Evidence offered in the paper:** slope of Fig. 2(c)
- **Depends on:** A-04, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20

### A-08
- **Text (verbatim):** "the analysis based on the in-phase response of the electron system in our Sommer-Tanner setup can provide an adequate description of the dc transport of the surface electrons on liquid helium."
- **Location:** Sec. III, p. 4
- **Type:** method
- **Tier:** 1, validation on a well-understood system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b), 2(c)
- **References cited for it:** [16], [17]
- **Depends on:** A-04, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-32

### A-09
- **Text (verbatim):** "the relative variation of the density ρ in the range between 1.17 and 2.17 K is ∆ρ/ρ ≈ 6 × 10^-3, resulting in the capacitance variation not exceeding ∆Cc/Cc ≈ 10^-3 [27]."
- **Location:** Sec. IV, p. 4
- **Type:** citation
- **Tier:** 1, tabulated property of liquid helium
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [27]
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Cross-talk and annealing of solid neon

### B-01
- **Text (verbatim):** "An abrupt decrease in Cc is observed near the triple-point temperature Tt = 24.56 K, which corresponds to the neon crystallization."
- **Location:** Sec. IV, p. 5; Fig. 3(a)
- **Type:** observation
- **Tier:** 1, expected signature of freezing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-02
- **Text (verbatim):** "at higher temperatures, the measured capacitance differs for the cooling and warming of the sample, with lower values of Cc during the warming."
- **Location:** Sec. IV, p. 5; Fig. 3(a)
- **Type:** observation
- **Tier:** 1, direct reading of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-24

### B-03
- **Text (verbatim):** "From the observed behavior we conclude that, at sufficiently high temperatures, some structural changes occur in the bulk solid neon over time."
- **Location:** Sec. IV, pp. 4-5
- **Type:** interpretation
- **Tier:** 2, mechanistic interpretation of a capacitance change
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)-(b)
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-24

### B-04
- **Text (verbatim):** "After 18 hours of annealing, the capacitance decreases by about 1.5% and continues to decrease at a progressively slower rate."
- **Location:** Sec. IV, p. 5; Fig. 3(b)
- **Type:** observation
- **Tier:** 1, direct reading of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-05
- **Text (verbatim):** "From this observation we conclude that sufficiently long annealing at high temperature removes the thermal-history effect almost completely."
- **Location:** Sec. IV, p. 5; Fig. 3(c)
- **Type:** interpretation
- **Tier:** 2, new sample-preparation result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c) traces 1-3
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-24

### B-06
- **Text (verbatim):** "For such annealed samples, the measured capacitance Cc is found to vary by about ∆Cc/Cc ≈ 7 × 10^-3 in the temperature range from 1.4 to 20 K, which is in reasonable agreement with the corresponding variation of the density ρ of solid neon"
- **Location:** Sec. IV, p. 5
- **Type:** comparison
- **Tier:** 1, order-of-magnitude comparison with a material property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) (5-18 K only); [28]
- **References cited for it:** [28]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-07
- **Text (verbatim):** "the capacitive cross-talk for the thickness of solid samples on the order of a millimeter varies substantially with the temperature and is strongly affected by the sample annealing."
- **Location:** Abstract; Sec. IV; Fig. 3
- **Type:** observation
- **Tier:** 2, new characterization result for the method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a)-(c)
- **Depends on:** B-02, B-04, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-24, P-27

### B-08
- **Text (verbatim):** "In particular, such measurements do not provide any evidence that annealing improves morphology of the solid neon surface."
- **Location:** Sec. IV, p. 5
- **Type:** interpretation
- **Tier:** 1, statement of a limitation
- **Headline:** no
- **Evidence offered in the paper:** logical
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group C: Electron response on solid neon

### C-01
- **Text (verbatim):** "The expected electron density from the electric field screening is estimated to be ns = 2.7 × 10^12 m^-2."
- **Location:** Sec. V, p. 6
- **Type:** quantity
- **Tier:** 1, textbook screening estimate
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2 with d = 0.78 mm, eps = 1.244
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-02
- **Text (verbatim):** "As can be seen, the Argand plot of the measured response of electrons on solid neon significantly deviates from that of electrons on superfluid helium."
- **Location:** Sec. V, p. 6; Fig. 4
- **Type:** observation
- **Tier:** 1, direct comparison of two figures
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 vs Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "Three different annealed samples of comparable thickness have been investigated and showed similar results."
- **Location:** Sec. V, p. 6; Fig. 4
- **Type:** observation
- **Tier:** 2, reproducibility statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (three Argand plots)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-30

### C-04
- **Text (verbatim):** "This gives us an estimate C = 0.42 pF, which corresponds to V0 = VinG(C/C0) = 255 µV."
- **Location:** Sec. V, p. 6
- **Type:** model
- **Tier:** 1, arithmetic scaling from the helium value
- **Headline:** no
- **Evidence offered in the paper:** scaling of 0.214 pF by 1.18 and 1.67
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14

### C-05
- **Text (verbatim):** "Clearly, unlike for the electron-on-helium system, an observed complex response of the electron system on solid neon significantly deviates from the model."
- **Location:** Sec. V, p. 6; Fig. 4 inset
- **Type:** observation
- **Tier:** 2, comparison of data with the standard model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 inset
- **References cited for it:** [17]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-32

### C-06
- **Text (verbatim):** "the observed response of electrons differs significantly from that of the surface-bound electrons on liquid helium and cannot be satisfactorily described by conventional models."
- **Location:** Abstract; Sec. I; Sec. V
- **Type:** interpretation
- **Tier:** 2, statement that standard models fail for this system
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 inset (lumped model only)
- **References cited for it:** [17], [18], [19], [20]
- **Depends on:** C-02, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-32

## Group D: Resistance extraction and temperature dependence

### D-01
- **Text (verbatim):** "Despite this, we managed to extract the resistance of the electron system from its in-phase response"
- **Location:** Abstract; Sec. V, p. 6; Eq. 5
- **Type:** method
- **Tier:** 2, new use of a method outside its validated regime
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 5, Fig. 5; validated on helium in Fig. 2(c)
- **References cited for it:** [16], [17]
- **Depends on:** A-08, C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-27, P-32

### D-02
- **Text (verbatim):** "In the high-temperature range between 16 and 20 K, the resistance shows an exponential dependence on T"
- **Location:** Sec. V, p. 6; Fig. 5
- **Type:** observation
- **Tier:** 1, direct reading of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "In a high-temperature range between 16 and 20 K, the resistance behavior is found to agree very well with the vapor-atom scattering mechanism"
- **Location:** Abstract; Sec. V; Fig. 5
- **Type:** interpretation
- **Tier:** 2, identification of a scattering mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 dashed line and inset
- **References cited for it:** [25], [29], [30]
- **Depends on:** D-01, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14, P-22, P-25

### D-04
- **Text (verbatim):** "In the considered temperature range from 16 to 20 K, which corresponds to the vapor pressure varying from 1.5 to 39 mbar"
- **Location:** Sec. V, p. 6; Eq. 6
- **Type:** quantity
- **Tier:** 1, tabulated vapour pressure
- **Headline:** no
- **Evidence offered in the paper:** Eq. 6 with NIST coefficients
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-34

### D-05
- **Text (verbatim):** "A = 4πa_s^2 = 1.815 × 10^-20 m^2 is the cross-section of electron scattering by the neon atom (as = 0.38 Å is the scattering length [29])"
- **Location:** Sec. V, p. 6
- **Type:** citation
- **Tier:** 2, key input parameter taken from literature
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-34

### D-06
- **Text (verbatim):** "the observed relationship between R and µ^-1 is almost linear, allowing its slope to be reliably determined."
- **Location:** Sec. V, p. 6; Fig. 5 inset
- **Type:** observation
- **Tier:** 2, basis of the density and mobility values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 inset
- **Depends on:** D-01, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-25, P-26

### D-07
- **Text (verbatim):** "At temperatures below about 10 K, the resistance is only weakly dependent on T, which indicates the scattering of electrons by the surface roughness"
- **Location:** Sec. V, p. 7; Fig. 5
- **Type:** interpretation
- **Tier:** 2, assignment of the low-T plateau to a mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [7], [14], [22]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14

### D-08
- **Text (verbatim):** "at lower temperatures it is consistent with temperature-dependent scattering by surface roughness."
- **Location:** Abstract; Sec. V p. 7; Sec. VI
- **Type:** interpretation
- **Tier:** 2, mechanistic interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 (data vs dashed line 10-16 K)
- **References cited for it:** [23]
- **Depends on:** D-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### D-09
- **Text (verbatim):** "This result is not inconsistent with an increase of resistance for electrons on solid neon observed in our experiment above 10 K."
- **Location:** Sec. VI, p. 7
- **Type:** comparison
- **Tier:** 1, weak consistency statement with theory
- **Headline:** no
- **Evidence offered in the paper:** comparison with [23]
- **References cited for it:** [23]
- **Depends on:** D-08
- **Supplementary material:** not needed

## Group E: Density and mobility

### E-01
- **Text (verbatim):** "From the linear fit to Eq. (7) shown by the solid line we determine Rs = 1.18 MΩ and ns/γ = 5.6 × 10^10 m^-2."
- **Location:** Sec. V, p. 6; Fig. 5 inset
- **Type:** quantity
- **Tier:** 2, fit parameters that carry the headline numbers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 inset
- **References cited for it:** [14]
- **Depends on:** D-01, D-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18, P-26

### E-02
- **Text (verbatim):** "Using an earlier estimate for γ = 0.29, we estimate the electron density ns = 1.6 × 10^10 m^-2. Surprisingly, this is significantly lower (more than two orders of magnitude) than the density expected from the electric field screening."
- **Location:** Abstract; Sec. V, p. 6
- **Type:** quantity
- **Tier:** 3, departs from the standard screening assumption by >100x
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 inset fit; gamma from helium
- **References cited for it:** [25], [29]
- **Depends on:** A-07, C-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-9, P-18, P-20, P-33

### E-03
- **Text (verbatim):** "Two other solid samples that were investigated showed similarly low densities of 2.2 and 2.4 × 10^10 m^-2."
- **Location:** Sec. V, p. 7
- **Type:** quantity
- **Tier:** 2, replication of a surprising value
- **Headline:** no
- **Evidence offered in the paper:** asserted; no R(T) or fit shown
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-04
- **Text (verbatim):** "From the estimated value of ns/γ, we find the electron mobility corresponding to the resistance RS to be µ = γ/(ensRS) = 94 m^2/Vs. Two other solid samples that were investigated showed somewhat lower mobilities of 41 and 48 m^2/Vs."
- **Location:** Abstract; Sec. V, p. 7
- **Type:** quantity
- **Tier:** 3, several times above earlier values on solid substrates
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 inset fit
- **References cited for it:** [29]
- **Depends on:** E-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-14, P-18

### E-05
- **Text (verbatim):** "This mobility is significantly larger than previously reported."
- **Location:** Sec. V, p. 7; Sec. VI p. 8
- **Type:** comparison
- **Tier:** 3, claim to exceed prior benchmarks
- **Headline:** no
- **Evidence offered in the paper:** comparison with [7, 14, 21, 22, 37]
- **References cited for it:** [7], [14], [21], [22], [37]
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-31

### E-06
- **Text (verbatim):** "Note that if we used the value of ns estimated from the electric field screening, as usually assumed, we would obtain a value of µ due to scattering by the surface roughness to be about two orders of magnitude lower."
- **Location:** Sec. V, p. 7
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** arithmetic
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group F: Interpretation and significance

### F-01
- **Text (verbatim):** "This implies the formation of a localized charge inside the bulk solid neon due to incident electrons penetrating the surface barrier."
- **Location:** Sec. I, p. 2
- **Type:** interpretation
- **Tier:** 2, mechanism for the low density
- **Headline:** no
- **Evidence offered in the paper:** asserted; Sec. VI calls it 'a possible reason'
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "We also note that formation of localized electron charge through trapping by the surface roughness of solid neon cannot be excluded [6, 7]."
- **Location:** Sec. VI, p. 7
- **Type:** interpretation
- **Tier:** 1, statement of an open alternative
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [6], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-03
- **Text (verbatim):** "which penetrate through the surface barrier of about 0.7 eV."
- **Location:** Sec. VI, p. 7
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** asserted without citation
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "These results suggest surface electrons as a suitable probe for studying the morphology of the neon surface but call for a better understanding of the experimental method applicable to such systems."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claim of usefulness of a probe
- **Headline:** yes
- **Evidence offered in the paper:** Secs. V-VI
- **References cited for it:** [13]
- **Depends on:** D-08, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-10

### F-05
- **Text (verbatim):** "Thus, a correct estimate of the electron density is an important factor in characterization of the scattering mechanism."
- **Location:** Sec. V, p. 7
- **Type:** significance
- **Tier:** 1, follows from R proportional to 1/(ns mu)
- **Headline:** no
- **Evidence offered in the paper:** logical
- **Depends on:** E-06
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We study the dc transport of electrons..." | A-08, D-01 (setup statement) |
| Abstract 2: "First, we find that the capacitive cross-talk..." | B-07, B-02, B-04, B-05 |
| Abstract 3: "Second, we find that, even for the annealed samples..." | C-02, C-05, C-06 |
| Abstract 4: "Despite this, we managed to extract the resistance..." | D-01, D-02 |
| Abstract 5: "In a high-temperature range between 16 and 20 K..." | D-03, D-04, D-05, D-06, D-07, D-08 |
| Abstract 6: "Our analysis indicates a high electron mobility..." | E-01, E-02, E-03, E-04, E-05 |
| Abstract 7: "These results suggest surface electrons as a suitable probe..." | F-04 |
| Sec. I conclusion: "This implies the formation of a localized charge..." | F-01 |
| Sec. IV conclusion: "sufficiently long annealing ... removes the thermal-history effect almost completely" | B-05, B-06, B-03, B-08 |
| Sec. VI: "surprisingly low density of electrons..." / possible reasons | E-02, F-01, F-02, F-03 |
| Sec. VI: "deviation of the electron resistance from the model prediction ... 10 to 16 K" | D-08, D-09 |
| Sec. VI: "The estimated value of the electron mobility at low temperatures is rather high" | E-04, E-05 |
| Sec. III summary: "the analysis based on the in-phase response ... adequate" | A-08 |

## Reading list for Phase 4

- [29] Ebner and Punyanitya (source of the scattering length that sets the vapour cross section; main outside support for D-05 and hence E-01, E-02, E-04).
- [30] NIST WebBook neon (Antoine coefficients; D-04, D-03).
- [25] Saitoh (vapour-scattering mobility formula; D-03, A-04).
- [14] Kajita (Matthiessen decomposition used for Eq. 7; prior mobility benchmark for E-05).
- Added: independent sources on the electron-neon scattering length, because the D-05 verdict rests on them (Fedus 2014; O'Malley 1963).

## Status note after Phase 2

43 claims: A 9, B 8, C 6, D 9, E 6, F 5. Cards: all seven core cards plus T-TRANSPORT, T-CRYOGENICS-THERMOMETRY, T-MODEL-FITTING, T-LOW-NOISE-ELECTRONICS, T-SAMPLE-ENVIRONMENT, T-REPRODUCIBILITY-ACROSS-SAMPLES. No supplementary material is referred to or missing.
