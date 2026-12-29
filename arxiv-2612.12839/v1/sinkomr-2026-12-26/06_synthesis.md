# Review of "Ultra-high-capacity and Stable Cathodes for Sodium-ion Batteries Discovered by Lifecycle-aware Active Learning"

| | |
|---|---|
| Paper | arXiv:2612.12839v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material (Notes S1–S2, Figs. S1–S45, Tables S1–S16) was not part of the arXiv submission, so claims resting only on it could not be judged.

## 1. Summary

The paper reports a closed loop that predicts capacity and retention of P2 sodium layered oxides from composition, processing and test protocol, makes twelve compositions, and finds one (R3-4) with 203 mAh/g, 98.9 % retention over 100 cycles and very long high-rate life, attributed to Cu-rich layers that pin the structure. The twelve measured values, the Cu-free control comparison and several long cycling curves are real content. The claims built on them are wider than the evidence. On the twelve selected cathodes the model does no better than predicting their average, although four further "OOD" compositions in Table 1 show some skill for retention. The mechanism in the abstract is at most compatible with the data: the strain map lacks a stated component and reference, pinning is not tested, and no measurement shows irreversible transitions being suppressed. The headline numbers come from single half cells with key conditions unstated, and the 4000-cycle result is only in missing material. No finding is rated Critical, because a narrower form of each headline claim that was judged stands; the most important single point is that the abstract's structural explanation is not established.

**In plain language.** The authors used a computer model to suggest battery materials and then made twelve of them. Several performed well in small test cells. The paper does not yet show that the model can tell the good new materials from the less good ones, or why the best one lasts longer. Some statements disagree with the paper's own figures.

## 2. What the paper establishes

