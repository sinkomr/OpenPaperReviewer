# Review of "From single junctions to networks: margination of rigid particles in blood flow in a low-cost biomimetic microvascular network-on-a-chip"

| | |
|---|---|
| Paper | arXiv:2612.18283v1 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures 10 µm polystyrene beads in washed red-cell suspensions flowing through a rounded PDMS network with diverging and converging sides, and reports a margination index (fraction of tracks within 12 µm of a wall) and particle speeds. The platform and the measured trends of the index with pressure and hematocrit in one confluence are shown. The physical reading is much less secure. The main reason is that the index has a fixed wall band and is never compared with its value for uniformly spread particles, which changes strongly with channel width; how much of the drop at the studied confluence is more than widening depends on a correction the paper does not make. In addition, the junction and upper-inlet centreline velocities are the same numbers at 14 of 20 conditions, and the outlet-to-inlet velocity ratio of about 2 is not shown to follow from flow conservation. No claim is rated Critical; each headline claim survives in a narrower form.

**In plain language.** The researchers built a small branching channel network to see where stiff beads travel in flowing red blood cells. Beads do sit near the walls more often in some places and at some settings. But the score used grows automatically when a channel gets narrower, so part of the reported network pattern may come from channel size. Some velocity data also need to be checked against the raw files.

## 2. What the paper establishes

- A connected diverging and converging microfluidic network with rounded profile was built and used (A-01).
- In the VB1 confluence, the fixed-band index falls with driving pressure at every region and hematocrit (C-02), and is lower in the junction region than in the inlets at all 20 conditions (C-05). As measured, it is largest at the 20 % sample (part of C-01).
- Over the network maps, the index is lower at 40 % than at 20 % hematocrit (D-05).
- Particle speeds rise with pressure (B-04, B-08); the junction has the lowest, flattest core speed in Fig. 4 (B-03).
- Methods done well: the detector training set, split, settings and software versions are stated; links crossing walls are rejected; Fig. 4 shows the individual points with bootstrap intervals; the paper states that Ht is the reservoir value and that beads do not represent cells or drugs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The index is not corrected for channel width (D-01, D-02, D-04, E-01)

For uniformly spread 10 µm particles the fraction within 12 µm of a wall is about 14 µm/(W − 10 µm): 0.16 at W = 100 µm, 0.28 at 60 µm, 0.47 at 40 µm (calculation, 05_methods Topic 2; assumes uniform lateral positions in the focal projection). So the index rises on narrowing and falls on widening with no migration. At VB1 (inlets about 50–60 µm, junction about 95–100 µm, read from Fig. 4a) the expected inlet/junction ratio is about 1.7 (1.25–2.4 for ±10 µm in each width); the observed one is 1.3–1.8, median 1.47. If instead the excess over the uniform value is compared, the junction stays below the inlets at 19 of 20 conditions, so the drop may be partly real. The arteriolar rise along AB1–AB3 coincides with narrowing, no particle partitioning is measured, and no matched straight channel is run. What holds: the fixed-band fraction differs between positions in the network, and Fig. 8 gives different values in the same channels for the two flow directions (ΔP not stated). Simulations do support central redistribution after confluences [C-001], so a real effect is plausible; this paper has not isolated it. Resolution: report the index relative to its uniform value for each measured width, or lateral concentration profiles.

#### I-2: The velocity data do not hang together (B-07, B-09, B-10, B-13)

In Fig. 6 the junction medians equal the upper-inlet medians (within 0.02 mm/s) at all Ht for 15 and 20 mbar and at Ht 10–30 % for 10 mbar, while Fig. 4 shows the two regions differing (junction about 3.3, upper inlet 4.3 mm/s). No condition plotted in Fig. 6 reproduces the Fig. 4 plateaus; Fig. 4 does not state its Ht or ΔP.

![Upper-inlet (left) and junction (right) centreline velocity](figures/fig6_upper_inlet_vs_junction.png)

*What to look at: compare the 10, 15 and 20 mbar points between the two panels. From Fig. 6 of Abbasi and Leonetti, arXiv:2612.18283v1; two panels cropped from the figure, placed side by side and downscaled.*

The main-outlet Vc is about twice that of each inlet (Fig. 6), which the text presents as mass conservation. With an outlet wider than each inlet, conservation gives about 0.9–1.4 if the profiles have similar shapes, and Fig. 4 shows about 1.27. A more curved outlet profile, which p. 6 mentions, could raise the ratio, so this is unshown rather than disproved. The velocity ratio Vc/Vw, a headline number, has a median of 2.9 at Ht 5 % and 1.8 at 30 %, with ranges 2.3–4.6 and 1.1–2.9, not simply 4 to 1.5. The paper does not allow one to tell which values are right. Resolution: regenerate Figs. 4–6 from the track files and publish them.

#### I-3: The index counts track pieces and its optimum coincides with an illumination change (A-05, C-01)

