# Phase 2: Claims registry

## Group A: Motivation and prior work

### A-01
- **Text (verbatim):** "Applications such as stationary digital tomosynthesis require field emitters that deliver tens of microamperes per tip without failing."
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, application requirement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "the case for it has rested on either single-parameter figures of merit or on measurements of SiC nanowire forests and tip arrays whose geometry have not been faithfully compared with other reference materials"
- **Location:** Abstract, p. 1; Sec. I
- **Type:** citation
- **Tier:** 1, statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** refs [4]–[8]
- **References cited for it:** [4]–[8]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-03
- **Text (verbatim):** "Compared with silicon it has roughly twice the melting temperature (3100 K against 1690 K) and a thermal conductivity 2.6 times higher (3.95 against 1.5 W cm⁻¹ K⁻¹)."
- **Location:** Sec. I, p. 2
- **Type:** quantity
- **Tier:** 1, handbook values
- **Headline:** no
- **Evidence offered in the paper:** quoted values
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-04
- **Text (verbatim):** "Applied to a set of high-power semiconductors 4H-SiC ranks first, with an expected current ratio of ×2.22 over silicon."
- **Location:** Sec. I, p. 2
- **Type:** quantity
- **Tier:** 1, simple formula
- **Headline:** no
- **Evidence offered in the paper:** Utsumi expression
- **References cited for it:** [4]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-05
- **Text (verbatim):** "The highest single-emitter current we are aware of for SiC is 1 µA DC (6 µA pulsed) from a single nanowire [7]"
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, reported record
- **Headline:** no
- **Evidence offered in the paper:** ref [7]
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Simulation

### B-01
- **Text (verbatim):** "The model reproduces the saturation plateau and its temperature dependence for arbitrary axisymmetric geometry and doping levels [10]."
- **Location:** Sec. II, p. 3
- **Type:** method
- **Tier:** 1, property of a published model
- **Headline:** no
- **Evidence offered in the paper:** ref [10]
- **References cited for it:** [9], [10]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-02
- **Text (verbatim):** "The model predicts that 4H-SiC yields more current than Si at any given voltage (Fig. 1)."
- **Location:** Sec. II, p. 3
- **Type:** model
- **Tier:** 2, model output for new material pair
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "for the same geometry, the temperature difference can reach several hundreds of Kelvin."
- **Location:** Sec. II, p. 4
- **Type:** model
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "Silicon emitters of this class are observed to fail at ISi ≈ 50 µA [11]."
- **Location:** Sec. II, p. 4
- **Type:** citation
- **Tier:** 2, anchors the lower bound of the prediction
- **Headline:** no
- **Evidence offered in the paper:** ref [11]
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "A 4H-SiC emitter of identical geometry reaches 365 K at ISiC ≈ 190 µA, a ratio of ×3.8."
- **Location:** Sec. II, p. 4
- **Type:** model
- **Tier:** 1, reading of Fig. 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-06
- **Text (verbatim):** "Reading the corresponding currents from Fig. 2 gives ISi = 166 µA and ISiC = 1.56 mA, a ratio of ×9.4."
- **Location:** Sec. II, p. 4
- **Type:** model
- **Tier:** 2, sets the upper bound of the prediction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 and Gomer's rule
- **References cited for it:** [12]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### B-07
- **Text (verbatim):** "Both criteria exceed Utsumi’s ×2.72 ratio"
- **Location:** Sec. II, p. 4
- **Type:** comparison
- **Tier:** 1, arithmetic comparison
- **Headline:** no
- **Evidence offered in the paper:** text
- **References cited for it:** [4]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-08
- **Text (verbatim):** "predict that 4H-SiC should sustain between 4 and 10 times more current before thermal failure or vacuum breakdown (VBD)"
- **Location:** Abstract, p. 1; p. 9
- **Type:** model
- **Tier:** 2, headline prediction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; two failure criteria
- **References cited for it:** [10], [11], [12]
- **Depends on:** B-04, B-05, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### B-09
- **Text (verbatim):** "Together with the agreement over four decades of current between the same model and the germanium measurements of Shepherd and Peria [16]"
- **Location:** Sec. V.A, p. 8
- **Type:** comparison
- **Tier:** 2, used as validation
- **Headline:** no
- **Evidence offered in the paper:** ref [16], via [10]
- **References cited for it:** [16]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-10
- **Text (verbatim):** "this supports the use of the model for numerical prediction rather than merely qualitative reasoning."
- **Location:** Sec. V.A, p. 8
- **Type:** interpretation
- **Tier:** 2, claim of quantitative validity
- **Headline:** no
- **Evidence offered in the paper:** ratio agreement and Ge comparison
- **References cited for it:** [10], [16]
- **Depends on:** B-09, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

