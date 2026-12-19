# Phase 2: Claims registry

35 claims in five groups. Page numbers as in `00_extraction.md`. A, samples and measurements; B, the model and its comparison with data; C, the unnormalized figure of merit and the Cu/Ta comparison; D, selection of Ru and Mo; E, framework, novelty and significance. Where one sentence of the paper carries two assertions that differ in evidence (D-02 and D-03), the sentence is quoted in both entries and the entry says which part it covers.

## Group A: Samples and measurements

### A-01
- **Text (verbatim):** "We synthesize Cu, Ru, W, Mo, Co, and Ir thin films with thicknesses ranging from 5 to 100 nm by physical vapor deposition (PVD)."
- **Location:** SI p. 5 (the main text, p. 2, gives "thicknesses ranging from 25 to 100 nm")
- **Type:** method
- **Tier:** 1, routine sample preparation statement
- **Headline:** no
- **Evidence offered in the paper:** SI description only; Fig. S5 shows four-point-probe values at 5 and 10 nm; Figs 2b and 3 show 20-118 nm
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-20

### A-02
- **Text (verbatim):** "These results demonstrate that the chosen SSTR configuration provides sufficient sensitivity to accurately determine the in-plane thermal conductivity of Ir, Mo, and Co thin films."
- **Location:** SI p. 9, Fig. S3 (figure on p. 10)
- **Type:** method
- **Tier:** 2, performance claim for a measurement at the edge of its sensitivity
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 (calculated sensitivities), Fig. S4b,d,f (residual windows), Fig. S5 (error bars)
- **References cited for it:** [4], [14], [35], [36]
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-5, P-24

### A-03
- **Text (verbatim):** "The total uncertainty reported in the thermal conductivity is calculated using Eq. S15, combining the fitting residual, spot-to-spot measurement variability, and propagated uncertainties in the thermophysical properties and thermal boundary resistances listed in Table S1."
- **Location:** SI p. 10 (and SI p. 8)
- **Type:** method
- **Tier:** 2, uncertainty budget of the headline new measurement
- **Headline:** no
- **Evidence offered in the paper:** Eq. S15, Fig. S5 error bars; "reported in Table S1" is stated but Table S1 holds no SSTR uncertainties; no uncertainty on σ; none on Figs 2b, 3
- **References cited for it:** [14], [34]
- **Depends on:** A-02
- **Supplementary material:** fully needed; partly available
- **Checklist items:** P-3, P-4, P-11, P-24

### A-04
- **Text (verbatim):** "For all three metals, the SSTR-measured thermal conductivity consistently exceeds the electronic contribution estimated from the Wiedemann–Franz relation."
- **Location:** SI p. 10, Fig. S5 (figure on p. 12)
- **Type:** observation
- **Tier:** 2, new result for Ir, Mo, Co; bears on the WF premise of the model
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (SSTR κ with error bars; WF κ_e without)
- **References cited for it:** [7], [37], [38]
- **Depends on:** A-02, A-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-26, P-23

### A-05
- **Text (verbatim):** "Representative fits for the 100 nm Ir, Mo, and Co films are presented in Fig. S2a, demonstrating excellent agreement between the measured response and the model."
- **Location:** SI p. 8, Fig. S2a, Table S1
- **Type:** observation
- **Tier:** 1, goodness of fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a; Fig. S2b (non-uniqueness); Table S1 (κ∥ values and uncertainties)
- **References cited for it:** [32], [33]
- **Depends on:** none
- **Supplementary material:** fully needed; available
- **Checklist items:** P-10, P-25

### A-06
- **Text (verbatim):** "The Cu, Ru, and W datasets are obtained from our previous studies [4, 15]"
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, reuse of published data
- **Headline:** no
- **Evidence offered in the paper:** Figs 2b and 3 (Cu, Ru, W points)
- **References cited for it:** [4], [15]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-07
- **Text (verbatim):** "(c) Effective κeffσeff values for barrierless Ru, W, Co, Mo, and Ir thin films, demonstrating their transport performance in the absence of adhesion and diffusion-barrier layers."
- **Location:** Fig. 3 caption, p. 4; SI p. 5 ("Cu and W films are deposited on 3 nm Ta/100 nm SiO2/Si substrates")
- **Type:** observation
- **Tier:** 1, labelling of the sample set
- **Headline:** no
- **Evidence offered in the paper:** SI p. 5 sample description
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-16, P-18

## Group B: The model and its comparison with data

