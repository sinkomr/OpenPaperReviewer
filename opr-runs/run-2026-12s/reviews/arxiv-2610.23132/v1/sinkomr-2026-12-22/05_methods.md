# Phase 5: Methods deep-dive

## Topic 1: Laser exposure and dose

**What the paper does.** 400 nm, 100 fs, 1 kHz, 120 µm spot, 1.2 and 5 mJ/cm2, line scans and a raster (pp. 3, 5).

**What standard practice requires.** Scan speed, overlap or pulses per site and beam-size definition; a fluence series where graded control is claimed [C-003].

**Assessment.** Gap. Cumulative dose cannot be reconstructed, and the raster piece and the tracks may not be equivalent (out-of-plane Hc about 47 against 36 mT). For orientation only, a calculation with assumed 40 % absorption and volumetric heat capacity 3×10^6 J/(m3 K) over the 14.6 nm metal stack gives a single-pulse rise of roughly 450 K at 5 mJ/cm2 and 110 K at 1.2 mJ/cm2; it neglects heat flow and accumulation and scales linearly with the assumed absorption.

**Claims affected.** A-03, D-04, D-07, F-01.

**What would close it.** Full exposure parameters and a fluence series.

## Topic 2: Kerr imaging, coercivity maps and domain size

**What the paper does.** Pixel loops over 2×2 bins; map on an 18–38 mT scale; chord length along Y against X.

**What standard practice requires.** Stated fit, binning, clipping, demagnetization protocol and uncertainty [C-008, unverified].

**Assessment.** Sound for the contrast between tracks and matrix, which agrees between image, map and loops. Gaps: the colour scale saturates in the bright spots; matrix between tracks reads 28–29 mT; domain cross-section and AC protocol are not defined.

**Claims affected.** C-02, D-02, D-06.

**What would close it.** Unclipped map, histogram of Hc in tracks, isolated-track test.

## Topic 3: MFM

**What the paper does.** Low-moment probes; lift 80 nm in exposed and 100 nm in pristine areas.

**What standard practice requires.** Comparable imaging conditions when signal distributions are compared (unverified judgement; signal falls and broadens with lift height).

**Assessment.** Gap: Fig. 1f compares histograms taken at different lift heights, so their widths are not comparable. The sign of the asymmetry between the two helicities, both at 80 nm if "laser exposed regions" covers them, is unaffected.

**Claims affected.** B-03, B-04.

**What would close it.** All three histograms at 100 nm, with area fractions quoted.

## Topic 4: Hard-axis magnetometry and derived quantities

**What the paper does.** In-plane VSM, tangent extrapolation to saturation, Keff = ½ Ms µ0Hk, α_eff = Hc/Hk.

**What standard practice requires.** Stated volume, background subtraction, fit window and uncertainty [C-008, unverified].

**Assessment.** The rise in PMA is robust. Numerical values are less so: Js is assumed, the after-exposure tangent gives 0.85 T on the plot, and α_eff mixes a local and a global measurement.

**Claims affected.** E-05, E-07, E-09.

**What would close it.** Area-method Keff, stated thickness, all ratios from one piece.

## Topic 5: Structure and mechanism

**What the paper does.** Infers annealing and relaxation from magnetic changes alone.

**What standard practice requires.** A structural probe where a structural mechanism is claimed; laser exposure of Co/Pt can mix interfaces [C-002].

**Assessment.** Gap: the mechanism is a hypothesis. It would be falsified by XRR or TEM showing intermixing or alloying at the 5 mJ/cm2 dose.

**Claims affected.** F-01, F-02, E-03.

**What would close it.** XRR, XRD, TEM with element mapping.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Single values from representative loops; one film; no error bars or counts; "All data … included" (p. 10).

**What standard practice requires.** Stated number of samples and locations and uncertainties [C-008, unverified]; deposited data [C-009].

**Assessment.** Gap. The factor-of-two effects are large compared with plausible scatter, but the low-fluence null result and small differences cannot be judged.

**Claims affected.** A-04, B-09, B-10, D-02.

**What would close it.** Counts, uncertainties, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | A-04, Topic 6 |
| P-2 | analysis redoable | not enough detail to tell | Topic 2 |
| P-3 | uncertainties on headline values | departs | C-02, D-02 |
| P-4 | propagation to derived values | departs | E-05 |
| P-5 | instrument and fluence calibration | not enough detail to tell | Topic 1 |
| P-6 | controls | complies | B-01, C-01 |
| P-7 | protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | alternatives tested | departs | F-01, B-08 |
| P-9 | processing described | departs | Topic 2 |
| P-10 | unprocessed data | departs | B-09 |
| P-11 | robustness to processing | not enough detail to tell | E-05 |
| P-12 | evidence in proportion | departs | B-10, F-01 |
| P-13 | independent lines of evidence | complies | E-04, D-02 |
| P-14 | conclusions match results | departs | B-11, C-04 |
| P-15 | values within limits | complies | E-05: Js, Keff unremarkable |
| P-16 | consistency of values | departs | E-07, B-05 |
| P-17 | derived numbers recomputable | departs | E-09 |
| P-18 | figures match text | departs | B-06, D-03, E-07 |
| P-19 | separate panels separate data | complies | B-02 |
| P-20 | sample size stated | departs | Topic 6 |
| P-21 | effect sizes with uncertainty | departs | E-01 |
| P-22 | representative data choice | departs | D-02 |
| P-23 | scatter consistent with method | complies | Figs. 1f, 2b, 4 show expected noise |
| P-24 | selection rules disclosed | departs | Topic 6 |
| P-25 | linear-polarization control | departs (optional) | B-04, B-08 |
| P-26 | interface change examined | departs | Topic 5 |
| P-27 | dose series | departs | D-07 |
| P-28 | same material for Hc and Hk | departs | E-09, A-03 |

## Effect on verdicts

No verdict changed.
