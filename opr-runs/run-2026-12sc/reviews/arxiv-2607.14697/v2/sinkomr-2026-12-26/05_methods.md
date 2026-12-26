# Methods deep-dive

## Topic 1: Field nulling and map background

**What the paper does.** States cancellation of a 15 mOe ambient field to +-0.25 mOe (p.3, p.18); shows no measurement of it. Maps are displayed with auto-centred colour scales.

**What standard practice requires.** A check of the residual field from the trapped flux itself: polarity balance [C-003] and response to applied field [C-001].

**Assessment.** Gap. The deposited maps [C-009] carry a graded background: fitted plane, corner to corner, about 3600 nT (Fig. 4a), 3000 nT (Fig. 4b), 340-390 nT (Figs. 5a, 6a), 57 nT (Fig. 5b, 40 K). 25 nT is the stated bound. It is not mentioned or explained. The vortex populations of Fig. 4(a) show that most of this slope was not a field acting during cooling; the part that was is not known. The coil is described two ways.

**Claims affected.** B-01, C-02, C-03, E-01, E-02.

**What would close it.** Field series through zero; background maps above and below Tc.

## Topic 2: Standoff and flux-quantum assumptions in the fits

**What the paper does.** London profile averaged over a disk loop, one flux quantum, z = 6.6 um from Fig. 3 (Appendices A, B; notebooks).

**What standard practice requires.** In the monopole limit only z + lambda is fixed (the paper's Eq. (1)), so z must be calibrated for the scan analysed.

**Assessment.** The forward model is correct (Eqs. B1-B6 check out) and my independent 2D refit reproduces the printed lambda values. Gap: z differs for the Fig. 4 scan (5.3 +- 0.6 um at one quantum; poorly fixed with flux free); the flux is not tested; quoted errors are fit errors only. For the negative Fig. 5(a) feature, free flux gives lambda 14.8 um and 1.9 quanta at nearly the same residual.

**Claims affected.** B-04, D-04, D-05, D-06, D-08.

**What would close it.** On-site z calibration, flux integration over a flat background, and an error budget.

## Topic 3: Amplitude calibration and colour bars

**What the paper does.** Colour bars in mPhi0 (Figs. 3-6); profiles in gauss.

**What standard practice requires.** The two should agree through the loop area.

**Assessment.** Gap in the figures, not in the profiles. A 10 um loop converts 100 nT to 3.8 mPhi0 (if each bar is meant to span the data). Data spans give about 230-300 mPhi0 in Fig. 3 (bars 19-21), 430 and 370 in Fig. 4 (63, 44), 118 in Fig. 5(a) (10), 14 in Fig. 5(b) (6), and 80-280 in the four Fig. 6 panels (50-56). The Bz calibration is consistent with one quantum for field-cooled vortices, so the colour-bar numbers appear wrong. CSV headers give mm for um.

**Claims affected.** none (labelling); it prevents reading amplitudes off the images.

**What would close it.** Correct the bars and state the flux-to-field conversion.

## Topic 4: Biot-Savart current inversion

**What the paper does.** Eqs. S3-S4 with h = 3 um, d = 6 um; insensitivity asserted for h < 8, d < 10 um.

**What standard practice requires.** Regularization and pickup-loop deconvolution, tested on synthetic data (unverified judgement).

**Assessment.** Sound as a qualitative view of the strong vortex in Fig. 3(e). Gap for Fig. 5(c,d): no filter, deconvolution or noise test; h differs from z. No code deposited for it.

**Claims affected.** D-07, F-05.

**What would close it.** Synthetic-vortex-plus-noise test.

## Topic 5: Zero-field statistics and controls

**What the paper does.** A null map (Fig. 3c), a 40 K null (Fig. 5b), one field-cooled/near-zero pair on one area (Fig. 4), four cool-downs (Fig. 6). Fig. 5(a) was found after several observations.

**What standard practice requires.** Polarity and density statistics over many cool-downs, against cooling rate and field [C-001] [C-003].

**Assessment.** The 40 K null and the same-area Fig. 4 comparison are well chosen. Gap: no rate or field dependence, no counts of scans or selection rule, and sign at recurring places is fixed.

**Claims affected.** C-02, D-01, D-09, E-01.

**What would close it.** See B-01 and C-02.

## Topic 6: Data availability

**What the paper does.** Deposits maps, profiles and notebooks [C-009].

**What standard practice requires.** Data and code for headline results.

**Assessment.** Sound, and what made this review's reanalysis possible. Missing: inversion code and Movie S1.

**Claims affected.** none.

**What would close it.** Add the inversion script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | complies | Topic 6 |
| P-2 | code available | departs | Topic 6 (inversion) |
| P-3 | same values everywhere | departs | A-02, Topic 1 (two coils) |
| P-4 | derived numbers recompute | departs | D-03, B-02 |
| P-5 | figures readable and matching | departs | Topic 3 |
| P-6 | separate data shown | complies | Topic 5 |
| P-7 | null comparisons | complies | C-01, C-05 |
| P-8 | selection effects | departs | D-01 |
| P-9 | alternatives measured | departs | C-02, D-05 |
| P-10 | evidence proportionate | departs | C-02, D-05, D-09 |
| P-11 | second line of evidence | departs | D-05 |
| P-12 | conclusions within results | departs | F-03, F-05, G-02 |
| P-13 | extreme values addressed | departs | D-05, D-08 |
| P-14 | processing described | departs | Topic 4, Topic 1 |
| P-15 | unprocessed data | complies | Topic 6 |
| P-16 | robust to processing | not enough detail to tell | D-07 |
| P-17 | numbers of cool-downs and vortices | departs | D-01, Topic 5 |
| P-18 | effect sizes with uncertainty | departs | D-04 |
| P-19 | selection rules | departs | Topic 5 |
| P-20 | scatter fits noise | complies | E-03 |
| P-21 | uncertainties stated | departs | B-01, D-04 |
| P-22 | uncertainties propagated | departs | Topic 2 |
| P-23 | calibrations described | departs | Topics 1, 3 |
| P-24 | residual field measured | departs | Topic 1 |
| P-25 | z per scan, z + lambda | departs | Topic 2 |
| P-26 | resolution plausible | departs | B-05 |
| P-27 | inversion tested | departs | Topic 4 |
| P-28 | polarity, field, rate statistics | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
