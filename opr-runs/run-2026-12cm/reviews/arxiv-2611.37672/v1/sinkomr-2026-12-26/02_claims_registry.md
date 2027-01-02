# Claims registry

## Group A: Set-up, data and processing

### A-01
- **Text (verbatim):** "Spatiotemporal imaging was performed in a confocal microscope setup (MicroTime 200, PicoQuant) using with a time correlated single photon detector, were the excitation and detection are spatially decoupled via a galvo scanner."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, standard instrument
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1a-d shows the resulting images
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### A-02
- **Text (verbatim):** "The data are smoothed with first-order locally estimated scatterplot smoothing (LOESS) and subsequently binned for quasi distant point spacing on a logarithmic scale for improved visualization; the raw data are available in the data repository."
- **Location:** Fig. 2 caption
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** no repository named
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-8, P-9

### A-03
- **Text (verbatim):** "the excitation-corrected standard deviation is a model independent analysis of the distribution and remains valid even when the spatial profile deviates from a Gaussian shape during the diffusion process."
- **Location:** p. 3, Eq. (1)
- **Type:** method
- **Tier:** 1, textbook property of second moments
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1); Figs. 2b, 3b
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-8

## Group B: Bright-zone kinetics and spectra

### B-01
- **Text (verbatim):** "The key result of this work is that the exciton diffusion is highly anisotropic with the crystallographic a-axis as the axis toward which, the exciton transfer is faster and reaching further."
- **Location:** p. 2, Introduction
- **Type:** observation
- **Tier:** 1, agrees with established rubrene transport
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1b-d, 2b, 3b
- **References cited for it:** [13]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-02
- **Text (verbatim):** "During the first ∼ 10 nanoseconds after excitation, the photoluminescence kinetics are described by a mono-exponential decay with a characteristic lifetime of ∼ 3.5 ns; this holds for both directions with very similar time constants."
- **Location:** p. 3; abstract; Fig. 2a
- **Type:** quantity
- **Tier:** 1, ns geminate decay is known
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a; Fig. 4a
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-16

### B-03
- **Text (verbatim):** "zones (bright regions in Figure 1e) where the emission spectra are dominated by the band at 650 nm (as shown in Figure 2d)"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, direct spectrum
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1e, 2d
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-04
- **Text (verbatim):** "For delay times after 100 ns the exciton dynamics becomes very anisotropic (Figure 2a) and the kinetics are well described by the random-walk recombination model"
- **Location:** p. 4, Fig. 2a
- **Type:** observation
- **Tier:** 1, established model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, Eq. (3)
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-19

### B-05
- **Text (verbatim):** "values for T0 γ of (0.90 ± 0.01) µs−1 are obtained for various samples along the a-axis and of (3.10 ± 0.05) µs−1 along the c-axis."
- **Location:** p. 4, Fig. 2a
- **Type:** quantity
- **Tier:** 2, fit result underlying an interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **References cited for it:** [30]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-16

### B-06
- **Text (verbatim):** "the different values obtained for T0 γ at longer (t> 0.1µs) are likely due to the directional dependent annihilation processes, in accordance to the different exciton densities observed in Figure 2a."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism for a fit difference
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-07
- **Text (verbatim):** "The extracted fitting constants appear largely robust; therefore, we did not apply a dedicated adaptation of the differential equations"
- **Location:** p. 4
- **Type:** method
- **Tier:** 1, robustness check
- **Headline:** no
- **Evidence offered in the paper:** comparison described, not shown
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group C: Diffusion quantification

### C-01
- **Text (verbatim):** "Interestingly, the diffusion distance L = σ reaches during this time interval of ∼ 10 ns a magnitude of ∼ 0.5 µm simultaneously along both axes, as shown in Figure 2b."
- **Location:** p. 3, Fig. 2b
- **Type:** quantity
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-02
- **Text (verbatim):** "Fitting this equation to the diffusion for the first 10 ns, the early time diffusion coefficient DT T is obtained as ∼ (2.1 ± 0.1) ×10−1 cm2 s−1 along a-axis and ∼ (3.3 ± 0.08) ×10−1 cm2 s−1 along c-axis."
- **Location:** p. 3, Fig. 2b
- **Type:** quantity
- **Tier:** 2, new values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, Eq. (2)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-21

