# Review of "First Cobotic-Assisted String Assembly of PIP-II SSR2 Cavities at Fermilab"

| | |
|---|---|
| Paper | arXiv:2609.17733, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a collaborative robot was used to align and install bellows and couplers in the pre-production SSR2 cavity string, completed in October 2025, and describes a markerless vision pipeline for automated coupler mating. The assembly itself and the pipeline design are credible as a status report. The abstract, however, announces cryomodule performance metrics and bellows torque control, and the body contains neither. The paper gives no contamination, RF, or alignment-accuracy data, so it shows that the operations were done, not how well they worked.

**In plain language.** A robot arm helped put together a chain of particle-accelerator cavities in a clean room. The paper shows photos and describes the steps. It promises performance numbers that are not there. It does not yet show that the robot keeps the parts cleaner or aligns them accurately.

## 2. What the paper establishes

- Cobot installation of couplers on single SSR2 cavities is mechanically feasible (B-01, B-02, B-04).
- The pre-production SSR2 string was completed in October 2025, with the cobot used on nine bellows and three couplers, alignment judged by operators (C-01, C-03, C-05).
- A markerless coupler-to-cavity alignment and assembly system has been developed; it is described in useful detail, needs no targets on the cavity, reports finding 15 to 16 of 16 flange holes, and includes divergence gates and a force-limited approach (D-01, D-02, D-04, D-08, D-09). How accurate and reliable it is, the paper does not say.

## 3. Main problems

### 3.1 Critical

#### I-1: Announced cryomodule metrics are absent (E-04)

The abstract states that performance metrics of the cryomodule are presented. None appears. The finding concerns this announcement; the string-completion and automation claims do not depend on it. A status paper from the same conference says the cryomodule had just been assembled and was ready for RF testing [C-004], so RF metrics did not yet exist there. Resolution: delete the sentence, or add measured data.

### 3.2 Major

#### I-2: The abstract also overstates the process description (E-02, E-03)

No bellows torque control is described. The coupler steps are detailed, but string assembly, the subject of the title, is outlined only: no joint sequence, bellows procedure or per-joint alignment criterion.

#### I-3: "No degradation" is asserted without data (B-03)

The paper says the cavities that received later coupler and bellows installations showed no degradation, and gives no numbers, cavity names or citation. Published tests are thin: the earlier installation paper reports that the two cavities tested performed within expected parameters without significant contamination, and says more installations are needed [C-001]; a companion paper reports one cavity's gradient and radiation comparable between its two tests [C-002]. Neither identifies before-and-after results for the later installations. The only plotted before/after overlay is for the first installation and is ambiguous: at 11.4 MV/m radiation reads about 0.6 before and 5 mGy/h after and Q0 about 1.6e10 and 1.3e10 (by eye), while near 13.7 MV/m both radiation series read about 6 mGy/h. The two test setups differ, so this does not show degradation either. Resolution: a per-cavity before/after table with matched detectors.

![Q0 and radiation of cavity S2-ZA-002 before and after coupler installation](figures/narug2024_fig4_crop.png)

*First robotic installation only (cavity S2-ZA-002). Crosses (right axis): green, low-power-coupler test before; pale cyan, high-power-coupler test after. From Fig. 4 of C. Narug et al., LINAC2024 MOPB056, doi:10.18429/JACoW-LINAC2024-MOPB056; CC BY 4.0; cropped from the published page.*

#### I-4: The unscoped "first" is too broad (C-04)

The title limits the claim to PIP-II SSR2 at Fermilab, which the paper supports. The Conclusion speaks of the first cobotic-assisted assembly of "a complete SRF cavity string". CEA reported in 2023 daily cobot use (flange blow cleaning) on ESS cavity strings [C-003]. Resolution: keep the title's scope, or state the criterion (the cobot aligns and installs components) and cite the earlier work.

## 4. Minor and cosmetic points

- D-02 (supported as a development claim): no pose error, residual misalignment, number of trials or failures is reported, and the SSR1 outcome is not stated. Reprojection error of about 1 px does not measure pose accuracy.
- A-04: force and torque accuracy and the speed condition in Table 1 are vendor values not checked here.
- B-05: the "severely reduced" contamination risk is not measured.
- B-06: the cited test paper covers only two cavities with high-power coupler.
- C-02: "most of the components": the stated counts give about half.
- D-03: "success" on HB650 is undefined.
- D-05, D-06: single-view insufficiency and one-time calibration are asserted.
- D-07: "one camera is sufficient" sits beside a "dual-camera mode" description.
- E-05, E-06, E-07, E-08: cleaning success, variability attribution, full simulation coverage and general adaptability lack data.
- Reference [8], a 2022 design paper, is placed after the 2025 integration statement; it can only describe the cryomodule design.

## 6. References

[14] supports the installations and feasibility; its one before/after plot concerns the first installation and does not settle B-03. [15] supports only part of the qualification statement. [10] supports the rinsing-simulation statement. [11] and [12] support the general cleanroom-practice context in part. References [1]–[9], [13] and [16]–[19] were not read.

## 7. Methods

