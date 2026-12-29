# Review of "Geometric frustration as a morphogenetic mechanism of protein crystals in demosponges"

| | |
|---|---|
| Paper | arXiv:2612.13177v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a lattice twist in the axial filaments of five demosponge species, maps strain across one filament of Stryphnus ponderosus by Bragg coherent diffraction imaging (BCDI), argues that a chiral tilt-stretch coupling produces the strain, and builds a growth model for the triangle-to-hexagon change of cross section. The twist measurement holds. A smooth, evolving strain of order 0.1 % in the measured (100) projection also holds. No claim is rated Critical, but the step from these observations to the conclusion that geometric frustration causes the strain and shapes the filament is not established. The most important reason is that nothing tests whether the strain depends on the twist: the specimen was fixed, bleached and dried, the full strain tensor rests on an assumed symmetry, and the model that links strain to twist uses a chosen coupling that is about ten times too weak at order-unity strength.

**In plain language.** Sponge glass needles have a thin crystal thread of protein and silica inside, and that thread is slightly twisted. The authors used X-rays to see that the thread is also unevenly stretched inside. They propose that the twist causes the stretching and that this shapes the thread as it grows. The twist and the stretching are measured, but the cause and the growth explanation are still hypotheses.

## 2. What the paper establishes

- A hexagonal silicatein/silica lattice with a ≈ 5.9 nm, c ≈ 11.5 nm in all five species (A-02), twisted at 0.07-0.25 deg/µm (A-03), with opposite sense in S. ponderosus and in the other four (A-04, convention not stated). The angle-height fits are linear.
- The main-shaft section is triangular and changes toward hexagonal near the branching region, with a smaller area (B-01, B-03).
- The (100)-projected strain is structured, repeatable between two scans of one section and changes along the filament (C-05, C-09). Raw BCDI data are deposited.
- Twist-induced elastic strain is far too small to explain it (D-01, D-03). The control calculations (lattice, finite-element, Frank, quadratic coupling) are thorough; this review's estimate (ΩR)²/2 = 2.4e-7 agrees.
- Within its assumptions the growth model produces a triangle-to-hexagon sequence with taper (E-03, E-06), and the supplement documents its numerics, parameter scans and mismatches in detail.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Two of the three strain components rest on an assumed symmetry whose test cannot detect its failure (C-01, C-03, C-04)

One reflection measures one displacement component, u_x (Supplementary Eq. 2). u_y, and so ε_yy, ε_xy and the trace (Figs. 3g, 4c, 4e), are built by assuming the displacement field is threefold equivariant (Eqs. 3-9). The lattice symmetry constrains material tensors, not the strain of a particular specimen with its own boundary and history.

The test offered, S3 (Eqs. 10-11), sums u_x over three rotated points. It therefore sees only angular harmonics of order 0, 3, 6, … of u_x and nothing of u_y. Counterexample (calculation by this review, checked numerically): u = (x² − y², +2xy) is not equivariant, gives S3 = 0, and Eq. 9 returns u_y = −2xy. ε_yy then has the wrong sign and the true trace 4x comes out as zero. A low S3 is necessary for the hypothesis but far from sufficient. The paper's comparison with random fields (p = 0.056 for one section, 0.014 over 33) shows that u_x meets this necessary condition better than most smooth fields do. Supplementary Fig. 13 is the same test in another form. No resolution or strain uncertainty is given, and there is one BCDI spicule.

What would resolve it: BCDI on a second, non-collinear reflection of the same sections.

#### I-2: The strain is not shown to come from the twist, or to be native (A-06, C-06, D-04, F-02)

The elastic controls rule out ordinary elastic responses *to the imposed twist*. They do not test sources that need no twist: drying shrinkage of hydrated silica, silica condensation or water gradients across the section, chemical attack, interface stress with the glass sheath. Such eigenstrains follow the cross-section shape, are continuous, and concentrate at edges and corners, so the continuity of the field (C-06) does not single out growth frustration. Supplementary 1.1 records formalin fixation, ethanol storage, sodium hypochlorite extraction and air drying, while the main text calls the filament "pristine" (A-06) and also says the diffraction survives loss of the protein. No control varies twist or preparation.

