# Phase 5: Methods deep-dive

## Topic 1: Optical-tweezer force and energy

**What the paper does.** Stepwise pull of a doublet, F = k dx, average curve, integral to the first minimum over trap displacement, common shape scaled by a linear F_peak law (p. 10, S11).

**What standard practice requires.** Integration to complete separation, separation measured between the cells or corrected for trap compliance, rate dependence checked, numbers of pairs and donors stated; compare the AFM protocol of [C-002].

**Assessment.** Gap. Stiffness calibration before each set is sound, but its value and uncertainty are not given.

**Claims affected.** A-01, A-02, A-03, A-05, A-06.

**What would close it.** Complete pulls with video-measured separation at two rates, and a PBS-only control.

## Topic 2: Confocal structure

**What the paper does.** Density-matched suspensions, 3D instance segmentation, boundary-corrected g(r), first-shell integral, independent mask-contact count, 3% series (pp. 10-11; S11, S12).

**What standard practice requires.** Cell and stack numbers, resolution and segmentation error stated (unverified judgement).

**Assessment.** Sound for dense samples: analytic boundary correction and a second counting route are real strengths. Gap: transfer to 3% suspensions, and the media list does not match the conditions.

**Claims affected.** B-01 to B-07.

**What would close it.** Matched-resolution dilute or banded-sample imaging and a complete media table.

## Topic 3: Continuum model and its prefactor

**What the paper does.** Eq. 1, gradient expansion, closure u = -W g, E_int at phi_gel, interaction divided by phi_bulk (0.03 for onset, 0.624<psi> for spectra), noise at 40 min and numerical diffusion for spectra.

**What standard practice requires.** One prefactor, derived, used for all comparisons; background gradient taken from the experiment (compare the protocol in [C-001]); grid convergence.

**Assessment.** Gap, and the main one. The drive convention, the gradient and the grid all move the predicted onset or spectra. The linear analysis itself is correct.

**Claims affected.** C-02, C-03, C-04, D-01, D-03, D-04, D-08, D-10.

**What would close it.** A derivation of the mobility and drive for a dilute aggregating suspension; measured gradient; sensitivity table of the onset to phi_0, G, phi_gel.

## Topic 4: Band image analysis

**What the paper does.** Optical density, Gaussian detrend, Hann-windowed periodogram, centroid over 1.2-5 mm; 2-5 mm power fraction for classification (p. 11, S7, S13).

**What standard practice requires.** A test of peaks against background, replicate tubes, a null comparison for agreement.

**Assessment.** The robustness table (S2) and frame-to-frame repeat are sound. Gap: one tube per condition; centroid near the window-set value.

**Claims affected.** D-02, D-05, D-06, D-08, D-09.

**What would close it.** Replicate tubes, index-matched imaging, time-resolved profiles.

## Topic 5: Statistics, sample size and exclusions

**What the paper does.** Regression with slope uncertainty and p value; Hct 30% series excluded with a stated reason; four earlier-series conditions flagged and the result checked without them.

**What standard practice requires.** Independent units stated for every point.

**Assessment.** The disclosure of exclusions is sound. Gap: tweezer and dense-confocal sample numbers and donors are not stated.

**Claims affected.** A-01, B-01, D-02.

**What would close it.** A table of donors, pairs, stacks and cells per condition.

## Topic 6: Availability

**What the paper does.** Names GitHub, Zenodo and KU Leuven deposits (p. 12).

**What standard practice requires.** Resolvable identifiers at the time of reading.

**Assessment.** Gap at the review date: the Zenodo DOIs did not resolve [C-007]; KU Leuven deposits are stated to open on publication.

**Claims affected.** E-06.

**What would close it.** Publishing the records.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data at stated places | departs | E-06; Topic 6 |
| P-2 | code available or described | not enough detail to tell | Topic 6 |
| P-3 | uncertainties on headline values | departs | A-06, D-05 |
| P-4 | uncertainty carried into E_int, l | departs | C-04, D-06 |
| P-5 | trap and length calibration | not enough detail to tell | Topic 1 |
| P-6 | no-Percoll control | complies | S12 and IPS 0 tube; none for tweezers (Topic 1) |
| P-7 | alternatives measured | departs | A-03, D-12 |
| P-8 | processing steps described | complies | S11, S13; G not printed (D-03) |
| P-9 | raw data shown | complies | Fig. 3B points |
| P-10 | robustness to choices | departs | D-03, D-08; Table S2 sound |
| P-11 | evidence matches claim size | departs | D-01 |
| P-12 | independent support | departs | E-02 |
| P-13 | abstract matches results | departs | D-10, E-01 |
| P-14 | values against prior work | departs | A-06, E-05 |
| P-15 | samples consistent | departs | B-07 |
| P-16 | derived numbers recompute | complies | A-04, B-05, D-04; E-04 departs |
| P-17 | figures show what text says | complies | Figs. 3, 5; see D-08 |
| P-18 | sample sizes stated | departs | Topic 5 |
| P-19 | effect sizes used | complies | B-05 |
| P-20 | exclusions disclosed | complies | Topic 5 |
| P-21 | scatter fits measurement | complies | Fig. 3 |
| P-22 | full-separation energy | departs | A-06 |
| P-23 | range against depletant size | departs | A-06, E-01 |
| P-24 | model prefactor and gradient | departs | D-01, D-03 |
| P-25 | time-resolved wavelength | departs | D-06 |
| P-26 | independent neighbour count | complies | B-02 |

## Effect on verdicts

No verdict changed.
