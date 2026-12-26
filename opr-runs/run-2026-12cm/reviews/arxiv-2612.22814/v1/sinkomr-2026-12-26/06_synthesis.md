# Review of "Spatially multiplexed atom interferometry for mapping structured forces and fields"

| | |
|---|---|
| Paper | arXiv:2612.22814, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper runs three or five 87Rb condensate interferometers side by side over 2 mm under shared standing-wave pulses, fits one common phase per shot and one phase per site, and reads the spatial phase profile. The central demonstrations hold: shared noise cancels, the magnetically induced phase slope follows the square of the applied gradient with the expected size, and a waveguide keeps a measurable mutual phase among three sites at 150 ms. Two results are weaker than a reader might take them. The gain from five sites reproduces for one 28-shot record but its size is not shown to be general, and the five-site output image suggests that neighbouring outputs may overlap. The curvature measurements agree with the coil model but agree equally with no change.

**In plain language.** The authors use several tiny clouds of ultracold atoms in a row to see how a force varies from place to place. The basic idea works in their data. The finer measurement of how the force "bends" is still too noisy to confirm the calculation, and the benefit of using five clouds instead of three rests on a single short run.

## 2. What the paper establishes

- Multi-site operation with shared pulses and cancellation of common phase noise (A-01, A-02, A-03, A-05), over 1838 shots, with a midpoint departure of −21.7 ± 3.2 mrad (B-01, B-02, B-03, F-02). Its physical source is not identified.
- A magnetic response: slope ∝ β², 0.90 of a uniform-gradient estimate, steepening with drive (C-01, C-02, C-03, C-04, C-05, C-08); curvature points consistent with the model (C-06). α is correct (A-07).
- The five-site values as printed (D-02, D-03), the mechanism of a gain (D-04), and transfer of the slope calibration to about 7 % (D-06).
- Guided interrogation at 2T = 150 ms with shared phase across sites (E-01, E-02, E-03, E-04). A test made for this review on the plotted points, shuffling shots between sites, rejects independent phases (p ≈ 0.002).
- Citations checked for the waveguide and curvature precedents (F-03, F-04).

Methods done well: whole-shot resampling that keeps site correlations; a calibration that fits the array position to the slopes only and leaves curvature as a held-out comparison; and figures whose plotted points allow the fits to be reproduced.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The five-site gain rests on one record and an undescribed detection (D-01, A-04)

Fig. 4d gives 90 → 43 mrad for one 28-shot record at 18.36 G/cm. Refitting the plotted points gives 90 → 42 mrad (robust width), so the number is right for that record. It is one of four drive settings; the comparison of all four is in Supplementary Information that was not supplied. The paper says that the gain depends on operating conditions (p. 7), and the discussion that it will depend on atom number, contrast and phase sharing at larger site counts (p. 9); the abstract states it without condition. A Monte Carlo for this review, using the paper's likelihood, gives a ratio of true spreads of 1.3 to 2.3 depending on the common phases sampled, so a ratio of 2 is not unusual, though single records scatter widely around it. The sites-1,3,5 fit of the same shots has two nearly equally likely midpoint departures, about +50 and 0 mrad, against +77 mrad from five sites; both agree within the three-site width, and the paper prints neither.

Separately, five sites with three momentum classes should give 15 outputs, while the recombined image of Fig. 4a shows about 11 peaks, and in the split image neighbouring arms are about one cloud width apart. This is an inference from one downsampled figure image and could also reflect nearly empty classes. The paper does not give the flight time or the regions of interest. If neighbouring clouds are shared, per-site populations mix sites whose phases differ by about 1.25 rad.

**To resolve:** show the averaged image with regions and a cross-talk bound; show the paired comparison for every setting and for repeated records.

#### I-2: The curvature comparison does not discriminate the model from no change (C-07)

In Fig. 3d the change from 1.44 to 4.32 G/cm is 0.150 ± 0.089 rad/mm² against 0.121 predicted. It is also 1.7σ from zero, and the other points are within 0.8σ of zero. The data are consistent with the model but do not test it in the sense of being able to reject the obvious alternative.

**To resolve:** errors 3 to 4 times smaller, or a source geometry with more curvature.

## 4. Minor and cosmetic points

- A joint fit of three simultaneous interferometers was used by Rosi et al. [C-001]; the estimator here extends it in likelihood form (A-06).
- The coil model behind Fig. 3d cannot be checked (parameters not supplied), and its curvature change rises linearly with β where a field proportional to β gives β² (C-09). An undisclosed bias or unequal coil currents would explain it.
- The dependence of the five-site gain on conditions cannot be evaluated (D-05).
- The outlook on localized forces is not tested: no localized source, the two extensions are not combined, and at 150 ms the arms separate by 1.77 mm, more than the site spacing (F-01).
- No source data accompany the arXiv version (F-05).
- The 1.7 µGal projection is correct arithmetic under its stated condition; scaling the guided record to the same shot number gives about 8 µGal (E-05).
- β is not stated for the Fig. 2 or Fig. 5 records; x_c has no uncertainty.

## 6. References

