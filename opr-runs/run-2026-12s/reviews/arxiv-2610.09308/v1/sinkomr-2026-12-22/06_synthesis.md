# Review of "Delamination in Large REBCO Coils"

| | |
|---|---|
| Paper | arXiv:2610.09308, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that paraffin-impregnated, insulated REBCO double pancakes tested at 4.2 K degraded, that bumps ("bubbles") on the conductor are delaminations, and that a similar one can be produced in a short sample by screening-current stress. Delamination in conductor from the degraded module 5 is well shown by etching and cross-sections, and a short sample delaminated under torque-magnetometry testing. The wider statements are weaker: the crossover-joint features were only photographed, after desoldering at 250 °C; no coil stress is calculated; and one quoted delamination strength (3.8 MPa) is a stress up to which no delamination occurred, so only a lower bound. The single most important gap is that electromagnetic stress is named as the cause without a stress estimate for the coil or a test of other causes.

**In plain language.** Superconducting tape in a test magnet was damaged, and some of the damage is clearly the layers of the tape pulling apart. Magnetic forces are a sensible explanation, but the paper does not calculate how large those forces were in the coil. Some statements, especially about the joints between coil sections, go further than the pictures show.

## 2. What the paper establishes

- Conductor from module 5 carried bumps that are delaminations (B-06, B-07, B-08). SEM and TEM images show an internal crack in the REBCO layer directly.
- Degradation was observed in windings and joints during the tests (B-01, B-02, B-10), as reported observations without traces.
- In this winding geometry the nominal transverse stress is compressive, and screening currents produce both signs of stress (D-01, D-02).
- Short samples delaminated in torque-magnetometry runs: a detached island and a cut-open bubble (C-08; Figs. 6, 7). These physical observations do not depend on reading the torque signal.
- The hedged statement that the short-sample bubble supports electromagnetic stress as the origin of the coil bubbles holds (D-04), with earlier work on the same tape type behind it.
- The disclosure that flux jumps cannot be told apart from delamination in the torque data (C-10) and the linear through-thickness stress argument (D-07, D-08) are sound.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Coil degradation is linked to delamination for one module only (B-03, B-09)

The statement that the bubbles coincide with TapeStar Ic dropouts is made without the data (Sec. III A). One section of module 5 has about 50 % Ic loss and bumps; it was peeled by hand, while the etching was done on another sample and the sample used for the cross-sections is not named. Nothing is shown for other degraded modules. The narrower statement that stands: conductor from module 5 is delaminated, which plausibly accounts for the loss in the measured section. Matched TapeStar traces and bubble positions, with an undamaged reference piece, would resolve it.

#### I-2: The joint damage is not shown to be delamination or to come from electromagnetic stress (B-11, B-13)

Rising joint resistance shows progressive degradation, not its cause (solder fatigue or bending of the bridge are alternatives). The features in Fig. 5(b) were not etched, sectioned or cut, and were photographed after the bridge was desoldered on a 250 °C hot plate and solder stripped; heating could enlarge gas-filled or weak spots. The narrower statement: the joint tapes show surface features that may be delamination. A cross-section of one feature and an untested joint desoldered the same way would settle it.

#### I-3: Electromagnetic stress as the cause, and the short sample as its reproduction (C-09, D-05, D-06)

No screening-current or stress calculation is given for any coil location, and thermal stress, trapped-cryogen expansion, handling and flux jumps are not tested. A reviewer estimate (calculation, rough): extrapolating the sheet current of the earlier torque study [C-001] to 11.4-16.4 T gives about 2.5-3.8e5 A/m, so K x B is about 4-6 MPa at small field angle, so the mechanism has the right order of magnitude; it falls at larger angles and ignores transport-current compression. "Proves" (Sec. III C) rests on one edge-copper sample with no before image and with flux jumps reported in the same setup. The coil bumps are regular transverse rows (Fig. 2) while the sample bump is a single irregular one on an etched, unsupported area (Fig. 7); stress states are not compared. Delamination of short samples by screening current is itself well supported (Fig. 6; [C-001]). What stands: electromagnetic stress is the leading candidate, and a bubble-type delamination can be found after such a test. A coil stress calculation compared with bubble positions, and repeated short-sample tests with controls, would resolve it.

#### I-4: Location of the crack within REBCO is shown only where imaged (D-09)