### B-01
- **Text (verbatim):** "Assuming (i) the Wiedemann–Franz relation for the electronic contribution to thermal conductivity, (ii) Matthiessen’s rule for the effective electron mean free path via Kinetic Theory considerations, and (iii) thermal and electrical conductivities scale with the effective mean free path, the normalized FOM becomes"
- **Location:** p. 2, Eq. 1-2; SI Eqs S1-S9
- **Type:** model
- **Tier:** 1, algebraic consequence of stated assumptions (Eq. 1 = (λ(d)/λ_bulk)²)
- **Headline:** no
- **Evidence offered in the paper:** SI derivation S1-S9
- **References cited for it:** [20], [21]
- **Depends on:** none
- **Supplementary material:** needed; available
- **Checklist items:** P-17, P-27

### B-02
- **Text (verbatim):** "we establish a predictive figure of merit (FOM) that quantifies how intrinsic scattering mechanisms limit the overall transport performance of candidate interconnect metals"
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 2, new use of a simple model as a predictor across metals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a against Fig. 2b; no fit, no parameter beyond λ_bulk
- **References cited for it:** [12]
- **Depends on:** B-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14, P-27

### B-03
- **Text (verbatim):** "Bulk electron mean free paths are taken from Ref. [12]. The model predicts that Cu exhibits the most pronounced degradation owing to its relatively long bulk mean free path (λbulk ≈ 39.9 nm)."
- **Location:** p. 2, Fig. 2a
- **Type:** model
- **Tier:** 1, standard value and a model consequence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a Cu curve (0.51 at 100 nm)
- **References cited for it:** [12]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "metals with shorter mean free paths, including Ru (≈ 6 nm), Co (≈ 11.8 nm), and Ir (≈ 7.1 nm), retain their transport performance even below 10 nm"
- **Location:** p. 2, Fig. 2a
- **Type:** model
- **Tier:** 1, model readout
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; Eq. 1
- **References cited for it:** [8]
- **Depends on:** B-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-05
- **Text (verbatim):** "The experimental results qualitatively agree with the model predictions and support the selection of alternative interconnect metals beyond Cu at nanoscale dimensions, as shown in Fig. 2(b)."
- **Location:** p. 3, Figs 2a, 2b
- **Type:** comparison
- **Tier:** 2, validation of a model by data
- **Headline:** no
- **Evidence offered in the paper:** Figs 2a, 2b
- **References cited for it:** none
- **Depends on:** B-01, B-06, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-18, P-21

### B-06
- **Text (verbatim):** "Normalized figures of merit facilitate comparisons relative to bulk properties but can obscure differences in the absolute transport performance relevant to practical interconnect applications."
- **Location:** p. 3; Fig. 2b y-axis "[κ(d)·σ(d)]/[κbulk·σbulk]"; SI Eq. S7
- **Type:** method
- **Tier:** 1, definition of the plotted quantity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (values on a bulk-normalized axis); no bulk reference values given
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-15, P-16, P-18

### B-07
- **Text (verbatim):** "Ru, W, Co, and Ir exhibit substantially weaker thickness dependence, consistent with their shorter electron mean free paths. Among these materials, Mo and Ir retain the highest transport performance over the investigated thickness range."
- **Location:** p. 3, Fig. 2b
- **Type:** comparison
- **Tier:** 2, ranking of the new metals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** none
- **Depends on:** B-06, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-23

## Group C: Unnormalized κσ and the Cu/Ta comparison

### C-01
- **Text (verbatim):** "Cu exhibits the highest transport performance for thicknesses exceeding approximately 20 nm because of its intrinsically high electrical and thermal conductivity."
- **Location:** p. 3, Fig. 3a
- **Type:** observation
- **Tier:** 1, expected result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **References cited for it:** [4]
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### C-02
- **Text (verbatim):** "Cu exhibits the most pronounced reduction in transport performance with decreasing thickness, and annealing further degrades its performance because of defect formation [4]."
- **Location:** p. 3, Figs 2b, 3a; Abstract ("substantially reduced by thickness scaling")
- **Type:** observation
- **Tier:** 2, central contrast of the paper; data from earlier work
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2b, 3a; ref. [4]
- **References cited for it:** [4]
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### C-03
- **Text (verbatim):** "Owing to the relatively low electrical and thermal conductivity of Ta, its inclusion substantially degrades the effective transport performance of Cu, particularly at reduced dimensions where the liner occupies an increasingly large fraction of the interconnect cross section."
- **Location:** p. 3, Fig. 3b; SI Eqs S10-S14; Abstract ("Ta liner resistance")
- **Type:** model
- **Tier:** 2, central contrast of the paper; result of an unvalidated calculation
- **Headline:** yes
- **Evidence offered in the paper:** SI Eqs S10-S14, Fig. 3b
- **References cited for it:** [3], [16]
- **Depends on:** C-05
- **Supplementary material:** fully needed; available but incomplete (L, A_i not given)
- **Checklist items:** P-9, P-11, P-17, P-28

