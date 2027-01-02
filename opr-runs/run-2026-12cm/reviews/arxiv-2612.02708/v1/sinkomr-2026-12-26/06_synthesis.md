# Review of "Interfacial Anchoring and Tilting Control Topological Defect Structures in Nematic Microwells"

| | |
|---|---|
| Paper | arXiv:2612.02708v1 |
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

The paper images 5CB in epoxy microwells under water or air and simulates them. It shows that the two top fluids go with visibly different textures and defects, a point-like four-brush state under water and line defects under air, and that some lines annihilate on video. The central mechanism, that splay or bend along two edges decides whether a line survives, is not established: it rests on two annotated simulation snapshots, no experiment identifies the edge arrangement, and line tension alone would explain the observed annihilation and survival. Several statements also disagree with the paper's own figures: the air-baseline centre is lit at 45°, the "static" line's end moves, the two "lines along the long edges" run through the depth, and the simulated box is about twice (or more) as deep relative to its width as the stated wells.

**In plain language.** The authors filled tiny rectangular pits with a liquid crystal and watched defects under a polarizing microscope. Changing what sits on top (water or air) changes the kind of defect seen. The explanation offered for why some defect lines vanish and others stay has not been demonstrated. Some descriptions in the text do not match the pictures.

## 2. What the paper establishes

- Defective and defect-free textures exist in these wells for both top fluids, with point-like features under water and lines under air (C-05 and the narrower forms of C-02 and C-04).
- Lines with both ends able to meet can annihilate within a few seconds (D-02).
- In the simulation, a boojum can exist as a surface-only core (C-03), and line ends sit where the edge winding changes (D-05).
- Sound practice: paired experimental and simulated images at two polarizer angles; measuring the wall anchoring instead of assuming it; listing model equations and parameters; video tracking of end points.

## 3. Main problems

### 3.1 Critical

#### I-1: The splay/bend rule for line survival is not demonstrated (D-07, D-08)

Fig. 3e,f are single simulated states with arrows drawn on them. No time series, repeat, force or energy, or control is shown, and no experimental well has its edge arrangement identified. The colour labelled splay/bend is the winding sense cos β (D-06). A line with both ends on one wall can shrink away, while one spanning opposite walls cannot get shorter than the width; this ordinary tension argument covers Fig. 3a–c and is not excluded. It would not explain the spanning line that escapes in the matching-edge simulation (Fig. 3f); showing that run in time would be direct support. Resolution: trajectories from simulations that differ only in the edge pairing, and experimental identification of the edge arrangement.

### 3.2 Major

#### I-2: The "static" spanning line moves (D-03, D-11)

In Fig. 3c the lower end goes from about 0.26 to 0.51 of the long side over 2.9 s (±0.03) and the upper end stays near 0.55. What is shown is a line that did not annihilate in 2.9 s.

![Frames of Fig. 3c](figures/fig3c.png)

*Compare the foot of the dark line in the first and last frames. From Fig. 3c of Andac et al., arXiv:2612.02708v1; cropped, enlarged and rearranged into two rows.*

#### I-3: The air baseline is not a vertical director in the bulk (B-03)

Fig. 1g is black at the centre at 0° but purple at 45°; the simulated Fig. 1h is bright at 45°. A director along the viewing axis would be dark at both.

#### I-4: Simulation geometry and validation (A-04, B-01)

Table I is 1:2:1 and the plotted yz slices are square; 25 × 50 × 13 µm is 1:2:0.52 and 50 × 100 × 13 µm is 1:2:0.26. Simulated colours differ from measured ones. A rerun at the true depth with a retardation comparison would settle both.

#### I-5: The tilt angle is unsupported and its effect is never tested (A-03, C-07, E-01)

23.6° ± 6.2° comes with no conoscopy data or model for converting the cross shift to a surface angle. One tilt value is used throughout, so "tilting control" in the title is not tested. At side walls the mismatch with a vertical top director is about 66° with this tilt and 90° without, so edge defects need not come from tilt. The defect-free air baseline also shows that this mismatch can be taken up without a visible line. Changing the top fluid does change the defects.

#### I-6: Line geometry is misdescribed (C-04, C-06)

The simulated isosurfaces of Fig. 2k,l run through the depth at the middle of each long wall, not along the long edges; the Fig. 2e line runs across the well. "Never" point defects under air has no count.

#### I-7: The water states rest on single examples (C-02)

"Defect-free or a single boojum" comes with one example each and no counts. The boojum example (Fig. 2a) has an unmentioned round object slightly off centre, which could be a bubble, droplet or particle anchoring the brushes.

![Bright-field image of Fig. 2a](figures/fig2a.png)

*The round object near the centre. From Fig. 2a of Andac et al., arXiv:2612.02708v1; cropped.*

#### I-8: Claims without any shown data (D-09, E-02)

The escape of a line with matching edges and its end state are not shown. No sensing experiment supports the biosensing statement.

## 4. Minor and cosmetic points

- A-01: three different well sizes; Fig. 3d separations (61 µm) exceed the stated 50 µm side.
- A-02: Fig. 1c caption swaps the water and air anchoring.
- A-05: s(r) is not an inverse order parameter.
- B-02, B-04: texture and director descriptions hold only in part.
- B-05: the side-wall conflict is real, but the stronger localization of the bend is not quantified or tested.
- C-01: no count supports "a substantial fraction"; no conclusion depends on the number.
- D-01, D-04: few examples; sign assignment of line ends not stated.
- D-10: the flat director region is in the interior, not at the upper face.
- E-03: hybrid anchoring is common in earlier work.
- Methods lists RM257, photoinitiator and methyl orange with no stated use; Eq. 10 reuses θ.

