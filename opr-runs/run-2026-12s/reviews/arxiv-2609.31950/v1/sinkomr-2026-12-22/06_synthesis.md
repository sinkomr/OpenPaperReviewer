# Review of "Nanodiamond Sensing of Stray Fields during Domain Reversal"

| | |
|---|---|
| Paper | arXiv:2609.31950v1 (listing gives Nano Lett. 26, 12527, 2026) |
| Notices on the paper | none found (arXiv page and Crossref record; publisher page not reachable) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places 140 nm nanodiamonds on and near a perpendicularly magnetized CoFeB strip and follows their ODMR spectra through magnetization reversal. It establishes that one sensor sees the local field step up and another sees it step down at the switching field, and that a third shows no step visible by eye; the opposite signs are what edge currents predict. It does not establish that simulations explain the data quantitatively: the one distance matched to the data is fitted, the sensor positions are not measured independently, no field value carries an uncertainty, and the paper's own simulation predicts a step of about 0.33 mT at the strip centre, where the change is called negligible. The main reason is that magnitudes are never tested against an independent prediction.

**In plain language.** Tiny diamonds were used as local magnet sensors next to a thin magnetic strip. They clearly register the strip flipping its magnetization, in opposite directions at different places. The stronger statements, that the sizes of these signals are explained quantitatively and that the method resolves very fine detail, are not yet shown.

## 2. What the paper establishes

- A-01, B-01, B-05: drop-cast nanodiamonds register reversal-induced field steps, seen in both sweep directions, of opposite sign for ND1 and ND2.
- A-02: a square MOKE loop with a coercive field near 21 mT.
- A-03, A-06: the fit has five free parameters after calibration; ND3 is far enough from the strip to serve as field reference.
- B-04: the ND1 step is about 0.6 mT (a direct estimate from Fig. 2d gives 0.66 +/- 0.15 mT).
- C-02, C-04: the sign structure of the edge field (opposite inside and outside) follows from magnetostatics.
- D-06, D-07, D-09: the statements on prior NV work, widefield resolution and domain-wall typing hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quantitative agreement with simulation is not tested (C-06, C-08, C-09)

The ND1 distance (740 nm) is chosen so that the simulation matches the measured step; ND2 is described only as "> 1 mT ... could be explained" by about 300 nm; ND5 has no number (p. 8, Fig. 4c). With the stated Ms and a 1 nm film, the thin-film edge formula [C-001] puts a 0.6 mT step at 1.1 um (1.47 um for 1.2 nm), and the plotted simulation is about 0.8 of that formula. Comparable CoFeB films measured Ms t of 0.90-0.93 mA for 1 nm [C-001, C-002], which would give about 0.7 um (0.89 um if scaled to 1.2 nm). These stacks differ from the paper's, so this measures sensitivity rather than error. The simulation curve itself does give 0.6 mT near 740 nm; what is missing is an independent test of it. Resolution: measured positions, measured Ms t, the simulation input, and fitted steps with errors.

#### I-2: The centre is not shown to be field-free (B-06, C-03)

