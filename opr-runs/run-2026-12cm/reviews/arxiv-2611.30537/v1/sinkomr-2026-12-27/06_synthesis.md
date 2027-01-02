# Review of "Correlated chemical and displacive disorder in a lithium-rich disordered rocksalt revealed by electron diffuse scattering"

| | |
|---|---|
| Paper | arXiv:2611.30537v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures three-dimensional electron diffuse scattering from Li2.5TiO3F0.5 crystallites, Fourier transforms it (3D-ΔPDF), and reports like-cation first-neighbour and unlike-cation second-neighbour preferences, anion shifts towards Ti and cation shifts. It then builds a two-interaction Monte Carlo model, tests it against X-ray powder PDF and derives lithium-migration statistics. The observations stand: the signs of the two correlations, the anion shift, and the better powder-PDF fit with displacements. The model is weaker than stated. At the chosen parameters its second-neighbour correlation is roughly two to three times too small relative to the first, which the paper does not test numerically. The statements about lithium-migration environments are model inferences: the sign of the 0-TM excess holds up in my own re-runs and the specific values belong to one parameter choice. The 16% tortuosity reduction could not be checked because the paper does not define the measure.

**In plain language.** The researchers used electrons to see how lithium and titanium atoms tend to arrange themselves in a battery material, and how nearby atoms shift. The basic pattern they report is visible in their data. Their simplified computer model captures the direction of each effect but not the strength of one of them. What it implies for lithium movement is a prediction of the model, not a measurement.

## 2. What the paper establishes

- Diffuse rings and stars unlike common published rocksalt patterns, reproduced on a second, larger crystallite (B-01, B-02, A-05).
- Signed occupational correlations: like cations first, unlike cations second (B-06, B-04). The signs alone place a two-interaction model in the J1 < 0, J2 > 0 quadrant (C-01).
- Anions shift towards Ti, with cation shifts (B-07, B-08, C-06, C-04).
- Displacements, with magnitudes taken from the electron data, improve the independent X-ray PDF fit from Rwp 18.62 to 15.16%; cation order alone does little (D-01, D-03, D-04, D-06).
- The interaction-landscape analysis (E-01 to E-04) is internally correct on my recount of the cluster algebra.
- In the model, 0-TM sites and percolation exceed random (F-01, F-02, F-03, F-06). My independent Monte Carlo (12×12×12 cells) gives 0-TM 31.9-32.4% against the paper's 32.2%, and about 97% percolation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The chosen model under-weights the second-neighbour correlation (C-03)

The abstract says the model reproduces the principal features. It reproduces positions and signs. The (±1,0,0) feature, which carries the unlike-second-neighbour result, is much smaller in the model half of Fig. 2b than in the experiment half.

![Fig. 2b: experiment left, model right](figures/fig2b_model_vs_experiment.png)

*What to look at: compare the blue spot at x = -1 (experiment) with x = +1 (model), against the red spots at (±½, ½). From Fig. 2b of Thompson et al., arXiv:2611.30537v1; cropped from the embedded image, unchanged otherwise.*

Readings of this ratio, (100) over (½½0):

| Source | Ratio |
|---|---|
| Experiment, Fig. 1f integrated boxes (colour scale; (100) saturates) | -1.3 or steeper |
| Experiment, Fig. 2b pixel averages | about -1.1 |
| Model, Fig. 2b pixel averages | about -0.4 (-0.2 to -0.5 by window size) |
| My Monte Carlo at J1/T = -0.5, J2/T = +0.5 (correlations only) | -0.53 |

The experimental values are uncertain: the (½00) null is half the size of the (½½0) value (B-05), and dynamical scattering is not estimated. Within the paper's own grid, (-0.5, 0.75) gives -1.4 in my runs, with 0-TM still above random (31.2%), so a better-fitting model may well keep that result. The paper's statements that the parameters are not unique (pp. 4, 6) do not cover this mismatch. A fit of J1 and J2 to the integrated values, with a model integrated map beside Fig. 1f, would settle it.

#### I-2: The 0-TM result is a model inference, not direct experimental evidence (F-05)

