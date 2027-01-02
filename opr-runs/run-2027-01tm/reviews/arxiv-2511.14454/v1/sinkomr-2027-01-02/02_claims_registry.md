# Claims registry: arXiv:2511.14454v1

## Group A: Premise, model and sample

### A-01
- **Text (verbatim):** "a spectroscopy study on thin films of BST showed signatures of a hybridization gap at 77 Kelvin [19], yet, a conclusive low temperature transport study of hybridized 3D TIs remains missing"
- **Location:** §I, p.1-2
- **Type:** citation
- **Tier:** 1, A statement about prior literature.
- **Headline:** no
- **Evidence offered in the paper:** Citation [19].
- **References cited for it:** [19]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "one can interpolate [22, 23] the material parameters of Bi2 Te3 and Sb2 Te3 and compute the hybridization gap as a function of thickness for a range of stoichiometries"
- **Location:** §II, p.2, Fig. 1
- **Type:** method
- **Tier:** 1, A modelling step.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; refs [22], [23].
- **References cited for it:** [22], [23]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-03
- **Text (verbatim):** "we expect an insulating phase for BST film thicknesses between 5-7 nm, and a nontrivial QSH phase between 3-5 and 8-10 nm"
- **Location:** §II, p.2
- **Type:** model
- **Tier:** 2, A model prediction that frames the experiment.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1.
- **References cited for it:** [14]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-04
- **Text (verbatim):** "a thickness of 6 nm, the thinnest achievable closed layer using our MBE system, where hybridization effects are most prominent"
- **Location:** §III, p.2, Fig. 2a
- **Type:** method
- **Tier:** 1, A statement about sample preparation.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a AFM and height histogram.
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

## Group B: High-temperature characterization

### B-01
- **Text (verbatim):** "This indicates that a carrier inversion has taken place when moving the gate voltage between these two extremes"
- **Location:** §IV, p.3, Fig. 3 inset
- **Type:** interpretation
- **Tier:** 1, Standard Hall sign reversal.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 inset.
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-02
- **Text (verbatim):** "the Hall resistances of these curves correspond to carrier densities nh = 3.8×1012 cm−2 and ne = 2.6×1012 cm−2 respectively"
- **Location:** §IV, p.3
- **Type:** quantity
- **Tier:** 1, Single-band Drude estimate.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 inset.
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "the (almost) flat Hall resistance found for VTG = 2 V, which we interpret as the chemical potential coinciding with the CNP, i.e. the DP"
- **Location:** §IV, p.3
- **Type:** interpretation
- **Tier:** 1, Routine identification of neutrality.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3.
- **References cited for it:** [28]-[31]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-04
- **Text (verbatim):** "the carrier densities correspond to an energy window between -150 meV and 125 meV, which falls within the typical band gap in BST [22]"
- **Location:** §IV, p.3
- **Type:** quantity
- **Tier:** 1, Order-of-magnitude conversion.
- **Headline:** no
- **Evidence offered in the paper:** Calculation from B-02.
- **References cited for it:** [22], [32]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Insulating state at low temperature

### C-01
- **Text (verbatim):** "an insulating gap opens around the Dirac point, as the conductivity is reduced to a value smaller than a permille of e2 /h"
- **Location:** §V, p.3, Fig. 4a
- **Type:** observation
- **Tier:** 2, A new transport observation.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4a, 4b, S3.
- **Depends on:** A-04
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-2, P-7, P-10

### C-02
- **Text (verbatim):** "The enhanced conductivity could be due to the enhanced density of states of a superconductor just above the gap edge"
- **Location:** §V, p.3; Fig. 4a
- **Type:** interpretation
- **Tier:** 2, An explanation of a feature.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; absence in Fig. 4b.
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### C-03
- **Text (verbatim):** "In the gapped region, we observe that Vxx equals Vbias : the bias voltage drops entirely over the (top-gated) region between the voltage probes as visible in Fig. 5"
- **Location:** §V, p.4, Fig. 5
- **Type:** observation
- **Tier:** 2, Central to the contact argument.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 and inset.
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### C-04
- **Text (verbatim):** "the insulating character stems from the ultrathin film itself, and not from an interface/contact effect"
- **Location:** §V, p.4; §VII
- **Type:** interpretation
- **Tier:** 2, Excluding contacts is the key control.
- **Headline:** yes
- **Evidence offered in the paper:** Au devices with four-terminal readout; Fig. 5.
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### C-05
- **Text (verbatim):** "a slight reduction in conductivity is observed for similar gate voltages where a gap was found in the 6 nm films. Although the reduction in conductivity is more pronounced for low bias voltages, the strong insulating behavior is absent"
- **Location:** §V, p.4, Fig. 6
- **Type:** observation
- **Tier:** 1, A direct reading of one device.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6.
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### C-06
- **Text (verbatim):** "measure an insulating phase around the Dirac point for low bias and at sub-Kelvin temperatures only in samples fabricated from the 6 nm films"
- **Location:** Abstract; §VII
- **Type:** comparison
- **Tier:** 2, A thickness dependence.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 6, 7, S3.
- **Depends on:** C-01, C-05
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-1, P-3, P-4

