# Review of "Collective behavior of the ultrafast-swimming bacterium Thiovulum builds plumes, fronts, and hollow funnels"

| | |
|---|---|
| Paper | arXiv:2612.19619v1 |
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

The paper reports plumes, a climbing front and hollow funnels in dense Thiovulum suspensions, and explains each with an added ingredient in a Hele-Shaw model. The observations of the three structures, the fall of plume wavelength with density and chamber height, the absence of plumes in a flat chamber and the climbing front in oxygenated water stand. No headline claim fails outright, but five need narrowing. The most important reason: the predicted wavelength curves depend on input values that differ between panels and from the stated chambers. The depth formula does not describe the paper's own simulations, the funnel mechanism is tested only in the model, and the dye reports redox state rather than oxygen level.

**In plain language.** These bacteria swim upward to a layer with the oxygen level they like, and the crowded layer is heavy enough to sink in streaks. Some streaks are hollow. The photographs and simulations support that picture broadly. The numbers that are said to match the theory, and the statement that the hollow streaks carry oxygen into oxygen-free water, are less secure than written.

## 2. What the paper establishes

- Upward swimming of dense cells is enough to make plumes, and they vanish when gravity no longer acts in the chamber plane while the cell layer remains (B-09, B-10; B-02).
- Measured plume wavelength falls with cell density and chamber height (B-03).
- An oxygen-dependent response produces a front that climbs from the bottom of an oxygenated chamber (C-01, C-03).
- In the model the front reaches one depth from either start, set by oxygen supply and uptake, and it lies shallower for denser samples in experiment (C-02, C-05, C-06).
- In the model, gravitaxis lifts the front above c*, and faster uptake or dilution changes funnel width as described (D-01, D-02, D-06, D-07, E-05).
- Methods done well: individual runs are plotted, the simulation code is archived, image enhancement is disclosed and the raw image shown, and several limits are stated in the text.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The wavelength predictions use inconsistent inputs, and the gap-width trend depends on them (B-01)

This review re-solved the linear stability problem and reproduces the plotted curves. They convert wavelengths with 76 mm, while Methods give chambers 51 mm tall. For the same 3 mm chamber, panels A and B use S = 1 and Pe_cell = 50; panel C's inputs amount to S = 1.8×10⁻³ and Pe_cell = 3.3, which implies a height of 10 mm; the geometry gives Pe_cell = 17. The paper says it predicts trends, with S and Pe_cell known to an order-one factor. That holds for density and height, but not for panel C's normalisation. With Pe_cell = Lz/b and 51 mm, the predicted gap-width trend rises if S at 3 mm is 0.3 or less and is nearly flat (19, 15, 17, 22 mm for b = 0.6–6 mm, against 3, 26, 15, 18 mm measured) at the S = 1 used in the other panels. The gap-scan culture may have differed (measured wavelengths at 3 mm are 3.9, 15 and 8 mm in panels A, C and D), but no density is given per sweep. The gap data are also not monotonic (B-04, B-05). Resolution: one input table and recomputed curves.

#### I-2: The front-depth formula does not describe the simulations (C-07)

With the simulation's own parameters Eq. (11), in the form SI 2.3 uses to place the simulated front, gives a depth of at least 0.54 Lz, but Fig. 3 shows about 0.2 Lz. A 1D solution by this review gives 0.19 Lz, with 84 % of the oxygen uptake above the c* contour, in the layer the derivation treats as cell-free, and depth scaling as (Λn)^−0.68 rather than ^−0.5. The formula is a scaling estimate for a sharp band under a cell-free gap. The fall of depth with density, and the front sitting where uptake balances supply, are unaffected. Resolution: simulated depth against Λ beside Eq. (S16).

#### I-3: Gravitaxis and the avoidance mechanism are shown in the model, not in the cells (A-04, D-03, D-04, D-05)

Upward orientation is attributed to Petroff et al. 2015 [C-002]; the text of that paper that was read places sulfur globules at the rear and says nothing about upward orientation. No gravitactic speed is measured, and α_g is chosen. Removing gravitaxis or repulsion is done only in simulation. Particle-depleted descending cores also occur with non-motile particles [C-003], although there evaporation drove them over much longer times than here; no non-motile control is shown. The hollow funnels are observed and the model accounts for them; that the cells make them this way is a hypothesis. Resolution: tracking in uniform oxygen, tracking and oxygen mapping at a funnel wall, a non-motile control. The hypothesis would be falsified by hollow funnels with non-motile cells, or by no upward bias in uniform oxygen.

