# Review of "Angle-dependent magnetoresistance and size effects in ultraclean CaVO3 thin films"

| | |
|---|---|
| Paper | arXiv:2612.26665, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle-dependent magnetoresistance (MR) of 38 nm CaVO3 films in van der Pauw and four-probe geometry. The measurements are useful: a large, near-linear perpendicular MR at about 5 K (58–65 % at 7 T), far above bulk crystals, and rotations in two planes. The explanations are not established. The main reason is quantitative: with the paper's own two-band values the second carrier, named as dominant for the linear MR, holds about 10 % of the zero-field conductance, so with an ordinary first channel it can raise the resistance by 17 % at most, not 65 %. The surface-scattering explanation of the fine structure uses the magnetic-field angle where the cited model has the electron's angle of incidence. The stated form MR ∝ |cos θ| does not fit the data, and "in-plane isotropy and film homogeneity" cannot follow from averaged data.

**In plain language.** The films' electrical resistance rises strongly in a magnetic field, much more than in bulk crystals. That observation holds up. Why it happens, and why it changes with field direction the way it does, is not shown by this work.

## 2. What the paper establishes

- A large near-linear perpendicular MR at 4.5–5 K in two films and two geometries, with no saturation to 7 T (B-02, B-03).
- For the RRR 60 film, 58 %, 48 % and 22 % at 7 T for the three field orientations (C-01), far above the bulk value of about 4 % (C-02, F-03).
- A dominant two-fold angle dependence at high field (C-03), fine structure with four- and two-fold symmetry (C-09), transverse MR above longitudinal (C-06), and a change from minima to maxima at 0° in the transverse rotation (C-10).
- Averaged MR of similar angular shape in the two geometries (C-11).
- A Hall signal consistent with more than one transport channel, with fitted values that reproduce the zero-field and Hall resistances (B-04, B-05); the cyclotron-radius and field-scale arithmetic (D-02, D-04, D-05).

Methods done well: two contact geometries on two pieces, and field rotation both across and along the current, which separates the field–current angle from the field–film angle.

## 3. Main problems

### 3.1 Critical

#### I-1: The assigned mechanism of the linear MR (D-06, D-09, D-03)

The paper concludes that intrinsic mechanisms, mainly impeded orbital motion, cause the linear MR, carried by the higher-mobility channel. From p. 4: σ1 ∝ 7.8×10^21 × 1104, σ2 ∝ 1.64×10^20 × 5710, so σ2/(σ1+σ2) = 0.098. The paper says channel 1 is in the low-field limit where the effect is masked. Switching channel 2 off then raises R by 1/(1 − 0.098) − 1 = 11 %; letting it respond as any relaxation-time Boltzmann channel with the same zero-field conductance, with either Hall sign, gives at most 17 % at 7 T. Reaching 65 % would need a share of about 30 %. The plain two-band formula with these values gives 6 % at 7 T. Fig. 2c shows 65 %. The data are also linear from about 0.5 T, well below the paper's B* = 2.75 T. The step from sharp Fermi-surface corners to local scattering is a possibility that the cited work also raises [C-003], and the group's earlier preprint offers it as "a possible picture" [C-004]; nothing shows that CaVO3 has such hot regions. The robustness of linear MR to a parallel conventional channel in [C-003] requires that channel to be in the high-field limit, which channel 1 is not. Resolution: a Boltzmann calculation of ρxx and ρxy that reproduces size and onset, or withdrawal of the assignment to channel 2.

#### I-2: Origin of the two-fold fine structure and the surface model (E-07, E-08)

Soffer's specularity is a function of the angle between each electron's wave vector and the surface normal [C-005]. Fig. 5 plots it against the magnetic-field angle, and its curves equal exp[−(4π(Δd/λF) sin θ)²]. So "p ≈ 1 for perpendicular fields independent of roughness" does not follow from the model, and no resistance is computed from p. The abstract's statement that surface scattering accounts for the two-fold fine structure therefore has no support. Resolution: a size-effect MR calculation with p evaluated over incidence angles.

### 3.2 Major

#### I-3: The two-fold variation is not shown to be a film-size effect, nor |cos θ| (C-04, E-01, E-02)

At 90° the MR is still 59 % (vdP, 5 K), 81 % (θ⊥) and 41 % (θ∥) of its value at 0°; |cos θ| requires zero (Figs. 2, 3). Most of the two-fold signal follows the angle between field and current (33 points in θ∥ against 11 points in θ⊥), the ordinary Lorentz-force difference, which needs no size effect. Only θ⊥ isolates the film normal, and bulk crystals with I ∥ a already differ between the two transverse field directions (ratio about 0.81 at 18 T [C-001]). Those crystals show the largest MR with field along the current, so the films do differ from bulk; which film property causes this is not tested. No size-effect calculation or thickness series is given. A film contribution to θ⊥ remains possible.

#### I-4: Homogeneity and isotropy (C-12, D-01)