### C-03
- **Text (verbatim):** "the diffusion distance along the a-axis continues to increase and is well described by the Fickian diffusion model introduced above, yielding diffusion coefficients in the range of D=(3.5 ± 0.01)×10−3 cm2 s−1 along the a-axis."
- **Location:** p. 4, Fig. 2b; Sec. IV
- **Type:** quantity
- **Tier:** 2, headline transport value
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b, Eq. (2)
- **References cited for it:** [29]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-21, P-22

### C-04
- **Text (verbatim):** "the diffusion in the non-geminate regime is strongly anisotropic, with diffusion coefficients differing by orders of magnitude, depending on the crystallographic direction."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, headline magnitude
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2b, 3b
- **Depends on:** C-03, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-15

### C-05
- **Text (verbatim):** "A triplet diffusion constant of 3.5 ×10−3 cm2 s−1 is reported for the fast axis [17, 31] of rubrene, which matches the value extracted in the present work."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 1, literature agreement
- **Headline:** no
- **Evidence offered in the paper:** cited values
- **References cited for it:** [17], [31]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "Alternatively, triplet exciton hopping times of 3 ps, 250 ps, and 2.6 µs along the three axes in rubrene, as reported in [5, 32], can be transformed to diffusion constants"
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1, imported inputs
- **Headline:** no
- **Evidence offered in the paper:** [5], [32]
- **References cited for it:** [5], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-07
- **Text (verbatim):** "A diffusion length LT T = √Dτ of ≈ 118 nm is obtained."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** D = 2.6e-1, tau = 3.5 ns
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group D: Dark zones

### D-01
- **Text (verbatim):** "no initial mono-exponential decay is observed, due to the ultrafast decay of the initially excited singlet state"
- **Location:** p. 5, Fig. 3a
- **Type:** observation
- **Tier:** 1, direct plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **References cited for it:** [10, 23]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-02
- **Text (verbatim):** "This is indicative of continuous time random walk based on Montroll-Weiss [35, 36]."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 3, new mechanism: dispersive transport with beta = 0.45
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a: exponents -0.5 and -1.5 summing to -2
- **References cited for it:** [35]-[39]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-18

### D-03
- **Text (verbatim):** "In this sector with dominant 564 nm and 600 nm emission the singlet-like diffusion is almost fully suppressed"
- **Location:** p. 5, Fig. 3b
- **Type:** observation
- **Tier:** 2, contrast between sectors
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### D-04
- **Text (verbatim):** "diffusion remains extremely weak along the c-axis with a diffusion constant of D=(0.67 ± 0.002)×10−3 cm2 s−1"
- **Location:** p. 5, Fig. 3b
- **Type:** quantity
- **Tier:** 1, fit value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-15, P-16

### D-05
- **Text (verbatim):** "Both types of zones experience identical long-time triplet exciton diffusion suggesting that despite their distinct initial dynamics, triplet exciton diffusion results in the same population of mobile triplet excitons"
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 2, links the two zones
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2b, 3b
- **Depends on:** C-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### D-06
- **Text (verbatim):** "This is consistent with our previously reported values [10], indicating that the parameter T0 γ is smaller in the zone with dominant 564 nm and 600 nm bands, compared to zones with 650 nm bands."
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 1, self-consistency
- **Headline:** no
- **Evidence offered in the paper:** [10]
- **References cited for it:** [10]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group E: Interpretation of the 650 nm band and early transport

