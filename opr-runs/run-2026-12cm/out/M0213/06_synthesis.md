# Review of "Field-dependent magnetic states in dipole-coupled halves within Fe3O4@SiO2 nanoellipsoids"

| | |
|---|---|
| Paper | arXiv:2612.18446v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a micromagnetic "digital twin" of a split Fe3O4@SiO2 nanoellipsoid from electron tomography, compares its hysteresis loop with an earlier idealized model, and images remanent states by electron holography. The split-core structure, the difference between the two simulated loops and the parallel remanent states of opposite sense are shown. The experimental confirmation of the twin is not. The main reason: at −40 mT, where holography is reported to show the antiparallel state and to match simulated "state 3", the paper's own simulation is almost fully reversed (m_z ≈ −0.94). The comparison with the idealized model also does not isolate which geometrical difference matters.

**In plain language.** The authors made a detailed computer copy of a tiny magnetic particle and compared it with images of real magnetization. The detailed copy behaves very differently from a simpler one. The experiment does not show that the detailed copy is the more accurate of the two; at one key field it disagrees with it.

## 2. What the paper establishes

- A split core with a narrow separation, seen by several imaging modes (A-01, A-02, A-03); reconstruction by a named procedure (A-06).
- The tomography-based model has a much narrower antiparallel interval in its computed loop than the earlier model (B-03), with non-uniform reversal (B-06) and an antiparallel-like state near 30 mT (B-08). The mesh is below the exchange length (B-01).
- Holography shows a clear bar-magnet remanent state (C-03) and a reversed one after −70 mT (C-06).
- The earlier model is correctly described as having parallel and antiparallel states (D-05).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The experiment does not match the simulation field by field (C-07, C-08)

Marker B3 (−40 mT) in Fig. 4a lies on the reversed saturation branch, and state (e) at the same field in Fig. 2 has both halves reversed. The text calls the measured state at this field antiparallel and equates it with simulated state 3. In the experiment full reversal is reported only at −70 mT; in the twin it is essentially complete by −37 mT. In Fig. 2d the right half reverses first and in Fig. 4c,d the left, though the two views are not registered to each other. The measured states are remanent ones, the simulated ones in-field. What agrees is the qualitative order, which the idealized model also gives [C-001].

![Simulated descending branch with the four experimental fields marked](figures/fig4a.png)

*B3 = −40 mT, described as the antiparallel state, sits near m_z = −0.94. From Fig. 4a of Smoliarova et al., arXiv:2612.18446v1; cropped.*

Resolution: simulate the experimental protocol on the imaged particle and compare phase maps.

#### I-2: The antiparallel state and the half-by-half reversal are not demonstrated (C-04, C-05)

Figs. 4b and 4e are clear. Figs. 4c and 4d are patchy with weak external field, and the halves' directions are drawn as arrows. The text describes 4c as a difference image in which unchanged regions vanish; then it does not map the right half at all, and magnetic phase is nonlocal in any case. Resolution: state how each panel was formed, and show opposite phase gradients across the two halves.

#### I-3: The role of minor geometrical features is not isolated (B-04, B-09)

Two loops are compared: the twin and a model built from 2D images of another particle. Sizes, volumes and gap are listed for neither, and no run varies one feature or removes the dipolar coupling. Resolution: matched smooth and rough models, single-half runs and a gap series.

#### I-4: The premise of a nonmagnetic gap (B-10)

The paper places nanometre crystallites inside the gap, and Fig. 1b shows material crossing it. If magnetic, they can couple the halves by exchange, which the model excludes. Resolution: composition of the gap and a model that keeps the bridges.

#### I-5: "More realistic description" and "overestimate the stability" lack a benchmark (D-01, D-02)

No measured quantity is compared quantitatively with both models. The partial reversal seen after −30 mT fits the twin better than the idealized model, but only by 2.5 mT; the intermediate state reported at −40 mT is not one the twin has. Resolution: switching fields measured in small steps on the modelled particle.

## 4. Minor and cosmetic points

- Fig. 1c does not say which direction its colours refer to, so the [011] texture has to be inferred (A-04); the interfacial grain size is not measured (A-05).
- Twin fidelity is unquantified (A-07).
- Crystalline anisotropy: 2|K1|/M_s ≈ 46 mT (K1 recalled), comparable with the 30 mT switching fields (B-02).
- The blue plateau plots at 0.060, not 0.04 (B-05); state (e) is at −40 mT, not −50 mT (B-07).
- The branch asymmetry of about 9 mT is attributed to discretization without a test (B-11); curvature and aspect-ratio explanations are untested (B-12, B-13).
- Both signs in the B–phase relations are reversed relative to the paper's phase equation (C-02).
- The closing suggestion that morphology control can tune remanence for biomedical use is untested: in Fig. 2a the twin keeps m_z ≈ 0.90 at zero field after saturation, and no morphology series is studied (D-04).
- Reversal assumption, field geometry and phase resolution need statements (C-01, C-10, C-11).
- Domain propagation and grain-boundary implications are conjecture (C-09, D-03).
- Figs. 1b and S1b appear to show one particle at lengths of about 650 and 830 nm; check the scale bars (Methods, Topic 3).
- Fig. 4 is called "Fig. 4d" for a simulated result and "Figure 4a" for the initial state on p. 8, where Fig. 2a and Fig. 4b appear to be meant.