Tracks end at any missed frame and recall is 0.905, so a slow near-wall particle can be counted several times; for independent misses and passages of 40 and 200 frames the expected counts are about 2.6 and 12 (assumption-dependent; correlated misses or frame skipping lower them). This undercuts the statement that each passage is counted exactly once. The Ht 20 % data, where the index peaks, were taken with UV at 70 % against 20–30 % at the neighbouring hematocrits (Table 1). Neither effect is shown to move the optimum; neither is excluded. No uncertainty or track number is given. Resolution: detector recall and tracks per particle per condition, and a repeat at fixed illumination.

#### I-4: Mechanisms are stated, not tested (B-02, B-14, C-04, D-03)

No cell-free layer, shear gradient, transverse flow or cell deformation is measured. Fig. 4 profiles are flat from 5 to 13 µm from the wall and then jump two- to threefold, which a low-viscosity wall layer with a plug core would not give (Poiseuille estimate: 1.2 mm/s at 5 µm, 2.7 mm/s at 13 µm). The ratio Vc/Vw keeps falling from Ht 20 to 30 % while the index falls, so the ratio cannot by itself be what drives the index. These explanations are hypotheses. Resolution: tracer-only control, fluid velocity and cell-free-layer measurements.

## 4. Minor and cosmetic points

- A-02: one cross-section shown; wide channels cannot be circular. A-03: "low-cost" not quantified.
- A-04: no test-split or per-Ht detector results. A-06: the "300%–400%" frame-counting inflation has no data.
- B-01: lower inlet rises earlier than stated. B-05: upper-inlet Vw at 15 mbar is not monotonic; 5 mbar inlet series coincide.
- B-07: the geometry dependence is shown for near-wall speeds, in one confluence.
- B-06: the fall of junction Vw is clear only at 20 mbar. B-11: 4 of 16 series peak at 5 %. B-12: the Fåhræus–Lindqvist effect does not explain faster flow at higher Ht [C-006].
- C-03: pressure mechanism untested. C-06: outlet index exceeds both inlets at 5 of 20 conditions and equals one at another.
- C-07 and E-04: [20] finds margination largely unaffected at bifurcations [C-001].
- E-02: platelet and carrier implications exceed a 10 µm bead study. E-06: [22] not checked. E-07: [10, 56] support only part of the mechanism.
- Text references to Figs. 5 and 6 are swapped; Vw is defined with 12 µm and with 10 µm; Ht and ΔP are missing for Figs. 4 and 8; p. 4 cites [36] and [37] for the wrong tools; the punch size "0.2 mm" looks wrong.

## 6. References

[18] and [17] support their use (abstract level). [20] supports the confluence statement and contradicts the bifurcation one (the paper also calls a confluence a "venular bifurcation", so this may be wording). [10] and [56] support only part of the mechanism. [26] could not be checked for the mesentery design. [22] exists (doi:10.1103/59c8-zjj2) but its abstract and text could not be opened (unverified). Not cited: bifurcating synthetic networks [C-009], measured hematocrit dependence [C-008], viscosity laws [C-006].

## 7. Methods

Fabrication and detector reporting are detailed. Gaps: finished channel dimensions, a uniform-distribution reference for the index, per-condition detection checks, numbers of donors, chips, repeats and tracks, uncertainties, and open data or code (05_methods.md).

## 8. What would settle the open questions

Smallest set for the Major issues: items 1–3.