Between sections i-ii and iv-v of Fig. 3, rms ε_xx falls from about 0.12 % to 0.07 % (this review's reading, roughly ±0.01 %). A source proportional to ΩR alone would give a ratio near 0.83, but shape also changes, and the paper's own model maps (Fig. 4, digitised) give about 0.7 for ε_xx. The amplitude change therefore does not decide between sources.

What would resolve it: strain versus twist rate and handedness across spicules and species, and a specimen never bleached or dried.

#### I-3: The coupling is not the symmetry-allowed one, and the agreement with data is narrower than concluded (D-06, D-07, D-08)

Equation 44, ε* = Ωr(A⊥ e_r e_r + A∥ e_θ e_θ), is written about the twist axis. In terms of the local tilt t = Ωr e_θ, the preferred set (1, −1) is −(2 t tᵀ − |t|² I)/|t|: a quadratic form divided by |t|, not linear in t. A linear local law in point group 321 (that of P3121) has one constant, ε_xx = −ε_yy ∝ t_y and ε_xy ∝ t_x in crystal axes (this review's calculation). Its radial-minus-azimuthal strain varies as cos 3θ and averages to zero around the axis, so it cannot give the radial extension and azimuthal contraction the paper describes. A linear coupling is therefore allowed (D-05), but Eq. 44 is not it. The same law is allowed in achiral trigonal classes, so chirality is not what permits it. Eq. 44 is best read as a phenomenological target metric, as the hedged wording on p. 9 allows; its curvature 3Ω/r is singular on the axis (Eq. 48).

The model color range in Fig. 4 is ±0.03 % against ±0.3 % for the data.

![Measured (c, e) and model (d, f) strain maps](figures/fig4cf_data_vs_model.jpg)

*What to look at: the color-bar ranges differ tenfold; in the triangular row the centre of the trace map has opposite signs. From Fig. 4c-f of Samuel et al., arXiv:2612.13177v1; cropped and downscaled.*

This review digitised the panels (colormap inversion, bounding-box alignment; r uncertain by perhaps ±0.1):

| Section | r for xx, yy, xy, trace | rms measured/model |
|---|---|---|
| Hexagonal | 0.91, 0.86, 0.83, 0.93 | 6.7-7.4 |
| Triangular | 0.38, 0.34, 0.45, 0.49 | 7-12 |

The hexagonal agreement is good, but a positive-edge, negative-centre pattern is generic. The paper says scaling was not enforced, and matching would need |A| of about 7-12 rather than order unity.

What would resolve it: rerun with the 321-allowed tensor, fit its amplitude, show residuals on the measured outlines, and compare with an eigenstrain alternative.

#### I-4: The growth mechanism is a model with unmeasured inputs, and the supplement's own comparison does not support "reproduces" (E-02, E-04, E-07, F-01)

The mechanism needs a soft longitudinal shear and a curved growth front. Neither is measured; the predicted front height is about 0.24 nm at 1 mm and 1.5 nm at 6 mm (E-02). The reference for soft shear (Meiri & Efrati, arXiv:2512.11562) studies model systems.

The length scale is set by k_diag/k_NN, which the supplement says is not measured; the figures present 0.05, for which completion is about a millimetre (at 0.01 it is 3.84 mm in model units). At the measured twist rate the hexagon is reached at 1.3 mm. That is of the order claimed, though longer than the 850 µm maximum shaft length on p. 6; the supplement gives the imaged spicule as about 1 mm. Because the paper states the dependence on stiffness, this point alone is Minor (E-04).

Supplementary 13.3.1 reports that the observed descent from s ≈ 0.8 to a regular hexagon takes about 50 µm against 0.7 mm in the model, and that the area ratio at s ≈ 0.8 is 1.4-1.6 against a predicted 2.4 (agreement is closer up to s ≈ 0.65). In Fig. 5 the model's triangular state has 2.09 µm² and shrinks 4.4-fold to 0.48 µm²; p. 6 gives a fall from about 0.8 to 0.6 µm². The main text's "reproducing the experimentally observed transition … and the accompanying change in filament diameter" carries none of this (E-07). What holds is the order of shapes and the direction of the taper. That "geometric frustration can act as an intrinsic driver" (F-01) is shown to be possible in a model, not demonstrated in the sponge.

What would resolve it: an independent stiffness value, the measured s(z) and A(z) plotted against the model on one axis, and transition position against twist rate across spicules.

## 4. Minor and cosmetic points

- P3121 was solved for T. aurantium only (A-01).
- The constant 0.12 deg/µm is shown over about 70-80 µm, not "the majority" of the shaft (B-02).
- Cross-section areas differ between main text (0.8 to 0.6 µm²) and supplement (0.455 to 0.65-0.75 µm²), without uncertainties (B-03).
- A linear tilt-strain coupling is not forbidden in all achiral structures: the trigonal classes 3m and -3m allow it (D-05).
- The predicted habit-change length is an order of magnitude from a model with unmeasured stiffness, not a quantitative match (E-04).
- The distal factor-4 twist and factor-20 area changes are "not shown" (B-04).
- Prior priority: a 2026 4D-STEM study maps local lattice orientation in protein microcrystals; no strain map was found (C-02). A lattice rotation in a sponge protein/silica filament (Monorhaphis chuni) attributed to a screw dislocation (Zlotnikov et al., Small 2015, abstract) is not cited.
- Beam-damage check is one section, by eye, with no dose (C-07).
- The twist within the 1.4 µm beam (0.17 deg) is about half the rocking-fringe period (0.33 deg for a 0.9 µm width); a Gaussian estimate gives first-fringe visibility near 0.4. Its effect after the partial-coherence correction is not quantified (C-08).
- "Roughly three orders" is three to four (D-02). The camming origin is a conjecture (D-09). The robustness window is k_diag/k_NN below about 0.07 (E-05). The BCDI statement is demonstrated on one silica-reinforced filament (F-03). Branching is a stated hypothesis (F-04).
- Reference 7 concerns dislocations at grain boundaries, not twisted molecular crystals (G-01). Reference 47's title is wrong in the main list.
- p. 7 says 32 sections; the supplement says 33 (80 µm at 2.5 µm spacing gives 33).
- Supplementary Fig. 5: twist uncertainty 0.00046 in the panel, 0.000045 in the caption. Supplementary Fig. 1 (0.251 deg/µm) lies outside the quoted 0.07-0.22 range, which uses a nine-spicule mean.
- Fig. 5e's caption describes the line as both free-area and fixed-area minimisation. Fig. 5g's caption and Supplementary 13.6 give different color normalisations.

## 6. References

Read in full or in the relevant part: Görlich 2020 (supports for T. aurantium), Schoeppler 2017 (supports), Grason 2020 (supports; title error), Meiri & Efrati arXiv:2512.11562 (supports the requirement for soft shear, not that the filament has it). Read at abstract level: Burbery 2017 (does not support its use), Hall & Grason 2017, Meiri & Efrati 2021, Boutet & Robinson 2008, Coughlan 2017. Most other background references were checked only as records, and those without identifiers were not checked.

## 7. Methods

Sound: the twist measurement; repeat BCDI scans and smooth evolution along 33 sections; deposited raw BCDI and tomography data; extensive elastic controls; detailed numerical documentation of the growth model. Gaps: preparation not excluded as a strain source; one reflection; no resolution or strain uncertainty; no code; coupling form and stiffness chosen rather than constrained.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness for the Major findings:

1. BCDI on a second reflection (I-1).
2. Strain amplitude and sign against twist rate and handedness, across several spicules, including unbleached and undried ones (I-2).
3. Model rerun with the 321-allowed coupling and fitted amplitude, against an eigenstrain alternative (I-3).
4. Independent stiffness estimate; s(z) and A(z) against the model; transition position against 1/Ω (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: persistent twist in five species | established |
| C-01: internal strain distribution directly resolved | established in part |
| C-05: structured, evolving strain | established |
| C-09: strain inhomogeneity and shape variation | established |
| D-01: strain far exceeds elastic response | established |
| D-04: orientation-dependent coupling suggested | established in part |
| D-08: model reproduces magnitude and organisation | established in part |
| E-06: model predicts the habit sequence | established (as a model result) |
| E-07: model reproduces observed transition and diameter change | established in part |
| F-01: frustration drives morphogenesis | established in part (possibility in a model only) |
| F-02: direct measurement of frustration's manifestation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Silicatein superlattice in P3121 | 1 | Partially Supported | Minor | High |
| A-02 | Common hexagonal lattice | 1 | Supported | none | High |
| A-03 | Persistent twist in five species | 2 | Supported | none | High |
| A-04 | Handedness | 2 | Partially Supported | Minor | Medium |
| A-05 | Twist implies frustration | 1 | Supported | none | Medium |
| A-06 | Pristine-state measurement | 2 | Partially Supported | Major | High |
| B-01 | Triangular habit in the main shaft | 1 | Supported | none | High |
| B-02 | Constant twist over most of the shaft | 2 | Partially Supported | Minor | High |
| B-03 | Habit transition and area decrease | 2 | Partially Supported | Minor | Medium |
| B-04 | Distal collapse | 2 | Cannot Evaluate | Minor | High |
| C-01 | Strain distribution directly resolved | 3 | Partially Supported | Major | High |
| C-02 | No prior strain mapping in a protein crystal | 2 | Partially Supported | Minor | Medium |
| C-03 | Symmetry completes the tensor | 2 | Unsupported | Major | High |
| C-04 | Test of the threefold assumption | 2 | Partially Supported | Major | High |
| C-05 | Structured, evolving strain | 2 | Supported | none | Medium |
| C-06 | Intrinsic property of the crystal | 2 | Unsupported | Major | High |
| C-07 | No beam damage | 2 | Partially Supported | Minor | High |
| C-08 | Two-dimensional reconstruction | 2 | Partially Supported | Minor | Medium |
| C-09 | Inhomogeneity and shape variation | 2 | Supported | none | High |
| D-01 | Strain exceeds elastic response | 2 | Supported | none | High |
| D-02 | Size of the longitudinal estimate | 1 | Partially Supported | Cosmetic | High |
| D-03 | Liquid-crystal and quadratic couplings too weak | 1 | Supported | none | High |
| D-04 | Orientation-dependent coupling suggested | 3 | Partially Supported | Major | High |
| D-05 | Linear coupling allowed by chirality | 2 | Partially Supported | Minor | Medium |
| D-06 | Radial/azimuthal form of the coupling | 3 | Unsupported | Major | Medium |
| D-07 | Close pattern agreement | 3 | Partially Supported | Major | High |
| D-08 | Magnitude and organisation reproduced | 3 | Partially Supported | Major | High |
| D-09 | Camming origin | 2 | Unsupported | Minor | High |
| E-01 | Longitudinal invariance | 1 | Supported | none | Medium |
| E-02 | Soft shear and curved growth front | 3 | Unsupported | Major | High |
| E-03 | Opposing shape preferences | 2 | Supported | none | Medium |
| E-04 | Millimetre length scale | 3 | Partially Supported | Minor | High |
| E-05 | Robustness | 2 | Partially Supported | Minor | High |
| E-06 | Predicted sequence | 2 | Supported | none | Medium |
| E-07 | Model reproduces observed transition and diameter change | 3 | Partially Supported | Major | High |
| F-01 | Frustration drives morphogenesis | 3 | Partially Supported | Major | High |
| F-02 | Direct measurement of frustration's manifestation | 3 | Partially Supported | Major | High |
| F-03 | BCDI established for protein assemblies | 2 | Partially Supported | Minor | Medium |
| F-04 | Branching hypothesis | 3 | Unsupported | Minor | High |
| G-01 | References for twisted molecular crystals | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Görlich et al., PNAS 2020 | full_text | confirmed |
| C-002 | Schoeppler et al., Sci. Adv. 2017 | full_text | confirmed |
| C-003 | Grason, Soft Matter 2020 (arXiv copy) | full_text | confirmed |
| C-004 | Meiri & Efrati, arXiv:2512.11562 | full_text | confirmed |
| C-005 | Burbery et al. 2017 | abstract | confirmed |
| C-006 | Zlotnikov et al., Small 2015 | abstract | confirmed |
| C-007 | 4D-STEM of protein microcrystals, Biophys. J. 2026 | abstract | confirmed |
| C-008 | Meiri & Efrati, Phys. Rev. E 2021 (arXiv copy) | abstract | confirmed |
| C-009 | Hall & Grason, Interface Focus 2017 (arXiv copy) | abstract | confirmed |
| C-012 | Boutet & Robinson 2008 | abstract | confirmed |
| C-013 | Coughlan et al. 2017 | abstract | confirmed |

## Appendix C: Limits of this review

- Many background references were not opened; references without identifiers were not record-checked. Refs. 43-44 (2D BCDI on wires) and the technique references were not read.
- Publisher copies refused or blocked in this run (IUCr, HAL, DORA): abstracts or other open copies were used.
- The raw data were not downloaded or re-reconstructed. Values read from figures carry the stated reading uncertainties.
- The literature search for prior strain mapping and prior twist reports was limited.
- The symmetry and S3 arguments are this review's own calculations, re-derived in the verification phase; a specialist should still check them.
- No finding rests on the paper's references that were checked only as records or not at all.
