# Review of "Substrate Miscut-Induced Reduction of Polytype Diversity and Activation of Near-Band-Edge Emission in Epitaxial Two-Dimensional InSe Films"

| | |
|---|---|
| Paper | arXiv:2612.36496v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares InSe films grown by molecular beam epitaxy on GaAs(111)B with and without a 5° miscut. It shows convincingly that the miscut film has tilted van der Waals planes, an aligned smooth surface, no indium droplets, a faster growth rate and an extra PL line at 1.27 eV. It does not show that miscut reduces the number of polytypes: the on-axis film was never examined by STEM, and the miscut result is one labelled column of one image. It therefore also does not show that the 1.27 eV line results from reduced polytype diversity. The identification of that line as near-band-edge emission is open, since it lies 68 meV below the reported bulk free exciton.

**In plain language.** Tilting the substrate slightly clearly changes how this layered semiconductor grows and how it glows. The paper's explanation, that the tilt leaves fewer kinds of crystal stacking and this switches on a new light emission, has not been tested. The new emission may come from defects rather than from the material's basic band gap.

## 2. What the paper establishes

- Lattice match and tilt: the planes follow the miscut, seen by STEM, RHEED and SEM (A-01, A-03, B-02).
- Morphology and growth: aligned surface texture against triangular mounds, lower roughness, no droplets, 3.3 times faster growth (A-04, A-06, A-08, A-09, A-10).
- Structure data: sharp interface, an ε-type stacked segment in the imaged column, γ-consistent XRD positions, Raman modes of InSe, In reflections on the on-axis film, no rotated layers in the imaged column (B-01, B-04, B-05, B-08 to B-11, B-13).
- PL observations: two bands in the miscut film, no 1.27 eV line on-axis, sub-gap bands with sublinear power law (C-01, C-02, C-05, C-10, C-12).
- Miscut matters for this growth (D-04).

Done well: the two films were grown simultaneously; a thicker on-axis film was added to test the thickness explanation; the Fig. 2 column labels let a reader recount the stacking; the paper says that XRD and Raman cannot separate polytypes.

## 3. Main problems

### 3.1 Critical

#### I-1: No like-for-like evidence that miscut reduces polytype diversity (B-07)

No on-axis film was analysed by STEM (p. 5, Fig. 2), though one was grown together with the miscut film. The comparison is imported from Hilse et al. [C-001], who found γ 52 %, β 24 %, ε 24 % in roughly 40 nm films grown at 350 °C after a different surface preparation, with no offcut stated. Any of those differences could matter. Their ε share (24 %) is no higher than the share of ε-type layers in this paper's miscut column (38 %, counted in this review by a different method), so only a reduction of β is suggested. The two surface orientations seen by AFM on the on-axis film concern in-plane domains, not stacking polytypes. The fix is the same STEM statistics on the co-grown on-axis film.

#### I-2: The emission is not shown to result from reduced polytype diversity (D-01)

The two films differ together in orientation, morphology, droplets, thickness and growth rate, and no experiment varies polytype content alone. The discussion words the link as "may account" (p. 9), but the abstract says "As a result". The miscut film itself still has a high density of stacking faults where the line appears. Matched films with measured polytype content, or cathodoluminescence correlated with STEM, would test it.

### 3.2 Major

#### I-3: Film-wide statements about polytypes rest on one column (B-03, B-06)

The column in Fig. 2 has 31 layers, about 26 nm of a 206 nm film (derivation: 31 × 0.83 nm). Of the 29 coloured layers 18 are γ-type and 11 ε-type. One run of five ε-type layers is a clear ε segment; isolated ones may be faults. No β-type rotation appears there, but β domains a few layers thick elsewhere are not excluded. Established: γ-type stacking is the majority, and no rotated layer is seen, in the imaged column.

![Stacking column of Fig. 2](figures/fig2_column.jpg)

*What to look at: green (ε-type) labels are frequent and interleaved with blue (γ-type), with one run of five. From Fig. 2 of Wojnar et al., arXiv:2612.36496v1; cropped to the labelled column and split into its upper (left) and lower (right) halves.*

#### I-4: The 1.27 eV line is not established as near-band-edge emission (C-04, C-11)