### E-01
- **Text (verbatim):** "We show that the geminate recombination is associated with the lifetime of 3.5 ns and the dominant emission band centred at 650 nm."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, assigns emission to the triplet pair
- **Headline:** yes
- **Evidence offered in the paper:** co-occurrence in bright zones, Figs. 2a, 2d
- **References cited for it:** [5, 40]
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-24

### E-02
- **Text (verbatim):** "Regions dominated by the 650 nm band exhibit excitons with an isotropic and high mobility with a diffusion constant of D∼ 2.5 × 10−1 cm2 s−1 along both a- and c-axis)"
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 3, fast isotropic transport far above film values
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b early part
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-20, P-21

### E-03
- **Text (verbatim):** "This entangled triplet pair behaves like a singlet species, which can diffuse via hops mediated by a mechanism similar to Förster energy transfer."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 3, new transport mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### E-04
- **Text (verbatim):** "This might be related that the linear thermal expansion coefficient is about four times larger along c, i.e., very little temperature differences due to laser illumination will considerably alter the orbital overlap."
- **Location:** pp. 4-5
- **Type:** interpretation
- **Tier:** 2, explains a four-order gap
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-05
- **Text (verbatim):** "These results introduce the 650 nm band as a fingerprint of geminate triplet-pair recombination"
- **Location:** Sec. IV; abstract
- **Type:** significance
- **Tier:** 3, proposes a spectroscopic marker
- **Headline:** yes
- **Evidence offered in the paper:** as E-01
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

## Group F: Quantum beats

### F-01
- **Text (verbatim):** "Occasionally, we observe quantum beats, without external magnetic fields."
- **Location:** p. 6, Fig. 4; Sec. IV
- **Type:** observation
- **Tier:** 3, zero-field beats in rubrene not previously shown here
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a-c, one trace
- **References cited for it:** [41, 42]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-19, P-23

### F-02
- **Text (verbatim):** "Predicted fundamental beating frequencies for rubrene are 0.48 GHz without Zeeman splitting and 0.6 GHz with external magnetic field [41, 42]."
- **Location:** p. 6
- **Type:** citation
- **Tier:** 1, imported numbers
- **Headline:** no
- **Evidence offered in the paper:** [41], [42]
- **References cited for it:** [41], [42]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-03
- **Text (verbatim):** "This is compatible with Monte-Carlo simulations [42]."
- **Location:** p. 6
- **Type:** citation
- **Tier:** 2, sole theory support for zero-field beats
- **Headline:** no
- **Evidence offered in the paper:** [42]
- **References cited for it:** [42]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-04
- **Text (verbatim):** "Quantum beating in areas nearby but outside laser excitation is observable, suggesting diffusion is key to preserve decent coherence."
- **Location:** Sec. IV; abstract
- **Type:** interpretation
- **Tier:** 3, mechanism for observability
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, no on-spot comparison shown
- **References cited for it:** [42]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Exciton diffusion in organic semiconductors" | background, no claim |
| Abstract 2: "Here, we investigate spatial" | A-01 |
| Abstract 3: "We determine the diffusion" | C-02, C-03, D-04 |
| Abstract 4: "We show that the geminate" | E-01, B-02 |
| Abstract 5: "Moreover, the diffusion" | B-01, C-04 |
| Abstract 6: "Finally, the 650 nm band" | E-05 |
| Abstract 7: "Diffusion is also supportive" | F-01, F-04 |
| Conclusion 1: "Real-space singlet and triplet" | B-03 |
| Conclusion 2: "Regions dominated by the 650" | E-02, B-02 |
| Conclusion 3: "In contrast, regions dominated" | D-03 |
| Conclusion 4: "At later times, a long range" | C-03, B-01 |
| Conclusion 5: "These results introduce" | E-05 |
| Conclusion 6: "Quantum beating in areas" | F-04 |

## Reading list

[10], [32], [40], [42] (high); [41], [5], [13], [17], [31], [21], [22] (medium, support for verdicts); plus C-010 (brought in by the review).
