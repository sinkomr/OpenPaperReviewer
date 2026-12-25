# Review of "Quantitative control and recording of materials-synthesis processes using an automated experimentation platform"

| | |
|---|---|
| Paper | arXiv:2609.14928v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a two-arm, two-pipette mixing rig with 3D-printed fixtures and AI-assisted control, and uses it to make ZIF-8 at three dispensing-speed settings for the second solution. The rig and the ZIF-8 identification by X-ray diffraction stand, and the nine alternating photographs show the sediment interface changing with speed. The headline result, that particle size depends strongly on speed and that this was reproduced, is shown in a narrower form: one dynamic-light-scattering (DLS) curve per speed shows a threefold shift, and the repeat DLS series is not shown. The integrated process record the paper emphasises is mostly not displayed. No claim is rated Critical; five are Major.

**In plain language.** A robot mixed two liquids to make a porous powder, adding the second liquid slowly, medium or fast. How the powder settled changed with the speed, and the particles seemed smaller after fast addition. Only one size measurement per speed is shown, so how firm the size result is remains open. The recording side of the system is described but its records are mostly not shown.

## 2. What the paper establishes

- A mixing rig was built from commercial instruments and printed holders and was used for real syntheses (Figs. 4, 5, 8).
- Every synthesis shown gave a white suspension (B-03), and the washed solids measured by XRD are ZIF-8 (B-04): the peak positions agree with its cubic cell.
- Dispensed masses of 4.80 ± 0.14 g and 4.51 ± 0.12 g are reported (B-01), and their ratio matches the estimated density ratio of the two solutions (B-02).
- Solid sits below a clear-looking supernatant (B-05).
- The sediment interface stands higher at faster dispensing, over three alternating rounds (C-02, C-04).
- A dispensing setting that recipes often give only in words can change the product (E-04).
- In the one series plotted, the DLS number distribution of redispersed powder moves from about 125 to 69 to 38 nm as the speed rises (narrower form of C-05).
- The paper states several limits itself: no manual comparison, DLS cannot separate growth from aggregation, the mechanism is unresolved, and Scherrer widths are uncorrected.

## 3. Main problems

### 3.1 Major

#### I-1: The size dependence and its repeatability rest on one shown DLS series (C-05, C-06, D-01)

Fig. 9b has one curve per speed. The text says the tendency was reproduced in two independent syntheses per condition, but shows no data for the second. Only number weighting is given, with no intensity data or polydispersity index. Reaction time is given as "more than one week" and is not said to be matched, and recovery by centrifugation is not checked. The authors' cited earlier study, a model built on literature data, ranks reaction time among the two most influential size variables, although its validation runs spanned only 30 to 1440 min [C-003]. A speed effect is plausible: Fig. 8 shows speed changing the sediment reproducibly, and an opposite-sign size effect is reported in water [C-002]. Sediment height is not a particle size, however: by a Stokes estimate, dispersed 38 nm particles would not form a sharp interface (D-05). Replicate distributions in all weightings, at equal reaction time, with electron microscopy, would settle it.

#### I-2: Reliable, integrated recording is described but only partly shown (A-01, E-05)

The title and abstract emphasise quantitative recording. The paper shows set speeds, a mean and standard deviation of dispensed mass, and images. No sensor trace, stirring or temperature record, joined run log or failure count appears, and ease of deployment is not measured. The records may be in the linked repository, which was not opened. One complete run log and a count of attempted and failed runs would resolve it.

## 4. Minor and cosmetic points

- A-02: A screenshot shows a two-robot workflow from a sentence; no code, test set or error rate is shown.
- A-03: The cited work guarantees output structure; its abstract does not report reduced run-to-run variability.
- A-05: The sensor hardware is shown, but no recorded trace appears anywhere.
- A-06: One frame shows one arm detected; pipette detection and accuracy are not shown.
- A-07: Search results for the maker datasheet give 340 C for this model, but no datasheet was opened.
- A-08: Separate pipettes remove direct sharing, but tip 2 delivers into a vial already holding solution 1.
- A-09: Depends on repository contents and user experience, neither of which was available.
- A-10: The repository named in the paper was not opened in this run.
- C-03: The nine photographs separate 1 from 11 mL/s clearly; whether scatter is "much smaller" than the gap between neighbouring speeds depends on where the curved surface is read. Tabulated heights and the reading rule would settle it.
- B-06: The interface is at a similar depth in all colours, but the profiles below it differ.
- B-07: Profiles are plotted, but no length scale, normalisation or concentration calibration is given.
- C-01: The arithmetic is right but the data sheet was not opened and times were not measured.
- C-07: Only a range is given; per-sample widths that would show no speed trend are absent.
- D-02: A textbook scenario with no time-resolved or number-density measurement; the paper itself says the mechanism was not resolved.
- D-03: True at 1 and 3.5 mL/s, not at 11 mL/s where the DLS mode is about 38 nm.
- D-04: Scherrer width and DLS alone cannot tell polycrystals, aggregates and strain apart.
- D-05: The second DLS series is not shown; photographs follow speed, but sediment height is not a calibrated size measure.
- D-07: The preprint text was not read.
- E-03: The cited article could not be read, so neither the quoted wording nor the recipe was checked.
- E-06: One recipe on one rig in one laboratory cannot show versatility or cross-laboratory reproducibility.
- The hot-plate maximum is given as 400 °C; unopened search summaries of the maker's data sheet say 340 °C (A-07). Please check.
- "Ten repeated experiments" (p. 8) is not matched to the nine alternating and the additional syntheses (B-01).
- The XRD reference lines in Fig. 9a are not identified.

