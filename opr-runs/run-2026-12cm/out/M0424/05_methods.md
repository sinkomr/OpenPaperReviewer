# Methods deep-dive

## Topic 1: INS dosing series on TOSCA

**What the paper does.** One sample dosed volumetrically at 77 K and measured at 15 K after each dose; can background subtracted; same detector mask for all states (S1).

**What standard practice requires.** Loading by manifold accounting with stated uncertainties; a repeat or desorption cycle for new features.

**Assessment.** Sound for observing the band. Gap: gauge, volume and temperature uncertainties not established; a single series, no repeat or recovery; dead volume not corrected, so loadings are upper bounds (stated).

**Claims affected.** A-01, A-05, E-11

**What would close it.** Volume and gauge uncertainties; a desorption or repeat series.

## Topic 2: Band fitting and shares

**What the paper does.** Non-negative Gaussians of shared width, sequential fitting in dose order, bootstrap, window and start tests (S1.2).

**What standard practice requires.** Robustness to the model and the starting values.

**Assessment.** Sound for the growth of the central component. Gap: reduction and background uncertainty omitted; experimental empty share 0.068 differs from the model intercept 0.091.

**Claims affected.** A-03, A-04, D-07

**What would close it.** A fit independent of dose order; common baseline for model and data.

## Topic 3: Potentials and spectrum calculation

**What the paper does.** Four MLIPs, Γ-point finite-difference force constants, AbINS; intensity scaling once per model, broadening matched to data (S2).

**What standard practice requires.** Quantified agreement and dispersion sampling when the claim is validation [C-008].

**Assessment.** Sound disclosure of scaling; no frequency scaling. Gap: no per-band score; three UMA comparisons use structures built with uMOF-MH.

**Claims affected.** B-01, B-05, C-06, D-04

**What would close it.** Per-band table; q-sampled spectra; independently built cells.

## Topic 4: Cell construction, MD and calibration

**What the paper does.** Packing, 30 ps MD, relaxation; onset depends on starting framework and packing (S2.4, S5.3, S5.4).

**What standard practice requires.** Equilibrium sampling of loading, or a statement of its absence.

**Assessment.** Gap: turned rings arise where packing puts a molecule in a closed window; gradual dosing gives none at 55 N2. The turned-fraction calibration rests on 7 turned cells.

**Claims affected.** D-01, D-05, D-07, E-02

**What would close it.** Grand-canonical or exchange sampling at 77 K; calibration with all potentials.

## Topic 5: Threading dynamics and free energy

**What the paper does.** Eight runs at 200/250 K, two events; umbrella sampling at 200 K, 27 windows per loading (S6).

**What standard practice requires.** Sampling at, or controlled extrapolation to, the experimental temperature.

**Assessment.** Sound convergence checks for one window and potential. Gap: nothing sampled at 77 K; linear extrapolation changes sign between 50 and 52 N2.

**Claims affected.** E-06, E-07, E-08, E-10

**What would close it.** Enhanced sampling at 77 K for several windows.

## Topic 6: Consistency and availability

**What the paper does.** ISIS catalogue DOI for data; structures, force constants and scripts on request (Data Availability, S7).

**What standard practice requires.** Deposited data and code.

**Assessment.** Gap: no public deposit of calculations. Main-text wording is stronger than the SI supports on the items of D-07, E-08, E-10, E-12 and C-04.

**Claims affected.** C-04, D-07, E-03, E-08, E-12

**What would close it.** Public deposit; reconciled text.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties on headline quantities | departs | Topics 1, 2; D-07 |
| P-3 | calibration described | not enough detail to tell | Topic 1 |
| P-4 | control for the effect | complies | E-03; empty framework |
| P-5 | alternatives tested by measurement | departs | E-02, D-06 |
| P-6 | processing described | complies | Topic 2 |
| P-7 | evidence proportionate to tier 3 | departs | D-06, F-02 |
| P-8 | conclusions match results | departs | F-01, F-05 |
| P-9 | consistency across text and SI | departs | Topic 6 |
| P-10 | numbers of cells and runs | complies | S2, S6 |
| P-11 | quantified spectral agreement | departs | Topic 3; B-01 |
| P-12 | potentials benchmarked for property | departs | Topic 3; B-05 |
| P-13 | sampling and temperature | departs | Topic 5 |
| P-14 | calibration tested independently | departs | Topic 4; D-05 |

## Effect on verdicts

No verdict changed.
