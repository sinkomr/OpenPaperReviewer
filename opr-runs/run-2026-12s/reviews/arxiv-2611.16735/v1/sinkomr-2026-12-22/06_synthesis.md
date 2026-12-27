# Review of "Tailored magnetic domain-wall ratchet effects through density gradients in triangular-hole arrays"

| | |
|---|---|
| Paper | arXiv:2611.16735v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper patterns amorphous CoZr films with triangular holes whose spacing or size is graded, images domain walls with Kerr microscopy and XMCD-PEEM, and reports depinning fields. The imaging results stand: in cooperative arrays only the wall moving toward the triangle tips advances, and in competing arrays the gradient makes the other wall move first, backward. Two broader statements go further than the data: that gradients substantially reduce stochasticity and give deterministic control, and that array periodicity enters a scaling law. The reasons are that the paper's own Figs. 7 and 11 show field spreads of 0.2–0.3 mT in graded arrays, and that the scaling law fits barely better with periodicity than without it (refit by this review of points read from Fig. 11). The rigid-wall description holds as a description with fitted parameters.

**In plain language.** The authors cut grids of tiny triangular holes into a magnetic film and watched magnetic boundaries move through them. Changing how crowded the holes are can make a boundary move the "wrong" way, and the pictures show this clearly. The claims that this makes the motion very repeatable, and that the spacing between hole tips matters in its own right, are much less secure.

## 2. What the paper establishes

