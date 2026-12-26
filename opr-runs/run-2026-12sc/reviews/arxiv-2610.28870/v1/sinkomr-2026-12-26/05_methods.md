# Phase 5: Methods deep-dive

## Topic 1: RF testing and how fields are quoted
**What the paper does.** Q(E) in vertical tests (Figs. 3, 5, 9, 13); conduction test re-evaluated with post-test bead pull and Eqs. 7, 8 (Fig. 30).
**What standard practice requires.** Calibrated power and coupling per mode; accelerating-mode gradient distinguished from other-mode peak fields.
**Assessment.** Sound: error bars on Q(E) points, and the post-test field redistribution is measured and used. Gap: Qext and power calibration after input-line damage are not given; a π/3 peak field is quoted as an accelerating gradient; points beyond the tipping point (Q0 down to 1e8) are not plotted.
**Claims affected.** D-01, C-07, C-09, B-07.
**What would close it.** π-mode V_acc from the measured profile; Qext and calibration table.

## Topic 2: Field mapping and frequency records
**What the paper does.** Bead pull after welding and after the HTC test; frequencies logged at each stage (Tables I, II).
**What standard practice requires.** Field amplitude from the square root of the bead phase shift.
**Assessment.** Sound and informative: the frequency log and before/after bead pull document the deformation. Gap: text calls decreases "increases" and energy ratios "field ratios".
**Claims affected.** C-01, C-08.
**What would close it.** Corrected wording.

## Topic 3: Magnetic field, cooldown and alternative loss mechanisms
**What the paper does.** Sensors for temperature and field; heater-controlled cooldown (Figs. 23-25).
**What standard practice requires.** Field at Tc reported and kept low, sensors zeroed [C-002].
**Assessment.** Gap: fluxgates read up to about 130 µT, against 1 µT assumed in the model and up to about 15 µT field components in [C-002]; this is not discussed, and trapped flux is not separated from film damage. One temperature sensor is excluded.
**Claims affected.** C-03, C-05, C-06, B-01.
**What would close it.** Fluxgate zero check; second low-field cooldown; vertical re-test.

## Topic 4: Data analysis: penetration depth and quoted values
**What the paper does.** Least-squares fit of Eq. 4 to Δλ (Fig. 16).
**What standard practice requires.** The model referenced to the same temperature as the data.
**Assessment.** Gap: Eq. 4 omits the 10 K term (refit of 139 points in B-08). Post-plating Q0 carries a wrong exponent; 8.9 MV/m Q0 is at the upper end of the plotted points.
**Claims affected.** B-04, B-08.
**What would close it.** Refit and corrected values.

## Topic 5: Preparation, controls and simulation
**What the paper does.** Weld trials on a sacrificial cavity; flange-cover qualification; ANSYS model.
**What standard practice requires.** Show the qualification data and state model inputs.
**Assessment.** Sound: sacrificial-cavity trial, optical inspection, OST. Gap: none of the qualification data are shown; no uncovered comparison; model geometry differs from hardware.
**Claims affected.** A-02, A-07, A-08, B-01, B-02.
**What would close it.** Weld sections, single-cell curve, model input list.

## Topic 6: Availability
**What the paper does.** No data statement.
**What standard practice requires.** A repository or stated access route.
**Assessment.** Gap; none of the verdicts depends on it.
**Claims affected.** none.
**What would close it.** Deposit Q(E), frequency and sensor logs.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | consistency and recomputation | departs | A-09, B-04, C-01, C-08, D-03 |
| P-2 | availability of data | departs | Topic 6 |
| P-3 | alternative loss causes | departs | C-05 |
| P-4 | comparison without mitigation | departs | A-08 |
| P-5 | mode, coupling, uncertainty | departs | D-01, B-07, D-04 |
| P-6 | diagnosis data shown | not enough detail to tell | B-06 |
| P-7 | model inputs and hardware | departs | B-01 |
| P-8 | localisation data shown | departs | A-07 |
| P-9 | weld sections shown | departs | A-02 |
| P-10 | fit matches data definition | departs | B-08 |
| P-11 | excluded sensor effect | departs | C-03 |
| P-12 | field and gradient at Tc | departs | C-05, C-06 |
| P-13 | like-for-like comparison | departs | D-03 |

## Effect on verdicts
No verdict changed.