## Group C: Fabrication, geometry and set-up

### C-01
- **Text (verbatim):** "we then test the prediction on nine Si and nine 4H-SiC emitters milled to the same geometry by Ga⁺ focused ion beam"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 1, design condition
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### C-02
- **Text (verbatim):** "Across the whole set, the emitters have an apex radius of 67.5 ± 6.1 nm, a height of 15.7 ± 0.3 µm, and a cone half-angle of 6.3 ± 1.0°."
- **Location:** Sec. III, p. 5
- **Type:** quantity
- **Tier:** 1, summary statistics
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "we estimate that it cannot account for a mean factor of seven in the emitted current before failure."
- **Location:** Sec. V.A, p. 8
- **Type:** interpretation
- **Tier:** 1, order-of-magnitude estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted; Table I
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-04
- **Text (verbatim):** "SRIM [15] simulations put the implantation peak within ≈50 nm of the surface and predicts dose densities high enough to degenerate the material"
- **Location:** Sec. III, p. 5
- **Type:** model
- **Tier:** 1, standard estimate
- **Headline:** no
- **Evidence offered in the paper:** SRIM (not shown)
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-05
- **Text (verbatim):** "broad ion milling in a Zeiss Orion NanoFab with He⁺ or Ne⁺, whose lighter mass removes the damaged layer with far less lattice disruption and for which degeneracy is not expected."
- **Location:** Sec. III, p. 5
- **Type:** method
- **Tier:** 2, claims a cleaner surface
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-06
- **Text (verbatim):** "The anode is a tungsten ball of ≈10 µm diameter"
- **Location:** Sec. IV, p. 6
- **Type:** method
- **Tier:** 1, set-up dimension
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b, 5
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

## Group D: I–V measurements and current ratios

### D-01
- **Text (verbatim):** "Every 4H-SiC emitter outperformed its silicon counterpart"
- **Location:** Abstract, p. 1; p. 7
- **Type:** observation
- **Tier:** 2, headline result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (group averages)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5

### D-02
- **Text (verbatim):** "by a factor of 4 to 10 (mean ≈7)"
- **Location:** Abstract, p. 1; p. 9
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-6

### D-03
- **Text (verbatim):** "Taken over the common measurement range, the ratio of the final recorded current lies between ×4 and ×10 with a mean of ≈7."
- **Location:** Sec. V.A, p. 7
- **Type:** quantity
- **Tier:** 2, defines the headline ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### D-04
- **Text (verbatim):** "in our experiments Si emitters are consistently emitting at lower voltages"
- **Location:** Sec. V.A, p. 7
- **Type:** observation
- **Tier:** 1, direct reading of curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-05
- **Text (verbatim):** "We attribute this effect to the presence of contaminants in the SEM chamber (which offers poor vacuum for field emission experiments) that locally modify the electron affinity of the emitter."
- **Location:** Sec. V.A, p. 7
- **Type:** interpretation
- **Tier:** 2, explains away a disagreement with the model
- **Headline:** no
- **Evidence offered in the paper:** cleaning test (not shown)
- **Depends on:** D-04, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### D-06
- **Text (verbatim):** "we cleaned the emitters by electron bombardment from the anode and obtained a factor of ~3 difference in current at the same voltage."
- **Location:** Sec. V.A, p. 7
- **Type:** observation
- **Tier:** 1, test reported in passing
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-07
- **Text (verbatim):** "These three regions can be clearly observed in the 4H-SiC emitters finished with Ga⁺ and He⁺"
- **Location:** Sec. V.A, p. 8
- **Type:** observation
- **Tier:** 1, visible in figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **References cited for it:** [17]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-08
- **Text (verbatim):** "with a strong saturation where the current grows by only about a factor of two over a 200 V span."
- **Location:** Sec. V.A, p. 8
- **Type:** quantity
- **Tier:** 1, read from curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-09
- **Text (verbatim):** "it can potentially result in near-uniform emission across an array at the few-hundred-nanoampere level over a wide voltage range"
- **Location:** Sec. V.A, p. 8
- **Type:** significance
- **Tier:** 2, device implication
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### D-10
- **Text (verbatim):** "a slope change is still visible above ≈250 V for Si and ≈325 V for 4H-SiC."
- **Location:** Sec. V.A, p. 8
- **Type:** observation
- **Tier:** 1, read from curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-11
- **Text (verbatim):** "why Ga+ and Ne+ do not result in such acute saturation."
- **Location:** Sec. VI, p. 10
- **Type:** observation
- **Tier:** 1, stated in outlook
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group E: Failure behaviour and interpretation

