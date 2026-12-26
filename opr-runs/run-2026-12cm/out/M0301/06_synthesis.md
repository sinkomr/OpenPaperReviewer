# Review of "Observation of a Space-Glass Time Crystal"

| | |
|---|---|
| Paper | arXiv:2612.07639v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2612.07639v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a vibrated, amorphous (bidisperse) packing of chiral granular spinners in a circular boundary rotates as one body with a period near 2.8 h, and calls this a "space-glass time crystal", rigid in space and time but ordered only in time. The coherent rotation of a spatially disordered packing is well supported, as is the path from the two monodisperse crystals through 11 compositions. The stronger claims are established only in part. The main reason is that temporal order is shown over about two periods: |G(t)| ends near 5.2 h although the text says the window exceeds 7 h, and the persistence P, used to say disorder lowers temporal order by only about 20%, is read at a lag of about 1% of a period. Glassy solidity, temporal rigidity and persistence at large size are not demonstrated.

**In plain language.** Thousands of small vibrating discs of two sizes, packed in a round dish, turn slowly together like a solid wheel. That is shown convincingly for a few turns. The data do not yet show that this is a new phase of matter that would keep time indefinitely, or that the disordered packing behaves as a true glass.

## 2. What the paper establishes

- The bidisperse packing has no long-range translational or orientational order (B-01, B-02), and crystalline order is lost away from the monodisperse limits (D-01).
- It rotates coherently, with particles keeping their radius (C-01, C-06), and the period agrees between |G(t)|, the spectrum and single trajectories (D-06, D-11).
- Rotation persists at all 11 compositions linking the two monodisperse limits (D-08), with rate and persistence varying smoothly (D-03, D-09).
- In the flower-shaped boundary the MSD stays below about one small-particle area for an hour and is subdiffusive (B-03, B-06).
- The steady drive sets no period near the observed one (A-05). The torque-balance estimate is algebraically sound and is offered with its mismatch to the data stated (E-04). The monodisperse rates fall steeply with size, about as R^-2.4 and R^-3 (E-02).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written stands in a narrower form.

### 3.2 Major

#### I-1: Temporal order is shown over about two periods (C-07)

Fig. 1c ends at about 5.2 h (1.9 periods of 2.77 h), while the text says the window "exceeds 7 hours". The spectral peaks of Fig. 3a are as broad as a record of this length allows. No repeated starts are reported for this packing, and size dependence was measured only for monodisperse packings, where the rotation rate falls as R^-2.4 to R^-3. A finite rigid body turned by a steady boundary torque would also give these data. The definition of time order in the large-volume limit [C-001] and the authors' earlier tests (random phase, added noise) on a monodisperse crystal [C-002] are the natural benchmarks. What stands: coherent periodic rotation over the window shown.

![Fig. 1c of the paper](figures/fig1c.png)

*The curve stops near 5 h, after four zeros; the inset trajectories run clockwise from light to dark. From Fig. 1c of Liu et al., arXiv:2612.07639v1, CC BY 4.0; cropped and enlarged.*

#### I-2: The persistence P cannot measure long-time order (D-04)

P is evaluated where the total MSD reaches 2.5 D_s^2. For rigid rotation of a disc of radius 28 D_s this is a turn of 0.079 rad, about 1.3% of a period (about 2 min at f_s = 0.41). "Reduces global temporal order by only about 20%" therefore stands only as: velocity directions are about 70–80% coherent over minutes. A phase-coherence measure at lags of several periods, against composition, would decide it.

#### I-3: The glass is not shown to be solid, and was probed in another geometry (B-04, B-05)

The MSD reaches about 0.85 D_s^2 at 1 h and is still rising with exponent about 0.65, without a plateau. This does not show that particles never leave their cages. The measurement used a flower-shaped boundary that suppresses the rotation under study. What stands: a dense, amorphous, subdiffusive packing. Co-rotating-frame dynamics of the circular run would settle it.

#### I-4: Rigidity, exactness and a distinct phase are stated more strongly than shown (C-09, C-10, F-01, F-02)

No perturbation or mechanical response is measured; rigidity is inferred from co-rotation and a roughly steady period. "Exact translational order only in time" conflicts with the paper's own "good accuracy", "time defects" and P ≈ 0.8. No transition or size study separates a "distinct phase" from one rotating state whose structure changes with composition. What stands: spatial crystalline order can be removed without stopping the collective rotation.

## 4. Minor and cosmetic points