### C-04
- **Text (verbatim):** "The impact of a 3 nm Ta adhesion layer is considered for Cu, leading to a reduction in its effective κσ and eliminating its performance advantage at lower thicknesses."
- **Location:** Fig. 3 caption (b), p. 4
- **Type:** comparison
- **Tier:** 2, comparison of Cu+Ta with the other metals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** none
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### C-05
- **Text (verbatim):** "The electrical conductivity of Ta is obtained from its measured electrical resistivity, while its electronic thermal conductivity is estimated using the Wiedemann–Franz relation with the Sommerfeld Lorenz number."
- **Location:** p. 3; SI p. 6 (ρ_Ta = 2.69e-6 Ω·m, σ_Ta = 3.69e5 S/m, κ_Ta ≈ 2.66 W/m·K)
- **Type:** quantity
- **Tier:** 1, input value
- **Headline:** no
- **Evidence offered in the paper:** SI statement of values only; the Ta resistivity measurement is not described
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-17

### C-06
- **Text (verbatim):** "In contrast, W and Ir show lower κσ values over the investigated thickness range, with Ir exhibiting the lowest transport performance owing to its relatively low electrical conductivity."
- **Location:** p. 3, Fig. 3a, 3c
- **Type:** observation
- **Tier:** 1, ranking read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (log scale), Fig. 3c (linear), Fig. S5
- **References cited for it:** none
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### C-07
- **Text (verbatim):** "annealing produces only minor changes in the normalized performance of Cu and Ru"
- **Location:** p. 3, Fig. 2b
- **Type:** observation
- **Tier:** 1, reading of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; also p. 3 "annealing further degrades its performance" for Cu
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### C-08
- **Text (verbatim):** "the unnormalized κσ reveals an improvement in Ru arising from microstructural modifications, as discussed below"
- **Location:** p. 3, Figs 3a, 3c
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3c only; no microstructure data in this paper (grain data are in [15]); "discussed below" refers to nothing
- **References cited for it:** none (ref. [15] is the source of the Ru data)
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-16

## Group D: Selection of Ru and Mo

### D-01
- **Text (verbatim):** "In contrast, Ru and Mo maintain favorable transport properties"
- **Location:** Abstract; p. 3 ("Among the candidate materials, Ru, Mo and Cu provide a favorable balance between transport performance and practical integration as shown in Fig. 3c")
- **Type:** comparison
- **Tier:** 2, headline result of the new measurements
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2b, 3a, 3c
- **References cited for it:** none
- **Depends on:** A-02, A-03, A-04, B-07, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-21, P-23

### D-02
- **Text (verbatim):** "Unlike Cu, both materials are compatible with barrierless integration while exhibiting excellent electromigration resistance [5, 13]."
- **Location:** p. 3; Abstract ("while enabling barrierless integration"). This entry covers Ru; the Mo part is judged in D-03.
- **Type:** citation
- **Tier:** 2, integration claim carrying a headline conclusion; no data of the paper
- **Headline:** yes
- **Evidence offered in the paper:** asserted by citation; the Ru, Mo, Co and Ir films were grown on SiO2 without a liner (SI p. 5), which shows deposition without a liner, not integration compatibility
- **References cited for it:** [5], [13], [17], [18]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29

### D-03
- **Text (verbatim):** "Previous studies further show that Mo adheres well to dielectric materials, including SiO2, low-κ organosilicate glass, and SiCO, without requiring adhesion or barrier layers [17, 18]."
- **Location:** p. 3; Abstract ("Mo ... enabling barrierless integration")
- **Type:** citation
- **Tier:** 2, integration claim carrying a headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** asserted by citation only
- **References cited for it:** [17], [18]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29

### D-04
- **Text (verbatim):** "relatively high cohesive energies and melting points of these aforementioned metals suggest intrinsically superior electromigration resistance [5, 13] and the potential for barrierless integration."
- **Location:** p. 1
- **Type:** interpretation
- **Tier:** 1, heuristic stated as a suggestion
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [5], [13]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29

### D-05
- **Text (verbatim):** "Although Co exhibits competitive transport performance (Fig. 3c) , its adhesion reliability and resistance to delamination require further investigation [19]."
- **Location:** pp. 3-4 (the sentence continues over the page break)
- **Type:** citation
- **Tier:** 2, grounds for excluding the metal that ranks highest in Fig. 3c
- **Headline:** no
- **Evidence offered in the paper:** asserted by citation
- **References cited for it:** [19]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29

### D-06
- **Text (verbatim):** "Within this framework, Ru and Mo emerge as the most promising candidates for future logic and memory interconnects."
- **Location:** p. 4; Abstract ("identifying them as promising candidates for next-generation CMOS interconnects")
- **Type:** significance
- **Tier:** 2, conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2b, 3a-c; refs [5], [13], [17], [18], [19]
- **References cited for it:** [5], [13], [17], [18], [19]
- **Depends on:** D-01, D-02, D-03, D-05, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-30

