# Review of "Hidden topology and depth-dependent helicity of magnetic bubbles in ferrimagnetic DyCo3 thin films"

| | |
|---|---|
| Paper | arXiv:2612.06499v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper simulates two magnetic bubble states in a 50 nm DyCo3 film: a continuously wound one and one with two Bloch-line-like defects. The central simulation results for the continuously wound state hold up: unit topological charge, an almost cylindrical core and a helicity that twists with depth. The comparison with experiment does not. The measured wall width in the cited study is about 50 nm, against 5-9 nm simulated, and the radius map used for the comparison comes from a one-cell model that gives about 38 nm where the ten-layer model gives 64.5 nm at the same parameters. The second state's stability and mesh independence are also untested.

**In plain language.** The authors use computer models to show that two magnetic "bubbles" can look alike from above but differ inside, and suggest ways to tell them apart. The basic picture is reasonable. The link to the real material is weak, because the simulated bubbles do not match the measured ones and two of the authors' own models disagree on their size.

## 2. What the paper establishes

- A continuously wound bubble relaxes at D = 0 with |Q| ≈ 1 in each layer (B-02), nearly constant radius (C-01) and a helicity changing by about 0.76π through the film (C-02, C-03), consistent with published theory.
- A second relaxed state with Q ≈ 0 in the inner layers is obtained on this mesh (B-03), well above the first in energy (B-04, B-05).
- DMI shifts the wall towards Néel, enlarges the bubble and narrows the wall up to D = 0.55 mJ/m^2 (D-01, D-04).
- Simulated images: normal-incidence X-ray contrast is the same for both states (G-01); tilted differential contrast and Lorentz images differ (G-02, G-04), and by a symmetry argument made in this review the tilted-beam difference does not depend on the wall orientation. The imaging settings are stated clearly.
- The energies in Table II agree with an independent demagnetization estimate to within 0.4 %.

## 3. Main problems

### 3.1 Critical

#### I-1: The comparison with the measured textures does not stand (F-02)

Ref. [26], read in its arXiv version, fits the same profile and reports R = 35±5 and 42±5 nm with w = 50±5 nm at -0.09 T, and classes the textures as compact skyrmions [C-001]. The paper quotes the radii only. The simulated w is 5.2-9.0 nm everywhere (Fig. 7b), so no parameter point reproduces the measured profile. The radius map also comes from the one-cell model (see I-3). Blur and deconvolution of the measured w, or the field difference, might account for part of the gap; neither is analysed. To resolve it, simulate the ten-layer film at -0.09 T, convolve with the 65 nm beam and fit as in [26].

### 3.2 Major

#### I-2: Stability of the type 2 state is not shown (B-01, B-06)

Q ≈ 1 in the outer layers and ≈ 0 inside implies Bloch points, which depend on mesh size [C-006]. No refinement in z, perturbed restart or barrier is reported, and an energy ordering cannot show that a state is a local minimum. Resolve with a dz series after perturbation.

#### I-3: The one-cell sweep does not represent the film (E-01, E-02)

At Ku = 1.68e5 J/m^3 and D = 0 the one-cell map gives R ≈ 38 nm and the ten-layer model 64.5 nm (Figs. 4d, 7a). The paper says the one-cell model cannot show depth structure, but uses its lengths. The map also uses a single seed. Resolve with cross-checks at several points.

## 4. Minor and cosmetic points

- C-04: w goes from 5.9 to 10.2 nm with depth (Fig. 4e); the text says it varies only slightly.
- C-06: the sign of mx in Fig. 4(a) matches z = 27.5 nm, not the stated 22.5 nm.
- C-05: a per-layer fit cannot misfit mx because helicity varies between layers.
- E-04: at large Keff, the "mixed" class of Fig. 6 includes states that Fig. 7 fits as pure Néel (γ = π above about 0.55 mJ/m^2, mixed class up to about 0.73); the paper does say the class boundaries depend on the clustering.
- G-06: the signatures are testable as proposed, but the images are noiseless and use 50 nm blur, against 65 nm in [26].
- D-03: Ref. [52] has the wall width increasing with D, opposite to the narrowing said to agree with it.
- D-02: D above 0.55 mJ/m^2 is computed by the methods but not shown; the text quotes a value at 0.6.
- E-03: BIC selects the largest number of clusters tested.
- E-05: class 2 extends to strongly negative Keff at large D.
- E-06: an unexplained region of constant R ≈ 33 nm in Fig. 7(a).
- G-03: the four-lobed pattern depends on the orientation of the type 2 wall.
- A-01: Ms is not stated in the preprint of [26]; Ku and A are unsourced.
- Eq. (2) writes the anisotropy as -Ku(m·z)^2, while the Table II energies follow the convention Ku[1-(m·z)^2]; the offset does not affect differences.
- Data and code are promised only with the final publication.

## 6. References

[26] supports the field and radii but not, as far as its preprint shows, Ms, and its wall width undermines the comparison. [27] supports the Néel-wall statement and already contains three-dimensional DyCo3 simulations with and without DMI that the paper does not mention. [58] supports the depth-dependent Néel component. [52] contradicts the claimed agreement on wall width. [20] did not settle that point.

## 7. Methods

In-plane discretization, the layer-resolved charge and the stated virtual-imaging settings are sound. Gaps: no mesh or stability test, no cross-check of the reduced model, no fit uncertainties, a narrow clustering range and labels not tested against γ, and no noise in virtual images.