Shubina et al. place the bulk free exciton at 1.338 eV at 10 K [C-002]; the line is 68 meV lower (1.338 − 1.270 eV), well beyond the binding energy of 14.5 meV [C-004] or about 20 meV [C-002]. A 206 nm film should show no appreciable confinement shift. The supporting comparison of E_A = 6.4 meV with the bulk exciton binding energy holds only as to order of magnitude. Strain, faulted stacking or defect levels could explain the line; which one is not known. The paper's own wording is more cautious (tentative assignment, possible shallow states) than its abstract and conclusion. A shallow state would count as near the edge only if it, or a strained film's gap, lay close to 1.27 eV, which was not measured. Absorption or PL excitation on the same film would settle it.

#### I-5: Improved structural order is shown for the surface, not the bulk (D-02)

Roughness, droplets and surface alignment improve. XRD and Raman are similar, there is no on-axis STEM, and the miscut column is heavily faulted. In-plane XRD and STEM statistics on both films would settle it.

## 4. Minor and cosmetic points

- Step-flow growth is consistent with the morphology but not singled out (A-05); the "higher orientational order" needs an in-plane scan (A-07).
- The RHEED change over the first 10 nm is not shown (A-02).
- Growth rate: 200 nm in 5 h is 0.67 nm/min, not 1 (A-11). The step-edge explanation of the rate is untested (A-12).
- XRD widths are not quantified (B-12).
- Bare GaAs spectrum not shown (C-03); no common intensity scale for the reference (C-08); thickness control also changed flux ratio (C-07).
- Exponent: the plot reads about 1.1 for the line labelled 1.0 and does not identify band-edge emission (C-09).
- E_A = 6.4 meV is under half the reported bulk exciton binding energy (14.5 to about 20 meV), and no reference is given (C-11).
- Fig. 4a′ peaks at 1.18 eV, not 1.9 eV (C-06).
- "May account" mechanism and the outlook statement are untested (D-03, D-05).
- Presentation: Fig. 4b caption swaps the colours; the quenching formula lacks C; the Fig. 1 caption gives 200 nm for both films; references [19] and [31] are the same work.

## 6. References

[27] supports mixed polytypes on GaAs(111)B only under other conditions, so it supports the paper's use in part. [28] supports its use; it reports 1.23 eV PL for γ-InSe on GaAs(111)B. [21] supports the Raman assignment. A closely related study, InSe on vicinal GaAs(111)B with enlarged single-orientation area (Onomitsu et al., 2025) [C-005], is not cited; only its abstract was read. The binding-energy comparison on p. 8 has no reference.

## 7. Methods

Co-grown controls and the use of several techniques are sound. Gaps: one film of each kind; one STEM column and none on-axis; no uncertainties on fitted quantities; XRD and AFM not described; PL peak separation undescribed; data on request only.

## 8. What would settle the open questions

