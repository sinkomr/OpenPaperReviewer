# Review of "Measurement of Magnonic Quantum Geometry"

| | |
|---|---|
| Paper | arXiv:2611.18897, v1 |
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

The paper shows how ratios of inelastic neutron intensities, taken in different Brillouin zones, give the pseudospin vector d̂(k) of a two-sublattice ferromagnet, and applies this to published Gd data. The central measured result holds: around K the in-plane vector has unit length and winds once, and near Γ it is constant, so the quantum metric is large at K and absent at Γ. The maps in Fig. 3 carry less than claimed: the radial dependence of the main panels is assumed from a Dirac cone, there are no units or errors, and the comparison with a model is by eye. The closed formulas for the metric lack a factor of 1/4 and their xy sign disagrees with Fig. 3c, and signs in Fig. 2, the text and Methods are inconsistent. The reconstruction itself was proposed before, including for Gd with simulated intensities, in a work the paper cites only for a Hamiltonian. These problems are correctable; none removes the measured texture.

**In plain language.** The authors use neutron scattering to read off the "shape" of spin-wave states in the metal gadolinium. The basic pattern they see is convincing. The final maps are partly built from an assumed form, some formulas and signs need correcting, and the idea of doing this was already proposed by others.

## 2. What the paper establishes

- The intensity formula for this class of magnet and its normalised ratio J (A-04, A-05), and the two-zone inversion for d̂x, d̂y (A-06, Eq. M.1).
- A unit-length in-plane d̂ winding once around K in Gd (C-01). The reviewer's digitization of Fig. 2 finds sqrt(d̂x²+d̂y²) ≈ 1.00 (16-84 % about 0.95-1.07) away from K, a consistency test the paper could report itself.
- A constant d̂ near Γ (C-06), one branch per L along (H,H) (C-03), and hence a large metric at K and none at Γ (D-06).
- That the metric can be obtained by differentiating the measured maps (D-03). The angular patterns of Fig. 3, including the insets, agree with Eq. (3) if x is along (K,−K), which the paper should state.
- d̂z = 0 in Gd from symmetry, as in the source study (E-06); the standard two-band metric and curvature formulas (A-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The experimental metric and the claimed agreement are narrower than stated (D-02, D-04, D-05)

The main panels of Fig. 3 insert the 1/q² law of a Dirac cone, so only their angular dependence is measured. The text says they are "based on the gapless Dirac magnon", but the caption calls them experimentally determined and a "model independent measurement". The derivative-based metric appears only as insets without axes or scale. No panel has units or uncertainties, the comparison with the model is by eye, and the mirror asymmetry mentioned is not quantified. Fix: full-size derivative maps with scales and a smoothing test, and cuts against the model on one scale.

#### I-2: What the method can give is narrower than stated (A-09, A-07)

The intensities depend on sin θ only, so the sign of d̂z, and of the Berry curvature, cannot come from them; the Method section gives no rule. The metric follows under two-band, equivalent-sublattice, isotropic assumptions. Gd (Ω = 0) does not test this.

#### I-3: Novelty relative to earlier work (E-01)

Reference 32 (first version January 2026) proposes the same structure-factor reconstruction of the full tensor and treats Gd with simulated intensities [C-001]. The source study already reported the winding in the same data [C-002]; the two-band intensity form is older [C-004]. The distinct contribution is applying the reconstruction to measured maps, and should be stated as that.

#### I-4: Generality to other magnets (E-03, E-04)

The massive-Dirac evidence (S6, S7) was not supplied. The materials named include CoTiO3, which has anisotropic exchange and antiferromagnetic stacking [C-005], outside the derivation.

## 4. Minor and cosmetic points

- The closed formulas for g^ij (p. 5) lack the factor 1/4 of Eq. (3), x and y are not defined, and the sign of g^xy disagrees with the product of the Fig. 2 maps as against Fig. 3c (D-01).
- The d̂y formula in Methods has the sign opposite to Eq. (M.1); if it was used, Fig. 2c and the winding sense are reversed, though not the metric of Eq. (3) (A-08).
- Fig. 2 caption signs for L=1 and L=2 are reversed relative to the panels (C-02).
- u+ is said to appear at even L; near Γ it is the lower branch that does (C-04).
- J maps have the sign opposite to Fig. 2a with the p. 3 branch definitions; d̂ should not depend on L (C-05).
- L=1 and L=2 intensities are combined without stating a Q-dependent correction; estimated effect on J near K about 0.04, calculation with a recalled form factor (B-02).
- Fixed ±1.5 meV windows cannot separate branches within about 0.03 r.l.u. of K (B-03).
- An uncited photoemission reconstruction in CoSn bears on "only engineered systems" (E-02) [C-006].
- The Fisher information is that of a one-magnon spinor, not a many-body measure (E-05).
- e^{ik·r} should be e^{−ik·r} (A-02).
- Fig. 2a caption reads "2 ± 0.02" for both colours; "Dada availability"; reference 29 pages are 381-385, not 281 [C-007]; reference 31 volume is 111, not 11 [C-008]; "King-Simth" for King-Smith [C-011]; reference 28 prints "Yu. M" for Yu, M. [C-012].

## 6. References

References 33 and 34 support their use [C-002][C-003]. Reference 32 supports its narrow use but contains much of what is presented as new [C-001]. Of reference 35, cited with 34 for the exchange range [C-009], and reference 30, the black-phosphorus measurement [C-010], only the abstracts were read; that of 35 does not mention the range.

## 7. Methods

The normalised ratio and two-zone inversion are sound, and the two-band reduction is well justified for Gd. Gaps: branch extraction and cross-L combination (Topic 1), sign conventions (Topic 2), metric construction (Topic 3), no reported norm test (Topic 4), no supplement or code; the data DOI was not opened (Topic 5).

## 8. What would settle the open questions

There are no Critical findings; items 1 and 2 address the Major items on the metric.

1. Show the derivative maps of Fig. 3 at full size with x, y and units defined, uncertainties, a smoothing test and cuts against the model.
2. Correct the formulas for g^ij and d̂y and release the analysis code, confirming the sign and branch assignments.
3. State the relation to reference 32 and the source studies.
4. Supply S1-S7; show how the sign of Ω is fixed.
5. Report |d̂| with errors, and I+, I− maps with their L.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: intensity formula for two-band ferromagnet | established |
| A-05: J depends only on the spinor | established |
| A-09: tensor from experiment without interaction models | established in part |
| C-01: winding-one texture at K | established |
| C-06: trivial geometry at Γ | established |
| D-02: experimental metric maps | established in part |
| D-03: model-free derivative route | established |
| D-04: agreement establishes protocol | established in part |
| D-05: model-independent measurement | established in part |
| D-06: large metric at K, none at Γ | established |
| E-01: establishes a framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | one spin per cell is trivial | 1 | Supported | none | High |
| A-02 | periodic part definition | 1 | Contradicted | Cosmetic | High |
| A-03 | two-band formulas | 1 | Supported | none | High |
| A-04 | intensity formula | 2 | Supported | none | Medium |
| A-05 | J is geometric | 2 | Supported | none | High |
| A-06 | two-G inversion | 1 | Supported | none | High |
| A-07 | Berry sign from symmetry | 2 | Unsupported | Major | Medium |
| A-08 | d̂y formula | 1 | Contradicted | Minor | High |
| A-09 | tensor without interaction models | 2 | Partially Supported | Major | Medium |
| B-01 | data from earlier studies | 1 | Supported | none | High |
| B-02 | combining L | 2 | Partially Supported | Minor | Medium |
| B-03 | energy windows | 1 | Partially Supported | Minor | Medium |
| C-01 | winding at K | 2 | Supported | none | Medium |
| C-02 | signs by L | 2 | Contradicted | Minor | High |
| C-03 | symmetry along (H,H) | 1 | Supported | none | Medium |
| C-04 | branch by L | 1 | Contradicted | Minor | High |
| C-05 | d̂x near Γ | 2 | Contradicted | Minor | High |
| C-06 | Γ trivial | 1 | Supported | none | Medium |
| D-01 | Dirac metric formulas | 1 | Contradicted | Minor | High |
| D-02 | experimental metric maps | 2 | Partially Supported | Major | Medium |
| D-03 | derivative route | 2 | Supported | none | Medium |
| D-04 | agreement establishes protocol | 2 | Partially Supported | Major | Medium |
| D-05 | model independent | 2 | Partially Supported | Major | Medium |
| D-06 | metric at K and Γ | 2 | Supported | none | Medium |
| E-01 | establishes framework | 2 | Partially Supported | Major | Medium |
| E-02 | only engineered systems | 1 | Partially Supported | Minor | Medium |
| E-03 | massive Dirac | 2 | Cannot Evaluate | Major | High |
| E-04 | applies to many magnets | 2 | Unsupported | Major | Medium |
| E-05 | Fisher information | 2 | Partially Supported | Minor | Medium |
| E-06 | d̂z = 0 in Gd | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wu et al., arXiv:2601.13963 | full_text | confirmed |
| C-002 | Scheie et al., PRL 128, 097201 | full_text | confirmed |
| C-003 | Scheie et al., PRB 105, 104402 | full_text | confirmed |
| C-004 | Shivam et al., arXiv:1712.08535 | abstract | confirmed |
| C-005 | Elliot et al., arXiv:2007.04199 | full_text | confirmed |
| C-006 | Kang et al., arXiv:2412.17809 | abstract | confirmed |
| C-007 | Gianfrate et al., Nature 578, 381 | abstract | confirmed |
| C-008 | Bałut et al., PRB 111, 125161 | abstract | confirmed |
| C-009 | Lindgård et al., PRL 35, 383 | abstract | confirmed |
| C-010 | Kim et al., Science 388, 1050 | abstract | confirmed |
| C-011 | King-Smith and Vanderbilt, PRB 47, 1651 | abstract | confirmed |
| C-012 | Yu et al., Natl. Sci. Rev. 7, 254 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Materials S1-S7 were not available.
- The dataset behind the data DOI was not opened (host blocked); no raw intensities were examined.
- Values from Figs. 2 and 3 were read from the images embedded in the PDF; the derivative check is qualitative.
- Sources read only as abstracts are marked above.
- The form-factor values and lattice constants used in B-02 are recalled, not verified.
- No person has checked this review.