#### I-4: Oxygen in the funnel core and cells reaching anoxic water are not measured (E-02, E-03)

Resazurin is a redox indicator: its product resorufin is pink above about −51 mV [C-005], so pink does not give an oxygen level. In Fig. 6A the water is pink down to the sulfidic layer, far below the front, whereas the model's water there is nearly anoxic. The cell sheets end in pink water near the front. The image does show surface water carried down through the funnels. The statement that cells are carried into anoxic water rests on simulation. Resolution: microsensor or optode profiles through funnels.

## 4. Minor and cosmetic points

- B-04: the gap-width rise is not monotonic (maximum near b = 1.5 mm).
- B-05: the net direction agrees in every sweep, but not at every step of the gap scan.
- C-08: depth falls overall with density; the paper states that it departs from the −1/2 law (a fit gives −0.29). The n_b values are 5 to 600 times below the bulk density of SI 2.3, more than the stated pipette dilution is shown to explain.
- B-07, B-08: only one tilt angle independently agrees with the curve, and the 30–45° dip is within run spread.
- C-04: the experiment does not show the oxic front reaching the anoxic depth.
- C-09: the c* contour is identified with the cell band; no oxygen or depth method is given.
- C-10: the simulations lower Pe_oxy·Λ by about 10⁵, so magnitudes and time scales are not comparable.
- A-01: one 3D section; movie not available.
- A-02: the speed record could not be checked.
- E-01: hollow cores in the scans are not shown.
- E-04: the dark layer marks reducing conditions; sulfide is not measured.
- E-06: the α_g = 0.1 no-advection curve ends near 0.09, not zero.
- F-02, F-05: extrapolations to other organisms and to sulfide budgets are untested.

## 5. Concerns raised at intake

None; the intake question was not asked because the run was automated.

## 6. References

[26] supports the 4 % preference (for T. majus). [28] does not show upward orientation. [36] supports the analogy drawn, and also shows particle-depleted plumes. [45] (abstract) supports the overlap numbers. [50] supports the setup and a 50 mm chamber height. [27], [30] and [31]–[33] could not be read. Reference records checked match; [29] has a published correction that no claim depends on.

## 7. Methods

