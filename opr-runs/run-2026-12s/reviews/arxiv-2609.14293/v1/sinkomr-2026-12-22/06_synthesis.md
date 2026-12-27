# Review of "Cryothermal Measurements of Variable-Emittance Coatings with Lower Phase Transition Temperatures for Space Thermal Control"

| | |
|---|---|
| Paper | arXiv:2609.14293 v1 |
| Notices on the paper | none found on arXiv or in the Crossref record of the journal version (doi:10.1016/j.applthermaleng.2026.134382, not read) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two VO2 Fabry-Perot coatings, undoped and W-doped, their temperature-dependent emittance, and steady-state radiative measurements against an 80 K coldfinger. The emittance switch and the roughly 25 C lowering with W processing are well shown, and the calorimetry does show heat flux rising sharply at the lower temperature for the doped coating. The quantitative calorimetry is weaker than stated. The paper's own Fig. 6 shows the coating data on heating about 15-37% below the model below and through much of the transition, against 5% error bars, although the text calls the agreement good. The Si-wafer validation departs by 10-20% at low temperature. The calibration leaves out exchange between the sample face and its room-temperature surroundings. The enhancement factors (3.5 and 2.5) should therefore be read with tens of per cent uncertainty. The space fluxes are calculations from the measured emittance, not measurements.

**In plain language.** The team made coatings that radiate more heat when they get warm, and showed that adding tungsten makes this happen at a lower temperature. That part is convincing. The measured amounts of heat do not match their calculations as closely as the text says, so the headline numbers are less certain than they look.

## 2. What the paper establishes

- B-01, B-02, B-03: a change of about 0.6 (undoped) and about 0.4 between 30 and 55 C (W-doped) in 4-24 um weighted normal emittance, with the transition about 25 C lower.
- E-05: the cryothermal flux of the doped coating rises at a correspondingly lower temperature. A smooth calibration cannot create this onset.
- F-01, F-02: the space fluxes follow, as predictions, from the fitted emittance (arithmetic checked). They carry no uncertainty, and the calorimetry does not confirm the insulating-phase values.
- A-01 to A-04, C-03, F-03: background, recipe, design calculation and heat-loss magnitude.
- Methods done well: spectra on heating and cooling in 5 C steps; low- and high-emittance calibrators; three static validation samples that agree above about 35 C; plots that show data and model together, which made this check possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Calibration omits stray exchange and is not shown to be geometry independent (D-01)

S(T) and Qpara(T) are obtained by forcing two references onto Eq. 3, which contains only the coldfinger. With F = 0.52-0.60 the sample face also sees other surfaces, which Sec. 5 itself mentions. S changes by a factor of 2.4 from -25 to 100 C (Fig. 5a). Over 0-100 C it changes by about 1.7; the same method at F = 0.85 changed by about 1.26 (C-001). That stray exchange explains the slope is a hypothesis: it assumes surroundings near 295 K and the same sensor in both studies. It would be falsified if S(T) stayed the same at two spacings or with an 80 K shroud.

#### I-2: Model agreement and validation are overstated (D-02, E-02, E-04)

Fig. 6 markers lie below the dashed curves: 88 against about 132 W/m2 at 59 C and 126 against about 200 W/m2 at 67 C (undoped); 134 against about 170 W/m2 at 39 C (doped). Fig. 5c Si points lie 10-20% above the curves below about 25 C. These are heating points; cooling points agree better in the upper transition. Agreement is good in the metallic phase and, for the Si samples, above about 35 C. The words "good agreement" and "undoubtedly verifies" hold only there. In addition, the plotted curves sit about 9% below Eq. 3 as printed (E-06, Minor).

#### I-3: Enhancement factors carry an unquantified uncertainty (E-01, E-03)

313/89 = 3.5 and 241/98 = 2.5 use insulating-phase points that are far below the model; model ratios at the same temperatures are about 2.6 and 2.1. The rise itself is real; the factor is not pinned down.

## 4. Minor and cosmetic points

- B-04: hysteresis of about 7 C (5.5-10 C) is read from Fig. 3a, not about 12 C.
- B-05: the 5% hemispherical reduction is assumed.
- B-06: room-temperature spectra cannot show temperature independence.
- C-01: theta_s/theta_i as defined does not decay exponentially; use (T - Tfinal). C-02: 3 C does not isolate heat loss.
- E-06: Eq. 3 does not reproduce the dashed curves.
- F-01, F-02 (no lowered verdict): the space fluxes need an uncertainty (window, hemispherical factor, fits) and should not be read as confirmed by the cryothermal tests.
- F-04: only part of the sample's view is the 80 K sink.
- Cosmetic, outside the claim list: references [44]-[46] are cited but missing; [15] lacks journal and year; Eq. 2 omits the sample area; the abstract's "up to 3.5 times with transition temperature lowered by 25 C from 1 at.% tungsten doping" can be read as giving 3.5 to the doped coating, whose factor is 2.5.

