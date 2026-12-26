# Review of "Correlating DC SQUID Performance with the Location of Trapped Magnetic Flux Using Scanning SQUID Microscopy"

| | |
|---|---|
| Paper | arXiv:2610.10442v1 |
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

The paper images trapped flux around DC SQUIDs with a scanning SQUID microscope and measures their critical current in the same cooldown. The central results hold. In the three-moat device the critical current tracks where each fluxon sits, an off-moat vortex on the far side of the SQUID partly cancels the moat flux, and a field-solver model reproduces six states to within 7.4 µA (about 2% of Ic). In the one-moat device the moat behaves as two separately filled regions. First off-moat vortices recur at layout-related places rather than at random. The weaker part is the further step of tying those places to the multilayer structure itself: the single most important reason is that no control separates the via arrays from the surrounding moat layout, and under a global field one device differs from the other three.

**In plain language.** Stray magnetic "whirlpools" can get frozen into superconducting chips and disturb their circuits. The authors photographed where they land and measured the effect on a sensitive loop, and the results match calculation well. Which feature of the chip makes the whirlpools favour certain spots is less settled.

## 2. What the paper establishes

- Imaging and electrical readout can be paired in one cooldown (A-05), a demonstration of value for validation and failure analysis (F-04).
- In the three-moat device the critical current depends on fluxon position, and an opposing off-moat vortex raises it (B-02, B-04, B-06, B-07). In this review, a standard two-junction model at the designed 522 µA and 9.1 pH reproduces the 379 µA minimum (A-02). The vortex coupling inferred from the data, -0.038 to -0.053 Φ0, brackets the simulated -0.043 Φ0.
- The simulated couplings agree with the measurements (C-01, C-02, C-03), on this one circuit.
- In the one-moat device, one fluxon lowers Ic by 19%, a second restores it to within about 2%, and the moat fills as two regions (D-01, D-03, D-05, D-07). In this review, two opposite couplings of about 0.38 and 0.44 Φ0 at 9.1 pH give the three states within 5 µA.
- Under a local coil the first off-moat vortex recurs in one region across moat geometries (E-01), and under a global coil it moves to the lower region (E-03). The repetition across separate devices argues for layout over random defects (E-02, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The link between trapping sites and the multilayer structure is stated more strongly than shown (E-04, E-07)

Under a global coil, one image per device is shown. Devices 2-4 trap just outside the left edge of the lower via array, while Device 1 traps inside that array, roughly 15 µm away in layout-relative position (Fig. 6). "Near a via array or edge" covers much of the device. Device 1's surrounding moats also differ, so the common site of Devices 2-4 could follow the moat layout rather than the via arrays or layer transitions. The paper says the microscopic origin is unclear, but states that the data "demonstrate" that the multilayer structure itself produces the landscape. The narrower statement established is that the site follows the device layout, with the multilayer structure a likely but untested contributor. Trapping-site histograms over many cooldowns, field reversal, and layout copies without via arrays or with changed outer moats would settle it.

## 4. Minor and cosmetic points

- A-04: no registration uncertainty between images and layout.
- B-01: unchanged Ic does not by itself show absence of flux.
- B-03: the one-fluxon drop is 5.4% (0.522 to 0.494 mA), not "approximately 6%".
- B-05, B-09: moat occupancy statements (lowest-energy state, "consistently" the rightmost moat) rest on single images; Ic cannot distinguish the outer moats.
- B-08: Device 1's local-coil site is not reproduced under a global field (Figs. 2, 6), so it is not yet shown to be a fixed pinning site.
- D-02: line cuts lack a position axis and bias-line marker.
- D-04: the measured two-fluxon cut is one broad dip; the two labelled peaks come from subtracting the one-fluxon curve. A two-source fit would show them directly.
- D-05 (verdict Supported): no Device 2 field simulation is shown. The Ic sequence alone would also fit one undivided moat if the loop inductance were near 13 pH rather than 9.1 pH, so a simulation or inductance measurement would help.
- D-06: the screening-current path is a proposal.
- E-06: the current-crowding idea has no field calculation.
- F-02: slit-moat placement "near sensitive parts" goes beyond ref. 30.
- F-03: ref. 25's prediction could not be checked.
- The vortex in a film thicker than the penetration depth would usually be called Abrikosov, not Pearl [C-009]; the ground-plane thickness is not stated.
- The abstract has a typo, "in provide feedback".
- The reference list gives ref. 46's authors with given and family names interchanged [C-011].
- Fluxon steps are about 0.5 mA of coil current in Device 1 and 1.3 mA in Device 2; a sentence on why would help.
- Moat dimensions are not given.

## 6. References

Refs. 35, 40, 43 and 47 support their use (35 and 40 read as abstracts). Refs. 30 and 31 support it in part. Refs. 25 and 26 could not be read beyond their abstracts, so the specific points they are cited for are unchecked. All 19 references with identifiers that were looked up match their records apart from the author-name order in ref. 46 [C-011].

## 7. Methods

Sound: same-cooldown pairing of images and Ic; a repeatable Ic readout with a few-µA cluster spread; repeated cooldowns for the field sweep; a local-versus-global field comparison; a coupling model with no fitted flux; separate devices that act as repeats for the local-field site. Gaps: solver inputs and moat dimensions unstated; no Device 2 simulation; quoted Ic uncertainties smaller than cooldown scatter; unknown number of cooldowns behind the site figures; line-cut decomposition by subtraction; no data statement.

## 8. What would settle the open questions

1. Trapping-site histograms per device under local, global and reversed fields (I-1).
2. Layout variants without via arrays and with changed outer moats (I-1).
3. A Device 2 field simulation, with and without the bias line, against all four Ic states.
4. Solver inputs, moat dimensions and registration uncertainty.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: flux location correlated with Ic in one cooldown | established |
| B-07: off-moat vortex raises Ic by opposing moat flux | established |
| C-02: simulation and measurement agree | established |
| C-03: field-solver calculation validated | established |
| D-05: bias line splits the moat into independent regions | established |
| E-02: layout rather than random defects governs the site | established |
| E-04: global-field sites near via arrays or edges | established in part |
| E-05: preferential sites regardless of moat configuration | established |
| E-07: multilayer structure produces nonuniform pinning | established in part |
| F-04: SSM useful for validation and feedback | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Design values | 1 | Supported | none | High |
| A-02 | Modulation depth | 1 | Supported | none | High |
| A-03 | Background field | 1 | Supported | none | Medium |
| A-04 | Registration | 1 | Partially Supported | Minor | Medium |
| A-05 | Same cooldown | 1 | Supported | none | High |
| B-01 | Zero-flux check | 1 | Partially Supported | Minor | High |
| B-02 | First fluxon threshold | 1 | Supported | none | High |
| B-03 | Six per cent reduction | 1 | Partially Supported | Minor | High |
| B-04 | Coupling mechanism | 1 | Supported | none | High |
| B-05 | Two-fluxon ground state | 1 | Unsupported | Minor | Medium |
| B-06 | Two states above 1.5 mA | 1 | Supported | none | High |
| B-07 | Opposing vortex | 2 | Supported | none | High |
| B-08 | Reproducible local site | 2 | Partially Supported | Minor | Medium |
| B-09 | Double occupancy | 1 | Partially Supported | Minor | Medium |
| C-01 | Simulated couplings | 2 | Supported | none | Medium |
| C-02 | Agreement of simulation and data | 2 | Supported | none | Medium |
| C-03 | Validation of the field solver | 2 | Supported | none | Medium |
| D-01 | One-fluxon state | 1 | Supported | none | Medium |
| D-02 | Line cut and side | 1 | Partially Supported | Minor | High |
| D-03 | Recovery with two fluxons | 1 | Supported | none | Medium |
| D-04 | Two peaks in the cut | 2 | Unsupported | Minor | High |
| D-05 | Moat split in two | 2 | Supported | none | Medium |
| D-06 | Screening current path | 2 | Unsupported | Minor | Medium |
| D-07 | Three-fluxon asymmetry | 1 | Supported | none | Medium |
| E-01 | Local-field site | 2 | Supported | none | Medium |
| E-02 | Layout rather than defects | 2 | Supported | none | Medium |
| E-03 | Shift under global field | 2 | Supported | none | Medium |
| E-04 | Consistent global-field site | 2 | Partially Supported | Major | Medium |
| E-05 | Sites regardless of moats | 2 | Supported | none | Medium |
| E-06 | Current crowding | 2 | Unsupported | Minor | Medium |
| E-07 | Multilayer pinning landscape | 2 | Partially Supported | Major | Medium |
| F-01 | Novelty of the correlation | 2 | Supported | none | Low |
| F-02 | Slit moats | 1 | Partially Supported | Minor | Medium |
| F-03 | Predicted behaviour | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Utility of SSM | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 25 | abstract | confirmed |
| C-002 | Ref. 26 | abstract | confirmed |
| C-003 | Ref. 40 | abstract | confirmed |
| C-004 | Ref. 30 | full text | confirmed |
| C-005 | Ref. 35 | abstract | confirmed |
| C-006 | Ref. 47 | full text | confirmed |
| C-007 | Ref. 31 | full text | confirmed |
| C-008 | Ref. 43 | full text | confirmed |
| C-009 | Tolpygo et al., arXiv:2210.10705 | full text | confirmed |
| C-010 | Ref. 48 (SQUID theory), checklist benchmark | metadata | unverified |
| C-011 | Ref. 46, record and abstract | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 25, 26, 35 and 40 were read only as abstracts (no open copy found). Ref. 48 was not opened.
- Refs. 30, 31, 43 and 47 were read as arXiv versions.
- The novelty statement (F-01) was checked only by a limited search.
- Raw data, layouts and solver inputs are not available. Values from figures were read from rendered crops.
- The SQUID-model checks assume two equal junctions, symmetric inductance and the designed 9.1 pH for Device 2; the D-05 verdict leans partly on that value and on reading image shapes by eye.
