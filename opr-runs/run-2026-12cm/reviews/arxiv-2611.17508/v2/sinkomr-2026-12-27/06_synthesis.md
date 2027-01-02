# Review of "In-plane diffusion, spurious drift and a physics-structured gap predictor for a free colloidal pair"

| | |
|---|---|
| Paper | arXiv:2611.17508v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the free relative motion of two 1.95 µm polystyrene spheres released from optical tweezers at five bath set points, builds a Fokker-Planck forecast of the gap from measured diffusivities, and asks whether the stochastic convention α can be extracted. Its central negative result holds: over one release the α-dependent shift of about 100 nm is far smaller than the spread of about 1 µm, and the data as analysed do not resolve α. The narrower points that need work are the attribution of a diffusivity deficit (from 1.35-fold at 2 °C to 3.7-fold at 40 °C) to "the measurement" while the sample environment is untested, a width match shown at one temperature on a centroid record whose slow motion did not match the images at 23 °C, an untested planar description, and a residual drift read as spurious drift without excluding bias. No finding is Critical.

**In plain language.** Two tiny beads were released in liquid and filmed for about a second. The spread of their separation can be forecast roughly; the small extra push that theory is about cannot yet be measured. The beads also seem to move more slowly than water should allow, and why is not yet known.

## 2. What the paper establishes

- The two-dimensional equation for the gap and its convention-dependent drift are correct for coplanar, force-free spheres (A-01), and the diffusivity estimator is the established noise-cancelling one (A-05).
- Centroid-based diffusivities are nearly the same in all five baths, far below water at the higher set points (B-01), with D⊥ above D∥ (B-02) and D∥ rising with gap (B-06); retracking at 23 °C gives similar pair values (B-05).
- On retracked images a single sphere already shows low diffusivity on both axes at 23 °C, so the pair is not the cause of the deficit (C-01, C-02). One laboratory axis matches water, as the paper reports.
- A predictor was built and scored on held-out releases (D-01); knowing α does not measurably improve its forecast at 12 °C (D-04), and first passage cannot resolve α (D-08).
- The conventions are not separated (E-01), drift is not significant at 2 and 40 °C (E-03), R² is low (E-04), α is undetermined (E-09), and width against α separates as expected (G-01).
- The defocus ring is shown not to be an axial coordinate, with a measured neighbour-induced distortion (F-02, F-04). The paper states several of its own limits and reports the disagreement between its two records.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cause of the diffusivity deficit is not located (C-03, C-05)

The abstract says the missing scale originates in the measurement. The isolated sphere excludes the pair, not the surroundings: height above a wall, medium, viscosity and in-cell temperature are not reported or not measured, and wall coupling acts on pair diffusion over long distances [C-011]. The text rejects a pixel rescaling using the laboratory values, but the retracked values (0.111, 0.138) are both brought near water by one factor of 1.92 (0.213±0.023, 0.265±0.019), equivalent to 68 nm instead of the nominal 49 nm per pixel (calculation; a hypothesis to test, not a finding that the scale is wrong). The temperature dependence in Table 1 argues against one scale only if the set points are the fluid temperatures, which the paper says were not established. A stage micrometer, in-cell thermometry and runs at measured heights would decide.

#### I-2: The width match rests on an unvalidated slow baseline (D-02, E-07)

Widths are compared at 12 °C only, with model/data from −9 % (10 ms) to +17 % (400 ms), on laboratory centroids. At 23 °C the raw gap from those files and from the videos has a median correlation of −0.06 (S6). Agreement of 0.965 was obtained after removing a 69 ms moving average, so it does not reach down to "sub-hertz". Two trackers of the same Brownian pair should share slow motion of hundreds of nanometres over a second; why they do not is unexplained (a tracker fault or mispaired records are hypotheses). The paper reports the mismatch and applies it to drift and α, not to the widths. Overlaying both traces for the 117 shared releases and tracking synthetic images would settle it.

#### I-3: The residual drift is not shown to be the spurious drift (E-05)

C − D⊥/ρ is called the spurious drift although forces, noise in the binning gap and the removal of fused releases are not excluded or quantified; noise biases drift inference unless handled [C-012]. The paper mentions forces (salt is proposed) but not the other two. An estimate with an assumed 20 nm gap noise gives about +90 nm/s at h = 100 nm and about −46 nm/s averaged over 100-900 nm, comparable in size to the quoted drifts (speculation: it rests on an assumed gap distribution and scales as noise squared). A negative average would lower α, and could also hide a drift where the result is zero (E-03). A force-free synthetic test through the whole pipeline at α = 1 would show the bias.

