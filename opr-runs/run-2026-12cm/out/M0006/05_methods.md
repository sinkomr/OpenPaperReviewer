# Methods deep-dive

## Topic 1: mechanical rotation and angle calibration
**What the paper does.** Motorized rotator with fine centring (SI S1); runout test (Fig. S1); contact by polymer dome.
**What standard practice requires.** Runout and angle zero reported with uncertainty (JCGM 100 [C-012]).
**Assessment.** Centring is demonstrated and adequate for a 20 µm spot. Gap: no angle-zero procedure or angle uncertainty; alignment centres differ by a few tenths of a degree between instances.
**Claims affected.** A-02, E-02, E-03.
**What would close it.** Angle read from the sample (moiré FFT orientation or period) with uncertainty.

## Topic 2: spectroscopy and processing
**What the paper does.** Cross-polarized micro-reflectance; smoothing, derivatives, quadratic angular background (SI S12).
**What standard practice requires.** Each important step of the data analysis stated so that it can be followed and repeated (JCGM 100, 7.1.4 [C-012]).
**Assessment.** Sound: polarization series, NA series, 1080° repeat. Gap: which maps had which steps; integration time and angle step of spectral sweeps; main peak differs between Fig. 2b and 2c.
**Claims affected.** B-06.
**What would close it.** Raw maps and a processing table.

## Topic 3: momentum-folding model
**What the paper does.** GME on a two-layer equivalent slab, normal incidence. SI S13.5 describes a radial momentum approximation that the published maps do not appear to use (C-03).
**What standard practice requires.** Evaluation at the folded vector (the paper's own Eq. S1), pupil averaging for NA 0.4, overlay on data.
**Assessment.** Gap: comparison by eye, no pupil averaging; S13.5 text to be corrected.
**Claims affected.** C-01, C-02, D-01, D-02.
**What would close it.** Pupil-averaged branches overlaid on Figs. 3e and 4c, and a corrected S13.5.

## Topic 4: full-wave calculations
**What the paper does.** GRCWA, 100 orders, for offsets; extended RCWA, 9 vectors per layer, for twist.
**What standard practice requires.** Convergence shown.
**Assessment.** Gap: no convergence or benchmark figure; detection channel differs from experiment.
**Claims affected.** C-05, E-04, E-07, E-09.
**What would close it.** Convergence curves; cross-polarized, NA-averaged output.

## Topic 5: moiré-period extraction
**What the paper does.** FFT with theory-guided peak choice (SI S2).
**Assessment.** Gap: the comparison is not independent; stated limit not the one applied.
**Claims affected.** A-04, A-05, A-06.
**What would close it.** Prediction-free extraction.

## Topic 6: replication and availability
**What the paper does.** One device; twelve alignments (Fig. S16). Zenodo link.
**What standard practice requires.** Stated number of devices; a deposit holding reusable data (FAIR principles, Wilkinson et al. [C-013]).
**Assessment.** Twelve alignments are a useful internal repeat. Gap: single device for spectra; deposit had no data on the review date [C-008].
**Claims affected.** F-06.
**What would close it.** A second device; a data record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code deposited | departs | F-06 |
| P-2 | uncertainties and calibration | departs | Topic 1; E-02 |
| P-3 | control without twist effect | complies | B-02 (single slab, polarizers) |
| P-4 | processing described and robust | departs | B-06, A-04 |
| P-5 | conclusions match results | departs | D-01, E-04, F-05 |
| P-6 | internal consistency | departs | A-06, B-01, E-08 |
| P-7 | replication and selection | departs | Topic 6, E-03 |
| P-8 | registry measured or set | departs | E-03, E-05 |
| P-9 | BIC symmetry and linewidth | departs | E-04, E-07 |
| P-10 | full momentum, convergence | departs | C-03 (description), C-05 |
| P-11 | quantitative model–data comparison | departs | C-01, C-02, D-02 |

## Effect on verdicts

No verdict changed.
