# Phase 2: Claims registry

## Group A: Sample and measurements

### A-01
- **Text (verbatim):** "Here, we study the transition in a 30-nm-thick sputter-grown Bi2Sr2CaCu2O8+δ (BSCCO) film through electrical-transport and ac-susceptibility measurements."
- **Location:** Abstract; Sec. II
- **Type:** method
- **Tier:** 1, routine film and measurements
- **Headline:** no
- **Evidence offered in the paper:** Sec. II, Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-7

### A-02
- **Text (verbatim):** "the reliability of the setup was independently verified using an approximately 25-nm-thick sputter-grown NbTiN reference film."
- **Location:** Sec. II; Fig. S1
- **Type:** method
- **Tier:** 1, routine reference measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **References cited for it:** [31]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3

## Group B: Gaussian Tc-distribution analysis

### B-01
- **Text (verbatim):** "The model reproduces the measured transition closely, yielding χ2red = 1.034 and R2 = 0.99972."
- **Location:** Sec. IV A, Fig. 3a
- **Type:** model
- **Tier:** 1, routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### B-02
- **Text (verbatim):** "The extracted parameters are Tc0 = 84.44 ± 0.01 K, σ = 4.62 ± 0.01 K, and Rn = 21.76 Ω."
- **Location:** Sec. IV A
- **Type:** quantity
- **Tier:** 1, fit values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-03
- **Text (verbatim):** "Its finite width indicates a distribution of local transition temperatures that accounts for the broadening of the measured R(T) transition within the present model."
- **Location:** Sec. IV A, Fig. 3b
- **Type:** model
- **Tier:** 1, statement within the model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "It increases gradually from nearly zero to unity over approximately 92–70 K, reflecting the progressive development of superconductivity across regions with different local Tc values."
- **Location:** Sec. IV A, Fig. 3c
- **Type:** interpretation
- **Tier:** 2, reads a volume fraction from resistance alone
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 2–5, Fig. 3c
- **References cited for it:** [22]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-05
- **Text (verbatim):** "The fitted value σ = 4.62 K therefore gives ∆T90–10 ≈ 11.8 K, in agreement with the width determined directly from the experimental R(T) data."
- **Location:** Sec. IV A
- **Type:** comparison
- **Tier:** 1, arithmetic check against data
- **Headline:** no
- **Evidence offered in the paper:** Appendix A, Fig. 3a
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-06
- **Text (verbatim):** "The derivative exhibits a single, approximately symmetric peak centered near Tc0."
- **Location:** Sec. IV A, Fig. 3a inset
- **Type:** observation
- **Tier:** 1, processed derivative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a inset
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### B-07
- **Text (verbatim):** "Overall, the agreement between the R(T) fit and the derivative analysis supports the internal consistency of the Gaussian Tc-distribution model."
- **Location:** Sec. IV A
- **Type:** interpretation
- **Tier:** 1, self-consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** B-01, B-06
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "two possible solutions are obtained: p = 0.1285 on the underdoped side and p = 0.1915 on the overdoped side"
- **Location:** Sec. IV A, Fig. 4
- **Type:** quantity
- **Tier:** 1, standard empirical relation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [43]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-09
- **Text (verbatim):** "At p ≈ 0.1285, the fitted width σTc = 4.62 K corresponds to σp ≈ 0.010."
- **Location:** Sec. IV A
- **Type:** quantity
- **Tier:** 1, error propagation
- **Headline:** no
- **Evidence offered in the paper:** arithmetic in text
- **Depends on:** B-08
- **Supplementary material:** not needed

### B-10
- **Text (verbatim):** "This estimate corresponds to a length scale of only a few in-plane lattice spacings and is compatible with disorder associated with oxygen dopants and structural variations in the BiO layers"
- **Location:** Sec. IV A
- **Type:** interpretation
- **Tier:** 2, microscopic length from a macroscopic width
- **Headline:** no
- **Evidence offered in the paper:** estimate in text
- **References cited for it:** [45], [1], [44]
- **Depends on:** B-09
- **Supplementary material:** not needed

## Group C: Ambegaokar–Halperin analysis

### C-01
- **Text (verbatim):** "The model captures the principal features of the transition, yielding Tc = 92 K, RN = 22 Ω, and Ic0 = 5.5×10−5 A."
- **Location:** Sec. IV B, Fig. 5
- **Type:** model
- **Tier:** 1, routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-02
- **Text (verbatim):** "It is therefore interpreted as an effective mean-field or local-pairing scale rather than the temperature at which global zero resistance is established."
- **Location:** Sec. IV B
- **Type:** interpretation
- **Tier:** 2, assigns a pairing onset to a fit parameter
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [43]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "At 90 K, this gives Ic ≈ 1.20 × 10−6 A and EJ ≈ 3.94 × 10−22 J."
- **Location:** Sec. IV B
- **Type:** quantity
- **Tier:** 1, arithmetic from fit values
- **Headline:** no
- **Evidence offered in the paper:** fit parameters
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "giving an effective activation energy ∆U = 2.71×10−21 J."
- **Location:** Sec. IV B, Fig. 5a inset
- **Type:** quantity
- **Tier:** 1, slope of plotted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a inset
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

### C-05
- **Text (verbatim):** "This agreement provides a useful consistency check between the two analyses and supports thermally activated phase dynamics as an important contribution to the measured dissipation."
- **Location:** Sec. IV B
- **Type:** comparison
- **Tier:** 2, offered as independent support for the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a inset, text
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-06
- **Text (verbatim):** "At lower temperatures, the model predicts a continued decrease in resistance, whereas the measured signal approaches a finite floor."
- **Location:** Sec. IV B, Fig. 5b
- **Type:** observation
- **Tier:** 1, visible in data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed

## Group D: Susceptibility and connectivity

### D-01
- **Text (verbatim):** "The raw signal exhibits a gradual diamagnetic transition over a broad temperature interval"
- **Location:** Sec. IV C, Fig. 6a
- **Type:** observation
- **Tier:** 1, direct data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "These values indicate that effective magnetic connectivity develops well below the mean transition temperature Tc0 = 84.44 K obtained from the transport analysis."
- **Location:** Sec. IV C
- **Type:** interpretation
- **Tier:** 2, identifies a fit midpoint with phase connectivity
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b, TJ = 65.32 K, ΔJ = 6.08 K
- **References cited for it:** [42]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

### D-03
- **Text (verbatim):** "The agreement between the derivative peak and TJ supports the consistency of the phenomenological connectivity description."
- **Location:** Sec. IV C
- **Type:** comparison
- **Tier:** 1, check of fit against the fitted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a inset
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-04
- **Text (verbatim):** "Taking λ0 ≈ 400 nm, consistent with reported values for thin, disordered BSCCO films [46, 47]"
- **Location:** Sec. IV C
- **Type:** citation
- **Tier:** 1, imported value
- **Headline:** no
- **Evidence offered in the paper:** none beyond citation
- **References cited for it:** [46], [47]
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "The fit yields x0 = 0.0337. Taking λ0 ≈ 400 nm, consistent with reported values for thin, disordered BSCCO films [46, 47], gives a = x0λ0 ≈ 13.5 nm."
- **Location:** Sec. IV C
- **Type:** quantity
- **Tier:** 2, length from arbitrary-unit data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **References cited for it:** [46], [47]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-06
- **Text (verbatim):** "Within this interval, the data are well represented empirically by χ(T) = χLT,0 +AT 3"
- **Location:** Sec. IV C, Fig. 6b inset
- **Type:** observation
- **Tier:** 1, empirical fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b inset
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "In this temperature range, both Cs(T) and J(T) are nearly saturated within the model"
- **Location:** Sec. IV C
- **Type:** model
- **Tier:** 1, property of the fitted functions
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** D-02
- **Supplementary material:** not needed

## Group E: Combined interpretation and significance

### E-01
- **Text (verbatim):** "we extend the Choy–Stoneham susceptibility model by introducing the superconducting fraction extracted from transport and a temperature-dependent connectivity factor"
- **Location:** Abstract; Sec. III C
- **Type:** method
- **Tier:** 1, description of the model built
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 8–9
- **References cited for it:** [42]
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "Incorporating the transport-derived superconducting fraction into the modified Choy–Stoneham model, together with the connectivity factor J(T), quantitatively relates the resistive and magnetic transitions."
- **Location:** Sec. V, conclusion
- **Type:** model
- **Tier:** 2, central new result
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 8–10, Fig. 6b
- **References cited for it:** [42]
- **Depends on:** B-04, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "This analysis provides a common framework for relating spatial inhomogeneity, dissipative phase dynamics, and magnetic screening in inhomogeneous superconducting films."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claimed framework
- **Headline:** yes
- **Evidence offered in the paper:** Secs. IV–V
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-04
- **Text (verbatim):** "The results identify separate temperature regimes corresponding to the onset of local superconductivity, expansion of the superconducting fraction, development of magnetic screening, and establishment of global phase coherence."
- **Location:** Abstract; Fig. 7
- **Type:** interpretation
- **Tier:** 2, assigns physical regimes to fit temperatures
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** B-04, C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### E-05
- **Text (verbatim):** "The transition therefore proceeds progressively, from locally superconducting regions to a connected, phase-coherent state."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, mechanism of the broadened transition
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 6, 7
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-06
- **Text (verbatim):** "the broadened superconducting transition of the 30-nm-thick BSCCO film is consistently described by the combined effects of spatially varying local transition temperatures and thermally activated phase dynamics."
- **Location:** Sec. V, conclusion
- **Type:** interpretation
- **Tier:** 2, apportions broadening between two mechanisms
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 5
- **References cited for it:** [23]
- **Depends on:** B-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-07
- **Text (verbatim):** "These reference analyses support the internal consistency and broader applicability of the framework"
- **Location:** Supplement C
- **Type:** significance
- **Tier:** 2, claimed validation on other materials
- **Headline:** no
- **Evidence offered in the paper:** Figs. S1, S2, Table S-I
- **References cited for it:** [27], [53]
- **Depends on:** E-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3

### E-08
- **Text (verbatim):** "Its normalized width, σTc /Tc0 = 5.47%, also lies within the range obtained for the other Bi-2212 systems."
- **Location:** Sec. V, Table I
- **Type:** comparison
- **Tier:** 1, comparison with digitised literature
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 8
- **References cited for it:** [15]–[19], [48]–[52]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The superconducting transition in thin high-Tc..." (background) | E-06 |
| Abstract 2: "Here, we study the transition..." | A-01 |
| Abstract 3: "The resistive transition is examined..." | B-03, C-01, E-06 |
| Abstract 4: "To relate the transport and magnetic responses..." | E-01, E-02 |
| Abstract 5: "The results identify separate temperature regimes..." | E-04, B-04, C-02, D-02 |
| Abstract 6: "The transition therefore proceeds progressively..." | E-05 |
| Abstract 7: "This analysis provides a common framework..." | E-03 |
| Conclusion 1: "In conclusion, the broadened..." | E-06 |
| Conclusion 2: "Incorporating the transport-derived..." | E-02 |
| Conclusion 3: "The analysis distinguishes the development..." | E-04, E-05 |
| Conclusion 4: "This combined framework provides a practical approach..." | E-03, E-07 |

## Reading list for Phase 4

[22], [23], [27], [42], [46], [47] (high), [43], [53] (medium), [9] (spot check).