1. Publish the track table and analysis code, and reconcile Fig. 6 with Fig. 4 and flow conservation.
2. Report the index relative to its uniform value using measured widths.
3. Give recall and tracks per particle by Ht, at fixed illumination, with replicate chips and donors.
4. Tracer-only control through the same pipeline.
5. Matched straight channels; cell-free-layer and transverse-flow measurements through a confluence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: connected diverging and converging network | established |
| B-07: Ht response of speeds depends on geometry | established in part |
| B-13: Vc/Vw falls from ~4 to ~1.5 | established in part |
| C-01: margination optimal near Ht 20 % | established in part |
| D-01: index rises along arteriolar orders | established in part |
| D-02: drop at each venular confluence | established in part |
| E-01: topology modulates margination beyond single channels | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Connected two-way network | 1 | Supported |  | High |
| A-02 | Rounded cross-section | 1 | Partially Supported | Minor | Medium |
| A-03 | Low cost | 1 | Unsupported | Minor | High |
| A-04 | Detection pipeline enables quantification | 1 | Partially Supported | Minor | High |
| A-05 | Each particle counted once | 2 | Unsupported | Major | Medium |
| A-06 | Frame counting inflates by 300–400 % | 2 | Unsupported | Minor | High |
| B-01 | Profile shape in Fig. 4 | 1 | Partially Supported | Minor | High |
| B-02 | Profile as blood-flow signature | 2 | Unsupported | Major | Medium |
| B-03 | Flat junction profile | 1 | Supported |  | High |
| B-04 | Vw rises with pressure | 1 | Supported |  | High |
| B-05 | Inlet Vw rises monotonically with Ht | 2 | Contradicted | Minor | High |
| B-06 | Junction Vw falls at 15–20 mbar | 2 | Partially Supported | Minor | High |
| B-07 | Ht response depends on branch geometry | 2 | Partially Supported | Major | Medium |
| B-08 | Vc rises with pressure | 1 | Supported |  | High |
| B-09 | Outlet doubles inlet by mass conservation | 2 | Unsupported | Major | Medium |
| B-10 | Uniform Vc(Ht) across regions | 2 | Partially Supported | Major | Medium |
| B-11 | Vc peaks at Ht 10 % everywhere | 2 | Partially Supported | Minor | High |
| B-12 | Fåhræus–Lindqvist boost at Ht 10 % | 2 | Unsupported | Minor | Medium |
| B-13 | Velocity ratio falls with Ht | 2 | Partially Supported | Major | High |
| B-14 | Ratio drop proves profile flattening drives margination | 2 | Unsupported | Major | High |
| C-01 | MI maximum near 20 % | 2 | Partially Supported | Major | Medium |
| C-02 | MI falls with pressure | 2 | Supported |  | Medium |
| C-03 | Mechanism of the pressure effect | 2 | Unsupported | Minor | High |
| C-04 | Mechanism of the hematocrit optimum | 2 | Unsupported | Major | High |
| C-05 | Junction MI lower than inlets | 2 | Supported |  | High |
| C-06 | Outlet recovery stays below inlets | 2 | Contradicted | Minor | High |
| C-07 | Confirmation of antimargination predictions | 2 | Unsupported | Minor | High |
| D-01 | MI increases along arteriolar orders | 2 | Partially Supported | Major | Medium |
| D-02 | MI drops at venular confluences | 2 | Partially Supported | Major | Medium |
| D-03 | Streamline mixing resets the cell-free layer | 2 | Unsupported | Major | High |
| D-04 | Plasma skimming drives the arteriolar increase | 2 | Unsupported | Major | High |
| D-05 | MI falls from 20 to 40 % | 2 | Supported |  | Medium |
| E-01 | Topology matters beyond single channels | 2 | Partially Supported | Major | Medium |
| E-02 | Implications for carriers and in vivo transport | 2 | Partially Supported | Minor | Medium |
| E-03 | Prior work is mostly single channels | 1 | Supported |  | Medium |
| E-04 | [20] reverses drift at bifurcations | 1 | Contradicted | Minor | High |
| E-05 | Stiffened-cell distributions | 1 | Supported |  | Medium |
| E-06 | Bifurcation study [22] | 1 | Cannot Evaluate | Minor | Low |
| E-07 | References for wall trapping | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bächer C, Kihm A, Schrack L, Kaestner L, Laschke MW, Wagner C, Gekle S (doi:10.1016/j.bpj.2018.06.013) | full_text | confirmed |
| C-002 | Kumar A, Graham MD (doi:10.1103/PhysRevLett.109.108102) | abstract | confirmed |
| C-003 | Grandchamp X, Coupier G, Srivastav A, Minetti C, Podgorski T (doi:10.1103/PhysRevLett.110.108101) | abstract | confirmed |
| C-004 | Chachanidze RD, Aouane O, Harting J, Wagner C, Leonetti M (arXiv:2409.02776) | abstract | confirmed |
| C-005 | Coutinho G, Moita AS, Rossi M, Moreira ALN (doi:10.1103/PhysRevFluids.8.103101) | abstract | confirmed |
| C-006 | Pries AR, Neuhaus D, Gaehtgens P (doi:10.1152/ajpheart.1992.263.6.H1770) | abstract | confirmed |
| C-007 | Fedosov DA, Caswell B, Popel AS, Karniadakis GE (doi:10.1111/j.1549-8719.2010.00056.x) | abstract | confirmed |
| C-008 | Fitzgibbon S, Spann AP, Qi QM, Shaqfeh ESG (doi:10.1016/j.bpj.2015.04.013) | abstract | confirmed |
| C-009 | Doshi N, Prabhakarpandian B, Rea-Ramsey A, Pant K, Sundaram S, Mitragotri S (doi:10.1016/j.jconrel.2010.04.007) | abstract | confirmed |
| C-010 | Li Y, Coletti F, Colombo M, Meng Y, deMello A (doi:10.1103/59c8-zjj2) | metadata | unverified |
| C-011 | Balogh P, Bagchi P (doi:10.1063/1.5024783) | abstract | confirmed |

## Appendix C: Limits of this review

- No data, code or supplementary material; the velocity questions cannot be resolved from the paper.
- Values from Figs. 4–6 and channel widths were read from the figure bitmaps; widths carry about ±10 µm, and the junction has no single width.
- [22] was not opened. [20] was read in full; most other sources at abstract level; [10], [18], [56] as arXiv versions.
- Background references were not checked. Sources named in the core checklist cards were not opened and are not relied on.