#### I-4: Planarity was not tested (F-01)

The Discussion says the planar description was tested. The main test was whether the ring radius can serve as height. S7 adds that the two ring radii differ too little to explain overlap by height, using the same uncalibrated cue. Projected gaps reach about −400 nm (Fig. 3) and the solver extends to −550 nm (S5). A gap of −200 nm needs a height difference of at least 0.86 µm unless the scale or tracking is wrong, and free diffusion over 0.9 s gives an axial spread of order 0.5 µm. The planar restriction itself is stated. 3D tracking or a projected 3D simulation would test it.

## 4. Minor and cosmetic points

- A-02, A-04: removal of the start-up transient and its decay for the drift are asserted, not shown.
- A-03: Fig. S1 has a maximum near 8 ms, not a flat plateau; the cited rule chose separate lags for drift.
- A-06: ref. [10] kept its traps on; it does not support the blinking statement [C-006].
- B-03, B-04: "the same way in all five baths" holds above about 300 nm; no unscaled theory comparison.
- C-04: agreement of two reductions of Dx is not an independent calibration.
- E-06: α errors are statistical only. At face value they exclude the thermodynamic α = 1 (4.4 standard errors at 12 °C; a weighted combination made by this review gives 0.22±0.06), which the paper does not discuss. It does leave α undetermined and lists systematic doubts, so this is read as evidence for unquantified systematics, not against α = 1.
- E-08: "unlike D" holds for the 23 °C pair; the isolated-sphere Dy differs by 1.75 between records, as the paper reports.
- D-03: the overestimate reaches 17 % for α = 1. D-05: no run without the calibrated field. D-06: α also changes the width by 5 %. D-09: synthetic recovery is a sign check. D-10: network and scaled field differ by up to a factor of two inside the fit window.
- E-02: the 40 °C mean moves about 130 nm. F-03: the factor 18 applies from 1.7 ms, not 3 ms (about 11).
- G-07: rests on a conference abstract that was not available. G-04 (cosmetic): the analogy with variational principles has no testable content.
- "Single-sphere diffusivity inside the pair" is not defined; 608 releases in Fig. S2 against 607 elsewhere.

## 6. References

Refs. [2]-[5] support their use (preprints read); [6], [8], [9], [16] on abstracts; [11] supports in part and carries a correction whose content was not read; [10] does not support the blinking statement. Uncited and relevant: pair diffusion near a wall with blinking tweezers [C-011].

## 7. Methods

Sound: release-wise train/test split, resampling over releases, noise-cancelling D estimator, open report of the image overlap and record mismatch. Gaps: length and temperature calibration, sample geometry and medium, tracker validation, projection, drift systematics, data only on request. The field fit uses two different forms with R² of 0.18-0.42.

## 8. What would settle the open questions

1. Overlay file and video gap traces and track synthetic images (I-2).
2. Stage micrometer, in-cell thermometry, measured height above the wall, stated medium (I-1).
3. Full-pipeline synthetic test at α = 1 with noise, exclusions and 3D motion (I-3, I-4).
4. Widths with error bars at all temperatures, against a constant-D baseline.

