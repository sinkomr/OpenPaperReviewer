# Review of "Bulk CMSX-4 Single-Crystal Builds via Laser-Directed Energy Deposition: Epitaxial Stability and Microstructure Evolution"

| | |
|---|---|
| Paper | arXiv:2611.16535v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 10 mm CMSX-4 rods, about 100 mm tall, built by laser directed energy deposition, with preset laser-power ramps and a moving cold-argon cooling rig, followed by a shorter solution heat treatment. The central practical results stand in narrower form: in the cooled builds a single-orientation core reaches from the substrate to near the top, about twice as far as in the one uncooled ramp shown, and a 10 h solution cycle dissolves the eutectic in the tested sample where the same cycle does not in Bridgman material. "Continuous single-crystal growth" is stronger than the evidence: Fig. 8 shows sizeable off-orientation bands along both edges, and a single build-direction map averaged at 10 degrees cannot establish a single crystal. The main weakness is the explanation: the method for getting melt-pool depth and gradient from a surface camera is not given, and several statements about those traces and the simulation disagree with the plotted figures.

**In plain language.** The team printed long metal rods meant to be one crystal. Cooling the rod with cold gas let the middle stay one crystal much higher, but the edges did not. The reasons offered for why are not well supported by the graphs. A shorter heating step worked on the sample tested.

## 2. What the paper establishes

- Ramping power gradually keeps the grain structure uniform higher than abrupt steps (A-02, A-04), and constant 1000 W without cooling overflows near 40 mm (A-06).
- In the upper part of the cooled builds the camera-derived peak temperature and depth are higher than in the uncooled ramp (D-08).
- The simulation shows the expected response to stronger or weaker cooling (C-01, C-03).
- Segregation and coarsening: DS material is much coarser (E-01, G-03), no systematic composition trend with height is seen (E-04), dendrite spacing is constant within its bars from 21 mm up in the cooled build and keeps rising without cooling to 45 mm (E-05, E-06).
- Heat treatment: 1 h at 1304 C is too short (F-03); the 10 h cycle is 47% shorter than 19 h and dissolves the eutectic in the tested L-DED sample but not in the DS sample (F-05, F-07); aged precipitate sizes agree within their spreads (F-02, F-08).

Done well: full-height EBSD and macro-etching of complete rods; a DS reference given the same heat treatments; a constant-power uncooled build that shows the shape limit cooling removes.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The rods have a single-orientation core, not a demonstrated single crystal (D-03, D-04)
Fig. 8 shows a uniform core, but pink, red and yellow bands run along both edges of the upper parts, and the top is polycrystalline. A rough colour count on the published image gives about 24-34% (Fig. 8a) and 16-21% (Fig. 8b) of mapped pixels outside the matrix colour in the upper three fifths, depending on threshold and rim exclusion; it is not an orientation measurement. Only the build-direction IPF is shown, which by geometry cannot separate grains rotated about the build axis, and maps are averaged at 10 degrees, while much smaller boundaries are studied as defects in cast CMSX-4 [C-005]. Unaveraged maps in two directions, pole figures and a misorientation profile would settle it.

![Fig. 8 with a mask of off-matrix colour](figures/fig8_edges.jpg)

*Look at the black bands at both edges of the reviewer's mask (right); the macrographs show these only faintly. Left: from Fig. 8 of Nalajala et al., arXiv:2611.16535v1, cropped; right: colour-threshold mask of its two maps made for this review.*

#### I-2: The doubling of build height rests on single builds and one uncooled recipe (D-07)
About 48-55 mm against 98-100 mm is what the two builds show. The cooled builds run at 950-1000 W late in the build while the uncooled one ramps to 850 W; higher power is part of the strategy, since 1000 W overflows without cooling. But only one uncooled recipe is reported from "multiple experiments", and no build is repeated. Read it as a result for these builds, not a limit of process control.

#### I-3: Melt-pool depth and gradient have no stated measurement method (B-01)
Fig. 7 shows a camera looking from one side, but no viewing geometry, emissivity treatment, spatial calibration or algorithm is given, and no sectioned melt pool checks the 1-3 mm depths. The text names an Optris camera; the large camera in Fig. 7 is labelled FLIR. Since the mechanism and the steady-state argument rest on these traces, the algorithm and a validation are needed.

#### I-4: The thermal traces do not support what the text draws from them (B-04, D-09)
- Stray-grain onset "matches" the start of the depth decrease at 50-60 mm: in Fig. 4b depth falls from about 40 mm; a further small step near 55 mm stays within the range seen at 15-35 mm, where growth was clean (B-04).
- Better growth with cooling is put down partly to "higher average thermal gradients": averaging the plotted curves over 48-100 mm gives about 1.9 (uncooled) against 1.6 x 10^5 K/m (both cooled). Only the constant-power build is clearly higher near the onset height (D-09).

![Fig. 9c, gradient traces](figures/fig9c_gradient.png)

