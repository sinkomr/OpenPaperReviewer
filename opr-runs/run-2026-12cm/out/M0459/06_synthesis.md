# Review of "Recoverable Necking Enabled by Reverse Phase-Boundary Motion in Liquid Crystal Elastomers"

| | |
|---|---|
| Paper | arXiv:2611.27194v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper reports that a neck formed in a monodomain liquid-crystal elastomer stretched across its director recovers on unloading by the retreat of its two interfaces, with little residual strain over a range of temperatures, although loading and unloading follow different stress paths. This experimental core holds: photographs, residual strains, stress–stretch curves and strain mapping at 80 °C support it. The explanatory layer is weaker. The energy model cannot be checked without the supplement, the gradient term is fitted to the widths it is said to account for, the temperature trends are not separated from ordinary viscoelasticity because no loading rate is given or varied, and the finite-length model does not reproduce the measured unloading stress.

**In plain language.** A stretched rubber-like strip thins in one region and then, when released, thickens back to almost its original shape. The paper shows this well. Why it happens in the way described is plausible but not yet shown.

## 2. What the paper establishes

- A-01, A-02, B-01, B-02: at 80 °C the neck grows and retreats through two moving fronts, between two roughly constant local stretch levels.
- A-03, A-04: large residual strain at 25 °C; no pronounced neck at 120 °C up to the small stretch tested.
- A-06, A-07, B-04: plateau stresses move in opposite directions with temperature at the protocol used, and recovery coexists with hysteresis and a lower unloading stretch level.
- B-05, C-04, D-02, F-03: similar normalized front shapes and similar fitted coefficients on both paths; the descriptive contribution stands.

Done well: stretches are referred to the thermally deformed state at each temperature, test-to-test spread is shown, the measured plateau stresses are kept distinct from the model coexistence stress, and the text states that cycle work need not equal interfacial or dissipated energy.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The nonconvex energy cannot be verified (C-01)

Appendix A gives the functional form and says relaxation of director and order parameter can make the tangent modulus negative. Parameters, calibration and the plot showing that it does (Fig. S7) are in the unsupplied supplement. The Maxwell curves are calibrated to loading data, and no director measurement is shown. Supplying these, with a measured director angle across a neck, would resolve it.

#### I-2: Widths are fitted, not independently accounted for, and the scaling test is weak (D-01; D-03 is Minor)

The gradient coefficient is estimated from the measured profiles (p.3), so matching widths is largely built in. A by-eye log-log fit to the five points of Fig. 4(a) gives an exponent of -0.30 ± 0.07 rather than -0.5 (calculation; five means read off the figure; the standard error ignores the plotted error bars, within which -0.5 is not excluded), over a factor 2.7 in barrier. Six temperatures appear in the coefficient inset and seven in Fig. 4(b); at 35 °C the coefficient is about three times its other values, while the scaling assumes it is nearly constant. The fit is stated on p.3, but the summary says regularization 'determines' the width. Predicting widths for a second specimen geometry from coefficients fitted on the first would test the description.

#### I-3: The finite-length model does not reproduce the measured unloading branch or boundary (E-02)

Residual strain falls between about 30 and 36 °C, while the model boundary is Tc ≈ 40 °C, which the text places in an "observed" window. In the Fig. 4(c) inset the model's localized branch unloads near 0.12 MPa at 40 °C; the measured unloading plateau there is about 0.035–0.039 MPa. The model peak at 25 °C is about 0.70 MPa against about 0.30 measured. An equilibrium construction is expected to unload near the Maxwell stress, and Appendix D says recovery also needs an accessible path and driving force against resistance; so the branch that sets Tc is not the one observed, and energetics alone do not explain the window. Residual strain against dwell time and rate near the boundary would show whether it is energetic or kinetic.

## 4. Minor and cosmetic points

- A-05: no neck is shown between 90 °C and the shaded upper edge near 108 °C (Minor).
- B-03: the lever-rule check is not independent, and DIC stretch near maximum (≈1.94) is about 12% below λ̄ = 2.2 (Minor).
- C-02: the shear data justifying diagonal kinematics are unavailable (Minor).
- C-05: Δgc restates the measured stress gap (Eq. 4), and 'bias against reverse conversion' is confusing beside the earlier statement that positive Δgc favours it (Minor). Rate-dependent stress and hysteresis are established in LCEs [C-004, C-005]; a relaxation time that shortens on heating could give the same temperature trends (hypothesis). No strain rate is stated or varied in the main text.
- C-03: theory misses the flat low-temperature unloading levels by up to about 0.25 (Minor). Fig. 3(c) shows a dashed "theory" curve for P_U that is not explained.
- D-03: the -1/2 scaling is neither established nor excluded by the plotted points; the text writes 'broadly' and no headline statement rests on the exponent (Minor; see I-2).
- D-04: interface energy over hysteresis work scales as one over specimen length (Minor).
- E-01: Tc carries no uncertainty and cannot be recomputed (Minor).
- F-01: He et al. could be read only as an abstract (Minor).
- F-02: Ohzono et al. report arrested shape recovery, not necking (Minor).
- F-04: the glassy-polymer citation could not be judged; its abstract speaks of recoverable extensions (Cosmetic).
- λ+L at 80 °C is about 1.90 in Fig. 3(a) and 1.79–1.82 in Figs. 2(b) and 3(b).
- Composition, specimen size, strain rate and DIC settings are absent from the main text.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[6] supports its use (abstract). [12] supports arrested shape recovery but not necking recovery (full text). [11] and [1] could not be judged from abstracts. [8], the source of the model, and [2] were not opened.