Sound: the pipeline is laid out step by step with sensible safety gates, and the calibration poses are simulated before cleanroom use. Gaps: no particle counts or leak check, no before/after RF table, no accuracy or success-rate data, no data or code statement.

## 8. What would settle the open questions

1. Cryomodule cold-test results, or removal of the abstract sentence (resolves I-1; smallest set for the Critical finding).
2. Before/after onset, radiation and Q0 with matched detectors for each cavity with a later coupler or bellows.
3. N automated matings with independently measured residual offset and angle, per cavity type, with failures and interventions.
4. Particle counts and leak check per joint, cobot against manual.
5. A string-assembly step list, including any bellows torque procedure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: single-cavity installations validated feasibility | established |
| C-01: string completed October 2025 | established |
| C-03: cobot used on nine bellows, three couplers | established |
| C-04: first cobot-assisted complete string | established in part (as the title scopes it) |
| D-01: no physical targets on cavity | established |
| D-02: markerless alignment and assembly system developed | established |
| E-02: process described in detail | established in part |
| E-04: cryomodule performance metrics presented | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Operator as main contamination source | 1 | Supported |  | Medium |
| A-02 | HPR predictable by simulation | 1 | Supported |  | Medium |
| A-03 | Payload carries coupler, bracket, cameras | 1 | Supported |  | Medium |
| A-04 | Table 1 specifications | 1 | Cannot Evaluate | Minor | Low |
| B-01 | First coupler installation, December 2023 | 1 | Supported |  | Medium |
| B-02 | Three more couplers and bellows installed | 1 | Supported |  | Medium |
| B-03 | No degradation of cavity performance | 2 | Unsupported | Major | Medium |
| B-04 | Feasibility validated | 1 | Supported |  | High |
| B-05 | Contamination risk severely reduced by pushing | 2 | Unsupported | Minor | Medium |
| B-06 | Cavities previously qualified at STC | 1 | Partially Supported | Minor | Medium |
| C-01 | String completed October 2025 | 1 | Supported |  | High |
| C-02 | Cobot used for most components | 1 | Partially Supported | Minor | Medium |
| C-03 | Nine bellows and three couplers by cobot | 2 | Supported |  | Medium |
| C-04 | First cobot-assisted complete string | 2 | Partially Supported | Major | Medium |
| C-05 | Alignment still needed a close operator | 1 | Supported |  | High |
| D-01 | No physical targets on the cavity | 2 | Supported |  | High |
| D-02 | Alignment and assembly system developed | 2 | Supported |  | Medium |
| D-03 | Applied with success to HB650 | 2 | Unsupported | Minor | Medium |
| D-04 | 15–16 holes, ~1 px reprojection | 2 | Supported |  | Medium |
| D-05 | Single view insufficient | 2 | Unsupported | Minor | Medium |
| D-06 | Camera calibration needed only once | 2 | Unsupported | Minor | Medium |
| D-07 | One camera is sufficient | 1 | Unsupported | Minor | Medium |
| D-08 | Simulation flags collisions and plannability | 1 | Supported |  | Medium |
| D-09 | Main assembly about one minute | 1 | Supported |  | Medium |
| E-01 | Longstanding objective | 1 | Supported |  | Medium |
| E-02 | Process described in detail | 1 | Partially Supported | Major | High |
| E-03 | Torque control for bellows | 1 | Contradicted | Major | High |
| E-04 | Cryomodule performance metrics | 1 | Contradicted | Critical | High |
| E-05 | Parts successfully cleaned | 1 | Unsupported | Minor | Medium |
| E-06 | Variability mostly human error | 2 | Unsupported | Minor | Medium |
| E-07 | All processes replicated in Isaac Sim | 2 | Unsupported | Minor | Medium |
| E-08 | Adaptable to any high-precision operation | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Narug et al., LINAC2024 MOPB056 | full_text | confirmed |
| C-002 | Sukhanov et al., LINAC2024 MOPB050 | full_text | confirmed |
| C-003 | Berry et al., SRF2023 TUPTB024 | full_text | confirmed |
| C-004 | Napoly, arXiv:2609.17155 | full_text | confirmed |
| C-005 | Parise et al., LINAC2024 MOPB070 | full_text | confirmed |
| C-006 | Passarelli et al., SRF2019 TUP095 | full_text | confirmed |
| C-007 | Passarelli et al., IPAC2018 WEPML014 | full_text | confirmed |
| C-008 | Universal Robots, UR16e fact sheet | none | unverified |

## Appendix C: Limits of this review

- The vendor data sheet for the UR16e [C-008] could not be reached (network refused), so Table 1 accuracies are unchecked. This leaves citation verification partial.
- Plot values from [14] Fig. 4 were read by eye from a log axis (about ±0.1 decade).
- The search for earlier cobot string assembly was limited; other laboratories may have relevant unpublished or later work. A CEA 2024 journal article could not be opened (network refused); it is not cited and nothing here relies on it.
- No automation code, data or supplementary material was available. Phase 4 sources were read in published versions; references [1]–[9], [13], [16]–[19] were not read.