### E-01
- **Text (verbatim):** "The 4H-SiC emitters were destroyed explosively, leaving a crater containing SiC debris and tungsten transferred from the anode"
- **Location:** Sec. V.B, p. 8
- **Type:** observation
- **Tier:** 2, identifies debris composition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-02
- **Text (verbatim):** "silicon emitters melted and collapsed, whereas the 4H-SiC emitters were destroyed by a violent VBD event."
- **Location:** Abstract, p. 1; p. 8
- **Type:** observation
- **Tier:** 2, headline observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 (one of each)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-9

### E-03
- **Text (verbatim):** "This suggests that silicon reached an intrinsic material limit"
- **Location:** Abstract, p. 1; p. 8; p. 10
- **Type:** interpretation
- **Tier:** 3, claims an intrinsic limit of the material
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5 morphology
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### E-04
- **Text (verbatim):** "while 4H-SiC was limited by the experimental conditions, and that further gains are available from improved vacuum and surface cleaning."
- **Location:** Abstract, p. 1; p. 8
- **Type:** interpretation
- **Tier:** 2, hedged outlook
- **Headline:** no
- **Evidence offered in the paper:** failure morphology
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group F: Agreement, significance and outlook

### F-01
- **Text (verbatim):** "in quantitative agreement with the simulations."
- **Location:** Abstract, p. 1; p. 10
- **Type:** comparison
- **Tier:** 2, headline agreement
- **Headline:** yes
- **Evidence offered in the paper:** ratio overlap
- **Depends on:** B-08, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### F-02
- **Text (verbatim):** "Here we close both gaps"
- **Location:** Abstract, p. 1; p. 9
- **Type:** significance
- **Tier:** 2, novelty claim
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II–V
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-03
- **Text (verbatim):** "4H-SiC as a high power emission material that is compatible with Si microfabrication processes."
- **Location:** Sec. VI, p. 10
- **Type:** significance
- **Tier:** 1, manufacturing claim
- **Headline:** no
- **Evidence offered in the paper:** asserted; FIB fabrication
- **References cited for it:** [13]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Applications such as stationary…" | A-01 |
| Abstract 2: "Silicon carbide (SiC) has long…" | A-02, A-03, F-03 |
| Abstract 3: "However, the case for it…" | A-02 |
| Abstract 4: "Here we close both gaps…" | F-02, B-08, C-01 |
| Abstract 5: "Every 4H-SiC emitter…" | D-01, D-02, F-01 |
| Abstract 6: "We also observed…" | E-02 |
| Abstract 7: "This suggests that silicon…" | E-03, E-04 |
| Conclusion 1: "We have investigated…" | F-02 |
| Conclusion 2: "On the theoretical side…" | B-08 |
| Conclusion 3: "On the experimental side…" | D-01, D-02 |
| Conclusion 4: "The quantitative agreement…" | F-01, F-03 |
| Conclusion 5: "The observed dual failure…" | E-02, E-03 |
| Outlook: "We propose four lines…" | E-04, D-11 |

## Reading list for Phase 4

[10], [11], [7] (high or main support); [4] and [16] could not be opened.
