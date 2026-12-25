# Phase 5: Methods deep-dive

## Topic 1: Intensity comparability across temperature

**What the paper does.** Compares absolute band areas between spectra taken at five temperatures and between two samples (Figs. 5-7). Laser power, exposure, objective and focusing are not stated.

**What standard practice requires.** An internal or external intensity standard or fixed, documented conditions, and repeats. This is the reviewer's judgement; no benchmark source was verified.

**Assessment.** Gap. The LN area changes 6.3-fold within solid ice. Ratios such as Iasym/Isym are much less sensitive to this and are the soundest quantity in the paper.

**Claims affected.** B-03, E-01, D-04, D-05.

**What would close it.** Internal standard, refocusing protocol, repeated series.

## Topic 2: The CaCl2 sample

**What the paper does.** Prepares "ice" from saturated CaCl2 solution (p. 5).

**What standard practice requires.** Stated concentration and a phase assignment consistent with the phase diagram: ice plus CaCl2.6H2O eutectic at -50 C [C-008].

**Assessment.** Gap. Spectra are liquid-like at -10, -5, 5, 10 C and ice-like at 0 C. Sharp features at 2885-2985 cm^-1 are not water bands and are not discussed (judgement: probably C-H).

**Claims affected.** A-02, B-08, B-10, D-02, D-04, D-05.

**What would close it.** Stated concentration and grade, photographs, a blank of the empty cell, cooling and heating series.

## Topic 3: Background and areas

**What the paper does.** Integrates to zero counts (Figs. 5, 6).

**What standard practice requires.** A stated background treatment [judgement].

**Assessment.** Gap, small for the conclusions. Subtracting a flat background read at 2600-2800 cm^-1 changes LN Iasym/Isym at 10 C from 1.49 to 1.72 and leaves the pattern of Fig. 7d.

**Claims affected.** A-04.

**What would close it.** Baseline subtraction stated and applied.

## Topic 4: Thermodynamic processing

**What the paper does.** Entropy as a linear function of Isym; derivative of an interpolated five-point curve; "enthalpy" in kJ/mol (Figs. 8, 9; Eqs. 7-9).

**What standard practice requires.** A calibrated proxy tested against known values, such as 6.01 kJ/mol for ice [C-009], with the code.

**Assessment.** Gap. The relation is assumed, contradicts Cp > 0, Fig. 9 does not follow Eq. (9), and the units carry no calibration. Axis label of Fig. 8a,c names a frequency while plotting areas.

**Claims affected.** C-04, C-05, D-01 to D-06, E-03.

**What would close it.** DSC, or removal of the thermodynamic quantities.

## Topic 5: Sampling and replication

**What the paper does.** Five temperatures 5 K apart, one series per sample.

**What standard practice requires.** Repeats and steps fine compared with the transition width.

**Assessment.** Gap. No onset, width or divergence can be resolved.

**Claims affected.** B-02, B-06, D-01.

**What would close it.** Three or more series with sub-kelvin steps near the transition.

## Topic 6: What is sound, and availability

**What the paper does.** Shows every integrated spectrum with its integration window and prints each area, so the derived ratios and slopes can be recomputed (they agree). Uses a controlled-temperature stage. No data or code statement.

**What standard practice requires.** Deposited spectra and scripts.

**Assessment.** Sound on showing spectra and areas; gap on data and code.

**Claims affected.** D-03.

**What would close it.** Deposit of spectra and the Python script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties given | departs | Topic 5 |
| P-3 | instrument calibration | not enough detail to tell | claim A-03 |
| P-4 | control without transition | departs | claim E-01 |
| P-5 | alternatives tested | departs | claim E-01 |
| P-6 | processing described and robust | departs | Topics 3, 4 |
| P-7 | conclusions match results | departs | claims E-02, E-03 |
| P-8 | values beyond limits | departs | claims C-05, D-04 |
| P-9 | internal consistency | departs | claims B-01, B-04, B-05, D-03 |
| P-10 | samples and repeats | departs | Topic 5 |
| P-11 | intensities comparable | not enough detail to tell | Topic 1 |
| P-12 | S_D definition | departs | claim B-05 |
| P-13 | phase consistent with diagram | departs | Topic 2 |
| P-14 | latent heat against known value | departs | claim D-04 |
| P-15 | non-water bands identified | departs | Topic 2 |

## Effect on verdicts

No verdict changed.