### D-07
- **Text (verbatim):** "Our results identify Ru and Mo as particularly promising candidates, exhibiting reduced resistivity scaling and enhanced transport efficiency relative to the other metals investigated."
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 2, comparison across metals
- **Headline:** no
- **Evidence offered in the paper:** Figs 2b, 3c; resistivity itself is not shown
- **References cited for it:** none
- **Depends on:** D-01, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-18, P-21

## Group E: Framework, novelty and significance

### E-01
- **Text (verbatim):** "we establish a transport framework by combining independently measured thermal and electrical conductivities with normalized and unnormalized transport figures of merit"
- **Location:** Abstract; p. 4 ("we establish a quantitative framework for evaluating nanoscale interconnect materials")
- **Type:** significance
- **Tier:** 2, new analysis framework
- **Headline:** yes
- **Evidence offered in the paper:** pp. 2-4, SI pp. 5-12
- **References cited for it:** [12], [8]
- **Depends on:** B-02, B-05, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-30

### E-02
- **Text (verbatim):** "Although several alternative metals have been proposed, a quantitative framework for evaluating their transport performance under nanoscale confinement remains unavailable."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claim of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted; the paper itself cites benchmarking work [5], [6], [8], [12]
- **References cited for it:** none
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-03
- **Text (verbatim):** "this work establishes a comprehensive framework for evaluating nanoscale interconnect materials and provides a critical experimental dataset for the selection of metals in next-generation integrated circuits."
- **Location:** p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S5, Figs 2b, 3; no table or repository
- **References cited for it:** none
- **Depends on:** E-01, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-3, P-14, P-20

### E-04
- **Text (verbatim):** "The results demonstrate that intrinsic transport performance alone is insufficient for material selection once thickness scaling and integration constraints are considered."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, conclusion
- **Headline:** no
- **Evidence offered in the paper:** Figs 3a-c
- **References cited for it:** none
- **Depends on:** C-02, C-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-05
- **Text (verbatim):** "Copper (Cu), the industry-standard material, exhibits a precipitous rise in resistivity near 25 nm due to enhanced surface and grain boundary scattering [4]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** [4]
- **References cited for it:** [4]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-29

### E-06
- **Text (verbatim):** "As CMOS technology continues to scale, metallic interconnects increasingly limit circuit performance through rising resistivity, self-heating, and reliability degradation."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, established background
- **Headline:** no
- **Evidence offered in the paper:** introduction, refs [1]-[3]
- **References cited for it:** [1], [2], [3]
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** none

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "As CMOS technology continues to scale, metallic interconnects…" | E-06 |
| Abstract 2: "Although several alternative metals have been proposed…" | E-02 |
| Abstract 3: "Here, we establish a transport framework by combining…" | E-01, B-01, B-06 |
| Abstract 4: "We apply this framework to Cu, Ru, W, Co, Ir, and Mo thin films using new steady-state thermoreflectance…" | A-01, A-02, A-03, A-04, A-05, A-06 |
| Abstract 5: "While Cu exhibits the highest intrinsic transport performance, its effective performance is substantially reduced…" | C-01, C-02, C-03, C-04, C-05 |
| Abstract 6: "In contrast, Ru and Mo maintain favorable transport properties while enabling barrierless integration…" | D-01, D-02, D-03, D-06 |
| Conclusion 1 (p. 4): "By combining normalized and unnormalized transport figures of merit…" | E-01 |
| Conclusion 2 (p. 4): "The results demonstrate that intrinsic transport performance alone is insufficient…" | E-04 |
| Conclusion 3 (p. 4): "Within this framework, Ru and Mo emerge as the most promising candidates…" | D-06 |
| Intro, p. 2: "Our results identify Ru and Mo as particularly promising candidates…" | D-07 |
| Intro, p. 2: "By combining independent thermal and electrical transport measurements, this work establishes…" | E-03 |
| Intro, p. 3: "The experimental results qualitatively agree with the model predictions…" | B-05, B-07 |
| Results, p. 3-4: Fig. 3 discussion (Cu highest; W and Ir lower; annealing; Ta layer) | C-01, C-04, C-05, C-06, C-07, C-08 |
| SI p. 5-6: derivation of the FOM | B-01, B-02, B-03, B-04 |
| SI p. 7-10: sensitivity and uncertainty statements; Fig. S5 | A-02, A-03, A-04, A-05, A-07 |

## Reading list for Phase 4

High priority in Phase 1: [4], [15], [12], [5], [17], [18], [19]. Added because a Major severity or a verdict rests on them: [38] and [7] and [37] (A-04: the size of phonon contributions), [8] (E-02), and the uncited barrierless Ru/Mo electromigration paper (D-03). [13] (CRC handbook) has no identifier or text that can be opened and is recorded as unverified. Full text was opened for [4], [15] (arXiv version of the published paper) and [38]; abstracts for the rest (the others are paywalled).