## 6. References

Blanc and Krommydas support the faster positive defect; Missaoui does so for ±1 point defects only. The statement was not found in the Vromans preprint and could not be judged from the Pawale abstract. Fournier–Galatola proposes a two-term potential that differs from Eq. (2). Schimming–Viñals supports the tensor decomposition but not the inverse-order-parameter reading. Miller et al. support DMOAP homeotropic anchoring, so the measured 24° tilt needs its data.

## 7. Methods

Sound: replica fabrication with SEM check, paired polarizer images, explicit model equations. Gaps: dimensions, anchoring calibration, tracking and quench protocol, simulation units, depth and initial conditions, counts, and no data or code.

## 8. What would settle the open questions

1. Simulated time series at the true aspect ratio with alternating and matching edges from several initial states (with 1 and 2 these resolve the Critical findings).
2. Experimental edge arrangement (for example FCPM) correlated with line fate, with counts.
3. Long-time end-point tracks of spanning lines.
4. Centre intensity against polarizer angle for the air baseline.
5. Conoscopy data and model for the treated epoxy, and a second tilt value.
6. Census of wells and states; inclusion-free boojum examples.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: simulation reproduces textures | established in part |
| C-02: water gives defect-free or one boojum | established in part |
| C-04: air gives lines, never points | established in part |
| D-02: same-edge lines annihilate | established |
| D-03: spanning line persists, static | established in part |
| D-07: splay/bend sets fate | not established |
| D-08: mechanism explains coexistence | not established |
| E-01: select, stabilize, erase | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Wells are 25 × 50 × 13 µm | 1 | Contradicted | Minor | High |
| A-02 | Caption: water homeotropic, air tangential | 1 | Contradicted | Cosmetic | High |
| A-03 | Wall tilt 23.6° ± 6.2° | 2 | Unsupported | Major | Medium |
| A-04 | Simulation matched to geometry | 2 | Contradicted | Major | Medium |
| A-05 | s(r) is inverse order parameter | 1 | Unsupported | Minor | Medium |
| B-01 | Simulated POM matches and validates | 2 | Partially Supported | Major | High |
| B-02 | Water baseline texture | 1 | Partially Supported | Minor | High |
| B-03 | Air centre dark, director vertical | 1 | Contradicted | Major | High |
| B-04 | Director near vertical over most volume | 2 | Partially Supported | Minor | Medium |
| B-05 | Bend due to weakly tilted anchoring | 2 | Partially Supported | Minor | Medium |
| C-01 | Substantial fraction long-lived defective | 2 | Unsupported | Minor | High |
| C-02 | Water: defect-free or one boojum | 2 | Partially Supported | Major | Medium |
| C-03 | Boojum purely interfacial (model) | 2 | Supported | — | Medium |
| C-04 | Air: lines along edges, never points | 2 | Partially Supported | Major | High |
| C-05 | Single transverse line | 1 | Supported | — | High |
| C-06 | Two lines along long edges | 2 | Contradicted | Major | Medium |
| C-07 | Wall tilt generates the lines | 2 | Unsupported | Major | Medium |
| D-01 | All lines end on edges | 1 | Partially Supported | Minor | Medium |
| D-02 | Same-edge lines annihilate | 2 | Supported | — | Medium |
| D-03 | Spanning line long-lived and static | 2 | Partially Supported | Major | High |
| D-11 | Its end points stay fixed | 1 | Contradicted | Major | High |
| D-04 | Positive end moves faster | 1 | Partially Supported | Minor | Medium |
| D-05 | Ends at edge-arrangement switches | 2 | Supported | — | Medium |
| D-06 | Colours denote splay/bend | 2 | Unsupported | Minor | Medium |
| D-07 | Splay/bend sets line fate | 2 | Unsupported | Critical | Medium |
| D-08 | Mechanism explains coexistence | 2 | Unsupported | Critical | Medium |
| D-09 | Matching edges: line escapes | 2 | Unsupported | Major | Medium |
| D-10 | Stable line separates upright and flat | 1 | Partially Supported | Minor | Medium |
| E-01 | Tilt and anchoring select/stabilize/erase | 2 | Partially Supported | Major | High |
| E-02 | Sensitive biosensing platform | 2 | Unsupported | Major | High |
| E-03 | Prior systems mostly homogeneous | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Miller et al., doi:10.1021/la304679f | full_text | confirmed |
| C-002 | Blanc et al., doi:10.1103/PhysRevLett.95.097802 | abstract | confirmed |
| C-003 | Krommydas et al., doi:10.1103/PhysRevLett.130.098101 | full_text | confirmed |
| C-004 | Missaoui et al., doi:10.1103/PhysRevResearch.2.013080 | full_text | confirmed |
| C-005 | Vromans et al., doi:10.1039/C6SM01146B | full_text | confirmed |
| C-006 | Pawale et al., doi:10.1002/admi.202300136 | abstract | confirmed |
| C-007 | Schimming et al., doi:10.1039/D1SM01584B | full_text | confirmed |
| C-008 | Fournier et al., doi:10.1209/epl/i2005-10253-5 | full_text | confirmed |
| C-009 | Liu et al., doi:10.1073/pnas.1301464110 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw images, videos or code were available. Image readings come from the PDF's rendered figures.
- Blanc and Pawale were read as abstracts only; Miller as the PubMed Central author manuscript; the other sources as preprints.
- Several references without identifiers, including [35] and [55], were not checked.
- Elastic constants of 5CB and the conoscopy-model remark rest on reviewer knowledge, not on a source opened here.
