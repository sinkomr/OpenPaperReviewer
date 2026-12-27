# Phase 5: Methods deep-dive

## Topic 1: Sequential MHz XPCS and the noise law

**What the paper does.** Shortest-lag SNR from the spread over 349 frame pairs (Eq. 22), compared with Eqs. 21 and 23 (Fig. 2a, Table 1).

**What standard practice requires.** Comparison of measured noise with the counting limit over the range of use [C-009, unverified].

**Assessment.** Sound for k ≈ 0.05–0.5: agreement within about 8% over seven q and two sub-sets, a useful result. Gap: not tested for the CV term (3% effect), and departs at small Nrep.

**Claims affected.** A-03, B-01.

**What would close it.** Scan CV and count rate.

## Topic 2: Rolling three-pulse scheme

**What the paper does.** Ten cycled patterns (Table 2); pair correlations with a threshold cut; off-correlation ten trains later.

**What standard practice requires.** The same noise accounting as the reference mode and a stated selection rule (as for the intensity filter of [C-007]).

**Assessment.** The delay coverage and recovery of smooth g2 are demonstrated. Gaps: noise exceeds expectation by 9–42% with a roughly k-independent excess (calculated from Table 1); one selection threshold; per-time comparison at one lag.

**Claims affected.** D-04, D-10, D-11, D-13.

**What would close it.** Vary cycle length; per-pulse position monitoring; SNR per minute against τ.

## Topic 3: Detector baseline and processing

**What the paper does.** AGIPD calibration, off-train subtraction, masking of pulse 30, exclusion of bad cells (App. B, C).

**What standard practice requires.** Off-correlation subtraction as in [C-007], with exclusions stated.

**Assessment.** Sound and largely described. Gaps: App. B says neighbouring trains for both modes while Sec. 3.1 uses ten trains later; App. C mentions dark values from non-illuminated cells for a pedestal estimate, and whether that estimate is applied is not said.

**Claims affected.** B-02, D-11.

**What would close it.** One description per mode; show results with and without the local dark estimate.

## Topic 4: Beam-induced effects and thresholds

**What the paper does.** D0 from Γ = D0 q² against k (Fig. 5); a g2 cut for ferritin (Eq. 27).

**What standard practice requires.** Fluence and pulse-number series [C-002, C-006].

**Assessment.** The first-100/last-100 split is an effective internal control for cumulative effects. Gaps: no written equilibrium criterion, no independent D0, Γ(q) fits not shown; Eq. 27 threshold definition inconsistent with Fig. 4a.

**Claims affected.** D-02, D-03, D-07.

**What would close it.** State the criterion (e.g. D0 within n σ of the low-fluence mean) and give a low-fluence or DLS reference.

## Topic 5: Modelling and simulation

**What the paper does.** Analytical variance with gamma fluctuations; Poisson simulation (App. A).

**What standard practice requires.** Comparison with other estimators [C-001].

**Assessment.** Algebra correct for the stated estimator; Fig. 7a plots the reciprocal of its label; count weighting not considered.

**Claims affected.** A-03, A-04, A-05, E-01.

**What would close it.** Simulate both estimators.

## Topic 6: Samples, uncertainty and availability

**What the paper does.** Two samples (silica, ferritin); D0 error bars; raw data DOI.

**What standard practice requires.** Sample description sufficient to repeat; uncertainties on headline numbers. Ferritin reference values exist [C-004].

**Assessment.** Gap: no particle size, concentrations, solvent, temperature or dose values; SNR ratios and thresholds without uncertainties; no analysis code statement. Raw data are identified by DOI (not opened in this review).

**Claims affected.** D-04, D-07.

**What would close it.** A sample table and released analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data identified | complies | Topic 6 |
| P-2 | analysis reproducible | not enough detail to tell | Topics 3, 4 |
| P-3 | consistency between sections | departs | Topic 3; D-13 |
| P-4 | numbers recompute | complies | B-01, C-02, D-13 |
| P-5 | figures match text | departs | A-04, D-03; Fig. 4d and 6 axes labelled g2 or g2−1 inconsistently |
| P-6 | separate data | departs | D-08 |
| P-7 | null correlation | complies | Fig. 4c; off-correlation |
| P-8 | alternatives measured | departs | D-02, D-11 |
| P-9 | proportionate evidence | departs | D-05, D-07 |
| P-10 | conclusions match results | departs | D-13, E-01 |
| P-11 | values beyond limits | complies | ratios to 1.08 within noise of σ over 349 pairs (≈4%) and rounding |
| P-12 | processing steps given | departs | D-03 |
| P-13 | robustness to choices | departs | D-03 |
| P-14 | units and numbers stated | not enough detail to tell | Nrep only implied in Table 1 |
| P-15 | uncertainties | departs | Topic 6 |
| P-16 | exclusions disclosed | complies | pulse 30, bad cells, threshold stated |
| P-17 | scatter fits noise | departs | D-10, D-11 |
| P-18 | calibrations described | complies | App. B |
| P-19 | beam effects checked | complies | D-06 |
| P-20 | baseline correction validated | not enough detail to tell | Topic 3 |
| P-21 | noise law over range | departs | A-03 |
| P-22 | other weightings | departs | A-03, E-01 |

## Effect on verdicts

No verdict changed.
