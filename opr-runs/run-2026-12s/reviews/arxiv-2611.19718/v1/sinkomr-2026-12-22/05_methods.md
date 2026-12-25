# Methods deep-dive

## Topic 1: Writing and preparation
**What the paper does.** Full He-FIB parameters (II-B), edge-scan and burned-spot focus checks, four listed process changes.
**What standard practice requires.** A statement of how many devices were made and measured (logic).
**Assessment.** Sound on recipe; gap on yield, selection, and a side-by-side old/new process record.
**Claims affected.** A-03, A-04, F-04.
**What would close it.** A device table with dose, chip, axis, IC, R.

## Topic 2: R(T) transport
**What the paper does.** 400 nA R(T) on film and junction with dR/dT (Figs. 2, 3).
**What standard practice requires.** A transition temperature quoted as defined, and barrier R(T) interpretation consistent with its slope.
**Assessment.** Sound data; gap in reading: the 52 K value is the zero-resistance point, and Fig. 3b has no low-temperature upturn (a rise appears only in IV-derived R).
**Claims affected.** A-02, B-01, B-02, B-03.
**What would close it.** Restated temperatures; R(T) below TC with IC suppressed.

## Topic 3: IV analysis
**What the paper does.** 5 µV criterion for IC; R from a linear fit 1–2 mV; Iexc by extrapolation.
**What standard practice requires.** Rn and excess current from one stated model that describes the curve, for He-FIB junctions often an RSJ/RCSJ fit with noise [C-003], [C-006].
**Assessment.** Gap. The stated linear procedure does not reproduce R or Iexc from Fig. 4a at low temperature; no uncertainty; Fig. 6 disagrees with Fig. 4a at 20 K.
**Claims affected.** C-01 to C-05, D-06, E-09.
**What would close it.** Raw IV files, fit code, overlays of fits.

## Topic 4: IC(B)
**What the paper does.** Both polarities at 35 K, unshielded (Fig. 5).
**What standard practice requires.** A known field zero and excess-current ratios formed per polarity.
**Assessment.** Sound demonstration of interference; gap in how the bound is formed (factor of two, though lower minima keep it near 5%) and in the field-offset explanation.
**Claims affected.** E-01 to E-05.
**What would close it.** Degauss or compensate, measure shielded and unshielded in one cooldown.

## Topic 5: Microwave response
**What the paper does.** One power, 20 K, 20.5 GHz.
**What standard practice requires.** Power dependence, as in [C-005].
**Assessment.** Sound for the existence of the ac effect; limited for current-phase statements.
**Claims affected.** E-06 to E-09.
**What would close it.** Step widths against power.

## Topic 6: Barrier modelling
**What the paper does.** Order-of-magnitude sheet-resistance estimate and verbal hopping picture.
**What standard practice requires.** A fitted functional form and tested alternatives [C-006].
**Assessment.** Gap: assumed length, no hopping fit, no SNS comparison.
**Claims affected.** D-03 to D-07.
**What would close it.** Dose and length series; Usadel versus hopping fits.

## Topic 7: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** Data that let a reader repeat the extraction.
**Assessment.** Gap, material here because Topic 3 cannot be resolved without the IV files.
**Claims affected.** C-01 to C-05.
**What would close it.** Deposit IV, R(T) and IC(B) files.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 3 |
| P-3 | Uncertainty on headlines | departs | C-04 |
| P-4 | Uncertainty propagated | departs | C-04, C-05 |
| P-5 | Calibration | not enough detail to tell | Topic 3 |
| P-6 | Unirradiated control | complies | Fig. 2, Fig. 3a |
| P-7 | Alternatives measured | departs | D-04 |
| P-8 | Processing matches raw curves | departs | C-01, C-03 |
| P-9 | Robust to fit choice | departs | C-04 |
| P-10 | Conclusions match results | departs | F-02, F-04 |
| P-11 | Independent evidence | complies | E-01, E-06 for Josephson behaviour; D-04 departs |
| P-12 | Values consistent | departs | B-03, C-03 |
| P-13 | Numbers recompute | departs | E-05 |
| P-14 | Figures show what text says | departs | B-02, E-08 |
| P-15 | Separate measurements agree | departs | E-03, E-09 |
| P-16 | Number of junctions | departs | C-04, F-04 |
| P-17 | Selection disclosed | not enough detail to tell | Topic 1 |
| P-18 | Stated Rn model | departs | Topic 3 |
| P-19 | Transport model tested | departs | D-04 |
| P-20 | Barrier length fixed | departs | D-05 |
| P-21 | Field zero and shielded IC | departs | E-04 |
| P-22 | Steps versus power | departs | E-07 |

## Effect on verdicts
No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