No finding is Critical; items 1-3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: diffusivity flat while water rises | established |
| C-01: isolated sphere shows same deficit | established (on retracked images, 23 °C) |
| C-02: deficit not from the pair | established |
| C-03: deficit originates in the measurement | established in part |
| D-01: predictor built and scored | established |
| D-02: width recovered to 800 ms | established in part |
| E-01: conventions not separated | established |
| E-03: drift zero at both ends | established |
| E-04: R² ≤ 0.22 | established |
| G-01: width forecastable, α ensemble | established |
| G-02: baseline and required measurements | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Radial equation of motion | 1 | Supported |  | High |
| A-02 | Cut of the first 60 frames | 1 | Unsupported | Minor | Medium |
| A-03 | Choice of sampling interval | 1 | Partially Supported | Minor | High |
| A-04 | Lag used for the drift | 2 | Unsupported | Minor | Medium |
| A-05 | Covariance estimator targets | 1 | Supported |  | Medium |
| A-06 | Citation for blinking tweezers | 1 | Contradicted | Minor | High |
| B-01 | Flat diffusivity across temperature | 2 | Supported |  | Medium |
| B-02 | Ordering of the two components | 1 | Supported |  | High |
| B-03 | Same D∥(h) in all baths | 1 | Partially Supported | Minor | High |
| B-04 | Ratios read as hydrodynamic hindrance | 2 | Partially Supported | Minor | Medium |
| B-05 | Retracked pair diffusivities | 1 | Supported |  | High |
| B-06 | Pair as source of position dependence | 1 | Supported |  | Medium |
| C-01 | Isolated sphere shows the deficit | 2 | Supported |  | Medium |
| C-02 | Deficit not from the pair | 1 | Supported |  | High |
| C-03 | Deficit attributed to the measurement | 2 | Partially Supported | Major | High |
| C-04 | Horizontal value as the calibration | 2 | Partially Supported | Minor | Medium |
| C-05 | Pixel rescaling dismissed | 2 | Partially Supported | Major | High |
| D-01 | Predictor built and scored held-out | 1 | Supported |  | High |
| D-02 | Width recovered to 800 ms | 2 | Partially Supported | Major | High |
| D-03 | Size of the overestimate | 1 | Partially Supported | Minor | High |
| D-04 | α adds nothing to the forecast | 2 | Supported |  | Medium |
| D-05 | Need for the calibrated field | 2 | Unsupported | Minor | Medium |
| D-06 | α moves only the mean | 1 | Partially Supported | Minor | High |
| D-07 | Small skill at 23 °C | 1 | Supported |  | Medium |
| D-08 | First passage cannot resolve α | 2 | Supported |  | Medium |
| D-09 | Synthetic recovery of α | 2 | Partially Supported | Minor | Medium |
| D-10 | Network against scaled field | 1 | Partially Supported | Minor | High |
| E-01 | Conventions not separated | 1 | Supported |  | High |
| E-02 | Small mean motion | 1 | Partially Supported | Minor | High |
| E-03 | Zero drift at 2 and 40 °C | 2 | Supported |  | Medium |
| E-04 | Low R² of the regression | 1 | Supported |  | High |
| E-05 | Residual drift taken as spurious | 2 | Partially Supported | Major | Medium |
| E-06 | Effective α values | 2 | Partially Supported | Minor | High |
| E-07 | Disagreement of file and video gaps | 2 | Partially Supported | Major | High |
| E-08 | D said to be independent of centroid | 2 | Partially Supported | Minor | High |
| E-09 | α left undetermined | 1 | Supported |  | High |
| F-01 | Test of the planar description | 2 | Unsupported | Major | High |
| F-02 | Ring radius rejected as height | 1 | Supported |  | High |
| F-03 | Fall of the ring-radius diffusivity | 1 | Contradicted | Minor | High |
| F-04 | Ring distortion by the neighbour | 1 | Supported |  | Medium |
| G-01 | Width forecastable, α an ensemble quantity | 2 | Supported |  | Medium |
| G-02 | Baseline and required measurements | 1 | Supported |  | Medium |
| G-03 | Thermal leak as possibility | 1 | Supported |  | High |
| G-04 | Analogy with variational principles | 2 | Unsupported | Cosmetic | Medium |
| G-05 | Prior wall demonstration | 1 | Supported |  | High |
| G-06 | Small-mass limit | 1 | Supported |  | High |
| G-07 | Temperature as a lever | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lau et al. (2007) | full_text | confirmed |
| C-002 | Volpe et al. (2010) | full_text | confirmed |
| C-003 | Brettschneider et al. (2011) | full_text | confirmed |
| C-004 | Hottovy et al. (2012) | full_text | confirmed |
| C-005 | Magazzù et al. (2019) | full_text | confirmed |
| C-006 | Paladugu et al. (2016) | full_text | confirmed |
| C-007 | Crocker et al. (1997) | abstract | confirmed |
| C-008 | Batchelor et al. (1976) | abstract | confirmed |
| C-009 | Clark et al. (1987) | abstract | confirmed |
| C-010 | Vestergaard et al. (2014) | abstract | confirmed |
| C-011 | Dufresne et al. (2000) | full_text | confirmed |
| C-012 | Frishman et al. (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, videos or code were available; nothing was reanalysed.
- [6], [8], [9], [16] were read as abstracts; [2]-[5], [11] and the wall study as preprints. The correction to [11] was not read.
- [12] (conference abstract) and [17] were not opened. [1], [7], [13]-[15], [18] had their records checked only; [12] and [17] were not checked at all.
- The abstract-only sources' quotations are as recorded in Phase 4; Phase 7 confirmed their records but did not reopen the abstracts.
- The wall-drag series used in C-03 is recalled, not checked against a source; no severity rests on it.
- Values read from figures carry the stated reading errors. The noise-bias estimate uses an assumed noise amplitude.