## 8. What would settle the open questions

1. Ten-layer simulations at the measurement conditions, blurred and fitted like the data of [26]. (Resolves the Critical finding.)
2. One-cell against ten-layer table of R, w and γ. (Needed with item 1.)
3. dz refinement and perturbed restarts for type 2.
4. γ overlay on the class map; wider BIC range.
5. Virtual images with noise, 65 nm blur and rotated type 2 states.
6. Release of inputs and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two metastable states with similar mz | established in part |
| B-02: type 1 has unit charge in every layer | established |
| B-03: type 2 suppresses Q inside | established |
| C-01: almost cylindrical core | established |
| C-02: depth-twisting helicity | established |
| D-01: DMI biases to Néel and changes R, w | established |
| E-02: reduced sweep maps Keff-DMI competition | established in part |
| F-02: radius map constrains D and Keff for the experiment | contradicted |
| G-01: normal incidence cannot distinguish | established |
| G-02: tilted differential contrast separates | established |
| G-04: LTEM fingerprint | established |
| G-06: testable route to hidden topology | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ms taken from Ref. [26] | 1 | Partially Supported | Minor | Medium |
| A-02 | Applied field | 1 | Supported | none | High |
| A-03 | Earlier observation at 90 K | 1 | Supported | none | High |
| A-04 | Néel walls at 26 K | 1 | Supported | none | High |
| A-05 | In-plane cell against exchange length | 1 | Supported | none | High |
| B-01 | Two metastable states | 2 | Partially Supported | Major | Medium |
| B-02 | Type 1 charge | 1 | Supported | none | High |
| B-03 | Type 2 suppresses Q inside | 2 | Supported | none | Medium |
| B-04 | Energies | 1 | Supported | none | Medium |
| B-05 | Type 1 favoured | 1 | Supported | none | High |
| B-06 | Energy ordering and metastability | 2 | Unsupported | Major | High |
| B-07 | Sign of my | 1 | Supported | none | High |
| C-01 | Cylindrical core | 1 | Supported | none | High |
| C-02 | Twisting helicity | 1 | Supported | none | High |
| C-03 | Span of γ | 1 | Supported | none | High |
| C-04 | Wall width variation | 1 | Contradicted | Minor | High |
| C-05 | Why mx misfits | 1 | Unsupported | Minor | Medium |
| C-06 | Depth of the plotted line scan | 1 | Contradicted | Minor | High |
| D-01 | DMI effect | 1 | Supported | none | High |
| D-02 | Radius and width numbers | 1 | Partially Supported | Minor | High |
| D-03 | Agreement with [20, 52] | 1 | Contradicted | Minor | High |
| D-04 | DMI not needed | 1 | Supported | none | High |
| E-01 | Length scales from the one-cell model | 2 | Contradicted | Major | High |
| E-02 | Sweep maps the competition | 2 | Partially Supported | Major | Medium |
| E-03 | BIC picks five | 1 | Partially Supported | Minor | High |
| E-04 | Class labels | 2 | Partially Supported | Minor | High |
| E-05 | Class 2 region | 1 | Partially Supported | Minor | High |
| E-06 | Trends in R | 1 | Partially Supported | Minor | Medium |
| E-07 | Width range | 1 | Supported | none | High |
| E-08 | Continuous helicity change | 1 | Supported | none | Medium |
| F-01 | Measured radius | 1 | Supported | none | High |
| F-02 | Constraint on D and Keff | 2 | Contradicted | Critical | High |
| F-03 | No unique parameters | 1 | Supported | none | High |
| G-01 | Normal incidence | 1 | Supported | none | Medium |
| G-02 | Tilted differential contrast | 2 | Supported | none | Medium |
| G-03 | Four lobes | 1 | Partially Supported | Minor | High |
| G-04 | LTEM | 1 | Supported | none | Medium |
| G-05 | MFM | 1 | Supported | none | High |
| G-06 | Testable route | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al. 2020 [26] | full text (arXiv) | confirmed |
| C-002 | Luo et al. 2023 [27] | full text (arXiv) | confirmed |
| C-003 | Wang et al. 2018 [52] | full text | confirmed |
| C-004 | Büttner et al. 2018 [20] | full text (arXiv) | confirmed |
| C-005 | Komineas et al. 2023 [58] | full text (arXiv) | confirmed |
| C-006 | Thiaville et al. 2003 | abstract | confirmed |
| C-007 | Montoya et al. 2017 [30] | abstract | confirmed |
| C-008 | Lemesh and Beach 2018 [32] | abstract | confirmed |
| C-009 | Holt et al. 2025 [43] | abstract | confirmed |
| C-010 | Pathak et al. 2024 [53] | abstract | confirmed |

## Appendix C: Limits of this review

- No simulations were rerun; data and code are not available.
- Values from Figs. 4, 5 and 7 were read from the plots; Figs. 6(a) and 7 were read by matching the colours of the embedded images to their colour bars.
- Ref. [26] was read as the arXiv v1 preprint, not the published version.
- Every source in Appendix B was opened (some at abstract level only; [26] as its arXiv v1 preprint). The paper's other background citations were not checked for content, and record lookups for some of them were rate-limited.
- Ref. [40] has no DOI and was not checked. Errata exist for background refs [11] and [35]; neither was read.