The record lookup matched 44 entries (ref. 39 has no DOI); two background references carry published corrections (refs. 4 and 38). Refs. 7, 19, 20, 21, 26, 27, 30 and 34 support their use, most read as preprints or abstracts [C-001 to C-007, C-009]. Ref. 29 [C-010] and ref. 39 [C-008] were not opened; no verdict rests on them.

## 7. Methods

Joint extraction is sound and reproducible from the plotted points, although the three-of-five subset has two nearly equal solutions. Short records need repeat or cross-setting comparisons. The magnetic slope calibration is sound in scaling and size; its curvature prediction lacks published inputs. Detection is shown to resolve three sites, not five. The guided record shows readout; it has no reference measurement or visibility figure. Data and Supplementary Information are absent.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1 to 3.

1. Averaged five-site image with regions of interest, flight time and cross-talk bound.
2. Three- against five-site comparison over all four settings and several records, with both subset values.
3. Longer three-site records at the two ends of the β scan.
4. Coil dimensions, currents and any bias field.
5. A localized source mapped with and without the guide, with source-off references.
6. Posting of source data and Supplementary Information.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: multiplexed BEC interferometry demonstrated | established |
| A-02: common-phase cancellation | established |
| C-01: spatially varying magnetic force probed | established |
| C-02: joint fit gives slope and curvature estimate | established |
| D-01: two added sites improve the curvature fit | established in part |
| E-01: guided 150 ms with spatial readout | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SMAI demonstrated | 2 | Supported | — | High |
| A-02 | Common noise cancels | 1 | Supported | — | High |
| A-03 | Three-site outputs resolved | 1 | Supported | — | High |
| A-04 | Five-site populations independent | 1 | Cannot Evaluate | Major | Low |
| A-05 | One phase per site closes | 1 | Supported | — | High |
| A-06 | Extends differential estimation | 1 | Partially Supported | Minor | Medium |
| A-07 | Zeeman coefficient | 1 | Supported | — | High |
| B-01 | D = −21.7 mrad | 2 | Supported | — | Medium |
| B-02 | µGal equivalents | 1 | Supported | — | High |
| B-03 | Averaging down | 1 | Supported | — | High |
| C-01 | Magnetic force probed | 2 | Supported | — | High |
| C-02 | Slope and curvature from joint fit | 1 | Supported | — | High |
| C-03 | Steeper with gradient | 1 | Supported | — | High |
| C-04 | x_c fit | 1 | Supported | — | Medium |
| C-05 | Gradient precision | 1 | Supported | — | Medium |
| C-06 | Curvature agrees with model | 2 | Supported | — | High |
| C-07 | Comparison tests prediction | 2 | Partially Supported | Major | High |
| C-08 | Separation from fixed offsets | 1 | Supported | — | Medium |
| C-09 | One coil model | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Five sites improve precision | 2 | Partially Supported | Major | Medium |
| D-02 | 90 to 43 mrad | 2 | Supported | — | Medium |
| D-03 | 77 mrad, −0.15 rad/mm² | 2 | Supported | — | High |
| D-04 | Mechanism of gain | 1 | Supported | — | Medium |
| D-05 | Gain depends on conditions | 1 | Cannot Evaluate | Minor | High |
| D-06 | Calibration transfers | 1 | Supported | — | Medium |
| E-01 | Guided 150 ms readout | 2 | Supported | — | High |
| E-02 | 0.606 rad contrast | 2 | Supported | — | High |
| E-03 | 66 µGal | 1 | Supported | — | High |
| E-04 | 1.77 mm separation | 1 | Supported | — | High |
| E-05 | 1.7 µGal projection | 1 | Supported | — | High |
| F-01 | Route to localized forces | 2 | Partially Supported | Minor | Medium |
| F-02 | Bend recovered | 1 | Supported | — | High |
| F-03 | Waveguide extended to three sites | 1 | Supported | — | High |
| F-04 | Rosi experiment | 1 | Supported | — | High |
| F-05 | Source data provided | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rosi et al. 2015 | full_text | confirmed |
| C-002 | Stolzenberg et al. 2025 | abstract | confirmed |
| C-003 | Petrucciani et al. 2026 | abstract | confirmed |
| C-004 | McDonald et al. 2013 | full_text | confirmed |
| C-005 | Wang et al. 2005 | abstract | confirmed |
| C-006 | Stockton et al. 2007 | abstract | confirmed |
| C-007 | Panda et al. 2024 | abstract | confirmed |
| C-008 | Steck, Rubidium 87 data | none | unverified |
| C-009 | Foster et al. 2002 | abstract | confirmed |
| C-010 | Ridley and Rodgers 2024 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information and source data were not available.
- Refits used points extracted from Figs. 4b and 5b; they are not the raw data, and axis calibration was taken from tick marks. Raw images were not available; the detection finding rests on one embedded raster.
- The Monte Carlo used fringe parameters and noise fitted to the plotted points, a Gaussian noise model and no cross-talk between sites.
- The extraction and refit scripts are not part of this folder.
- Most sources were read as preprints or abstracts; refs. 29, 35 and 39 were not opened.
- The listing abstract was not compared character by character.