One SEM and one TEM section (sample not identified) and one peeled island support the conclusion. In Fig. 6 the copper-side face is largely bright, and the earlier torque study [C-001] also saw buffer-interface fracture in places. The narrower statement: in the places examined the crack lies mainly within REBCO. Sections from several bubbles would settle how general it is.

## 4. Minor and cosmetic points

- 3.8 MPa is not a detected delamination strength (C-11). Sec. III C says no delamination occurred up to 3.8 MPa and that the sample was degraded by 12 T; Sec. IV defines the strength as the stress just before delamination. The value should be given as "at least 3.8 MPa", assuming the later damage was not a flux jump.
- The edge-copper comparison (C-12) rests on one new sample of each type, while island values alone differ (2.5 and 3.6 MPa); [13] could be read only as an abstract.
- The stress values have no formula, current density, uncertainty or sample count; two island samples are mentioned and one value given (C-02).
- "Both sides show black residual REBCO" does not match the bright central copper-side face in Fig. 6 (C-04).
- "No delamination up to 3.8 MPa" rests only on the absence of a torque drop (C-05); the 12 T degradation is not shown (C-06).
- Bubble collapse on copper removal does not show a vacuum (C-07); the related coil study suggests trapped gas [C-002].
- "3-5 MPa" is wider than what [8] measured: one 3.6 MPa event, two survivals at 5.0 and 7.1 MPa; values from [6] and [7] could not be checked (A-06).
- The >30 T comparison has no stress value or source (A-07); the >10 MPa "most commercial tapes" statement could not be checked, and the abstract of [2] concerns GdBCO (A-03); transport-current and negative-current statements cite presentations (A-04, D-03).
- About 50 % Ic loss has no baseline or criterion (B-04).
- Mitigation by pre-compression is untested (E-01); the new joint design is not shown (E-02).
- Cosmetic: the IEEE template footnote is left in; "delamnation", "surround edge copper"; no scale bars in Figs. 2 and 5-7; [5] is listed as 2024 while the DOI record gives 2025; [8] has no year.

## 6. References