Fig. 4c gives Bz of about 0.167 mT at the centre, reversing sign, so a 0.33 mT step, more than half the ND1 step (ND5 is drawn about 1.7 um from an edge, where the curve implies about 0.38 mT). This is small beside the near-edge step, but no bound on the ND5 step is quoted. A ridge fit of the Fig. 3c,d pixels suggests a step of about +0.2 mT (-6.8 +/- 1.0 and -4.9 +/- 1.1 MHz at 22.25 mT, near ND2's switching field; close to zero at 22.9 mT). This is an indication from rendered figures, not a detection. Resolution: fit the raw ND5 spectra and state the value or bound.

#### I-3: Positions behind the three responses are not measured (B-08)

In Fig. 2a ND1 and ND2 both lie on the drawn outline to within a pixel, so "at the edge" and "just outside" rest on the signal sign. One sensor stands for each response. Resolution: AFM or SEM positions and more sensors.

#### I-4: Robustness of the fit is not shown in the available material (A-04)

No fitted spectrum, residual, uncertainty or test is in the main text; the SI was not obtained. Resolution: overlays with errors.

#### I-5: Spatial resolution and the breadth of the method claim (D-01, D-03)

No sub-diffraction feature is resolved: sensors are several um apart and located optically. One device, one loop per direction and no uncertainties support "quantitative" and "transferable" only in part. Resolution: AFM-placed sensors closer than the optical limit, and a known-geometry benchmark.

## 4. Minor and cosmetic points

- B-02: 22.9 +/- 0.3 mT and 21.0 +/- 0.4 mT differ by 1.9 mT (about 3.8 combined sigma) but are called in agreement.
- B-03: the plotted resonance moves down at ND1, not up (and up at ND2); "frequency" should read "field" or "splitting", in the abstract too.
- C-01: Eq. (2) Bz numerator should be the distance from the edge.
- A-05: sensitivity of 20 uT/sqrt(Hz) is not derived.
- C-05: Ms is unsourced and anisotropy unstated.
- C-07: the ND2 step is given only as a bound, as a "frequency jump" in mT.
- B-07, D-05: ref. 26 reports edge-versus-bulk differences in FMR; ref. 17 also detected nucleation by an ND resonance step in a field sweep.
- D-02: resolution approaching scanning-probe NV with tens-of-nm nanodiamonds is a prospect; none is used.
- D-04: refs. 40 and 41 use diamond nanobeams, not nanodiamonds.
- D-08: the device-level outlook is not tested.
- B-09 (cosmetic): Fig. 3 sweep labels are opposite to the field axes.
- Methods: CoFeB thickness is 1 nm in Fig. 1 and 1.2 nm in Methods (05_methods, Topic 4).

## 6. References

Ref. 5 supports its use. Refs. 27, 25, 17, 26 and 11 support theirs in part. Refs. 40 and 41 do not support being listed as nanodiamond studies. Other references were checked at most for record or not at all.

## 7. Methods

Sound: both sweep directions, an off-strip reference sensor, a physically grounded fit model and a correct sign structure. Gaps: no uncertainties, null result without bound, simulation inputs incomplete, positions not measured, one device, no data statement.

## 8. What would settle the open questions

1. AFM/SEM positions of the measured NDs (smallest set for the Major findings, with item 2).
2. Fitted field steps with uncertainties for ND1, ND2 and ND5 from raw spectra.
3. Measured Ms t and the OOMMF input file, then a prediction at the measured positions.
4. Finer field steps and repeated loops near Hc.
5. Same-spot MOKE at matching sweep rate and laser power.
## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: NDs sense reversal stray fields | established |
| A-04: robust constrained fit | cannot be evaluated (SI not obtained) |
| B-06: negligible change at centre | established in part |
| B-08: three position-dependent responses | established in part |
| C-08: quantitatively explained by simulations | established in part |
| C-09: independent validation | established in part |
| D-01: beyond the diffraction limit | established in part |
| D-03: simple, transferable, quantitative | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ND sensors see reversal fields | 1 | Supported | none | High |
| A-02 | MOKE coercive field | 1 | Supported | none | High |
| A-03 | Parameter count of the fit | 1 | Supported | none | High |
| A-04 | Robustness of the constrained fit | 2 | Cannot Evaluate | Major | High |
| A-05 | Sensitivity value | 2 | Unsupported | Minor | High |
| A-06 | ND3 as field reference | 1 | Supported | none | Medium |
| B-01 | ND1 jump | 1 | Supported | none | High |
| B-02 | ND and MOKE coercive fields | 1 | Contradicted | Minor | High |
| B-03 | Direction of the ND1 step | 1 | Contradicted | Minor | High |
| B-04 | ND1 field step | 2 | Supported | none | Medium |
| B-05 | ND2 field step is negative | 2 | Supported | none | High |
| B-06 | No change near the centre | 2 | Partially Supported | Major | Medium |
| B-07 | Novelty relative to FMR work | 2 | Partially Supported | Minor | Medium |
| B-08 | Three responses tied to position | 2 | Partially Supported | Major | Medium |
| B-09 | Sweep labels of Fig. 3 | 1 | Contradicted | Cosmetic | High |
| C-01 | Edge-field formula | 1 | Contradicted | Minor | High |
| C-02 | Positions of extrema | 1 | Supported | none | High |
| C-03 | Centre field vanishes | 2 | Partially Supported | Major | High |
| C-04 | Sign of the step across the edge | 1 | Supported | none | High |
| C-05 | Simulation parameters | 2 | Unsupported | Minor | Medium |
| C-06 | Inferred ND1 distance | 2 | Partially Supported | Major | Medium |
| C-07 | Inferred ND2 distance | 2 | Partially Supported | Minor | Medium |
| C-08 | Quantitative explanation | 2 | Partially Supported | Major | High |
| C-09 | Independent validation | 2 | Partially Supported | Major | High |
| D-01 | Beyond the diffraction limit | 2 | Partially Supported | Major | Medium |
| D-02 | Resolution comparable to scanning NV | 2 | Unsupported | Minor | Medium |
| D-03 | Simple, transferable, quantitative | 2 | Partially Supported | Major | Medium |
| D-04 | Attribution of ND studies | 1 | Contradicted | Minor | High |
| D-05 | Prior ND work | 2 | Partially Supported | Minor | High |
| D-06 | Prior NV work mostly static | 1 | Supported | none | Medium |
| D-07 | Widefield resolution | 1 | Supported | none | High |
| D-08 | Device-level outlook | 2 | Unsupported | Minor | Medium |
| D-09 | Domain-wall type by scanning NV | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hingant et al. (2015) | full_text | confirmed |
| C-002 | Tetienne et al. (2015) | full_text | confirmed |
| C-003 | Rable (2023) | full_text | confirmed |
| C-004 | Rable et al. (2022) | full_text | confirmed |
| C-005 | Du et al. (2017) | full_text | confirmed |
| C-006 | Lee-Wong et al. (2020) | full_text | confirmed |
| C-007 | Ho et al. (2026) | full_text | confirmed |
| C-008 | Broadway et al. (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supporting Information was not obtained (publisher HTTP 403; no arXiv ancillary files), so ND3, ND4, the fit details and extended simulations were not reviewed.
- Raw data are not available; ridge positions were read from rendered figures. An automated fit of ND1 maps was too noisy and was not used.
- Outside sources were read as arXiv versions, not the journal versions. Refs. 17, 26, 27, 25, 40, 41 and the main article of ref. 5 were read in full; ref. 11 only in its abstract and located passages. Ref. 5's supplement was read in part. Background references were not checked.
- The journal version was not compared with the arXiv v1.