Stability inputs are inconsistent (Topic 1). The front depth has no stated measurement method and the density sampling is unreliable (Topic 2, minor). Simulations are documented and archived but the depth formula was not checked against them (Topic 3). Dye processing is disclosed; dye calibration is missing (Topic 4). The flat chamber is a good buoyancy control; gravitaxis has no experimental control and there is no non-motile control (Topic 5). Runs are few and the stability code is not archived (Topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of weight for the Major findings:
1. Recompute Fig. 2 from one input table (smallest step for I-1).
2. Oxygen optode or microsensor profiles through funnels and the front (I-4, I-3).
3. Cell tracking in uniform oxygen and at funnel walls; non-motile controls (I-3).
4. Compare Eq. (11) with simulations (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: plumes need only upward swimming | established |
| B-10: flat chamber removes plumes, keeps front | established |
| B-01: oxygen-free model predicts wavelength trends | established in part |
| C-01: front from oxygen preference | established |
| C-05: front where uptake balances supply | established |
| C-06: shallower when denser | established |
| D-03: funnels need preference and gravitaxis | established in part |
| D-04: cells leave the core sideways | established in part |
| E-02: funnel carries oxygen down | established in part |
| E-03: funnel carries cells into anoxic water | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2D chamber represents 3D | 2 | Partially Supported | Minor | Medium |
| A-02 | fastest bacterium | 2 | Cannot Evaluate | Minor | Low |
| A-03 | preferred oxygen level | 1 | Supported | none | High |
| A-04 | gravitaxis from sulfur globules | 2 | Unsupported | Major | Medium |
| B-01 | oxygen-free model predicts wavelength trends | 2 | Partially Supported | Major | Medium |
| B-02 | LSA matches simulation | 1 | Supported | none | High |
| B-03 | density and height shorten wavelength | 1 | Supported | none | High |
| B-04 | gap widening lengthens wavelength | 1 | Partially Supported | Minor | High |
| B-05 | same direction in all sweeps | 2 | Partially Supported | Minor | High |
| B-06 | LSA tracks simulated onset and measured rate direction | 1 | Supported | none | Medium |
| B-07 | tilt follows curve | 2 | Partially Supported | Minor | High |
| B-08 | non-monotonic tilt | 2 | Unsupported | Minor | High |
| B-09 | plumes need only upward swimming | 2 | Supported | none | Medium |
| B-10 | flat chamber keeps front, no plumes | 1 | Supported | none | Medium |
| C-01 | front from oxygen preference | 1 | Supported | none | Medium |
| C-02 | same resting place from both starts | 1 | Supported | none | High |
| C-03 | experiment reproduces oxic sequence | 1 | Supported | none | High |
| C-04 | oxic front climbs to same distance | 2 | Partially Supported | Minor | High |
| C-05 | rests where consumption balances supply | 2 | Supported | none | Medium |
| C-06 | shallower front when denser | 2 | Supported | none | Medium |
| C-07 | two-layer depth formula | 2 | Contradicted | Major | Medium |
| C-08 | data bear out the formula | 2 | Partially Supported | Minor | Medium |
| C-09 | depth about 200 µm | 2 | Partially Supported | Minor | Medium |
| C-10 | simulation keeps the balance | 1 | Partially Supported | Minor | High |
| D-01 | αg = 0 plumes are oxygen-poor | 1 | Supported | none | High |
| D-02 | gravitaxis lifts the front above c* | 1 | Supported | none | High |
| D-03 | funnels need preference and gravitaxis | 2 | Partially Supported | Major | Medium |
| D-04 | cells leave core sideways | 2 | Partially Supported | Major | Medium |
| D-05 | hollow core is a microaerophilic signature | 2 | Partially Supported | Major | Medium |
| D-06 | consumption closes funnels | 1 | Supported | none | High |
| D-07 | dilution widens funnel | 1 | Supported | none | Medium |
| E-01 | hollow cores in scans | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | carries oxygen down the core | 2 | Partially Supported | Major | Medium |
| E-03 | carries cells into anoxic water | 2 | Partially Supported | Major | Medium |
| E-04 | dark sulfidic layer | 1 | Partially Supported | Minor | Medium |
| E-05 | diffusion alone does not reach the lower half | 1 | Supported | none | High |
| E-06 | deep fraction without advection | 1 | Contradicted | Minor | High |
| F-01 | hollow funnel is new | 2 | Supported | none | Low |
| F-02 | expected in other organisms | 2 | Partially Supported | Minor | Low |
| F-03 | tilt effects could shorten wavelength | 1 | Supported | none | Medium |
| F-04 | sheet overlap numbers | 1 | Supported | none | Medium |
| F-05 | funnels could push sulfide boundary down | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Thar & Fenchel 2001 | full_text | confirmed |
| C-002 | Petroff et al. 2015 | full_text | confirmed |
| C-003 | Dunstan et al. 2018 | full_text | confirmed |
| C-004 | Johnson et al. 2026 | full_text | confirmed |
| C-005 | Wagner et al. 2019 | full_text | confirmed |
| C-006 | Jørgensen & Revsbech 1983 | abstract | confirmed |
| C-007 | Schaible et al. 2026 | metadata | unverified |
| C-008 | Qi, simulation code (Zenodo) | full_text | confirmed |
| C-009 | Fenchel 1994 | metadata | unverified |
| C-010 | Metcalfe & Pedley 2001 | metadata | unverified |
| C-011 | Kuznetsov et al. 2004 | none | unverified |
| C-012 | Chertock et al. 2012 | metadata | unverified |
| C-013 | Correction to ref. [29], PNAS 2016 | metadata | unverified |

## Appendix C: Limits of this review

- Movies S1–S9 were not available; no magnified funnel frames.
- [27], [30], [31]–[33] not read. [28] read to about 74 % (body text). [36] read as arXiv v1. [45] abstract only.
- Fetched web pages for [26], [28], [45] and the resazurin source were read through a fetch tool that returns quotations and summaries.
- The stability solver and 1D model used here are this review's own; no raw experimental data were available.
- Plot values were read by eye from rendered figures (about ±5 %).