## 7. Methods

Temperature-controlled cycling with stated replication and a clear two-level DIC picture are sound. Gaps: rate and dwell time; DIC settings and the DIC-versus-grip stretch offset; calibration and parameters; fits without an independent test; no data statement.

## 8. What would settle the open questions

1. Rate-varied cycles and plateau relaxation tests (I-3; C-05).
2. The supplement: parameters, calibration data, Φ(λ,T), finite-length solution (I-1, I-3).
3. Width prediction for a second geometry, with all fitted values tabulated (I-2).
4. Director angle across a neck (I-1).
5. Fiducial-mark check of λ̄.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: neck recovers nearly completely | established |
| A-06: opposite temperature trends of plateaus | established |
| A-07: recovery despite hysteresis | established |
| B-01: interfaces retreat (DIC, 80 °C) | established |
| C-01: nonconvex description gives energetic basis | not established |
| D-01: gradient regularization accounts for width | established in part |
| F-03: mechanism identified; recoverability is not reversibility | established |

C-01 is not established here because its evidence was not available (Cannot Evaluate), not because it was found wrong.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Neck recovers nearly completely | 2 | Supported |  | High |
| A-02 | Neck grows and retreats at 80 °C | 1 | Supported |  | High |
| A-03 | Residual strain at 25 °C | 1 | Supported |  | High |
| A-04 | No pronounced necking at 120 °C | 1 | Supported |  | High |
| A-05 | Extent of the recoverable-necking window | 2 | Partially Supported | Minor | Medium |
| A-06 | Opposite temperature trends of the plateau stresses | 2 | Supported |  | Medium |
| A-07 | Recovery despite hysteresis | 1 | Supported |  | High |
| B-01 | DIC shows interface retreat | 1 | Supported |  | High |
| B-02 | Levels vary little, fractions change | 1 | Supported |  | High |
| B-03 | Lever-rule reconstruction | 1 | Partially Supported | Minor | Medium |
| B-04 | Distinct reverse deformation path | 2 | Supported |  | Medium |
| B-05 | Profiles superpose | 1 | Supported |  | High |
| C-01 | Nonconvex description as energetic basis | 2 | Cannot Evaluate | Major | High |
| C-02 | Diagonal kinematic approximation | 1 | Cannot Evaluate | Minor | High |
| C-03 | Theory captures coexisting levels | 2 | Partially Supported | Minor | Medium |
| C-04 | Opposite trends of model-loading and measured unloading stress | 1 | Supported |  | High |
| C-05 | Reduced bias against reverse conversion | 2 | Partially Supported | Minor | Medium |
| D-01 | Gradient regularization accounts for interface width | 2 | Partially Supported | Major | Medium |
| D-02 | Comparable loading and unloading coefficients | 1 | Supported |  | Medium |
| D-03 | Inverse-square-root width scaling | 2 | Partially Supported | Minor | Medium |
| D-04 | Interfacial cost appreciable on the scale of hysteresis | 2 | Partially Supported | Minor | Medium |
| E-01 | Model zero-load boundary | 2 | Cannot Evaluate | Minor | High |
| E-02 | Energetic access explains recovery window | 2 | Partially Supported | Major | Medium |
| F-01 | He et al. reported neck recovery | 1 | Cannot Evaluate | Minor | Low |
| F-02 | Ohzono et al. on necking recovery | 1 | Unsupported | Minor | High |
| F-03 | Mechanism identified; recoverability is not reversibility | 2 | Supported |  | Medium |
| F-04 | Glassy polymers and permanent deformation | 1 | Cannot Evaluate | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Higaki et al. 2013 | abstract | confirmed |
| C-002 | He et al. 2020 | abstract | confirmed |
| C-003 | Ohzono et al. 2021 | full_text | confirmed |
| C-004 | Martin-Linares et al. 2020 | abstract | corrected |
| C-005 | Wei et al. 2023 | abstract | corrected |
| C-006 | Giudici and Biggins 2020 | abstract | confirmed |
| C-007 | Kang et al. 2025 | metadata | unverified |
| C-008 | Haward and Thackray 1968 | abstract | confirmed |
| C-009 | Audoly and Hutchinson 2016 | metadata | unverified |
| C-010 | iDICs Good Practices Guide 2018 | metadata | unverified |

## Appendix C: Limits of this review

Supplementary material, movies and data were not available. Several publisher and repository pages were refused, so most sources were read as abstracts only and three not at all. Values from figures were read by eye. References [3], [5], [7], [9], [10] and [15]–[23] were not examined for content.
