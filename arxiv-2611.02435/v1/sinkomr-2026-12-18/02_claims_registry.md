# Phase 2: Claims registry

31 claims in 7 groups. Quotes are verbatim from arXiv v1 (page = PDF page). Symbols that the text extraction garbles (√, γ̄, λ) were checked against the page images and the TeX source.

## Group A: Model, circuit design and the loss mapping

### A-01
- **Text (verbatim):** "In the Hermitian limit, where γ̄ = 0, the quadrupole and trivial regimes lie below and above λc = √2, respectively."
- **Location:** p. 2, below Eq. (1); Fig. 1(b)
- **Type:** model
- **Tier:** 1, a property of a known BBH-type model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b); SM S2–S3 (not supplied)
- **References cited for it:** [15], [16]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-17

### A-02
- **Text (verbatim):** "Band spectra and biorthogonal nested Wilson loops identify a loss-driven topological transition accompanied by closure and reopening of the real line gap."
- **Location:** Abstract; p. 2; Fig. 1(b)
- **Type:** model
- **Tier:** 2, a result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(b) (phase diagram); spectra and Wilson-loop numerics only in SM S2, S3
- **References cited for it:** [16], [52], [59]
- **Supplementary material:** fully needed for the spectra and Wilson loops; not available
- **Checklist items:** P-2, P-14, P-26

### A-03
- **Text (verbatim):** "For fixed λ > √2, patterned loss drives the gapped trivial insulator into the quadrupole phase at γ̄c = 2√(λ²−2). … At the experimental coupling ratio λ = 10, the threshold is γ̄c ≃ 19.8."
- **Location:** p. 2
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b) dashed curve; SM S3
- **References cited for it:** [52], [59]
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "Grounding sublattices b, c, f, and g through equal resistances R adds JR = Pin/R and realizes the normalized loss γ̄ = 1/(ωcRC1)."
- **Location:** p. 2, after Eq. (2)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2); SM S4
- **References cited for it:** [30], [66]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-17, P-24

### A-05
- **Text (verbatim):** "Patterned grounding resistors introduce on-site loss while the conservative couplings remain fixed."
- **Location:** Abstract; p. 3–4 (the same board is measured before and after adding R)
- **Type:** method
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b) schematic; text, p. 3–4
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "The nominal components give fc ≃ 1.027 MHz and γ̄ ≈ 2.3 × 10³, well above γ̄c."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** component values on p. 3; R on p. 3–4; "component-based estimates rather than direct loss measurements"
- **Depends on:** A-03, A-04, C-01
- **Supplementary material:** partly needed (SM S6 for loss conventions); not available
- **Checklist items:** P-3, P-4, P-17

## Group B: Hermitian reference circuits (λ = 0.1 and λ = 10 without grounding)

### B-01
- **Text (verbatim):** "At ω/ωc = 1.080, the map in Fig. 2(f) is concentrated at the corners with unequal amplitudes, consistent with the predicted Hermitian corner modes."
- **Location:** p. 3; Fig. 2(c), 2(f)
- **Type:** observation
- **Tier:** 1, the standard topolectrical corner-impedance signature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c) and 2(f)
- **References cited for it:** [30]
- **Supplementary material:** partly needed (window definition, SM S5); not available
- **Checklist items:** P-24, P-25

