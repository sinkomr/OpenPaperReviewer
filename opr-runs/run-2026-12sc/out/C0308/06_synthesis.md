# Review of "Two-dimensional quantum Griffith singularity in three-dimensional ZrN$_x$ superconducting films"

| | |
|---|---|
| Paper | arXiv:2608.28166v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport on ~200 nm epitaxial ZrNx films and concludes that films with x ≳ 1.30, although three-dimensional superconductors, show a two-dimensional quantum Griffiths singularity (QGS). The measurements of epitaxial structure, three-dimensionality, moving crossing points and a steeply rising effective exponent zν largely stand. The quantitative case for activated (infinite-randomness) scaling is weak, and the main reason is internal: Eq. (8) with the tabulated parameters cannot reach the measured zν (I-1). The data labelled x≃1.35 also carry the resistivity of the x≃1.30 film, which needs correcting (§4). No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors measured how the electrical resistance of thin zirconium nitride films changes with magnetic field near absolute zero. They see an unusual pattern that has been linked to tiny disordered superconducting patches. The pattern is there, but the calculations offered to support that explanation do not fit together well, and other explanations were not ruled out.

## 2. What the paper establishes

- Epitaxial rock-salt films over the composition series (A-01, A-03, A-04), with Tc falling broadly with x (B-01).
- Thickness about six times the coherence length or more, so the films are 3D superconductors (B-05); an unusual Bc2⊥ > Bc2∥ (B-02) with good empirical fits (B-03).
- For x≃1.35 (see §4 on its labelling) and 1.50, isotherms under both field orientations cross over a range of fields (C-02), and field destroys superconductivity (C-06).
- The data cannot follow a d = 3 single-crossing power law, for any finite z (C-04). This is a sound test.
- zν(Bc) is well described by the activated form (D-03), and the three cited 3D QGS reports are represented correctly (E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The activated-scaling support is inconsistent or weakly discriminating (D-06, D-07)

Eq. (8) gives zν = νψ ln(T̃0/T). With Table II's ν and T̃0 and ψ = 0.5, its largest value at T ≥ 0.5 K is 2.14, 2.28, 1.30 and 1.67 for the four panels of Fig. 8, while the plotted zν reaches 5.46, 5.44, 3.19 and 2.59. No assignment of measured temperatures to points removes this. The T̃0 values are of the size a least-squares fit returns (for x≃1.35 ⊥, about 9.5 K from the digitized points against 9.36 K in Table II), so the problem is that the fit does not describe the data. The same values are then used for the collapse in Fig. 9, which covers only 0.5-1.0 K on a raw-resistivity axis, without the correction term that Ref. [14] uses for drifting crossings [C-004], although the paper says such corrections matter as temperature rises. The overlay is approximate and does not single out this form.

![Fig. 8 with the largest value Eq. (8) allows](figures/fig8_eq8_overlay.png)

*What to look at: points above the green dashed line, the largest zν that Eq. (8) gives at T ≥ 0.5 K with the Table II values. From Fig. 8 of Han et al., arXiv:2608.28166v1; cropped, with lines and labels added.*

To resolve: plot zν against T with the Eq. (8) curve, or correct the equation or table, and refit with a correction-to-scaling term.

#### I-2: The analysis behind zν and its divergence is thinly documented (D-01, D-02)

One three-isotherm window is shown, and a three-curve rescaling with a fitted factor per curve tests little. zν rises steeply on cooling down to 0.5 K; divergence at T = 0 is an extrapolation. For x = 1.50 there are 14 and 13 points, more than the 7 windows that the isotherms of Fig. 5 give or the 10 of Fig. 6; with 0.1 K steps, 14 windows would reach 2.0 K, above that film's Tc. No point has an uncertainty. To resolve: list every window with temperatures, Bc, ρc and zν ± σ.

#### I-3: Dimensional identification and the QGS conclusion are not secured (D-08, E-01, E-06)

The form zν ∝ |Bc − B*|^(−νψ) is the same in any dimension. νψ = 0.70-0.86 is nearer the 2D value 0.61 [C-005] than the 3D value near 0.45 [C-006], but 15-41 % above it; a 3D film series described with 0.6 has been reported [C-014]; 3D activated scaling is not tested on these data. The crossings lie within about 0.5 % of the high-field resistivity; fluctuations, a saturating Bc2(T), weak normal-state temperature dependence and sample inhomogeneity are not excluded. Established instead: transport phenomenology like that reported as QGS, which is suggestive rather than compelling.

#### I-4: The microscopic origin is not measured (E-02)

Strong disorder is evident, but no vacancies, interstitials or superconducting puddles are observed in these films. The defects come from a study of other films [C-007]. To resolve: structural and local-probe data on these films.

#### I-5: A cited theory argument points the other way (E-05)

Ref. [53] states that coupling to the bath grows at most with a puddle's surface and concludes from this that a sharp quantum Griffiths phase is an artifact of the model, while Griffiths-like behaviour may occur over an intermediate range [C-009]. The paper cites it as illustrating the validity of its picture. Read as arXiv v1; the published text was not opened. To resolve: state the source's conclusion and why it does not apply, or drop the sentence.

## 4. Minor and cosmetic points

- E-08: Figs. 5(a,c), 6(a,b), 7 and 9(a,b), labelled x≃1.35, show ρ = 0.82-0.86 mΩ cm. Fig. 2(a) and Table I put x≃1.35 near 1.4 mΩ cm and x≃1.30 near 0.84. The transition fields do not settle which film was measured; a second specimen or a geometry error could also explain it. Identify the specimen and correct labels or values; the conclusions, stated for x ≳ 1.30, stand either way.
- E-04: that effectively 2D rare regions dominate the transport is a hypothesis without independent evidence; III.C and IV partly say so.
- C-05: z = 1 "for all d" is not shown by the cited work; Ref. [2] gives z = d for its short-range dirty-boson problem [C-001].
- D-04: νψ ranges to 0.86, not 0.8 (15-41 %, not 15-35 %). D-05: the fixed-0.60 curves sit above the data at low field.
- A-02: x has no uncertainty; the cited preprint puts a strong insulator at x ≳ 1.33 [C-007].
- A-05: n has no Hall data or method and is large. A-07: kFℓ of 0.31-0.63 is not "slightly" below 1. A-08: disorder and n are not separated.
- A-06: the printed kFℓ formula is the formula for ℓ (cosmetic). B-04: ξ⊥(0.7Tc)/d is about 1/6, not 1/7 (cosmetic).
- C-01: the x = 1.21 control is not plotted. C-03: data for x = 1.30 and 1.42 are not shown.
- E-03: Ref. [51] offers the sheet network tentatively and questions it [C-008].
- Fig. 6 captions disagree with the curves drawn. Ref. [1] is printed as Phys. Rev. Mater. but is Nature Reviews Materials; Ref. [10] volume "3550" should be 350; Ref. [53] prints "A. A. Kivelson" for S. A. Kivelson; "Tabel I" (III.A).

## 6. References

Refs. [24], [25], [26] and [41] support their use. [14] supports the formulas, but its correction term is not used. [28] (preprint) and [51] support in part. [2] does not support z = 1 for all d. [53] (preprint) contradicts the use made of it. [35] (abstract) concerns single-layer FeSe, not ZrNx.

## 7. Methods

Sound: film geometry, both field orientations, dense temperature steps, XRD with φ scans, and the d = 3 power-law test. Gaps: composition and Hall accuracy; specimen labelling; current and linearity unstated; analysis windows and uncertainties; self-consistency of the activated fit; no plotted control; no data statement.

## 8. What would settle the open questions

No finding is Critical; the first two address the main analysis problems.

1. zν against T with Eq. (8) and Table II values (I-1).
2. A table of all analysis windows with uncertainties, and the data (I-2).
3. A joint activated fit with correction term, compared with 3D activated and fluctuation-conductivity null models (I-1, I-3).
4. Identification of the specimen in Figs. 5-9 (E-08).
5. Measurements below 0.1 K to test the divergence.
6. STEM, ERDA and a local probe of the superconducting regions (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: films are 3D superconductors | established |
| C-02: isotherms cross over a broad field range | established |
| D-01: adjacent isotherms follow 2D power-law scaling | established in part |
| D-02: zν increases and diverges | established in part |
| D-07: activated 2D scaling is obeyed | established in part |
| D-08: zν(B) follows the 2D law | established in part |
| E-01: 2D QGS observed | established in part |
| E-02: QGS due to Zr vacancies and N interstitials | established in part |
| E-06: compelling evidence for 3D QGS | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | epitaxy | 1 | Supported |  | High |
| A-02 | composition | 1 | Partially Supported | Minor | Medium |
| A-03 | lattice constant | 1 | Supported |  | High |
| A-04 | rock salt to 1.50 | 1 | Supported |  | High |
| A-05 | carrier concentration | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | kFl formula | 1 | Contradicted | Cosmetic | High |
| A-07 | kFl below 1 | 1 | Partially Supported | Minor | High |
| A-08 | n suppresses Tc | 1 | Partially Supported | Minor | Medium |
| B-01 | Tc trend | 1 | Supported |  | High |
| B-02 | anisotropy | 2 | Supported |  | Medium |
| B-03 | Bc2 fit | 1 | Supported |  | High |
| B-04 | 1/7 ratio | 1 | Contradicted | Cosmetic | High |
| B-05 | 3D films | 1 | Supported |  | High |
| C-01 | x=1.21 merges | 1 | Cannot Evaluate | Minor | High |
| C-02 | broad crossing | 1 | Supported |  | High |
| C-03 | four films similar | 1 | Cannot Evaluate | Minor | High |
| C-04 | not 3D power law | 2 | Supported |  | High |
| C-05 | z=1 for all d | 1 | Unsupported | Minor | Medium |
| C-06 | field-tuned transition | 1 | Supported |  | High |
| D-01 | 2D power-law scaling | 2 | Partially Supported | Major | High |
| D-02 | zν diverges | 2 | Partially Supported | Major | High |
| D-03 | activated fit of zν(Bc) | 2 | Supported |  | Medium |
| D-04 | νψ range | 1 | Contradicted | Minor | High |
| D-05 | 0.60 also fits | 1 | Partially Supported | Minor | Medium |
| D-06 | T0 from Eq. (8) | 2 | Partially Supported | Major | Medium |
| D-07 | activated collapse | 2 | Partially Supported | Major | Medium |
| D-08 | 2D law of zν(Bc) | 2 | Partially Supported | Major | Medium |
| E-01 | observation of 2D QGS | 2 | Partially Supported | Major | Medium |
| E-02 | attributed to defects | 2 | Partially Supported | Major | Medium |
| E-03 | Giraldo-Gallo picture | 1 | Partially Supported | Minor | High |
| E-04 | 2D rare regions | 2 | Unsupported | Minor | High |
| E-05 | surface dissipation argument | 2 | Contradicted | Major | Medium |
| E-06 | compelling evidence | 2 | Partially Supported | Major | Medium |
| E-07 | prior 3D QGS | 1 | Supported |  | High |
| E-08 | identity of x≃1.35 data | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. P. A. Fisher, P. B. Weichman, G. Grinstein, D. S. Fisher, Boson localization and the superfluid-insulator transition, Phys. Rev. B 40, 546 (1989) | abstract | confirmed |
| C-002 | M. P. A. Fisher, Quantum phase transitions in disordered two-dimensional superconductors, Phys. Rev. Lett. 65, 923 (1990) | abstract | confirmed |
| C-004 | N. A. Lewellyn et al., Infinite-randomness fixed point of the quantum superconductor-metal transitions in amorphous thin films, Phys. Rev. B 99, 054515 (2019) | full_text | confirmed |
| C-005 | T. Vojta, A. Farquhar, J. Mast, Infinite-randomness critical point in the two-dimensional disordered contact process, Phys. Rev. E 79, 011111 (2009) | full_text | confirmed |
| C-006 | S.-B. Liu et al., Three-dimensional quantum Griffiths singularity in bulk iron-pnictide superconductors, Natl. Sci. Rev. 11, nwae220 (2024) | full_text | confirmed |
| C-007 | F. Chen et al., Emergence of superconducting dome in ZrNx films via variation of nitrogen concentration, Sci. Bull. 68, 674 (2023) | full_text | confirmed |
| C-008 | P. Giraldo-Gallo et al., Field-tuned superconductor-insulator transition in BaPb1-xBixO3, Phys. Rev. B 85, 174503 (2012) | full_text | confirmed |
| C-009 | A. Kapitulnik, S. A. Kivelson, B. Spivak, Colloquium: Anomalous metals: Failed superconductors, Rev. Mod. Phys. 91, 011002 (2019) | full_text | confirmed |
| C-010 | Z. Cui et al., The activated scaling behavior of quantum Griffiths singularity in two-dimensional superconductors, J. Phys. D: Appl. Phys. 56, 374002 (2023) | abstract | confirmed |
| C-011 | J. He et al., Electronic evidence of an insulator-superconductor crossover in single-layer FeSe/SrTiO3 films, PNAS 111, 18501 (2014) | abstract | confirmed |
| C-012 | Y. Xing et al., Quantum Griffiths singularity of superconductor-metal transition in Ga thin films, Science 350, 542 (2015) | abstract | confirmed |
| C-013 | S. Qi et al., Quantum Griffiths Singularity in a Three-Dimensional Superconductor to Anderson Critical Insulator Transition, Phys. Rev. Lett. 133, 226001 (2024) | full_text | confirmed |
| C-014 | Z. X. Wang et al., Quantum Griffiths singularity in three-dimensional MoTiN superconducting films, Phys. Rev. B 109, 224508 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- [14], [24]-[26], [28], [35], [41], [51], [53] read as arXiv preprints; published versions not opened. The E-05 finding rests on arXiv:1712.07215v1 of [53].
- [2], [3], [35], [43] and Ref. [10] (C-012) read as abstracts. For [1], [27], [30], [32], [49], [50] at most the record was checked. References 4-9, 11-13, 15-23, 29, 31, 33, 34, 36-40, 44-48 were not looked up.
- No underlying data; plot values and point counts were read from rendered figures.
- No correction notices searched beyond the registry lookups.
