# Methods deep-dive

## Topic 1: Footprint imaging and anisotropy

**What the paper does.** Bright-field imaging, MATLAB thresholding, αR read when R⊥ is steady, within 100 s (Sec. II D).
**What standard practice requires.** Calibrated scale, stated volume, a stated steadiness criterion, replicate spread.
**Assessment.** Gap. The planar control at αR = 1 is sound. SI diameters are far too large for 2 µL (A-11); silicone oil is not shown to be steady (A-10); ±0.1 is unexplained (A-12).
**Claims affected.** A-10, A-11, A-12, C-07.
**What would close it.** Scale calibration, volume check, criterion, per-run values.

## Topic 2: Surfaces and roughness

**What the paper does.** Replicated wrinkles, profilometry, r from Eq. 1.
**What standard practice requires.** A, d and r per surface with uncertainty.
**Assessment.** Eq. 1 is sound (A-01). Gap: A–d pairs and uncertainties are not listed (A-02).
**Claims affected.** A-02, D-06.
**What would close it.** A surface table.

## Topic 3: Liquids, θY and the Bond number

**What the paper does.** Literature γ for simple liquids, pendant drop for surfactants, static θY on planar PDMS.
**What standard practice requires.** Measured values with uncertainty; a stated reading time; correct Bo.
**Assessment.** A wide liquid set with planar θY on the same material is a strength. Gaps: Bo does not follow from its definition (A-08); Silwet concentration conflicts (B-02); γ reading time unclear (A-04). Swelling of PDMS by the oils is not addressed (reviewer's judgement, no source checked).
**Claims affected.** A-04, A-07, A-08, B-02.
**What would close it.** A liquid table with γ, ρ, θY, uncertainties; a swelling check.

## Topic 4: Scaling analysis and fits

**What the paper does.** Plots αRΠ against rΠ; parabolic δ fit; sigmoid map (Eq. 3).
**What standard practice requires.** Plotting the dimensionless quantity of interest, a null comparison, residuals, the fitted function as used.
**Assessment.** Gap: shared factor on both axes (C-04, C-05); fit limit contradicts data (C-09); Eq. 3 as printed does not give Fig. 4(b) (D-05). The rough-surface energy departs from Wenzel's relation [C-001] (C-02).
**Claims affected.** C-02 to C-14, D-05, D-06.
**What would close it.** αR − r against θY with uncertainties; the actual fit code.

## Topic 5: Sliding

**What the paper does.** Silwet, 2 and 9 µL, vertical plate, A ≈ 4 µm and flat.
**What standard practice requires.** Repeats, onset angle or volume, hysteresis, defined velocity.
**Assessment.** The paired flat/wrinkled design is sound. Gaps: single runs, no αR, quoted speeds disagree with traces (E-03).
**Claims affected.** E-01, E-03, E-04, E-07, E-08.
**What would close it.** Repeats, several amplitudes, αR for each run.

## Topic 6: Availability

**What the paper does.** Data on request; no code.
**Assessment.** Gap: the per-point values behind Figs. 2–4 are not available.
**What standard practice requires.** A deposited table.
**Claims affected.** A-12, D-05.
**What would close it.** Deposit data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties stated | departs | A-12; Topics 1–3 |
| P-3 | uncertainty propagation | departs | C-10, D-06 |
| P-4 | calibration | not enough detail to tell | A-11; Topic 1 |
| P-5 | planar control | complies | B-06, E-01 |
| P-6 | null test of scaling | departs | C-04, C-05 |
| P-7 | processing described | departs | A-10, D-05 |
| P-8 | evidence matches claims | departs | F-02, E-08 |
| P-9 | internal consistency | departs | A-11, B-02, C-11, C-12 |
| P-10 | numbers recomputable | departs | A-08, D-05, E-03 |
| P-11 | replicates stated | departs | A-12, E-04 |
| P-12 | equilibrium footprint | departs | A-10, A-11 |
| P-13 | Wenzel relation | departs | C-02 |
| P-14 | hysteresis for sliding | departs | E-01, E-07 |

## Effect on verdicts

No verdict changed.
