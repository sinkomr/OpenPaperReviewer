# Methods deep-dive

## Topic 1: Low-temperature calorimetry

**What the paper does.** Relaxation method, PPMS above 2 K and a dilution insert below, on 5–14 mg pressed pellets (p.11–12).

**What standard practice requires.** Addenda subtraction and agreement of the two ranges at their overlap (unverified judgement).

**Assessment.** Sound over most of the range: dense data to below 0.2 K, and corannulene's two sets agree well. Gap: for coronene, perylene, pyrene, tetracene and pentacene they differ by about 3–10% near 2 K (Fig. 3a), which is comparable to the smallest excesses.

**Claims affected.** A-02, B-01, B-02, B-08.

**What would close it.** Overlap plots, addenda data, a repeated pellet.

## Topic 2: Decomposition into c1, c3 and the excess

**What the paper does.** c1, c3 from Cp/T = c1 + c3T² + bT⁴ over an unstated interval; Tmax from a LOESS maximum; Hmax at Tmax; d fitted (p.12, Supp. 1.4).

**What standard practice requires.** A stated window, its variation, and covariances (unverified judgement).

**Assessment.** The procedure is described in outline and the sensitivity is acknowledged. Gaps: the window and b are not given; the GCC form implies b = (Hmax−c3)π²/(4Tmax²), which is not compared with the fitted b; the refit table repeats Table 1; no propagated bands are shown; the model comparison statistics are absent. The excess is a difference of two numbers each quoted to ±10%.

**Claims affected.** B-02, B-04, B-07, B-09, B-10, B-12.

**What would close it.** Publish the Cp data and code; give window, b, covariance matrix, residuals.

## Topic 3: Thermal conductivity

**What the paper does.** Axial steady state with shields, 4.5–320 K, differential thermocouples (p.12); six-parameter form, Eq. (3).

**What standard practice requires.** Stated geometry, a radiation-loss estimate or reference sample, parameter uncertainties (unverified judgement).

**Assessment.** Sound: repeat scatter below 2% and smooth curves; uncertainty budget stated. Gaps: two different sample geometries; no radiation estimate or blank; the cited cryostat paper's title covers 80–300 K (C-007; not opened); corannulene has no points between about 130 and 290 K (Fig. 6b); parameters without errors; E and κ0 rest on the top third of the range.

**Claims affected.** A-01, D-03, D-05, D-06.

**What would close it.** Dimensions per sample, a reference-material run, confidence intervals.

## Topic 4: Raman spectroscopy

**What the paper does.** 830 nm, 300 K, three scans, Bose correction without background subtraction, Lorentzian fits; one perylene scan excluded with reason (p.12, Supp. 3).

**What standard practice requires.** Background modelled before the Bose correction (unverified judgement).

**Assessment.** Sound in its candour: the background effect is quantified and the exclusion stated. Band positions are usable; centroids are not. Temperature under the laser is unmeasured. The spectra are of the 300 K phase, which for pyrene and coronene (single crystals) is not the phase of the heat-capacity range (C-003, C-001).

**Claims affected.** C-02, C-03, E-02, E-03, F-03.

**What would close it.** Low-temperature spectra on the measured pellets.

## Topic 5: Samples

**What the paper does.** Commercial powders, purities listed, pressed at ≈1 GPa (p.11).

**What standard practice requires.** Phase, density and porosity of the measured pellets (unverified judgement).

**Assessment.** Gap, stated by the paper for diffraction: no diffraction, density or porosity. Corannulene is 95% pure.

**Claims affected.** F-02, F-03, F-04.

**What would close it.** Powder diffraction and densities.

## Topic 6: Statistics and availability

**What the paper does.** Pearson, leave-one-out and permutation tests on five points (p.12, Supp. 5).

**Assessment.** The correlation analysis is reproducible from the tables and properly hedged. No data or code availability statement.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Deposit Cp, κ and spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6; B-07 |
| P-2 | consistent samples and values | departs | A-01, B-09 |
| P-3 | derived numbers recompute | departs | E-01, C-02; most recompute |
| P-4 | figures match text | departs | B-09, B-12 |
| P-5 | blanks and controls | departs | Topic 3; D-05 |
| P-6 | evidence in proportion | departs | F-03, F-05 |
| P-7 | processing choices tested | departs | Topic 2; Topic 4 complies for Raman |
| P-8 | correlation statistics | complies | E-02, E-03 |
| P-9 | uncertainties propagated | departs | B-10, Topic 2 |
| P-10 | calorimeter overlap | departs | A-02 |
| P-11 | robustness to c3 and window | departs | B-02 |
| P-12 | radiation loss | departs | D-05 |
| P-13 | pellet characterisation | departs | F-02 |
| P-14 | same phase for Raman and Cp | not enough detail to tell | F-03, D-05 |

## Effect on verdicts

No verdict changed.