## 6. References

Kim et al. [22] supports the opposite-trend statement (full text read). Wang et al. [33] supports the particle-size point only as background citing others. Willard and Louf [27] supports the structure guarantee, not reduced variability (abstract read). The Cravillon abstract [35] does not settle how addition time would act. Missaoui et al. [32], Smales et al. [21] and the Sartorius manual [29] could not be read, so the recipe's source, the quoted "slowly added" wording and the pipette speed table are unchecked. The A-Lab reference [17] carries a correction, which the paper cites [18].

## 7. Methods

XRD identification is sound. Alternating the run order, weighing each dispense and imaging under fixed geometry are sound practice. Gaps: DLS with number weighting only and no shown replicates; unquantified sediment heights at unmatched settling age; masses not broken down by speed; dispense times not measured; no instrumental-width correction for Scherrer; sample sets not linked to one run list; no raw data statement.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1 and 3.

1. Replicate DLS (three or more independent syntheses per speed; intensity and number weighting, polydispersity index) at equal reaction time, with electron microscopy.
2. A run table giving speed, measured dispense time, mass, reaction time, yield and interface height for every vial.
3. A complete recorded log of one run, plus success and failure counts.
4. A test of centrifugation recovery, and Scherrer widths with a line-width standard.
5. A manual-addition comparison if manual variability is to be claimed as a cause of poor data quality.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: platform for reliable automation and quantitative recording | established in part |
| A-10: code, CAD and documentation public | not established (repository not opened by this review) |
| B-03: white suspension | established |
| B-04: XRD confirms ZIF-8 | established |
| C-05: size depends strongly on speed | established in part |
| C-06: reproduced, confirming repeatability | established in part |
| E-04: such parameters can govern data quality | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we constructed a simple, easy-to-deploy automated experimentation... | 2 | Partially Supported | Major | Medium |
| A-02 | it automatically generates device control code according to the... | 2 | Partially Supported | Minor | Medium |
| A-03 | Constraining the output of the LLM to a structured JSON format... | 1 | Partially Supported | Minor | Medium |
| A-04 | the platform also supports voice input (Figure 2). | 1 | Supported | none | High |
| A-05 | The environmental and motion data obtained from these sensors are... | 1 | Unsupported | Minor | Medium |
| A-06 | the robot arms and electric pipettes are detected by YOLOv8 [28]... | 1 | Partially Supported | Minor | Medium |
| A-07 | The temperature of the hot-plate stirrers can be set from room... | 1 | Cannot Evaluate | Minor | Low |
| A-08 | One robot arm and one electric pipette are assigned to each of... | 1 | Partially Supported | Minor | Medium |
| A-09 | The platform lowers the programming barrier through the automatic... | 2 | Cannot Evaluate | Minor | Low |
| A-10 | All control code, CAD models, and documentation are made publicly... | 1 | Cannot Evaluate | Minor | Low |
| B-01 | In ten repeated experiments, the dispensed masses of solutions 1... | 1 | Supported | none | Medium |
| B-02 | The difference between the mean dispensed masses of solutions 1... | 1 | Supported | none | Medium |
| B-03 | A white suspension phase was observed in all synthesis experiments... | 1 | Supported | none | High |
| B-04 | X-ray diffraction measurements confirmed that it was ZIF-8. | 1 | Supported | none | High |
| B-05 | The white suspension phase of ZIF-8 was concentrated in the lower... | 1 | Supported | none | High |
| B-06 | because the present samples were white, no contrast difference due... | 1 | Partially Supported | Minor | High |
| B-07 | comparing transmitted-light intensity profiles along the depth... | 2 | Partially Supported | Minor | Medium |
| C-01 | nominal average dispensing speeds of approximately 1, 3.5, and 11... | 1 | Cannot Evaluate | Minor | Low |
| C-02 | the position of the interface between the suspension phase and the... | 2 | Supported | none | Medium |
| C-03 | the variation within each condition was much smaller than the... | 2 | Partially Supported | Minor | Medium |
| C-04 | This result suggests that the observed differences among the... | 2 | Supported | none | Medium |
| C-05 | its particle size distribution depends strongly on the solution... | 2 | Partially Supported | Major | Medium |
| C-06 | This dependence was reproduced in repeated runs, confirming the... | 2 | Partially Supported | Major | Medium |
| C-07 | The apparent Scherrer crystallite size, estimated from Gaussian... | 1 | Partially Supported | Minor | Medium |
| D-01 | These results demonstrate that the dispensing speed of solution 2... | 2 | Partially Supported | Major | Medium |
| D-02 | this tendency can be attributed to the effect of the dispensing... | 2 | Unsupported | Minor | Medium |
| D-03 | the apparent crystallite size was much smaller than the... | 1 | Partially Supported | Minor | High |
| D-04 | the observed dependence of the particle size on the dispensing... | 2 | Unsupported | Minor | Medium |
| D-05 | This tendency was reproduced in two independent syntheses for each... | 2 | Partially Supported | Minor | Medium |
| D-06 | the opposite trend, smaller particles at longer addition times,... | 1 | Supported | none | High |
| D-07 | both decreasing and increasing particle size with faster addition... | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Full autonomy of materials experiments is anticipated, but its... | 1 | Supported | none | Medium |
| E-02 | which is a parameter that is difficult to control or record in... | 1 | Supported | none | Medium |
| E-03 | In the previous report on ZIF-8 synthesis referenced in this study... | 1 | Cannot Evaluate | Minor | Low |
| E-04 | the control and recording of process parameters that are rarely... | 2 | Supported | none | Medium |
| E-05 | It can also record, in an integrated manner, liquid-addition... | 2 | Partially Supported | Major | Medium |
| E-06 | The automated experimentation platform presented in this study is... | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Willard and Louf, Efficient Guided Generation for Large Language Models, arXiv (2023) | abstract | confirmed |
| C-002 | Kim et al., Surfactant-Free, Size-Controllable, and Scalable Green Synthesis of ZIF-8 Part | full_text | confirmed |
| C-003 | Wang et al., Materials process informatics-assisted precise particle size control of metal | full_text | confirmed |
| C-004 | Cravillon et al., Fast nucleation and growth of ZIF-8 nanocrystals monitored by time-resol | abstract | confirmed |
| C-005 | Missaoui et al., Rapid room-temperature synthesis and characterizations of high-surface-ar | metadata | unverified |
| C-006 | Smales et al., DACHS and RoWaN: the automated and traceable synthesis of ZIF-8, ChemRxiv ( | metadata | unverified |
| C-007 | Sartorius, Picus 2 pipette operating instructions, WPI6002-e230902 (2023) | none | unverified |
| C-008 | IKA, RET control-visc data sheet | none | unverified |
| C-009 | Szymanski et al., Author Correction: An autonomous laboratory for the accelerated synthesi | full_text | confirmed |
| C-010 | Burger et al., A mobile robotic chemist, Nature 583, 237 (2020) | abstract | confirmed |
| C-011 | Merchant et al., Scaling deep learning for materials discovery, Nature 624, 80 (2023) | abstract | confirmed |
| C-012 | Szymanski et al., An autonomous laboratory for the accelerated synthesis of inorganic mate | abstract | confirmed |
| C-013 | ISO 22412:2017, Particle size analysis: dynamic light scattering | none | unverified |
| C-014 | ISO 8655, Piston-operated volumetric apparatus | none | unverified |
| C-015 | Kitchin, The evolving role of programming and LLMs in the development of self-driving labo | metadata | unverified |

## Appendix C: Limits of this review

- The linked code repository was not opened (attaching it was not permitted), so A-09, A-10 and possible run logs are unassessed.
- Publisher and vendor pages on hosts the network blocks were not opened: references [32], [29] and the hot-plate data sheet are unverified, as are [21] and [19].
- ISO 22412 and ISO 8655 are recalled, not opened, and are used only as unverified judgement. The ZIF-8 cell constant and DMF properties used in the estimates are also recalled.
- Fig. 8 heights were measured by the reviewer on the embedded composite image; 1 versus 3.5 mL/s depends on the reading rule, and no raw photographs were available.
- No raw XRD or DLS data were available. No person has checked this review.