[8] supports 3.6 MPa and screening-current delamination, in part the "3-5 MPa" wording. [9] supports its use. [11] supports the instrument basis. [13] and [2] could be read only as abstracts, which do not settle their use ([13]'s mentions a protective role of edge copper as background, without its results). [1] could not be read; the statement it is cited for (A-02) rests on later works that repeat it. [6], [7] and [12] are presentations that were not obtained.

## 7. Methods

Post-mortem work on module 5 (etching and two cross-sections) is sound for showing delamination there. The torque test is backed by physical inspection, but its numbers lack traces and a stated calculation. There is no coil stress analysis, no control for heating, handling or cryogen effects, and no data statement or plotted measurement.

## 8. What would settle the open questions

1. Screening-current stress calculation for module 5, the end modules and crossover turns, compared with bubble positions and widths.
2. Cross-section of a joint feature, and a desoldering control on an untested joint.
3. TapeStar traces with bubble positions and reference pieces.
4. Torque and temperature traces with the stress formula; several edge-copper and island samples with detected onsets; imaging before and after.
5. Cross-sections from several bubbles.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: degradation in windings and joints | established |
| B-09: degradation caused by delamination | established in part |
| B-13: delamination bubbles in coils and joints | established in part |
| C-09: experiment proves bubbles from EM stress | established in part |
| D-04: short-sample bubble supports the inference | established |
| D-05: coil bubbles caused by EM stress | established in part |
| D-06: similar bubble in similar conditions | established in part |
| D-09: delamination within REBCO, not at the buffer | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Delamination as a design challenge | 1 | Supported | none | High |
| A-02 | Delamination in epoxy-impregnated coils | 1 | Supported | none | Medium |
| A-03 | Anvil-test strength above 10 MPa | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Delamination by transport current | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Delamination by screening current | 1 | Supported | none | High |
| A-06 | Strength as low as 3-5 MPa | 2 | Partially Supported | Minor | Medium |
| A-07 | Comparison with stress above 30 T | 2 | Unsupported | Minor | Medium |
| A-08 | Earlier observation in a coil | 1 | Supported | none | High |
| B-01 | Degradation in windings and joints | 1 | Supported | none | Medium |
| B-02 | Resistive voltage at 620 A | 1 | Supported | none | Medium |
| B-03 | Bubbles matched to TapeStar dropouts | 2 | Cannot Evaluate | Major | High |
| B-04 | About 50 % Ic degradation | 1 | Partially Supported | Minor | Medium |
| B-05 | Residue on both peeled faces | 1 | Supported | none | Medium |
| B-06 | Wrinkled band after copper etch | 1 | Supported | none | Medium |
| B-07 | Crack in SEM cross-section | 1 | Supported | none | Medium |
| B-08 | Crack in TEM cross-section | 1 | Supported | none | High |
| B-09 | Degradation caused by delamination | 2 | Partially Supported | Major | High |
| B-10 | LSC1-2 reached 645 A | 1 | Supported | none | Medium |
| B-11 | Joint resistance and its cause | 2 | Partially Supported | Major | High |
| B-12 | Surface features beside the joint | 1 | Supported | none | Low |
| B-13 | Delamination bubbles in coils and joints | 2 | Partially Supported | Major | High |
| C-01 | Stress largest with field parallel | 1 | Supported | none | High |
| C-02 | Island delamination at 2.5 MPa | 2 | Partially Supported | Minor | Medium |
| C-03 | Lower than the earlier 3.6 MPa | 1 | Supported | none | High |
| C-04 | Fracture mostly within REBCO (island) | 2 | Partially Supported | Minor | Medium |
| C-05 | No delamination up to 3.8 MPa | 1 | Partially Supported | Minor | Medium |
| C-06 | Degradation by 12 T | 1 | Cannot Evaluate | Minor | High |
| C-07 | Collapse indicating vacuum | 2 | Unsupported | Minor | Medium |
| C-08 | Delamination confirmed by cutting | 1 | Supported | none | High |
| C-09 | Torque experiment proves bubbles from EM stress | 2 | Partially Supported | Major | Medium |
| C-10 | Flux jumps hard to separate | 1 | Supported | none | High |
| C-11 | Strengths of 3.8 and 2.5 MPa | 2 | Partially Supported | Minor | Medium |
| C-12 | Edge copper raises strength | 2 | Unsupported | Minor | Medium |
| D-01 | Nominal stress is compressive | 1 | Supported | none | High |
| D-02 | Screening currents give both signs | 1 | Supported | none | High |
| D-03 | Negative current from inductive voltage | 2 | Cannot Evaluate | Minor | High |
| D-04 | Short-sample bubble supports the inference | 2 | Supported | none | Medium |
| D-05 | Coil bubbles were caused by EM stress | 2 | Partially Supported | Major | Medium |
| D-06 | Similar bubble in similar conditions | 2 | Partially Supported | Major | Medium |
| D-07 | Linear stress through the thickness | 1 | Supported | none | High |
| D-08 | Lower stress at an internal crack | 1 | Supported | none | High |
| D-09 | Delamination is within the REBCO layer | 2 | Partially Supported | Major | Medium |
| E-01 | Pre-compression by tension and overband | 2 | Unsupported | Minor | Medium |
| E-02 | Improved joint design | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source (first author) | Access | Status |
|---|---|---|---|
| C-001 | J. Lu et al. | full_text | confirmed |
| C-002 | J. Lu et al. | full_text | confirmed |
| C-003 | J. Lu et al. | full_text | confirmed |
| C-004 | H.S. Shin and A. Gorospe | abstract | confirmed |
| C-005 | R. Pascua et al. | abstract | confirmed |
| C-006 | J. Jaroszynski et al. | full_text | confirmed |
| C-007 | Y. Yan et al. | abstract | confirmed |
| C-008 | T. Takematsu et al. | metadata | unverified |
| C-009 | J. Rogers et al. | none | unverified |
| C-010 | M. Bonura et al. | none | unverified |
| C-011 | C. L. Esparseil et al. | none | unverified |
| C-012 | Y. Yanagisawa et al. | metadata | unverified |
| C-013 | N.J. Long et al. | metadata | unverified |
| C-014 | I. R. Dixon et al. | none | unverified |

## Appendix C: Limits of this review

- No torque, voltage, resistance, Ic or TapeStar data are in the paper.
- Values from figures are read from photographs and micrographs, without scale bars in most.
- [1] was not read; [2] and [13] only as abstracts; [3], [4] not read (record only); [6], [7], [10], [12] not obtained. Preprint versions of [5], [8] and [9] were read, not the published ones.
- No supplementary material exists for this paper.