### C-07
- **Text (verbatim):** "This insulating phase is measured consistently in various devices fabricated from a BST film of thickness 6 nm, using either Ti/Pd or Au contacts"
- **Location:** §VII, p.6
- **Type:** observation
- **Tier:** 2, Reproducibility statement.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 7, S3, S4c.
- **Depends on:** C-01
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-3, P-11

### C-08
- **Text (verbatim):** "The gap size is found to be the largest close to the intrinsic position of the chemical potential, which is tuned by controlling the Bi:Sb ratio"
- **Location:** §VII, p.6
- **Type:** observation
- **Tier:** 1, A gate-dependence statement.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, S3.
- **References cited for it:** [21], [22]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

## Group D: Magnetic field and gap size

### D-01
- **Text (verbatim):** "We attribute this low-field behavior to a suppression of a superconducting gap"
- **Location:** §VI, p.5, Fig. 7
- **Type:** interpretation
- **Tier:** 2, Assigns a feature to contacts.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a-c.
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### D-02
- **Text (verbatim):** "For increasing magnetic field, the gap increases over the entire range between 0 and 8 T"
- **Location:** Fig. 7 caption (c); §VI
- **Type:** observation
- **Tier:** 2, A field-dependent observation.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7b, 7c, 8.
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### D-03
- **Text (verbatim):** "The opening of a band gap with increased magnetic field is in line with earlier measurements and theory on similar Bi-based compounds [39]"
- **Location:** §VI, p.5
- **Type:** comparison
- **Tier:** 2, Comparison with literature.
- **Headline:** no
- **Evidence offered in the paper:** Citation [39].
- **References cited for it:** [39]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "the measured gap is predicted to scale linearly with B by a factor of gµB , whereas the data in Fig. 7(b) and (c) suggest a nonlinear dependence"
- **Location:** §VI, p.5
- **Type:** comparison
- **Tier:** 2, A test of a model.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7b, 7c.
- **References cited for it:** [24]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### D-05
- **Text (verbatim):** "By performing temperature-dependent measurements we find that the gap closes at T ≈ 3 K [42], which would imply Egap ≈ 0.26 meV"
- **Location:** §VI, p.5; Fig. S4b
- **Type:** quantity
- **Tier:** 2, Only energy-scale estimate of the gap.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4b.
- **References cited for it:** [42]
- **Depends on:** C-01
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-6, P-14

### D-06
- **Text (verbatim):** "we do not observe a crossover between an insulating state and a chiral state with quantized conductance as predicted by some models [40]"
- **Location:** §VI, p.5
- **Type:** observation
- **Tier:** 1, A reported absence.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7, 8.
- **References cited for it:** [40]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group E: Geometry and temperature (supplement)

### E-01
- **Text (verbatim):** "the voltage required to cross the gap scales with device length"
- **Location:** SM §3, p.5; Fig. S3
- **Type:** observation
- **Tier:** 2, Supports a series-barrier picture.
- **Headline:** no
- **Evidence offered in the paper:** Figs. S3c,d, S4b.
- **Depends on:** C-01
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-3, P-4

### E-02
- **Text (verbatim):** "the temperature dependence of the gap is independent of geometry"
- **Location:** SM §3, p.5; Fig. S4b
- **Type:** observation
- **Tier:** 2, Used to argue a common gap.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4b.
- **Depends on:** E-01
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-1, P-6

### E-03
- **Text (verbatim):** "comparing the threshold voltage gradient (electric field) to the temperature at which the insulating regime vanishes, since both quantities are proportional to the gap size"
- **Location:** SM §3, p.6; Fig. S4c
- **Type:** interpretation
- **Tier:** 2, Premise of the cross-film analysis.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4c.
- **Depends on:** E-01, E-02
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-2, P-14