### B-02
- **Text (verbatim):** "The maps at ω/ωc = 0.311 and 0.710 are edge-dominated [Figs. 2(d) and 2(e)], whereas that at ω/ωc = 0.350 is bulk-dominated [Fig. 2(g)]."
- **Location:** p. 3; Fig. 2(d), (e), (g)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d), (e), (g)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "Without patterned loss, the configuration with λ = 0.1 exhibits a pronounced corner-localized response near the design frequency; see Fig. 4(a)."
- **Location:** p. 5; Fig. 4(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-25

### B-04
- **Text (verbatim):** "Increasing the coupling ratio to λ = 10 removes this corner concentration, while resonances associated with other modes remain, as shown in Fig. 4(b)."
- **Location:** p. 5; Fig. 4(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "These observations are consistent with the Hermitian quadrupole and trivial phases, respectively, separated by the critical hopping ratio λc."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a), 4(b)
- **Depends on:** A-01, B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

## Group C: Loss-induced configuration (λ = 10 with grounding resistors)

### C-01
- **Text (verbatim):** "we connect resistors with measured mean resistance R = 6.61 mΩ to sublattices b, c, f, and g, leaving the reactive couplings unchanged."
- **Location:** p. 3–4; Figs. 3, 4(d)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; measurement method and uncertainty not given
- **Supplementary material:** partly needed (SM S6); not available
- **Checklist items:** P-3, P-5, P-27

### C-02
- **Text (verbatim):** "Figures 3(a)–(c) progress from predominantly bulk to edge to corner responses at the frequencies specified in the caption."
- **Location:** p. 4; Fig. 3(a)–(c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)–(c), independent colour scales
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18

### C-03
- **Text (verbatim):** "The corner enhancement in Fig. 3(c) is consistent with the predicted loss-induced quadrupole phase."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c); Fig. 1(b) phase assignment
- **Depends on:** A-02, A-03, C-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-13

### C-04
- **Text (verbatim):** "The experimental peak near ω/ωc = 1 and the map in Fig. 3(c) jointly identify a localized corner response."
- **Location:** p. 4; Fig. 3(e), 3(c)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e) (P̃) and 3(c)
- **Depends on:** C-02
- **Supplementary material:** partly needed (SM Fig. S5, absolute P); not available
- **Checklist items:** P-9, P-11, P-23

### C-05
- **Text (verbatim):** "For (a), (b), and (d), the measured spectra qualitatively agree with theory and simulations, while the maps support the predicted presence or absence of corner localization."
- **Location:** p. 5–6; Fig. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a), (b), (d) spectra and maps
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group D: Tuning the loss and the corner-contrast metric

### D-01
- **Text (verbatim):** "whereas (d) shows stronger corner concentration: the corner-to-noncorner ratios at the respective design frequencies ω = ωc are 2.677 and 7.671"
- **Location:** p. 5; Fig. 4(c), 4(d); SM S5
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c), (d) maps; values asserted with SM S5 as source
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-21, P-28

### D-02
- **Text (verbatim):** "Comparing two finite-loss configurations, we observe enhanced corner contrast at stronger patterned loss within the same predicted phase."
- **Location:** Abstract; p. 5–6; Fig. 4(c), (d)
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c), (d); ratios 2.677/7.671 and 1.452/3.870
- **Depends on:** D-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-20, P-21, P-22

### D-03
- **Text (verbatim):** "The contrast difference between Figs. 4(c) and (d) is consistent with Eq. (3), although the measurements do not isolate a unique cause. In the strong-loss limit, eliminating the resistively grounded sublattices yields induced damping proportional to λ²/γ̄ in the retained subspace"
- **Location:** p. 6
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3); SM S6 (not supplied)
- **Depends on:** D-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8

### D-04
- **Text (verbatim):** "Corner enhancement is quantified by the ratio of the mean impedance magnitude at the four corner nodes to the mean over all noncorner nodes, including edge nodes. The simulated corner-response threshold in Fig. 1(b) uses a ratio of at least 1.1 at ω = ωc"
- **Location:** p. 5; Fig. 1(b); SM S5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SM S5 (not supplied)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-11, P-22, P-28

## Group E: Disorder simulations

### E-01
- **Text (verbatim):** "The selected Hermitian realizations retain pronounced corner concentration, including at W = 20% [SM, Fig. S3]."
- **Location:** p. 5
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S3 (not supplied)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-1, P-22

### E-02
- **Text (verbatim):** "In the loss-induced circuit simulated with R = 10 mΩ, corner enhancement also persists: at W = 10%, the mean impedance magnitude at the four corner nodes is 12.007 times the mean over all noncorner nodes [SM, Fig. S4]."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SM Fig. S4 (not supplied)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-20, P-28

### E-03
- **Text (verbatim):** "Disorder simulations further show that corner enhancement survives finite variations of both capacitances and inductances in the tested realizations."
- **Location:** Conclusion, p. 6
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SM Figs. S3, S4 (not supplied); one realization per W stated on p. 5
- **Depends on:** E-01, E-02
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-20, P-22

