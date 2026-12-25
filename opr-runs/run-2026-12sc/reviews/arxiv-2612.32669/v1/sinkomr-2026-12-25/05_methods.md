# Methods deep-dive

## Topic 1: Line shape and linewidth

**What the paper does.** Lorentzian FWHM of echo FFT spectra; two-peak mean above 160 K (pp.2, 4).

**What standard practice requires.** Separation of static and dynamic width, and of unresolved splitting; no verified external benchmark used.

**Assessment.** Sound for the large ambient-to-pressure contrast. Gap: broad non-Lorentzian lines are fitted as Lorentzians; Eq. (11) writes 2π/T2, whereas the angular-frequency FWHM of a Lorentzian is 2/T2; Fig. 4(a) axis offset.

**Claims affected.** A-06, B-05.

**What would close it.** Second moments, the corrected axis and equation.

## Topic 2: Relaxation measurements

**What the paper does.** T1 by saturation recovery; T2 as a Lorentzian decay rate.

**What standard practice requires.** Recovery and decay curves and fit functions, especially for an inhomogeneous line (C-PROCESSING card).

**Assessment.** Gap: none shown; in the broadened state T1 may be distributed. Under pressure the lines are narrow and this matters less.

**Claims affected.** B-02, D-03, E-02.

**What would close it.** Representative curves and stretched-exponent values.

## Topic 3: Hyperfine tensors and Korringa analysis

**What the paper does.** Three rotations at 210 K, a literature chemical-shift tensor [21] and χs [22]; F = 1.6.

**What standard practice requires.** A fit consistent across rotations and propagated errors (JCGM 100:2008) [C-015]; a form factor for the field direction [C-010].

**Assessment.** The method is the usual one and Knight shifts follow arithmetically. Gaps: site-B inconsistencies; F without uncertainty; chemical shift taken from a different salt; no error bars on K.

**Claims affected.** A-07, E-01, E-03.

**What would close it.** Residuals, principal values, uncertainty on F and K.

## Topic 4: Pressure and sample state

**What the paper does.** Clamp cell, lead manometer, STYCAST-coated crystal, cell shift correction by comparison (p.2).

**What standard practice requires.** Stated pressure history and a check of the superconducting state [C-003].

**Assessment.** Sound: the manometer and the with/without-cell and bare/coated comparisons. Gaps: no Tc measured; unexplained 0.12 GPa.

**Claims affected.** C-03, C-04, C-05, E-03, E-06.

**What would close it.** AC susceptibility with the NMR coil on the same crystal; derivation of 0.12 GPa.

## Topic 5: Samples, statistics and availability

**What the paper does.** One crystal, bare then coated; error bars in Figs. 5 and 6; no availability statement.

**What standard practice requires.** Stated sample count, defined error bars, accessible data (C-STATISTICS, C-AVAILABILITY cards).

**Assessment.** Gap: error bars undefined, data not available; the main contrasts are large compared with scatter.

**Claims affected.** none.

**What would close it.** A data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Analysis described | departs | Topics 1–3 |
| P-3 | Uncertainties on derived values | departs | A-07, E-01, E-03 |
| P-4 | Calibrations described | complies | Topics 1, 4; A-06 |
| P-5 | Effect-absent comparison | complies | C-02; y orientation in B-05 |
| P-6 | Alternatives tested | departs | B-04, C-05, E-06 |
| P-7 | Raw curves shown | departs | Topic 2 |
| P-8 | Conclusions matched to results | departs | B-07, B-08, E-03 |
| P-9 | Internal agreement | departs | A-06, A-07, E-03 |
| P-10 | Recomputable numbers | departs | E-01; K values reproduce in E-02 |
| P-11 | Sample count and scatter | not enough detail to tell | Topic 5 |
| P-12 | Form factor definition | departs | E-01 |
| P-13 | State of each sample established | departs | C-03, C-04 |
| P-14 | Static/dynamic separation | complies | B-05, B-06 |

## Effect on verdicts

No verdict changed.