- Wall motion toward the triangle tips in periodic arrays (B-01, B-05) and only in that direction in cooperative arrays (D-01, D-02).
- Backward propagation in competing arrays, driven by the gradient, with mirrored designs as a good internal control (D-03, D-04, D-05). The local asymmetry itself is not reversed.
- Depinning fields that scale mainly with 1/bx, with similar forward slopes for both triangle sizes, nonzero intercepts, and a backward/forward slope ratio of about 1.3, well below the narrow-wall elastic value of 2.24 (F-02, F-03, F-04, F-06, F-07).
- A rigid-wall form with fitted parameters that describes the fields and, unlike the elastic form, accommodates the measured backward/forward ratio (F-08).
- Qualitative wall textures: cross-ties and edge half-antivortices around the holes (C-01, C-03, C-04).
- Uniaxial film anisotropy, documented in the supplement (A-02). The geometric prediction H_F/H_B = sin θ is correctly quoted (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Reduced stochasticity and determinism are shown only in part (E-03, E-05)

The support is one comparison (Fig. 9): the two half-loops of one graded array agree within about 0.08 mT, against a 0.39–1.04 mT range in one periodic array. The two statistics differ (two values against a whole array), and the periodic range rests largely on two low points. Elsewhere in the paper graded arrays scatter more: row 4 of the Fig. 7 cooperative C array depins at about 0.61 and 0.83 mT on the two branches; D-type and E-type points in Fig. 11 span about 0.3 mT at fixed bx. These spreads match the backward/forward separation of 0.13–0.29 mT. Methods says further loops gave equivalent results, but they are not shown. Narrower statement: gradients control the direction and order of propagation, and in at least one array tighten the agreement between branches. Repeated loops with per-row distributions would settle it.

#### I-2: The periodicity term of the scaling law is not supported (F-09, F-10)

Points read from Fig. 11 reproduce H·bx = 3.89 + 0.01 p·bx with R² = 0.76. The same form with bx in place of p·bx also gives 0.76 (0.73 against 0.75 with residuals in log H·bx), and allowing the intercept to depend on b without p gives 0.82. The related conclusion that periodicity influences depinning through the V–AV structure (F-10, Unsupported) is an untested hypothesis: the field difference between triangle sizes at matched bx can come from size as well as from p = bx + b. Narrower statement: H·bx rises roughly linearly with bx or p·bx, a usable interpolation over the measured range. Matched bx at three or more triangle sizes would help separate the two.

## 4. Minor and cosmetic points

- H_B − H_F is 0.13–0.29 mT (19–60%), with overlap only for bx = 9.1–16.8 µm, not 0.1–0.2 mT over the whole range (E-01).
- The order-of-magnitude dispersion ratio compares unlike statistics (E-02).
- 5 µm periodic fields are about 0.6–0.7 of the 2.5 µm ones, not nearly half (B-02).
- Cycle-to-cycle variability and the larger scatter of edge rows are stated without data (B-03, D-06); attribution to intrinsic disorder is untested (B-06).
- Free-film pair density is about 0.5–1 per µm in the one image, so the reduction between holes is uncertain (A-03, C-02).
- The stated cause of the reduced scatter, density variation fixing the length between holes, is not tested; periodic arrays also fix that length (E-04).
- The rigid-wall parameters σ0, δ and σ′ are set from the fitted data, so the agreement is not an independent test; forward fields alone are fitted nearly as well by C/(bx + w) with no intercept (F-05, F-08).
- The half-antivortex recombination pathway is inferred from static images (C-05).
- Cross-ratchet suppression appears only in the conclusions, without data (F-11).
- Fig. 11 caption mentions blue periodic points that are not visible, and calls the curves fits "in the log–log scale" although they are linear fits drawn on log axes.
- The text writes ΔL_DW where L_DW = bx + 2Δz tan θ is meant; the relation between x in Table I and bx is not written out; film coercivity differs between Kerr, SQUID and MOKE values without comment.
- No data or code availability statement; the fifteen arrays are not listed.

## 6. References

Refs. 16 and 10 were read in full and support their use; ref. 16 also reports that finite wall width does not significantly change the elastic forward/backward asymmetry. Refs. 19 and 32 were read as abstracts: 32 supports its use for free walls, 19 does not settle the cited point. Refs. 14, 18 and 20 were not opened.

## 7. Methods

Kerr imaging of wall position, mirrored gradient designs and supplementary film characterization are sound. Gaps: one loop per array, row exclusions without shown data, no coefficient uncertainties, no comparison of fit forms, and free parameters taken from the fitted data.

## 8. What would settle the open questions

1. (Resolves I-1) Many field cycles on a periodic and a graded array with matched b and bx; per-row switching-field distributions with identical exclusions.
2. (Resolves I-2) The table of points behind Fig. 11, fits with and without p, and arrays with matched bx and three or more values of b (p = bx + b cannot vary with both fixed).
3. (Tests the rigid-wall account) Micromagnetic or independent measurement of δ and σ(z); competing arrays with b = 2.5 µm.
4. A field series in XMCD-PEEM following one wall across a row.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Cooperative arrays: forward only | established |
| D-02: Gradient reinforces the ratchet | established |
| D-03: Competing arrays: top wall moves first | established |
| D-04: Inverse ratchet and access to backward propagation | established |
| E-03: Reduced stochasticity and reproducibility | established in part |
| E-05: Deterministic control | established in part |
| F-08: Rigid-wall model describes the fields | established |
| F-09: Empirical scaling law | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Array design | 1 | Supported | none | Medium |
| A-02 | Film anisotropy | 1 | Supported | none | High |
| A-03 | Vortex density in the free film | 1 | Partially Supported | Minor | Low |
| A-04 | Backward propagation not previously accessed | 2 | Cannot Evaluate | Minor | Low |
| A-05 | Novelty of graded asymmetric arrays | 2 | Supported | none | Low |
| A-06 | Dispersion in periodic arrays | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Sequence in periodic arrays | 1 | Supported | none | High |
| B-02 | Size dependence of periodic pinning fields | 1 | Partially Supported | Minor | Medium |
| B-03 | Row and cycle variability | 1 | Partially Supported | Minor | High |
| B-04 | Ideal periodic arrays in simulation | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Preferred direction | 1 | Supported | none | High |
| B-06 | Disorder dominates | 2 | Partially Supported | Minor | Medium |
| C-01 | Charge at tips and bases | 1 | Supported | none | Medium |
| C-02 | Fewer vortex pairs between holes | 2 | Partially Supported | Minor | Low |
| C-03 | Half-antivortices at base corners | 1 | Supported | none | Medium |
| C-04 | Lower wall is a cross-tie matched to the period | 2 | Supported | none | Medium |
| C-05 | Half-antivortex recombination | 2 | Unsupported | Minor | Medium |
| D-01 | Cooperative arrays: forward only | 2 | Supported | none | High |
| D-02 | Gradient reinforces the ratchet | 2 | Supported | none | Medium |
| D-03 | Competing arrays: top wall moves first | 2 | Supported | none | High |
| D-04 | Inverse ratchet and access to backward propagation | 2 | Supported | none | High |
| D-05 | Origin of backward motion | 2 | Supported | none | High |
| D-06 | Edge rows excluded for scatter | 1 | Unsupported | Minor | High |
| E-01 | Separation of backward and forward fields | 2 | Partially Supported | Minor | High |
| E-02 | Dispersion versus periodic array | 2 | Partially Supported | Minor | High |
| E-03 | Reduced stochasticity and reproducibility | 2 | Partially Supported | Major | High |
| E-04 | Cause of reduced stochasticity | 2 | Unsupported | Minor | Medium |
| E-05 | Deterministic control | 2 | Partially Supported | Major | High |
| F-01 | Elastic-wall prediction | 1 | Supported | none | High |
| F-02 | Spacing governs the fields | 2 | Supported | none | High |
| F-03 | Common forward slope | 2 | Supported | none | High |
| F-04 | Backward/forward slope ratio | 2 | Supported | none | Medium |
| F-05 | Effective wall width | 2 | Partially Supported | Minor | High |
| F-06 | Nonzero intercepts | 2 | Supported | none | Medium |
| F-07 | Range and triangle size | 1 | Supported | none | Medium |
| F-08 | Rigid-wall model describes the fields | 2 | Supported | none | Medium |
| F-09 | Empirical scaling law | 2 | Partially Supported | Major | High |
| F-10 | Periodicity influences depinning | 2 | Unsupported | Major | High |
| F-11 | Cross-ratchet suppression | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Marconi et al. 2011 | full_text | corrected |
| C-002 | Pérez-Junquera et al. 2008 | full_text | confirmed |
| C-003 | Alija et al. 2009 | abstract | confirmed |
| C-004 | Donahue 2012 | abstract | confirmed |
| C-006 | Al Bahri et al. 2026 | full_text | confirmed |
| C-007 | Herrero-Albillos et al. 2018 | metadata | unverified |
| C-008 | Gomez et al. 2011 | metadata | unverified |
| C-009 | Pérez-Junquera et al. 2006 | metadata | unverified |

## Appendix C: Limits of this review

- Refs. 14, 18 and 20 could not be opened; several publisher and repository hosts were blocked. Ref. 19 and ref. 32 were read as abstracts only.
- Values from plots were read from the figure images (about ±0.01 mT for fields). The refits use this review's point reading, not the authors' data; overlapping symbols are partly omitted.
- No raw data, repeated loops or array list were available.
- Novelty statements were checked only by web search.