The introduction calls the increased 0-TM population "direct experimental evidence". The experiment constrains pair correlations. A tetrahedron is a four-site object whose statistics come from Monte Carlo of a pair-only Hamiltonian with parameters chosen by eye. What is established is experimental evidence for like-cation first neighbours, which pair models translate into more 0-TM sites (in my runs, 27.8% or more against 26.0% random for every J1 < 0, J2 > 0 point tried). A probe of four-site environments, or a model with a tetrahedron term fitted to the data, would test it.

#### I-3: The tortuosity reduction cannot be evaluated (F-04)

The results and conclusion report about 16% lower tortuosity than for random cation mixing. The text and supplement give no definition, algorithm, figure or uncertainty. The code repository cited on p. 10 was not used in this review, so it may hold the definition. Putting the definition, both values and their scatter in the paper would settle it.

## 4. Minor and cosmetic points

- D-02: a short correlation range does not by itself show the crystallites represent the bulk, and the powder PDF hardly responds to cation order (Rwp 18.87 to 18.62%). Seven crystallites with representative patterns (p. 3) support the transfer; the paper should say how many showed the signature.
- A-01: XRD shows phases, not the Li or F content of the rocksalt phase.
- A-06: punch and fill parameters are not varied.
- B-05: the (½00) null reads -0.40 of full scale, and (1,½,0) +0.24; "slight" understates this.
- C-02: no agreement measure for the parameter grid.
- C-05: the 0.1 Å shift is chosen by eye.
- C-07: the 0.025 Å Ti-Ti mode is not shown to be needed.
- D-05: no random-cation-plus-displacement PDF control.
- E-05: the strain explanation is a hypothesis, as p. 9 says.
- A-07: the Fig. 1 caption writes 1 r.l.u. ≈ 4.1 Å where a unit cell is meant.
- p. 4: ref. [9] is a simulation study and cannot show that pair terms account for the correlations observed here.
- p. 7: the pair-interaction transform is labelled q; J(q) appears to be meant.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Refs. [4], [12], [26] and [35] support their use (the first from its abstract). [3] and [9] support it in part. [10] could not be judged from its abstract. No retraction was found on the records that resolved; ref. [24] carries a published correction and no claim here depends on it. [9], [3], [26] and [35] were read as preprints and [12] as an accepted manuscript.

## 7. Methods

Sound: replication on a second crystallite; clearly described punch-and-fill and integration; independent X-ray test with magnitudes not fitted to it; converged Monte Carlo. Gaps: composition measurement (Topic 1), no dynamical-scattering estimate (Topic 2), no processing-robustness test or numerical integrated values (Topic 3), model selection by eye (Topic 4), no isolating PDF control (Topic 5), tortuosity undefined (Topic 6), raw data and processing code not public (Topic 7).

## 8. What would settle the open questions

No claim is Critical. In order of weight:

1. Tabulate experimental and model integrated 3D-ΔPDF values with uncertainties, and fit J1, J2 (or α1, α2) to them (I-1).
2. Define tortuosity, recompute it with 0-TM and percolation over the fitted parameter range, and test a four-site term (I-2).
3. Report how many crystallites were screened, and measure Li and F content (D-02, A-01).
4. Add the random-cation-plus-displacement PDF fit and a fit without the Ti-Ti mode.
5. Vary the punch parameters and simulate dynamical scattering for one thickness.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: 3D-ΔPDF resolves occupational and displacive correlations | established |
| B-06: like first, unlike second neighbours | established |
| B-07: anions shift towards Ti | established |
| C-06: accompanying cation displacements | established |
| C-03: minimal model reproduces principal features | established in part |
| D-03: better powder-PDF agreement | established |
| F-02: above-random 0-TM in constrained configurations | established |
| F-05: direct experimental evidence on 0-TM | established in part |
| F-07: route to constrain atomistic models | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD shows the target composition | 1 | Partially Supported | Minor | High |
| A-02 | Lattice parameter | 1 | Supported | - | High |
| A-03 | STEM-EDX F/Ti ratio | 1 | Supported | - | Medium |
| A-04 | Model insensitive to composition | 1 | Supported | - | Medium |
| A-05 | Two crystallites agree | 1 | Supported | - | High |
| A-06 | Bragg removal by seed-skewness punch | 1 | Partially Supported | Minor | Medium |
| A-07 | Reciprocal lattice unit in caption | 1 | Contradicted | Cosmetic | High |
| B-01 | Diffuse rings in [100] | 1 | Supported | - | High |
| B-02 | Morphology differs from common DRX | 2 | Supported | - | Medium |
| B-03 | 3D-ΔPDF resolves both kinds of correlation | 2 | Supported | - | Medium |
| B-04 | Box integration removes displacement | 1 | Supported | - | High |
| B-05 | Integration error is small | 2 | Partially Supported | Minor | Medium |
| B-06 | Like first, unlike second neighbours | 2 | Supported | - | Medium |
| B-07 | Anions move towards Ti | 2 | Supported | - | High |
| B-08 | Which vectors carry displacement | 1 | Supported | - | High |
| C-01 | Signs fix the interaction quadrant | 2 | Supported | - | High |
| C-02 | Neighbouring parameters fit equally | 2 | Partially Supported | Minor | Medium |
| C-03 | Minimal model reproduces the data | 2 | Partially Supported | Major | Medium |
| C-04 | Anion shift dominates the change | 1 | Supported | - | High |
| C-05 | Anion shift of about 0.1 Å | 2 | Partially Supported | Minor | Medium |
| C-06 | Cation displacements accompany the anions | 2 | Supported | - | Medium |
| C-07 | Ti-Ti first neighbours separate | 2 | Unsupported | Minor | Medium |
| D-01 | Average structure fails below 5 Å | 1 | Supported | - | High |
| D-02 | Crystallites are representative | 2 | Partially Supported | Minor | Medium |
| D-03 | Model improves powder-PDF agreement | 2 | Supported | - | High |
| D-04 | Cation order alone is insufficient | 2 | Supported | - | High |
| D-05 | PDF further validates the model | 2 | Partially Supported | Minor | High |
| D-06 | First peak shifted to shorter r | 1 | Supported | - | High |
| E-01 | One continuous J1-J2 landscape | 2 | Supported | - | High |
| E-02 | Tetrahedra under J1 | 1 | Supported | - | High |
| E-03 | Morphology alone does not fix transport effect | 1 | Supported | - | High |
| E-04 | Negative J1 with positive J2 | 2 | Supported | - | High |
| E-05 | Strain explains the second-neighbour sign | 2 | Partially Supported | Minor | Medium |
| F-01 | 0-TM fraction of the model | 2 | Supported | - | High |
| F-02 | Above-random 0-TM population | 2 | Supported | - | High |
| F-03 | Larger percolating network | 2 | Supported | - | High |
| F-04 | Lower tortuosity | 2 | Cannot Evaluate | Major | High |
| F-05 | Direct experimental evidence on 0-TM | 2 | Partially Supported | Major | High |
| F-06 | Agreement with Liu et al. | 2 | Supported | - | Medium |
| F-07 | A route to constrain atomistic models | 2 | Supported | - | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Small 22, e14811 (2026), read as arXiv:2508.08112v1 | full_text | confirmed |
| C-002 | Ji et al., Nat. Commun. 10, 592 (2019), read as arXiv:1806.06096v1 | full_text | confirmed |
| C-003 | Sun et al., J. Am. Chem. Soc. 145, 11717 (2023) | full_text | confirmed |
| C-004 | Szymanski et al., Chem. Mater. 35, 4922 (2023) | abstract | confirmed |
| C-005 | Ouyang et al., Adv. Energy Mater. 10, 1903240 (2020) | abstract | confirmed |
| C-006 | Roth et al., IUCrJ 8, 695 (2021), read as arXiv:2103.08543v1 | full_text | confirmed |
| C-007 | Schmidt et al., Nat. Commun. 14, 6512 (2023), read as arXiv:2305.02180v1 | full_text | confirmed |

"full_text" for longer sources means the file was opened and the sections bearing on the use were read.

## Appendix C: Limits of this review

- The raw diffraction data were not examined (private link). The authors' GitHub repository is outside what this review was permitted to read, and nothing from it is used (see 07_verification.md).
- Values from Figs. 1f, 2b and 2f were read from colours and pixels. The colour scale clips at ±1.
- My Monte Carlo is an independent re-implementation of Eq. 1 and of the displacement rules on a smaller cell (12×12×12). I did not compute diffuse scattering or a PDF from it.
- Tortuosity was not checked.
- Published versions of several sources were not opened (Appendix B). Ref. [40], the ionic-radius reference and most background references were not read.
- Supplementary material was supplied in the PDF and nothing referenced is missing.