*From about 90 to 99 mm the uncooled (blue) trace is the highest. From Fig. 9c of Nalajala et al., arXiv:2611.16535v1, cropped.*

#### I-5: Insufficient remelting is a hypothesis (B-05)
No remelt depth or stray-grain depth is measured, and edge grains growing inward are not excluded. Melt-pool sections at heights with and without stray grains would test it.

#### I-6: Steady state is not shown, in the model or the builds (C-02, C-04, D-01, D-11)
The h = 270 run's depth falls from about 2.48 mm at 9 mm to 1.42 mm at 22 mm (43%), and the run stops at 22 mm of 100 (C-02, C-04). In the cooled builds, the camera peak temperature still falls by about 200 C and depth from about 2.5 to 1.5 mm over the height, mostly in the initial power ramp, with about 100 C of drift after 40 mm (D-11); drift is reduced late in the build compared with the uncooled ramp, but no interface quantity is validated (D-01). PDAS is constant only above 21 mm, before cooling starts at 22 mm.

## 4. Minor and cosmetic points

- A-01, G-02: statements resting on works that could not be opened.
- A-03: two thirds of the clean base of the stepped build was deposited at 800 W, so "higher power-speed gives cleaner growth" does not follow.
- A-05: stray grains appear on both edges below 48 mm.
- B-02: absolute temperatures lack emissivity or calibration. B-03: the gradient is roughly level only from about 21 to 60 mm, with one peak, not from the start.
- B-06: the premise that gradient scales with speed is unsupported. B-07: the power schedules are preset; "feedback" is at most between trials.
- C-05: measured PDAS (56-62 um) is about twice the h = 270 prediction; agreement is in trend only. C-06: rig settings are not derived from the model.
- D-02: the uncooled ramp kept its shape above 850 W. D-05: Fig. 8 has no colour key and its matrix is orange, not the [001] red of Fig. 2e. D-06: the edge bands of the map are much fainter in the macrograph. D-10: single builds cannot attribute the small constant-power gain.
- E-02: Al is not resolved from k = 1 and Cr is omitted. E-03: Co and Ta differ between Table I, Fig. 16 and Fig. 12.
- F-01: no post-solutionizing image of sample I. F-04: homogenization shown on one sample and one 10-point line. F-06: no optimum or rate measured. The crack-like network in Fig. 15g-h is not discussed and may indicate damage or incipient melting.
- G-01: shown as a shape limit without cooling only.
- The DOI printed for reference [50] is that of [46]; the authors of [2] are garbled; reference entries print no titles. The text lists four PDAS heights, Fig. 13 plots five.

## 6. References

Reference [25] supports its use and [46], [49] in part, all on abstracts only. [26], [27], [31], [40], [41] could not be opened, so the baseline, the model's h and PDAS relation and the substrate-cooling statement are unverified. [43] and [6] could not be judged for the specific use from their abstracts.

## 7. Methods

EBSD: full-height maps, but one direction and 10 degree averaging. Infrared: useful in-situ record, derivation missing. Controls: a good shape control at 1000 W; cooling and power confounded for grain structure; no replicates. Simulation: qualitative aid only. Composition and heat treatment: good DS comparison; absolute EPMA values inconsistent; no calorimetry. Data and code only on request.

## 8. What would settle the open questions

1. Unaveraged EBSD data with a second reference direction or pole figures, misorientation and stray-grain fraction against height, for both cooled builds and the uncooled ramp.
2. Replicate builds, and cooled against uncooled at matched power schedules where shape allows.
3. The infrared extraction method, calibration and validation against sectioned melt pools.
4. A simulation run to full height with a fitted, localized h.
5. EPMA standards and grid analysis, DSC, and intermediate solution times.

