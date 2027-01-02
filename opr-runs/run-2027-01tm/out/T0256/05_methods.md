# Phase 5: Methods deep-dive

## Topic 1: Magnetotransport and SdH mass analysis
**What the paper does.** 0.39 K sweeps; temperature series to 10.6 K; polynomial background; neighbouring-maxima amplitude; LK fit per filling factor (pp. 6, 14).
**What standard practice requires.** Mass from amplitude against temperature, with frequencies checked in 1/B [C-003].
**Assessment.** Sound in part: the amplitude construction is shown, is insensitive to a smooth background, and the raw sweeps are plotted (Fig. S3), which made this review's checks possible. Gaps: no uncertainty on the mean; undefined "Variance"; exclusion of ν = 3 chosen after the fit; T_D not identifiable; low-field labels uncertain.
**Claims affected.** C-05, D-02, D-03, D-04.
**What would close it.** Index plot of minima; Dingle analysis; uncertainty including scatter between filling factors.

## Topic 2: Fourier analysis and background processing
**What the paper does.** FFT in 1/B of background-subtracted sweeps cropped to ν > 3 (Figs. S5, S6). Fig. S4 appears to show the fitted backgrounds, not subtracted data as captioned.
**What standard practice requires.** Peaks consistent with the carrier density and independent of temperature [C-003].
**Assessment.** Gap: the marked peak does not match the oscillations (an axis compressed by about 2 would reconcile the positions) and drifts with temperature; window, padding and field range are not given. Fitted backgrounds at low temperature bend differently from those at high temperature, so the heavily smoothed fit follows the oscillations in part.
**Claims affected.** D-05.
**What would close it.** Code, window and range; FFT of the raw derivative or of a background fitted the same way at all temperatures.

## Topic 3: Far-infrared magneto-spectroscopy
**What the paper does.** Faraday transmission, 0.5 T steps, ratio to mean spectrum, linear fit (pp. 3, 7, 14).
**What standard practice requires.** A stated reference spectrum and a fit range with uncertainty [C-001].
**Assessment.** Sound measurement: a clear cyclotron line over 1.5 to 8 T, and the mass conversion is right. Gaps: normalization as described is inconsistent with the colour values; no uncertainty; the high-field part of the fit is in the quantum limit.
**Claims affected.** E-01, E-02, E-05.
**What would close it.** Individual spectra with peak positions and the formula used.

## Topic 4: k·p modelling and comparison
**What the paper does.** Eight-band model with strain and Burt-Foreman ordering; literature parameters; offset, density and broadenings set to match transport (pp. 3, 5).
**What standard practice requires.** Stated parameters and treatment of charge transfer [C-001]; the measured mass compared with a cyclotron mass.
**Assessment.** Sound: method established and fit inputs disclosed. Gaps: Eq. 2 curvature mass; no self-consistent electrostatics for the doped sample (replaced by a hand-set offset); no sensitivity study; no bilayer or control calculation.
**Claims affected.** B-02, B-05, E-03, E-04, F-03.
**What would close it.** Self-consistent calculation at the measured density, cyclotron masses, and a parameter scan.

## Topic 5: Samples, controls and availability
**What the paper does.** One 6,9,9,8-nm structure; no structural characterization; data on request; no code.
**What standard practice requires.** A comparison structure for a claimed design effect; repeated growths for a reproducibility claim.
**Assessment.** Gap: neither is present, so nothing measured isolates the effect of the quad-layer design.
**Claims affected.** A-02, B-02, F-01, F-02.
**What would close it.** A bilayer control, gate-tuned density, repeated growths, XRD or TEM.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 5 |
| P-2 | uncertainties | departs | D-04, E-01 |
| P-3 | control structure | departs | Topic 5, F-02 |
| P-4 | processing described, robust | departs | Topic 2, D-05 |
| P-5 | evidence matches claims | departs | F-01, F-02 |
| P-6 | internal consistency | departs | C-03, C-05, F-04 |
| P-7 | samples, choices, scatter | departs | D-04 |
| P-8 | FFT against density | departs | D-05 |
| P-9 | comparable mass | departs | B-05 |
| P-10 | like-for-like reference mass | departs | B-07 |
| P-11 | LK fit identifiable | departs | D-02 |
| P-12 | IR normalization | departs | E-05 |
| P-13 | model inputs declared | not enough detail to tell | C-06, Topic 4 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed B-07 and D-05 (see 07_verification.md).