- Fig. 1c shows no decay of |G| to about 5.2 h; the stated window above 7 h is not plotted (C-04).
- Spontaneity of the time-translation breaking is not checked by repeated starts for this packing (C-08).
- For f_s = 1 the zero crossings in Fig. 2b fall at about 0.72, 2.55 and 4.93 h, half-periods about 30% apart, so "periodic to high accuracy" is not shown for that crystal (D-05).
- Eq. (1), an average over all particle pairs, as written would be far below 1 at short lag; Fig. 1c needs a normalisation that is not stated (C-05).
- The Fig. 1c inset trajectories run clockwise; the text says counterclockwise (C-02).
- "Up to 7 hours" rests on a video that was not available (C-03).
- For f_Bragg, the window l_W and any baseline are not given; an isotropic ring gives 6 l_W/pi, so the plotted 0.01–0.03 needs windows under about 1° or a subtraction (D-02).
- |omega| is not monotonic for small particles: about 65 rad/h at R_eff = 5.8 and 83 at 7.0 (E-01).
- Two extra particles on 49 raise phi by 0.032, not 0.05 (E-03).
- The gamma ≈ 0.7 attributed to Refs. [15, 23] is not in their preprints (E-05).
- Ref. [8] is a proposal and Ref. [12] a holographic model, not realisations (A-02). Ref. [15] itself says its dense-phase rotation sense is set by a bias (A-04).
- The explanation of |omega| against composition is untested (D-10); "time defects" are not quantified (D-07).
- Simulations in 2016 found rigid rotation of disordered confined spinners [C-004]; the paper does not cite this (F-03).
- "Maximal bidispersity" for f_s = 0.41 is loose. Ref. [16] is printed as "W. Anderson" (not checked). Error bars are not defined.

## 6. References

Ref. [15] supports the monodisperse spacetime crystal; as a preprint it does not give gamma ≈ 0.7 and does not support calling its rotation sense spontaneous. Ref. [23] supports the use of the flower boundary; whether it gives gamma ≈ 0.7 could not be settled. Refs. [8] and [12] do not support "realization". Ref. [5] supports the equilibrium no-go statement. Published versions of [15] and [23] were not read in full.

## 7. Methods

Sound: structural diagnostics (g(r), S(q)), the composition series with both limits, and agreement of the period across three analyses. Gaps: the G(t) formula; record length; lag choice for P; undisclosed f_Bragg settings; glass dynamics in another geometry; no repeats or perturbations for the bidisperse packing; no uncertainties on exponents; no data or code statement; the video is not supplied.

## 8. What would settle the open questions