There are no Critical findings; items 1-3 address most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-04: continuous single-crystal growth | established in part |
| D-07: nearly twice the height | established in part |
| D-01: near-steady-state conditions | established in part |
| D-11: near-constant temperature, depth, PDAS | established in part |
| C-04: simulations confirm steady state | established in part |
| E-05: PDAS constant above 21 mm | established |
| F-05: 47% shorter solutionizing | established |
| F-02: similar aged precipitates | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior-work baseline | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Abrupt steps: clean to about 20 mm | 1 | Supported | none | Medium |
| A-03 | Attribution of the clean base to high power and speed | 2 | Unsupported | Minor | High |
| A-04 | Gradual ramp extends epitaxy | 2 | Supported | none | Medium |
| A-05 | Uniform to 48 mm except one streak | 1 | Partially Supported | Minor | Medium |
| A-06 | Overflow limit at constant 1000 W | 1 | Supported | none | Medium |
| B-01 | Depth and gradient from the infrared camera | 2 | Unsupported | Major | High |
| B-02 | Peak temperature over the first 15 mm | 1 | Partially Supported | Minor | Medium |
| B-03 | Gradient constant to 50 mm | 2 | Partially Supported | Minor | Medium |
| B-04 | Stray-grain onset matches the fall of depth | 2 | Unsupported | Major | Medium |
| B-05 | Insufficient remelting as the cause | 2 | Unsupported | Major | Medium |
| B-06 | Gradient scaling with scan speed | 2 | Unsupported | Minor | Low |
| B-07 | Power adjustment informed by thermal feedback | 1 | Partially Supported | Minor | Medium |
| C-01 | Initial transient in the simulation | 1 | Supported | none | Medium |
| C-02 | Near-steady state beyond 5 mm | 2 | Contradicted | Major | High |
| C-03 | Effect of the cooling coefficient | 1 | Supported | none | Medium |
| C-04 | Simulations confirm a steady state | 2 | Partially Supported | Major | Medium |
| C-05 | Measurements consistent with simulations | 2 | Partially Supported | Minor | High |
| C-06 | Cooling system guided by simulation | 2 | Partially Supported | Minor | High |
| D-01 | Near-steady-state at the solidification interface | 2 | Partially Supported | Major | Medium |
| D-02 | Good topology beyond 40 mm only with cooling | 2 | Partially Supported | Minor | High |
| D-03 | Very few stray grains at the edges | 1 | Partially Supported | Major | Medium |
| D-04 | Continuous single-crystal growth validated by EBSD | 2 | Partially Supported | Major | High |
| D-05 | [001] orientation from the IPF map | 1 | Partially Supported | Minor | Medium |
| D-06 | EBSD matches the macro-etch | 1 | Partially Supported | Minor | Medium |
| D-07 | Nearly twice the height of process control alone | 2 | Partially Supported | Major | Medium |
| D-08 | Higher temperature and depth with cooling | 1 | Supported | none | Medium |
| D-09 | Higher average gradients with cooling | 2 | Contradicted | Major | Medium |
| D-10 | Attribution of the constant-power gain | 2 | Unsupported | Minor | Medium |
| D-11 | Uniformity of temperature, depth and PDAS | 2 | Partially Supported | Major | High |
| E-01 | Coarser DS microstructure | 1 | Supported | none | High |
| E-02 | Which elements segregate where | 1 | Partially Supported | Minor | High |
| E-03 | Quantitative composition table | 1 | Partially Supported | Minor | Medium |
| E-04 | No macrosegregation | 1 | Supported | none | Medium |
| E-05 | PDAS constant above 21 mm | 2 | Supported | none | Medium |
| E-06 | PDAS rises without cooling | 1 | Supported | none | Medium |
| F-01 | Eutectic dissolution in sample I | 1 | Unsupported | Minor | High |
| F-02 | Similar aged precipitates | 1 | Supported | none | Medium |
| F-03 | 1 h at 1304 C leaves eutectic | 1 | Supported | none | High |
| F-04 | Complete dissolution and homogenization in all samples | 2 | Partially Supported | Minor | Medium |
| F-05 | 47% shorter solutionizing | 2 | Supported | none | Medium |
| F-06 | "Optimized", "faster dissolution" | 2 | Partially Supported | Minor | High |
| F-07 | Shorter time needed than DS, owing to fine scale | 2 | Supported | none | Medium |
| F-08 | Aging response unaffected | 1 | Supported | none | Medium |
| G-01 | Constant parameters limit epitaxy | 2 | Partially Supported | Minor | Medium |
| G-02 | Substrate cooling only for small parts | 2 | Cannot Evaluate | Minor | Low |
| G-03 | 4-8 times finer scale | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [26] Bhure et al. 2024 | none | unverified |
| C-002 | Liu et al., Materials 2025 (DED monitoring review) | full_text | confirmed |
| C-003 | [27] Bhure et al. 2025 | none | unverified |
| C-004 | [31] Nalajala et al. 2026 | none | unverified |
| C-005 | Paszkowski et al., Materials 2021 | full_text | confirmed |
| C-006 | [43] Matache et al. 2016 | abstract | confirmed |
| C-007 | Tjandra et al., Metall. Mater. Trans. A 2023 | full_text | confirmed |
| C-008 | [46] Ramsperger et al. 2015 | abstract | confirmed |
| C-009 | [49] Karunaratne et al. 2000 | abstract | confirmed |
| C-010 | [40] Chen et al. 2019 | none | unverified |
| C-011 | [41] Nie et al. 2021 | none | unverified |
| C-012 | [25] Buchbender et al. 2020 | abstract | confirmed |
| C-013 | [50] Ramsperger and Koerner 2016 | metadata | unverified |
| C-014 | [6] Ramsperger et al. 2016 | abstract | confirmed |

## Appendix C: Limits of this review

- Publisher sites refused or blocked access; the authors' earlier works [26], [27], [31] and references [40], [41] were not read, and several others only as abstracts.
- No raw EBSD, infrared or EPMA data; no supplementary material exists.
- Values read from figures and the curve and pixel estimates are approximate, made from the published raster images.
- Checklist benchmarks on EBSD geometry and process-model practice are the reviewer's judgement, not verified sources.