## 6. References

[42] and [39] were read in full and support their use (the review's own first description of the calibration in [39] was corrected in verification). [41], [18] and [11] support theirs at abstract level. [15]'s vacuum-test statement could not be checked (C-004, unverified). Other DOI records checked match; contents were not read.

## 7. Methods

Emittance measurement is adequate for the size of the switch but has no stated uncertainty and a 4-24 um window. The heat-flux calibration is the main weakness. Validation is informative and shows where the method departs. One specimen per coating, W content not measured, data on request.

## 8. What would settle the open questions

1. (Resolves I-1 to I-3.) Repeat the calibration at two spacings or with an 80 K shroud, and re-derive Fig. 6 with residuals.
2. Deposit steady-state Qin, Vhfs, Ts and F for every run, with the sensor model and the inputs for the dashed curves.
3. An uncertainty budget for eps, F, S and Qpara, carried into the factors and space fluxes.
4. Integrated hemispherical emittance; longer-wavelength reflectance.
5. W content measurement and a repeat mount.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Undoped emittance switch | established |
| B-02: Doped emittance switch | established |
| B-03: Transition lowered by 25 C | established |
| D-01: Calibration of S and Qpara | established in part |
| D-02: Si-wafer validation | established in part |
| E-01: Undoped enhancement 3.5 times | established in part |
| E-03: Doped enhancement 2.5 times | established in part |
| E-05: Lower-temperature switching seen in cryothermal tests | established |
| F-01: Space fluxes, undoped | established (as a model prediction) |
| F-02: Space fluxes, doped | established (as a model prediction) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Prior-work test conditions | 1 | Supported | none | High |
| A-02 | Doping rate | 1 | Supported | none | Medium |
| A-03 | Fabrication recipe | 1 | Supported | none | Medium |
| A-04 | Design gain from AR coating | 1 | Supported | none | Medium |
| B-01 | Undoped emittance switch | 2 | Supported | none | Medium |
| B-02 | Doped emittance switch | 2 | Supported | none | Medium |
| B-03 | Transition lowered by 25 C | 2 | Supported | none | High |
| B-04 | Hysteresis widths | 1 | Partially Supported | Minor | High |
| B-05 | Hemispherical correction | 1 | Partially Supported | Minor | Medium |
| B-06 | Static samples temperature-independent | 1 | Partially Supported | Minor | Medium |
| C-01 | Faster time constant | 2 | Partially Supported | Minor | Medium |
| C-02 | Smaller heat loss | 1 | Unsupported | Minor | Medium |
| C-03 | Heat loss magnitude | 1 | Supported | none | Medium |
| D-01 | Calibration of S and Qpara | 2 | Partially Supported | Major | Medium |
| D-02 | Si-wafer validation | 2 | Partially Supported | Major | High |
| E-01 | Undoped enhancement 3.5 times | 2 | Partially Supported | Major | Medium |
| E-02 | Undoped model agreement | 2 | Contradicted | Major | High |
| E-03 | Doped enhancement 2.5 times | 2 | Partially Supported | Major | Medium |
| E-04 | Doped model agreement | 2 | Contradicted | Major | High |
| E-05 | Lower-temperature switching seen in cryothermal tests | 2 | Supported | none | Medium |
| E-06 | Model curves follow Eq. 3 | 1 | Partially Supported | Minor | Medium |
| F-01 | Space fluxes, undoped | 2 | Supported | none | Medium |
| F-02 | Space fluxes, doped | 2 | Supported | none | Medium |
| F-03 | Novelty of W-doped vacuum tests | 1 | Supported | none | Medium |
| F-04 | Cryostat mimics space | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Wang (arXiv:2509.13794) | full_text | confirmed |
| C-002 | A. M. Morsy et al. (doi:10.1038/s41598-020-70931-0) | full_text | corrected |
| C-003 | N. Boman (doi:10.2514/1.T7183) | abstract | confirmed |
| C-004 | K. Tang et al. (doi:10.1126/science.abf7136) | abstract | unverified |
| C-005 | V. K. Rajan et al. (doi:10.1063/5.0269526) | abstract | confirmed |
| C-006 | K. Sun et al. (doi:10.1002/adom.202201326) | abstract | confirmed |

## Appendix C: Limits of this review

The journal version was not read. Values from figures were read from rendered panels. Raw data are not public. The full text of [15] was not reached; [33], [40], [19] and other background references were not read. The calibration explanation in I-1 is a hypothesis.