Averaging two current directions removes in-plane anisotropy, and the four-probe "average" is the mean of the θ⊥ and θ∥ scans, which stands in for two current directions only if the film is already isotropic. Similar averages in two pieces do not discriminate disorder-driven linear MR [C-006] from intrinsic. Resolution: direction-resolved data and a homogeneity or disorder-dependence test.

#### I-5: Attribution of the four-fold structure (E-06)

A four-fold term is clear in the transverse rotation: fits to curves digitized from Fig. 3d give it equal to or larger than the two-fold term at 1–3 T, and it persists to 7 T. Its link to the Fermi surface rests on the symmetry match and the loss at 55 K, but θ⊥ was not measured at 55 K, and no calculation or control is given. The Fermi surface is a candidate, not an established cause. Resolution: a Boltzmann calculation in the θ⊥ geometry and repeated rotations.

#### I-6: The concluding causal statement (F-02)

Enhanced purity and size effects are not varied, so the data show large MR in clean films, not that these causes induce it.

## 4. Minor and cosmetic points

- A-02: "multi-band transport governs the temperature-dependent resistivity" is not analysed here.
- A-03: the inset of Fig. 1b gives α of 2.5–2.75 at 7–16 K, not about 2. The earlier preprint does show α near 2 below 10 K [C-004].
- A-04: CaVO3's Fermi surface has been measured by de Haas–van Alphen [C-002].
- B-01: at 55 K the field exponent is about 1.5.
- B-06: the second carrier density falls at 55 K; it does not increase.
- C-05: in θ⊥ at 1–2 T the MR at 90° is not a minimum relative to 0°.
- C-07, C-08: explanations for longitudinal MR, specular scattering and skipping orbits are untested.
- C-13: no RRR 60 mobility is given; the MR ratio runs from 0.75 to 0.89.
- D-07: a fall of MR with temperature does not single out the model.
- E-10: the cusp is offered as a "may"; no MR is computed and the l_eff formula has no angle in it.
- D-08: μ2B = 1.86 at 7 T and 55 K.
- E-03: the variation reaches about 33 points, not "up to 25%".
- E-04: the angles 2° and 7° hold at 7 T.
- E-05: thermal broadening is a weaker explanation than the drop in mobility.
- E-09: the formula gives l_eff = 402 and 251 nm (carrier 1), 405 and 127 nm (carrier 2).
- F-01: the three proposed causes of the enhancement are untested.
- The abstract's "5 K" four-probe values were measured at 4.5 K, for the RRR 60 film; the RRR 72 film reaches 65 %. No four-probe data at 55 K are shown. p. 6 cites "Fig. 2" for the RRR 60 film.
- The abstract's "consistently linear" holds at 5 K; the body correctly describes 55 K as partly quadratic.

## 6. References

[9] supports the bulk benchmark. [11] supports the field scale B*, and enhanced scattering at sharp corners only as a possibility. [25] does not support the use of the field angle (abstract read). [13] supports that inhomogeneity gives linear MR, not the direction argument. [6] (preprint) supports two electron channels and offers impeded motion only as a possibility. [7] and [5] support in part. [22] and [23] could not be opened; no finding rests on them.

## 7. Methods

Sound: two geometries, two pieces, two rotation planes, I–V slope resistances, fitted values consistent with Rs(0) and Hall data. Gaps: no harmonic or functional fit of the angle scans; no uncertainties on two-band values; no check of the two-band values against ρxx(B); specularity evaluated at the wrong angle; no thickness, disorder or bulk control; excitation, alignment and repeatability unstated; supplementary material and data not posted.

## 8. What would settle the open questions

Smallest set for the Critical findings (first two items):