### E-04
- **Text (verbatim):** "This general trend shows that a similar mechanism underlies the insulating behavior in different films. We attribute this to a reproducible hybridization gap in ultrathin BST"
- **Location:** SM §3, p.6
- **Type:** interpretation
- **Tier:** 3, Claims a reproducible hybridization gap.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4c.
- **Depends on:** E-03
- **Supplementary material:** fully needed (available)
- **Checklist items:** P-2, P-4

### E-05
- **Text (verbatim):** "the hybridization gap cannot be directly obtained by only studying the bias voltage at which a gap is closed"
- **Location:** SM §3, p.5; §VI
- **Type:** method
- **Tier:** 1, A stated limitation.
- **Headline:** no
- **Evidence offered in the paper:** Figs. S3, S4.
- **Depends on:** E-01
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-6

### E-06
- **Text (verbatim):** "the gap size is much smaller than the theoretically predicted gap, which can be attributed to the presence of charge puddles [35], however, for other samples the measured gap is much larger than expected"
- **Location:** §VII, p.6
- **Type:** comparison
- **Tier:** 2, A comparison with theory.
- **Headline:** no
- **Evidence offered in the paper:** none stated.
- **References cited for it:** [35]
- **Depends on:** E-05
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-6

## Group F: Headline interpretation and significance

### F-01
- **Text (verbatim):** "Observation of the surface hybridization gap in the electrical transport properties of the ultrathin topological insulator"
- **Location:** Title
- **Type:** interpretation
- **Tier:** 3, First transport identification of a specific gap.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4-8, S3-S4.
- **Depends on:** C-01, C-06
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-2, P-4, P-14, P-15

### F-02
- **Text (verbatim):** "which indicates the presence of a hybridization gap"
- **Location:** Abstract; §VII
- **Type:** interpretation
- **Tier:** 3, Mechanism assignment.
- **Headline:** yes
- **Evidence offered in the paper:** Same as F-01; §VII "Combining these considerations".
- **Depends on:** C-04, C-06
- **Supplementary material:** partly needed (available)
- **Checklist items:** P-4, P-15

### F-03
- **Text (verbatim):** "the absence of a quantized conductance in the 9 nm film contradicts with this model, which predicts a nontrivial QSH phase for this thickness"
- **Location:** §V, p.4
- **Type:** comparison
- **Tier:** 2, A test of the model.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6.
- **References cited for it:** [14]
- **Depends on:** A-03, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

### F-04
- **Text (verbatim):** "The effect of a perpendicular magnetic field on the hybridization gap is studied but remains partially unresolved"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, A cautious summary.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8.
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "Since the observed insulating phase for the studied film thickness and stoichiometry aligns with theoretical predictions, this study represents a significant step toward engineering quantum spin Hall devices"
- **Location:** §I, p.1; cf. Abstract, last sentence
- **Type:** significance
- **Tier:** 2, Framing of importance.
- **Headline:** no
- **Evidence offered in the paper:** Rests on F-02.
- **Depends on:** F-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Title | F-01 |
| Abstract 1: "We study the three-dimensional…" | scope statement; A-04 |
| Abstract 2: "It is expected that in this limit…" | A-03 |
| Abstract 3: "We fabricate … only in samples…" | C-01, C-06, F-02 |
| Abstract 4: "The effect of a perpendicular magnetic field…" | F-04, D-02 |
| Abstract 5: "The results form an important step…" | F-05 |
| Conclusion: "We experimentally observed an insulating phase…" | C-01 |
| Conclusion: "This insulating phase is measured consistently…" | C-07 |
| Conclusion: "The gap size is found to be the largest…" | C-08 |
| Conclusion: "Samples with Ti/Pd contacts…" | C-04 |
| Conclusion: "Upon measuring a BST device … 9 nm" | C-05, C-06 |
| Conclusion: "Combining these considerations…" | F-02 |
| Conclusion: "In a small number of devices…" | E-06 |
| Conclusion: "We would like to suggest… smear out / tunnel / impurity density" | E-01, E-05 |
| Conclusion: "An important observation … magnetic field" | F-04, D-02 |
| Conclusion: "In all cases, our results contradict predicted…" | D-06, D-04 |
| Conclusion: "Therefore, further research is required…" | recommendation; F-01 |
| Conclusion: "We believe … showcase … opens up the possibility" | F-05, C-08 |

## Reading list (Phase 4)

[19], [39], [23], [35], [40], [41]; and sources brought in by the review: Taskin et al. (2012), Liao et al. (2015), Middleton and Wingreen (1993).