- The literature dataset has the stated size and coverage, and all twelve new compositions are more complex than any record in it (A-01, A-02).
- The quoted average errors on the twelve cathodes follow from Table 1 (A-06).
- Cu ranks first in the model's SHAP attribution (A-11).
- On four compositions marked "OOD" in Table 1 the retention predictions follow the measurements (A-08).
- In one cell of each, R3-4 fades less than the Cu-free control at 0.1 C and 10 C and recovers well after a rate test (C-07, C-08, C-10); one 1.5 Ah pouch cell keeps about 94 % over 300 cycles (C-13).
- XRD shows a small c-axis expansion with Cu (D-01); EDS shows no clear layering of the other elements (D-07).
- Ni and Fe K edges change with charge and Cu barely does (E-02); Mn XAS changes less after cycling in R3-4 (E-06).
- The round-by-round predicted front and the filtering procedure are reported as such (B-03, B-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The strain-pinning explanation is not established (D-06, D-05, E-05)

Fig. 5G does show negative bands on both sides of one bright layer, which under the usual convention is compression, as the text says. But it names no strain component, reference region or sign convention, the positive core (about +0.3) is very large for a lattice strain, and a filtering artefact is not excluded. The paper reports a reversible P2-OP4-P2 transition in both R3-4 and the Cu-free sample (p. 16), so no irreversible transition is shown to be suppressed. No measurement follows the Cu layers during cycling. What stands is narrower: R3-4, which has at least one Cu-enriched layer, changes its lattice less than the control in one cycle to 4.2 V and degrades less. Bulk Cu substitution, a different amount of Na removed or minor impurities could also produce this. **To resolve:** labelled strain maps with line profiles, and a comparison at fixed bulk composition with and without the layers.

#### I-2: The model's ability on new samples is overstated (A-03, A-07, A-08, C-03)

Recomputed from Table 1, R² on the twelve cathodes is −0.03 for retention and −0.32 for capacity, and predicting their mean gives a mean absolute percentage error of 4.7–4.8 %, the same as the model's 4.8–5.2 %. The errors are small because the twelve values are close together. Table 1's four "OOD" rows, which the text does not describe, give retention R² 0.78 but capacity R² −2.2. The later literature records do show a relation (Fig. 3B), so a narrower statement holds. The cross-validation is not said to be grouped by study, which leaves the gain from processing and protocol inputs (retention R² 0.67 to 0.88) open to leakage [C-002]; the capacity gain is in missing figures. The "matched conditions" result (p. 10) compares measurements with predictions: R3-4's own predicted retention (89.3 %) is below the predicted literature maximum (91.8 %). **To resolve:** grouped cross-validation, trivial baselines and rank metrics.

#### I-3: The 203 mAh/g is a single half-cell value that uses sodium the material does not contain (C-04)

One electron per formula unit is 261.6 mAh/g for R3-4 (M = 102.45 g/mol), so 203 mAh/g is 0.776 Na while the solid holds 0.66 Na (172.7 mAh/g). The extra can come from the Na-metal counter electrode on discharge, which a full cell does not offer. The initial Coulombic efficiency of about 104 % in Fig. 4A (about 98 % in Fig. 4D) also implies a first charge of about 196–207 mAh/g, 13–20 % above the sodium inventory, so parasitic charge or a different composition is involved. No window, cell count or scatter is given for this value. **To resolve:** first-cycle curves with window, the measured composition (table S16, not supplied) and replicate cells.

#### I-4: The cycling headlines lack their evidence or conditions (C-05, C-06)

98.85 % after 100 cycles at 1 C is one bar in Fig. 4B with no voltage window or replicates; at 1 C the capacity is about 130 mAh/g, not 203, and at 0.1 C the same material keeps 89.7 % after 50 cycles. The 0.009 % per cycle over 4000 cycles at 20 C (about 64 % retention) appears only in figs. S39–S40, which are missing: it cannot be evaluated. **To resolve:** supply the curves, windows, loadings and replicate cells.

#### I-5: The comparison with the literature is overstated (C-01, C-02)

The count of ten of twelve follows from nominal values in Fig. 3F, but three pass by a few mAh/g or less and the literature points mix protocols: Ref. 39 reports retention over 80 cycles at 10 mA/g [C-009], not 100 cycles at 1 C. The "70 % higher capacity and 155 % higher retention" are margins at matched values (Fig. 3F arrows): against the one point of equal retention (Ref. 38) and the one of similar capacity (Ref. 8). R3-4 does not exceed the best plotted capacity (206 mAh/g) or, measurably, the best retention (about 99 %). Neither end point could be checked in full [C-008, C-006]. Refs. 37 and 39 also report initial capacities of about 210 and 214 mAh/g [C-007, C-009].

#### I-6: Phase purity of the twelve and the extent of the Cu-rich layers are not shown (B-06, D-04)

Fig. 5H shows one Cu-enriched line in one field of view; how common such layers are is unknown. The refinements for all twelve samples are not supplied.

#### I-7: The in situ lattice numbers contradict their own description (E-04)

The text reports c-axis contraction of 1.76 % and 2.35 %; Fig. 7B plots these as positive (expansion) and monotonic, while the (002) peak in Fig. 7A, C first moves down and then up in angle. The quoted volume changes (1.71 %, 2.79 %) agree, or nearly agree (2.5 % computed for Cu-free), with c expanding; with the stated contraction V would change by about 5 % and 7 %. The smaller (002) swing of R3-4 (0.59° against 0.94°) does stand.

![Fig. 7A–D of the paper](figures/fig7AD.jpg)

*What to look at: note (002) in A moving first to lower and then to higher angle, and Δc/c in B rising as a positive number. From Fig. 7 of Dong et al., arXiv:2612.12839v1; cropped to panels A–D.*

#### I-8: Post-cycling integrity and oxygen reversibility (E-07, E-08)

The enlarged view of cycled R3-4 in Fig. 7I has a long crack-like dark band, although the text says there is no microcrack formation; in the Cu-free panel thinner dark lines are labelled "nano cracks". R3-4 does look less fragmented than the control. "Highly reversible anionic redox" has no data beyond the second charge.

![Fig. 7I, J of the paper](figures/fig7IJ.jpg)

*The dark band across the enlarged R3-4 view (top right). From Fig. 7 of Dong et al., arXiv:2612.12839v1; cropped to panels I and J and enlarged.*

#### I-9: Neither Ψ nor the loop is tested against an alternative (B-02, F-01)

Ψ's constants are not given, its two variance terms have different units, and no synthesis or ablation tests what it is meant to select. No baseline selection strategy was run, so "accelerated" discovery has not been measured.

## 4. Minor and cosmetic points

- Weak XRD reflections, mainly in the Cu-free trace (near 37, 38 and 43°), are not indexed (D-02).
- The two MAPE values for the representative split are swapped relative to Fig. 3B (A-05).
- Fig. 1A shows a search space of 2 x 10^14; the text says 2 x 10^13 (B-01).
- "Outperforming all competing approaches" needs tuning and fold details (A-04).
- Ensemble uncertainties look too narrow: 5 of 24 values lie beyond two uncertainties (A-09).
- The Fig. 3C "score" is undefined (A-10).
- "Strategic exploration" is not testable from a UMAP plot (B-05).
- Periodicity of the contrast is not measured (D-03); OP4 is not indexed (E-03); the oxygen-redox feature is faint and unquantified (E-01).
- "Unprecedented" 4000 cycles has no comparison shown (C-14).
- GITT/impedance, the literature comparison table and the pouch energy density (171.3 Wh/kg) could not be evaluated (C-09, C-11, C-12).
- Table 1's four "OOD" rows are not explained in the text; Ref. 42 is not cited in the text; Fig. 5B is called electron diffraction in the caption and a Fourier transform in the text; Fig. 7I is called atomic resolution but shows no atomic columns.

## 6. References

All checked records match the list. Ref. 37 supports the plotted point for its doped sample [C-007]; Ref. 39 supports its point only in part, with a different protocol [C-009]; Ref. 40's abstract supports the retention [C-010]. Refs. 8, 38 and 41, which carry the ends of the literature front, could not be read in full (publisher pages closed, no open copy found); the Ref. 8 abstract reports 118 mAh/g for its headline material, so the plotted 206 mAh/g is worth checking [C-006]. Ref. 25 (read as a preprint) supports the search method as a method [C-012]; Ref. 43 concerns early-cycle curves of Li-ion cells, a weaker precedent than the sentence suggests [C-014]. Ref. 36 was read only as an abstract [C-013].

## 7. Methods

- Electrochemistry: recipe and electrolyte reported; windows for screening and long-cycle tests, cell counts and pouch construction missing [C-001].
- Model: holding back later literature records is sound; grouping, baselines, code and data missing [C-002].
- Selection: no control arm; Ψ and grid constants missing.
- Diffraction: refinements missing; sign inconsistency [C-003].
- Microscopy: good atomic-resolution images, but one region and an unlabelled GPA map [C-005, record only].
- Spectroscopy: XAS comparisons clear; mRIXS qualitative [C-004].
- Availability: data on request; supplement, source data and code absent.

## 8. What would settle the open questions

1. The smallest set for the structural explanation: strain-component maps with line profiles over several particles, and long-cycle in situ diffraction of samples with and without Cu layers at equal bulk composition.
2. Replicate R3-4 and control cells with stated windows, first-cycle curves and ICP composition.
3. Supplementary file, dataset and code.
4. Grouped cross-validation, baselines and rank correlation.
5. Corrected Δc/c values and their sign.
6. Crack statistics before and after cycling.
7. A baseline selection arm and a test of Ψ.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: processing and protocol inputs raise accuracy | established in part |
| A-07: the model generalizes to unseen samples | established in part |
| C-01: 10 of 12 surpass the literature front | established in part |
| C-04: 203 mAh/g at 0.1 C | established in part |
| C-05: 98.9 % after 100 cycles at 1 C | established in part |
| C-06: 0.009 % per cycle over 4000 cycles at 20 C | not established |
| D-04: Cu-rich coherent layers | established in part |
| D-06: strain fields pin slabs and suppress irreversible transitions | established in part (compatibility only; the mechanism is untested) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | dataset counts | 1 | Supported | none | High |
| A-02 | coverage of five-element records | 1 | Supported | none | High |
| A-03 | CPP inputs raise cross-validated R2 | 2 | Partially Supported | Major | Medium |
| A-04 | LaSAN beats all baselines | 2 | Partially Supported | Minor | Medium |
| A-05 | representative-split scores | 1 | Contradicted | Minor | High |
| A-06 | external MAPE values | 2 | Supported | none | High |
| A-07 | generalization to unseen samples | 2 | Partially Supported | Major | High |
| A-08 | results show the model captures physical trends | 2 | Partially Supported | Major | Medium |
| A-09 | ensemble uncertainties | 1 | Partially Supported | Minor | Medium |
| A-10 | Ni-Fe-Mn score surfaces | 2 | Partially Supported | Minor | Medium |
| A-11 | SHAP ranks Cu first | 1 | Supported | none | High |
| B-01 | size of the search space | 1 | Contradicted | Minor | High |
| B-02 | what Ψ selects for | 2 | Unsupported | Major | High |
| B-03 | Ψ filter leaves about 400, four made | 1 | Supported | none | Medium |
| B-04 | predicted front moved between rounds | 1 | Supported | none | Medium |
| B-05 | progression shows strategic exploration | 2 | Unsupported | Minor | Medium |
| B-06 | all twelve phase-pure P2 | 2 | Cannot Evaluate | Major | High |
| C-01 | 10 of 12 beyond the literature front | 2 | Partially Supported | Major | High |
| C-02 | 70 % and 155 % above the best reported | 3 | Partially Supported | Major | Medium |
| C-03 | beyond the predicted literature maxima | 3 | Unsupported | Major | High |
| C-04 | 203 mAh/g at 0.1 C | 3 | Partially Supported | Major | Medium |
| C-05 | 98.9 % after 100 cycles at 1 C | 3 | Partially Supported | Major | Medium |
| C-06 | 0.009 % per cycle over 4000 cycles at 20 C | 3 | Cannot Evaluate | Major | High |
| C-07 | Cu-free comparison | 1 | Supported | none | Medium |
| C-08 | rate recovery | 1 | Supported | none | Medium |
| C-09 | GITT and impedance | 1 | Cannot Evaluate | Minor | High |
| C-10 | 1200 cycles at 10 C | 2 | Supported | none | Medium |
| C-11 | compares favorably with recent oxides | 2 | Cannot Evaluate | Minor | High |
| C-12 | 171.3 Wh/kg pouch cell | 2 | Cannot Evaluate | Minor | High |
| C-13 | pouch cycling | 2 | Supported | none | Medium |
| C-14 | unprecedented 4000 cycles | 3 | Unsupported | Minor | Medium |
| D-01 | c-axis expansion with Cu | 1 | Supported | none | Medium |
| D-02 | both materials phase-pure P2 | 1 | Partially Supported | Minor | Medium |
| D-03 | periodic heterogeneity | 2 | Partially Supported | Minor | Medium |
| D-04 | Cu-rich coherent layers | 2 | Partially Supported | Major | Medium |
| D-05 | compressive strain around the layers | 2 | Partially Supported | Major | Medium |
| D-06 | strain pins slabs and suppresses irreversible transitions | 2 | Partially Supported | Major | Medium |
| D-07 | other elements homogeneous | 1 | Supported | none | Low |
| E-01 | lattice oxygen is involved | 2 | Partially Supported | Minor | Low |
| E-02 | Ni and Fe active, Cu little | 2 | Supported | none | Medium |
| E-03 | P2-OP4-P2 via P2/O2 intergrowth | 2 | Partially Supported | Minor | Medium |
| E-04 | c contraction 1.76 % against 2.35 % | 2 | Contradicted | Major | High |
| E-05 | Cu layers act as rigid pins | 2 | Unsupported | Major | High |
| E-06 | Mn environment preserved | 2 | Supported | none | Medium |
| E-07 | no microcracks in cycled R3-4 | 2 | Contradicted | Major | Medium |
| E-08 | highly reversible anionic redox after cycling | 2 | Unsupported | Major | High |
| F-01 | accelerated, interpretable, scalable discovery | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cao et al., Nat. Nanotechnol. 2019 | full_text | confirmed |
| C-002 | Kapoor and Narayanan, Patterns 2023 | abstract | confirmed |
| C-003 | Toby, Powder Diffr. 2006 | abstract | confirmed |
| C-004 | Dai et al., Joule 2019 | full_text | confirmed |
| C-005 | Hÿtch et al., Ultramicroscopy 1998 | metadata | unverified |
| C-006 | Ref. 8, Liu et al. 2023 | abstract | confirmed |
| C-007 | Ref. 37, Zhu et al. 2022 | full_text | confirmed |
| C-008 | Ref. 38, Wen et al. 2019 | abstract | confirmed |
| C-009 | Ref. 39, Yang et al. 2019 | full_text | confirmed |
| C-010 | Ref. 40, Liu et al. 2025 | abstract | confirmed |
| C-011 | Ref. 41, Jeong et al. 2025 | metadata | unverified |
| C-012 | Ref. 25, Wei et al. 2025 | full_text | confirmed |
| C-013 | Ref. 36, Zhao et al. 2020 | abstract | confirmed |
| C-014 | Ref. 43, Zhang et al. 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material: B-06, C-06, C-09, C-11, C-12 could not be judged, and capacity ablation, curves and refinements behind other claims were not seen.
- Refs. 8, 38 and 40 were read only as abstracts, Ref. 36 as an abstract (two repository copies were refused by the network policy of this session), Ref. 41 not at all; Refs. 25 and 43 as preprints and Ref. 39 as a repository submitted version. Ref. 27 was not opened.
- The GPA method reference was confirmed only as a record.
- Values read from plots carry reading errors of about ±1 % (Coulombic efficiency), ±1 mAh/g (Fig. 3F) and ±0.5° (Fig. 5A peak positions).
- The literature dataset is not available, so the front and the dataset counts were checked only against the figures.