1. A Boltzmann calculation of ρxx(B, θ) and ρxy(B) on the CaVO3 Fermi surface with the proposed scattering anisotropy, compared with size, onset and angle dependence.
2. A size-effect calculation with p(incidence angle), or removal of the surface-scattering attribution.
3. Repeated up and down rotations with harmonic analysis of raw data.
4. A thickness series, and a bulk crystal in the same three geometries.
5. Direction-resolved vdP data and a homogeneity or disorder series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: linear perpendicular MR at low temperature | established |
| C-01: 58, 48, 22 % at 7 T | established |
| C-02: strongly enhanced over bulk | established |
| C-03: dominant two-fold symmetry | established |
| C-09: four- and two-fold fine structure | established |
| D-06: second carrier dominates the linear MR | contradicted |
| D-09: intrinsic mechanisms, mainly impeded motion | not established |
| E-01: two-fold symmetry indicates film effects | established in part |
| E-02: variation explained by size effects | established in part |
| E-06: four-fold structure from the Fermi surface | established in part |
| E-07: two-fold structure from surface scattering | not established |
| F-02: purity and size effects induce the enhancement | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | RRR and ageing | 1 | Supported | — | High |
| A-02 | Multi-band transport governs R(T) | 2 | Unsupported | Minor | Medium |
| A-03 | α approaches 2 at low temperature | 1 | Contradicted | Minor | High |
| A-04 | CaVO3 Fermi surface unconfirmed | 1 | Partially Supported | Minor | High |
| B-01 | Linear at 5 K, quadratic at 55 K | 1 | Partially Supported | Minor | High |
| B-02 | No saturation to 7 T | 1 | Supported | — | High |
| B-03 | Linear perpendicular MR at low temperature | 2 | Supported | — | High |
| B-04 | Two electron-like carriers from Hall curvature | 1 | Supported | — | Medium |
| B-05 | μB at 7 T | 1 | Supported | — | High |
| B-06 | Both densities increase at 55 K | 1 | Contradicted | Minor | High |
| C-01 | MR values at 7 T | 2 | Supported | — | High |
| C-02 | MR enhanced over bulk | 2 | Supported | — | High |
| C-03 | Two-fold symmetry dominates | 1 | Supported | — | High |
| C-04 | MR ∝ |cos θ| | 2 | Contradicted | Major | High |
| C-05 | Minima at 90° at all fields | 1 | Contradicted | Minor | High |
| C-06 | Transverse exceeds longitudinal | 1 | Supported | — | High |
| C-07 | Longitudinal MR from current spreading | 2 | Unsupported | Minor | Medium |
| C-08 | Specular scattering and skipping orbits | 2 | Unsupported | Minor | Medium |
| C-09 | Fine structure with four- and two-fold symmetry | 2 | Supported | — | High |
| C-10 | Minima turn into maxima | 1 | Supported | — | High |
| C-11 | Two geometries look alike | 1 | Supported | — | High |
| C-12 | Isotropy and homogeneity demonstrated | 2 | Unsupported | Major | High |
| C-13 | MR ratio equals mobility ratio | 2 | Unsupported | Minor | High |
| D-01 | Inhomogeneity excluded | 2 | Unsupported | Major | High |
| D-02 | Impeded-orbital-motion field scale | 2 | Supported | — | High |
| D-03 | Sharp corners impede orbits | 2 | Partially Supported | Major | Medium |
| D-04 | Cyclotron radius exceeds thickness | 1 | Supported | — | High |
| D-05 | Second carrier high-field crossover | 1 | Supported | — | High |
| D-06 | Second carrier dominates the linear MR | 3 | Contradicted | Critical | High |
| D-07 | Temperature trend supports the model | 1 | Partially Supported | Minor | High |
| D-08 | Both carriers low-field at 55 K | 1 | Contradicted | Minor | High |
| D-09 | Intrinsic mechanisms are the main cause | 3 | Unsupported | Critical | High |
| E-01 | Two-fold symmetry indicates film effects | 2 | Partially Supported | Major | High |
| E-02 | Variation explained by size effects | 2 | Partially Supported | Major | High |
| E-03 | Variation of up to 25 % | 1 | Contradicted | Minor | High |
| E-04 | Projected diameter angles | 1 | Partially Supported | Minor | High |
| E-05 | Fine structure lost by thermal broadening | 2 | Unsupported | Minor | Medium |
| E-06 | Four-fold structure from the Fermi surface | 2 | Partially Supported | Major | Medium |
| E-07 | Two-fold fine structure from surface scattering | 3 | Unsupported | Critical | Medium |
| E-08 | p = 1 for perpendicular field | 2 | Contradicted | Major | Medium |
| E-09 | Effective mean free paths | 1 | Contradicted | Minor | High |
| E-10 | Cusp from field-dependent mean free path | 2 | Unsupported | Minor | Medium |
| F-01 | Causes of the enhancement | 2 | Unsupported | Minor | Medium |
| F-02 | Purity and size effects induce the enhancement | 3 | Partially Supported | Major | High |
| F-03 | Bulk MR at 7 T | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jung et al. 2002 | full_text (preprint) | corrected |
| C-002 | Inoue et al. 2002 | full_text (preprint) | confirmed |
| C-003 | Hinlopen et al. 2022 | full_text (preprint) | corrected |
| C-004 | Müller et al. 2026 | full_text (preprint) | corrected |
| C-005 | Soffer 1967 | abstract | confirmed |
| C-006 | Parish and Littlewood 2003 | full_text (preprint) | confirmed |
| C-007 | Brahlek et al. 2024 | full_text (parts) | confirmed |

## Appendix C: Limits of this review

- The supplementary material (S1–S6) was not available; the two-band fit, the |cos θ| fit and the Soffer–Cottey application could not be inspected.
- No raw data. Angle curves were digitized from the figure images; the low-field harmonic amplitudes are below 1 % MR and depend on the figures being faithful.
- The conductance-share bound assumes two parallel channels as the paper's two-band model does, an ordinary first channel, the fitted zero-field values and, for the 17 %, a four-fold relaxation-time response in the second. If the fitted channels are not physical carriers, the assignment has even less basis, and the bound is not a statement about real Fermi-surface sheets.
- Refs. [1]–[4], [8], [10], [12], [14]–[24] (other than those listed), [26], [27] were not read; [22] and [23] were sought and not opened.
- Preprint versions were read for C-001, C-002, C-003, C-004 and C-006.
