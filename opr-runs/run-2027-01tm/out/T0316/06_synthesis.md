# Review of "Vortex-parity-controlled diode effect in Corbino topological Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2601.14384v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in Corbino-geometry Josephson junctions on a bulk-insulating topological insulator the preferred supercurrent direction reverses with the parity of the number of Josephson vortices. The observation holds up: in the circular device the sign alternates for vortex numbers 1 to 8 (and mirrored at negative values) at 0.25 K, with several independent field cools per plateau, and the square device agrees over a smaller range. That neither control alternates also holds for the devices measured. What is not established is the cause. The paper's model reproduces the alternation but is plotted with the opposite polarity and several times smaller size; its non-topological comparison is not defined; and a later preprint finds that non-topological Corbino junctions with suitable inhomogeneity give the same parity dependence. So "signature of topological superconductivity" and "non-Abelian anyons" should read as "consistent with". One panel (Fig. 2h) also has an inverted axis.

**In plain language.** The device behaves like a one-way street for supercurrent whose direction flips each time one more magnetic vortex is added. That flipping is convincingly measured. The paper argues it comes from exotic particles useful for quantum computing, but the measurements cannot tell that apart from more ordinary explanations.

## 2. What the paper establishes

- Parity-alternating diode polarity in the circular device (C-04), antisymmetric in field (C-05), over |nv| ≤ 8 on plateau averages up to 0.55 K (C-06), and in the square device for −4 ≤ nv ≤ 5 (C-07, C-10).
- Controlled vortex entry under field cooling, with a flux period that fits one penetration depth across three devices (B-04, B-05). This is a solid method.
- Geometry-selected interference in polygonal Corbino junctions: re-entrance at nv = ±4, ±8, ±12 and ±2 in the square (B-01 to B-03, B-06, B-07).
- No parity alternation in a graphene Corbino junction over a wide gate and temperature range (E-01), or periodic switching in a linear 3DTI junction (E-03, E-06).
- Junction characterization (A-04 to A-06), residual current and inversion-symmetry breaking (C-01 to C-03), and the exclusion of parity-conservation and dynamic mechanisms (D-02).
- The edge-mode boundary-condition picture as a proposal (D-03, F-04), and cautious treatment of node lifting (E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model does not yet carry the attribution to topology (D-04, D-06, D-07)

- Fig. 3c has positive η at odd nv and negative at even nv; the circular-device data (Fig. 2e) have the reverse for nv > 0. Model |η| is 0.001–0.035 against 0.05–0.2 measured. The overall sign could follow from current and field conventions or the sign of the impurity, but none is stated. The model therefore shows alternation, not the observed polarity.
- The non-topological model of Fig. 3d is not defined in the paper or SI, is shown for one case, and gives values near zero for nv ≥ 5.
- Huang and Wang (arXiv:2607.04104v2, a later preprint) [C-001] construct trivial Corbino models with parity-alternating polarity. Their inhomogeneity profile is chosen to produce it, so this shows that a trivial route exists, not that it acts in these devices.
- The preprint of the cited theory [C-002] asserts that the switching is unique to Majorana junctions, but its main text shows no trivial diode calculation.
- The same preprint assigns the edge-mode boundary conditions differently from the paper (same relative parity).

Resolution: publish both models with parameters and conventions, and scan inhomogeneity profiles in each.

#### I-2: The controls do not isolate topology or closed-loop geometry (E-02, E-04, E-05)

The graphene junction differs from the 3DTI devices in superconductor, contact type, length and size, as well as topology. The linear junction differs in protocol (continuous sweep, no field cooling) and has no quantized vortex number. Each is one device. They show that the effect is not automatic, but not that topology or a closed loop is necessary.

Resolution: a matched non-topological Corbino junction; several devices of each kind under one protocol.

#### I-3: Topological superconductivity and non-Abelian anyons are inferred, not detected (F-01, F-02, F-03)

Only DC switching currents are measured. Nothing probes a zero mode, its parity or exchange statistics, and the paper argues itself that the vortex Majorana states carry no current (p. 4). The link is through the model (I-1). The supported statement is that the polarity pattern is consistent with a topological edge-mode model.

Resolution: a test whose outcome differs between the Majorana and trivial harmonic-selection mechanisms. One candidate is a gate-defined local perturbation whose sign is reversed, which [C-001] proposes as a test of its own mechanism; whether the topological model predicts a different response has to be computed.

## 4. Minor and cosmetic points

- C-08: the η axis of Fig. 2h has inverted tick labels (−0.2 above zero). As labelled it shows η ≈ −0.2 to −0.3 at nv = +2, where Fig. 2g, the caption's formula and ED Fig. 3h give a positive value.

![Fig. 2g and 2h: panel h points follow panel g, but the eta axis runs from -0.2 at top to +0.2 at bottom](figures/fig2gh.png)

*What to look at: the points in h move the same way as in g, while the h axis is numbered upside down. From Fig. 2g,h of Park et al., arXiv:2601.14384v1; cropped and rescaled.*

- C-09: irregular η at high nv shows quantized values consistent with nA-scale current resolution; disorder is not the only reading.
- Methods: state the Ic criterion, current step, sweep rate, switching statistics and device and cool-down counts; ΔIc (3–14 nA in the circle) is comparable to the 1–10 nA AC excitation.
- A-01, A-02: the Te cap's harmlessness to Sn-BSTS electronic states is inferred from Bi2Te3 work [C-007] and AFM.
- A-03: single-surface transport is not measured on these devices.
- D-01: "locked at zero energy" holds for an ideal symmetric junction with well-separated vortices; neither is quantified.
- D-05: robustness to model parameters is asserted without data.
- F-05: refs [37–39] are all InAs-based; none is a 3DTI junction.
- Cosmetic: ref. [50] has three authors (Flensberg, Hansen, Octavio); ref. [28] can now be cited as PRB 113, 174511 (2026).

## 6. References

Refs [8], [9], [24], [28], [36] and [50] support their use. [37]–[39] support only the InAs half of the sentence they are cited for. [44] supports the capping method for Bi2Te3 films, not Sn-BSTS. [49] was reached only as an abstract. Refs [19] and [45] carry publisher corrections; no finding depends on them.

## 7. Methods

Sound: field cooling with a verified flux period; extensive gate and temperature mapping of the graphene control; antisymmetry in field as an internal check. Gaps: switching-current procedure and statistics; control matching; model definition; replication counts; raw data and code.

## 8. What would settle the open questions

1. Publish the model code, parameters and sign conventions for both the topological and trivial cases, with an inhomogeneity scan (I-1).
2. A matched non-topological Corbino junction, and further 3DTI Corbino devices (I-2).
3. Tunable local perturbations (two opposite gates) to see whether polarity follows the inhomogeneity, compared with what each model predicts (I-1, I-3).
4. Raw I–V data, criterion, step and switching histograms (Topic 1).
5. Correct the Fig. 2h axis.

No finding is Critical; items 1 to 3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: polarity alternates with vortex parity | established |
| C-06: robust up to \|nv\| ≤ 8 and 0.55 K | established |
| C-07: also in the square junction | established |
| D-04: model reproduces the findings | established in part |
| D-07: comparison supports topological origin | established in part |
| E-05: linked to topology plus closed-loop geometry | established in part |
| E-06: absent in the two controls | established |
| E-01: graphene shows no alternation | established |
| F-01: manifestation of topology with non-Abelian anyons | established in part |
| F-02: experimental signature of topological superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Te cap properties | 1 | Partially Supported | Minor | Medium |
| A-02 | AFM comparison | 1 | Partially Supported | Minor | High |
| A-03 | Single-surface transport | 2 | Partially Supported | Minor | Medium |
| A-04 | Zero resistance | 1 | Supported | none | High |
| A-05 | Induced gap | 1 | Supported | none | Medium |
| A-06 | Transparency | 1 | Supported | none | Medium |
| B-01 | Uniform circle | 1 | Supported | none | High |
| B-02 | Polygon selection rule | 1 | Supported | none | High |
| B-03 | Interferometry as CPR probe | 2 | Supported | none | Medium |
| B-04 | Flux periodicity | 1 | Supported | none | High |
| B-05 | Circle at 1.6 K | 1 | Supported | none | High |
| B-06 | Square re-entrance | 1 | Supported | none | High |
| B-07 | Second harmonic | 2 | Supported | none | Medium |
| C-01 | Residual current | 1 | Supported | none | High |
| C-02 | Origin of residual current | 1 | Supported | none | Medium |
| C-03 | Inversion symmetry broken | 1 | Supported | none | High |
| C-04 | Parity-alternating diode polarity (circle) | 3 | Supported | none | High |
| C-05 | Antisymmetry | 2 | Supported | none | High |
| C-06 | Range of the alternation | 2 | Supported | none | Medium |
| C-07 | Alternation in the square junction | 2 | Supported | none | Medium |
| C-08 | Fig. 2h sign | 1 | Contradicted | Minor | High |
| C-09 | Why the alternation stops | 2 | Unsupported | Minor | Medium |
| C-10 | Two geometries | 2 | Supported | none | Medium |
| D-01 | MBS hybridization | 2 | Partially Supported | Minor | Medium |
| D-02 | Parity and dynamics excluded | 2 | Supported | none | Medium |
| D-03 | Boundary condition switch | 1 | Supported | none | Medium |
| D-04 | Model against data | 3 | Partially Supported | Major | High |
| D-05 | Parameter robustness | 2 | Unsupported | Minor | Medium |
| D-06 | Trivial model | 3 | Partially Supported | Major | Medium |
| D-07 | Model comparison as discriminator | 3 | Partially Supported | Major | Medium |
| E-01 | Graphene control | 2 | Supported | none | High |
| E-02 | What the graphene control isolates | 3 | Unsupported | Major | High |
| E-03 | Linear junction | 2 | Supported | none | Medium |
| E-04 | Necessity of the closed loop | 2 | Unsupported | Major | Medium |
| E-05 | Topology plus geometry | 3 | Partially Supported | Major | Medium |
| E-06 | Absence in controls | 2 | Supported | none | Medium |
| E-07 | Node lifting | 1 | Supported | none | High |
| F-01 | Non-Abelian anyons | 3 | Partially Supported | Major | Medium |
| F-02 | Signature of topological superconductivity | 3 | Partially Supported | Major | Medium |
| F-03 | Probe of topology | 3 | Unsupported | Major | Medium |
| F-04 | What the model suggests | 2 | Supported | none | Medium |
| F-05 | What refs [37–39] studied | 1 | Partially Supported | Minor | High |
| F-06 | Earlier signatures ambiguous | 1 | Supported | none | Medium |
| F-07 | Prior 3DTI Corbino work | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Huang and J. Wang, Vortex-Number-Controlled Josephson Diode Polarity in Corbino Junctions, arXiv:2607.04104 (2026) | full_text | confirmed |
| C-002 | O. Lesser et al., Theory of reentrant superconductivity in Corbino Josephson junctions, Phys. Rev. B 113, 174511 (2026) | full_text | confirmed |
| C-003 | A. Costa et al., Sign reversal of the Josephson inductance magnetochiral anisotropy and 0–π-like transitions in supercur | full_text | confirmed |
| C-004 | A. Banerjee et al., Phase Asymmetry of Andreev Spectra from Cooper-Pair Momentum, Phys. Rev. Lett. 131, 196301 (2023) | full_text | confirmed |
| C-005 | N. Lotfizadeh et al., Superconducting diode effect sign change in epitaxial Al-InAs Josephson junctions, Communications  | full_text | confirmed |
| C-006 | K. Laubscher and J. D. Sau, Detection of Majorana zero modes bound to Josephson vortices in planar superconductor–topolo | full_text | confirmed |
| C-007 | K. Hoefer et al., Protective capping of topological surface states of intrinsically insulating Bi2Te3, AIP Advances 5, 0 | full_text | confirmed |
| C-008 | T. Misawa et al., Single-surface conduction in a highly bulk-resistive topological insulator Sn0.02Bi1.08Sb0.9Te2S using | abstract | confirmed |
| C-009 | Y. Zhang et al., Ac Josephson effect in Corbino-geometry Josephson junctions constructed on Bi2Te3 surface, Chinese Phys | abstract | confirmed |
| C-010 | S. K. Kushwaha et al., Sn-doped Bi1.1Sb0.9Te2S bulk crystal topological insulator with excellent properties, Nature Comm | abstract | confirmed |
| C-011 | K. Flensberg, J. Bindslev Hansen and M. Octavio, Subharmonic energy-gap structure in superconducting weak links, Phys. R | abstract | confirmed |
| C-012 | L. Fu and C. L. Kane, Superconducting Proximity Effect and Majorana Fermions at the Surface of a Topological Insulator,  | abstract | confirmed |
| C-013 | E. Grosfeld and A. Stern, Observing Majorana bound states of Josephson vortices in topological superconductors, PNAS 108 | full_text | confirmed |
| C-014 | T. A. Fulton and L. N. Dunkleberger, Lifetime of the zero-voltage state in Josephson tunnel junctions, Phys. Rev. B 9, 4 | abstract | confirmed |
| C-015 | S. Park and P. Recher, Detecting the Exchange Phase of Majorana Bound States in a Corbino Geometry Topological Josephson | abstract | confirmed |

## Appendix C: Limits of this review

- Values were read from the paper's raster figures; no raw data are available.
- Refs [28], [9], [24], [37]–[39] and [44] were read as preprints. Refs [8], [36], [40], [49], [50] and the method sources were reached as abstracts or records only; most background references were not opened.
- The supplementary material of C-001 was not read. No model in the paper or in C-001 was re-run.
- Ad hoc items P-24 and P-27 are unverified judgement.