1. Records of tens of periods for the bidisperse packing, with the phase diffusion of the rotation angle. (Smallest set for I-1, I-2 with item 2.)
2. The same at two or more system sizes and over repeated starts.
3. Added noise or a kick, following the period and phase.
4. Co-rotating-frame MSD, cage-relative MSD and overlap function in the circular run.
5. The G(t) formula as computed, l_W and baseline, the coordinate convention, and the full trajectory data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: No long-range translational order | established |
| B-05: Amorphous solid with glassy dynamics | established in part |
| C-01: Rigid-body rotation | established |
| C-07: Long-range temporal order; a time crystal | established in part |
| C-09: Rigid in space and time | established in part |
| C-10: Exact order in time only | established in part |
| D-04: Temporal order reduced by only about 20% | established in part |
| D-06: Disordered sample remains periodic | established |
| D-08: Continuous connection to the spacetime crystal | established |
| F-01: Rigidity and order decoupled; space and time breaking decoupled | established in part |
| F-02: A distinct classical phase | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Time glass and time liquid experiments lacking | 1 | Supported | — | Medium |
| A-02 | Where spacetime crystals have been realised | 1 | Partially Supported | Minor | High |
| A-03 | Particle chirality | 1 | Supported | — | Medium |
| A-04 | Chirality not spontaneously selected, unlike Ref. [15] | 1 | Partially Supported | Minor | High |
| A-05 | Drive is effectively time independent | 1 | Supported | — | High |
| B-01 | No long-range translational order | 2 | Supported | — | High |
| B-02 | No orientational order from S(q) | 1 | Supported | — | Medium |
| B-03 | MSD stays below about one particle area | 1 | Supported | — | High |
| B-04 | Particles never leave their cages | 2 | Unsupported | Major | Medium |
| B-05 | Amorphous solid with glassy dynamics | 2 | Partially Supported | Major | Medium |
| B-06 | Local MSD exponent | 1 | Supported | — | High |
| C-01 | Rigid-body rotation | 2 | Supported | — | Medium |
| C-02 | Rotation sense | 1 | Contradicted | Minor | High |
| C-03 | Persistence up to 7 hours | 2 | Cannot Evaluate | Minor | High |
| C-04 | No envelope decay over a window above 7 h | 2 | Partially Supported | Minor | High |
| C-05 | Definition of G(t) | 1 | Partially Supported | Minor | High |
| C-06 | Constant-radius trajectories | 1 | Supported | — | High |
| C-07 | Long-range temporal order; a time crystal | 3 | Partially Supported | Major | Medium |
| C-08 | Spontaneous breaking of continuous time translation | 2 | Partially Supported | Minor | Medium |
| C-09 | Rigid in space and time | 3 | Partially Supported | Major | Medium |
| C-10 | Exact order in time only | 3 | Partially Supported | Major | High |
| D-01 | Spatial order lost away from the limits | 2 | Supported | — | Medium |
| D-02 | Definition of the space-crystalline fraction | 1 | Partially Supported | Minor | Medium |
| D-03 | Directional persistence against composition | 2 | Supported | — | Medium |
| D-04 | Temporal order reduced by only about 20% | 3 | Partially Supported | Major | High |
| D-05 | Crystalline samples periodic to high accuracy | 2 | Partially Supported | Minor | Medium |
| D-06 | Disordered sample remains periodic | 2 | Supported | — | Medium |
| D-07 | Time defects | 2 | Partially Supported | Minor | Medium |
| D-08 | Continuous connection to the spacetime crystal | 2 | Supported | — | Medium |
| D-09 | Angular velocity against composition | 1 | Supported | — | High |
| D-10 | Why the rate varies with composition | 2 | Unsupported | Minor | Medium |
| D-11 | Peak frequencies and periods | 1 | Supported | — | High |
| E-01 | Rate falls monotonically with size | 1 | Contradicted | Minor | High |
| E-02 | Power-law exponents | 2 | Supported | — | Medium |
| E-03 | Effect of two extra particles | 1 | Contradicted | Minor | High |
| E-04 | Torque-balance scaling | 1 | Supported | — | High |
| E-05 | Subdiffusion exponent from earlier work | 1 | Unsupported | Minor | Medium |
| F-01 | Rigidity and order decoupled; space and time breaking decoupled | 3 | Partially Supported | Major | Medium |
| F-02 | A distinct classical phase | 3 | Partially Supported | Major | Medium |
| F-03 | Proposal and first realisation of space-glass time crystals | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Watanabe and M. Oshikawa, Absence of quantum time crystals, Phys. Rev. Lett. 114, 251603 (2015) | full_text | confirmed |
| C-002 | G. Liu, J. Bai, M. Baggioli, J. Zhang, Three-stage melting of a macroscopic continuous spacetime crystal, PNAS 123, e2613063123 (2026) | full_text | confirmed |
| C-003 | Z. Zheng, C. Jiang, Y. Chen, M. Baggioli, J. Zhang, Topological signatures of collective dynamics and turbulent-like energy cascades in apolar active granular matter, PNAS 123, e2510873123 (2026) | full_text | confirmed |
| C-004 | B. C. van Zuiden, J. Paulose, W. T. M. Irvine, D. Bartolo, V. Vitelli, Spatiotemporal order and emergent edge currents in active spinner materials, PNAS 113, 12919 (2016) | full_text | confirmed |
| C-005 | T. Li et al., Space-time crystals of trapped ions, Phys. Rev. Lett. 109, 163001 (2012) | abstract | confirmed |
| C-006 | P. Yang, M. Baggioli, Z. Cai, Y. Tian, H. Zhang, Holographic dissipative space-time supersolids, Phys. Rev. Lett. 131, 221601 (2023) | abstract | confirmed |
| C-007 | T. Haga, Time glasses: Symmetry-broken chaotic phase with a finite gap, Phys. Rev. Research 8, 013257 (2026) | abstract | confirmed |
| C-008 | R. C. Verstraten, R. F. Ozela, C. Morais Smith, Time glass: A fractional calculus approach, Phys. Rev. B 103, L180301 (2021) | full_text | confirmed |
| C-009 | Z. Wang, P. M. Schindler, M. Bukov, M. H. Michael, Discrete time liquids, arXiv:2610.30266 (2026) | abstract | confirmed |
| C-010 | N. Träger et al., Real-space observation of magnon interaction with driven space-time crystals, Phys. Rev. Lett. 126, 057201 (2021) | abstract | confirmed |
| C-011 | A. P. Petroff, C. Whittington, A. Kudrolli, Density-mediated spin correlations drive edge-to-bulk flow transition in active chiral matter, arXiv:2301.04710 (2023) | full_text | confirmed |
| C-012 | H. Zhao and I. I. Smalyukh, Space-time crystals from particle-like topological solitons, Nature Materials 24, 1802 (2025) | abstract | confirmed |
| C-013 | J. Smits, L. Liao, H. T. C. Stoof, P. van der Straten, Observation of a space-time crystal in a superfluid quantum gas, Phys. Rev. Lett. 121, 185301 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Video 1 was not available.
- Published versions of Refs. [15] and [23] were not read in full; findings use the preprints. Whether they state gamma ≈ 0.7 is unsettled.
- Several background references were checked by record only. Ref. [16] was not checked. No finding rests on them.
- Values from figures were read from rendered pages; raw data are not available.
- The literature search for earlier experiments was not exhaustive.