1. STEM stacking statistics, many columns and depths, on the co-grown on-axis and miscut films. (Resolves I-1 and narrows I-2; smallest set for the Critical findings together with item 2.)
2. PL of films differing only in polytype content, or spatially correlated cathodoluminescence and STEM.
3. Absorption or PL excitation to locate the band edge; fit uncertainties.
4. In-plane XRD φ-scans and peak widths for both films.
5. A repeat growth with matched flux for the thick on-axis control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: planes tilted by the miscut angle | established |
| B-03: γ-InSe predominant | established in part |
| B-06: only γ and ε present | established in part |
| B-07: miscut reduces diversity relative to on-axis | not established |
| C-04: near-band-edge emission emerges | established in part |
| D-01: emission results from reduced polytypes | not established |
| D-02: improved structural order | established in part |
| D-04: miscut is a key growth parameter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice match | 1 | Supported | none | High |
| A-02 | Streaks sharpen in first 10 nm | 1 | Partially Supported | Minor | High |
| A-03 | Streak inclination | 1 | Supported | none | High |
| A-04 | Aligned step morphology | 1 | Supported | none | Medium |
| A-05 | Step-flow mechanism | 2 | Partially Supported | Minor | Medium |
| A-06 | Two pyramid orientations | 1 | Supported | none | Medium |
| A-07 | Higher orientational order | 2 | Partially Supported | Minor | Medium |
| A-08 | rms roughness | 1 | Supported | none | Medium |
| A-09 | Indium droplets | 1 | Supported | none | High |
| A-10 | Rate ratio 3.3 | 2 | Supported | none | High |
| A-11 | Growth rate 1 nm/min | 1 | Contradicted | Minor | High |
| A-12 | Step edges explain the faster growth | 2 | Unsupported | Minor | Medium |
| B-01 | Sharp interface | 1 | Supported | none | High |
| B-02 | Planes tilted by the miscut angle | 1 | Supported | none | High |
| B-03 | γ-InSe predominant | 2 | Partially Supported | Major | Medium |
| B-04 | ε-InSe inclusions | 2 | Supported | none | Medium |
| B-05 | No rotated layers seen | 2 | Supported | none | Medium |
| B-06 | Only γ and ε in the films | 2 | Partially Supported | Major | Medium |
| B-07 | On-axis films are more diverse, so miscut reduces diversity | 2 | Unsupported | Critical | Medium |
| B-08 | Raman modes | 1 | Supported | none | High |
| B-09 | Linewidth and quality | 1 | Supported | none | Medium |
| B-10 | Intensity and thickness | 1 | Supported | none | Medium |
| B-11 | XRD indexing | 1 | Supported | none | High |
| B-12 | Narrow XRD peaks, order on both | 1 | Partially Supported | Minor | Medium |
| B-13 | Indium reflections | 1 | Supported | none | High |
| C-01 | Two peaks in miscut film | 2 | Supported | none | High |
| C-02 | 1.27 eV absent on-axis | 2 | Supported | none | High |
| C-03 | GaAs deep levels | 1 | Cannot Evaluate | Minor | High |
| C-04 | 1.27 eV line is near-band-edge emission | 2 | Partially Supported | Major | Medium |
| C-05 | 1.20 eV band defect-related | 1 | Supported | none | Medium |
| C-06 | Reference band maximum at 1.9 eV | 1 | Contradicted | Cosmetic | High |
| C-07 | Absence is due to miscut, not thickness | 2 | Partially Supported | Minor | Medium |
| C-08 | Reference intensity comparable | 1 | Cannot Evaluate | Minor | High |
| C-09 | Exponent 1.0 indicates near-band-edge | 2 | Partially Supported | Minor | Medium |
| C-10 | Sublinear exponent 0.8 | 1 | Supported | none | Medium |
| C-11 | 6.4 meV matches exciton binding energy | 2 | Partially Supported | Minor | Medium |
| C-12 | Common origin of broad bands | 2 | Supported | none | Medium |
| D-01 | Fewer polytypes cause the emission | 2 | Unsupported | Critical | High |
| D-02 | Improved structural order | 2 | Partially Supported | Major | Medium |
| D-03 | Diversity may weaken on-axis NBE | 2 | Unsupported | Minor | Medium |
| D-04 | Miscut is a key growth parameter | 2 | Supported | none | Medium |
| D-05 | Pave the way to heterostructures | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hilse et al. 2025 | full_text (arXiv v1) | confirmed |
| C-002 | Shubina et al. 2019 | full_text (arXiv v1) | confirmed |
| C-003 | Schmidt et al. 1992 | abstract | confirmed |
| C-004 | Camassel et al. 1978 | abstract | confirmed |
| C-005 | Onomitsu et al. 2025 | abstract | confirmed |
| C-006 | Wojnar et al. 2025 | full_text (arXiv v1) | confirmed |
| C-007 | Balakrishnan et al. 2018 | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists or was supplied; the bare-GaAs spectrum is "not shown".
- Hilse, Shubina and Wojnar [28] were read as arXiv preprints, not the published versions.
- Camassel, Schmidt and Onomitsu were read as abstracts only.
- References [35] and [38] and the background references were not opened; they are the paper's citations for routine assignments that this review checked by recomputation or in other sources. Many background references were not checked at all.
- Figure values were read from the images embedded in the PDF; the STEM layer count uses the paper's own labels and was not re-derived from raw images.
- The core checklist cards' benchmark sources were not opened; no finding rests on them.