## 6. References

[30] supports the existence of the earlier model and its states; it was read at abstract level plus excerpts, and its parameters (in supporting information) were not accessible. [51], cited for M_s, could not be checked: its abstract gives no value.

## 7. Methods

Tomography and simulation tools and main parameters are stated. Missing: segmentation and gap data, convergence and control runs, particle identity, per-panel holography processing, and any data or code statement.

## 8. What would settle the open questions

1. Simulated remanent phase maps for the imaged particle under the real field protocol.
2. Per-panel processing and absolute φ_M for each state, with line profiles.
3. Smaller field steps on that particle to measure switching fields.
4. Control simulations: matched idealized geometry, single halves, gap series, bridges, cubic anisotropy.
5. Calibration check, gap composition, deposited data.

No finding is Critical; items 1–3 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two coupled halves separated by a narrow gap | established |
| B-03: narrower antiparallel interval than the 2D-derived model | established |
| B-04: minor features substantially alter reversal | established in part |
| B-09: reversal governed by coupling and shape | established in part |
| C-04: parallel and antiparallel states resolved | established in part |
| C-08: holography confirms the simulated sequence | established in part |
| D-02: more realistic description of the field response | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two-halves morphology | 1 | Supported |  | High |
| A-02 | EDXS confirmation | 1 | Supported |  | High |
| A-03 | Fragmented internal structure | 1 | Supported |  | High |
| A-04 | [011] texture | 1 | Partially Supported | Minor | Medium |
| A-05 | [111] interfacial crystallites | 2 | Partially Supported | Minor | Medium |
| A-06 | Reconstruction procedure | 1 | Supported |  | Medium |
| A-07 | Fidelity of the twin | 2 | Partially Supported | Minor | Medium |
| B-01 | Material parameters and mesh | 1 | Supported |  | High |
| B-02 | Neglect of crystalline anisotropy | 2 | Partially Supported | Minor | Medium |
| B-03 | Narrower antiparallel interval | 2 | Supported |  | Medium |
| B-04 | Geometry as the cause | 2 | Partially Supported | Major | Medium |
| B-05 | Idealized-model numbers | 1 | Partially Supported | Minor | High |
| B-06 | Saturation and surface deviations | 1 | Supported |  | Medium |
| B-07 | Field of state (e) | 1 | Contradicted | Minor | High |
| B-08 | Antiparallel-like state near 30 mT | 2 | Supported |  | Medium |
| B-09 | Mechanism of reversal | 2 | Partially Supported | Major | Medium |
| B-10 | Nonmagnetic gap | 2 | Partially Supported | Major | Medium |
| B-11 | Cause of branch asymmetry | 2 | Unsupported | Minor | Medium |
| B-12 | Curvature as nucleation sites | 2 | Partially Supported | Minor | Medium |
| B-13 | Aspect ratio and switching field | 1 | Unsupported | Minor | Medium |
| C-01 | Phase separation | 1 | Partially Supported | Minor | Medium |
| C-02 | Induction–phase relations | 1 | Contradicted | Minor | High |
| C-03 | Remanent bar-magnet state | 1 | Supported |  | High |
| C-04 | Parallel and antiparallel resolved | 2 | Partially Supported | Major | Medium |
| C-05 | Meaning of the difference image | 2 | Unsupported | Major | Medium |
| C-06 | Full reversal at −70 mT | 1 | Supported |  | Medium |
| C-07 | −40 mT as simulated state 3 | 2 | Contradicted | Major | High |
| C-08 | Holography confirms the sequence | 2 | Partially Supported | Major | Medium |
| C-09 | Nucleation and grain boundaries | 2 | Unsupported | Minor | Medium |
| C-10 | Resolution in holography mode | 1 | Partially Supported | Minor | Medium |
| C-11 | Field geometry | 1 | Partially Supported | Minor | Medium |
| D-01 | Idealized models overestimate stability | 2 | Partially Supported | Major | Medium |
| D-02 | More realistic description | 2 | Partially Supported | Major | Medium |
| D-03 | Grain-boundary reversal in soft magnets | 2 | Unsupported | Minor | Medium |
| D-04 | Tunable remanence for biomedicine | 2 | Unsupported | Minor | High |
| D-05 | Earlier model | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Steinkraus et al. 2025 ([30]) | abstract | confirmed |
| C-002 | Niraula et al. 2021 ([51]) | abstract | unverified |
| C-003 | Moreno et al., arXiv:1909.02470 | full_text | confirmed |
| C-004 | Vansteenkiste et al., arXiv:1406.7635 | full_text | confirmed |
| C-005 | Almeida et al., arXiv:2204.10220 | full_text | confirmed |
| C-006 | Gatel et al., arXiv:2610.21275 | full_text | confirmed |

## Appendix C: Limits of this review

Not read: the whole text of [30] (passages only, through a page-fetch tool) or its supporting information; the full text of [51]; the other references. "Full text" for C-003, C-004 and C-006 means the relevant sections. No raw data, mesh or scripts were available. Values read from figures carry the reading uncertainties in the extraction. The K1 value and some textbook statements are from recollection.