## Group F: Interpretation, headline and significance

### F-01
- **Text (verbatim):** "Here, we experimentally realize loss-induced quadrupole topology in a square-octagon RLC circuit whose ideal Hermitian limit is a gapped trivial insulator."
- **Location:** Abstract; title; Conclusion, p. 6
- **Type:** interpretation
- **Tier:** 2, a new realization within an established framework; the evidence for "topology" is indirect (impedance maps)
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4; Fig. 1(b) (theory) with the experimental markers A–D
- **References cited for it:** [52], [59], [30]
- **Depends on:** A-02, A-03, B-04, C-02, C-03, D-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6, P-8, P-12, P-13, P-14, P-26

### F-02
- **Text (verbatim):** "Impedance spectroscopy and spatial maps reveal corner-localized responses consistent with the predicted quadrupole phase."
- **Location:** Abstract; Conclusion, p. 6; Figs. 3, 4
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), 4(c), 4(d)
- **Depends on:** C-02, C-03, D-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-13, P-14

### F-03
- **Text (verbatim):** "These observations demonstrate loss-controlled higher-order boundary responses and show that their visibility depends on modal contributions as well as the bulk topological phase."
- **Location:** Conclusion, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Eq. (3); SM S6
- **Depends on:** D-02, D-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-14

### F-04
- **Text (verbatim):** "These results connect dissipation-driven topology to observable boundary responses in RLC circuits."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the whole paper
- **Depends on:** F-01, F-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-14

## Group G: Context, novelty and cited statements

### G-01
- **Text (verbatim):** "A distinct route uses patterned on-site loss to drive an already gapped trivial insulator into a quadrupole phase through bulk-gap closure and reopening at fixed conservative couplings [59]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation [59] only
- **References cited for it:** [59]
- **Supplementary material:** not needed
- **Checklist items:** none beyond P-14

### G-02
- **Text (verbatim):** "Experimentally, loss-induced topological states have been observed in both first-order [55, 56] and higher-order systems [57, 58], where dissipation opens a topological gap in an initially gapless Hermitian system [57, 58]."
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [55], [56], [57], [58]
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "Previous theory identifies a finite-disorder regime of corner localization in both Hermitian and non-Hermitian quadrupole insulators [61]."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation [61] only
- **References cited for it:** [61]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Non-Hermitian topological transitions offer a route to controlling topology through dissipation, but their experimental signatures depend on how loss modifies the system's response."
- **Location:** Abstract, first sentence
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** introduction, citations [49]–[54]; Fig. 4(c), (d)
- **References cited for it:** [49]–[54]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Non-Hermitian topological transitions offer…" | G-04 |
| Abstract 2: "Here, we experimentally realize loss-induced quadrupole topology…" | F-01 |
| Abstract 3: "Patterned grounding resistors introduce on-site loss…" | A-05 |
| Abstract 4: "Band spectra and biorthogonal nested Wilson loops identify…" | A-02, A-03, A-01 |
| Abstract 5: "Impedance spectroscopy and spatial maps reveal corner-localized responses…" | F-02, C-02, C-03, C-04 |
| Abstract 6: "Comparing two finite-loss configurations, we observe…" | D-02, D-01 |
| Abstract 7: "These results connect dissipation-driven topology…" | F-04 |
| Conclusion 1: "We have experimentally realized loss-induced quadrupole topology…" | F-01 |
| Conclusion 2: "Patterned grounding resistors tune on-site loss…" | A-05, A-06, C-01 |
| Conclusion 3: "Impedance spectra and spatial maps reveal corner-localized responses…, with markedly different degrees of corner contrast…" | F-02, D-02 |
| Conclusion 4: "Disorder simulations further show that corner enhancement survives…" | E-01, E-02, E-03 |
| Conclusion 5: "These observations demonstrate loss-controlled higher-order boundary responses…" | F-03, D-03 |

## Reading list for Phase 4

High priority from Phase 1: [59], [52], [16], [30], [58]. Added because a headline or tier-2 claim leans on them as main outside support: [57] (G-02) and [61] (G-03).
