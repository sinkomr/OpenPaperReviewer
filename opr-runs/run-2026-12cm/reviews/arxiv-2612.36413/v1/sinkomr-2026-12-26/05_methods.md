# Phase 5: Methods

## Topic 1: Absolute noise calibration

**What the paper does.** Sec. VI, Eqs. (5)-(9): transistor sweep of R at one temperature; P_bg from R to 0, S_I^Amp from the high-R slope, G(R) from the model (Fig. 5).

**What standard practice requires.** A check of the absolute scale: a junction of known F (Au, F = 1) [C-003, C-004] or a temperature series [C-006], with uncertainties.

**Assessment.** Gap. The shape is well constrained by Fig. 5(d), and Johnson noise at the assumed 4.2 K sets the absolute scale. That scale has no independent test (one temperature, no thermometer reading given); the Au junction gives 0.61.

**Claims affected.** C-05, D-02, D-03, E-02.

**What would close it.** Known-F junction or temperature series; error budget for G, R, T, detector conversion.

## Topic 2: Data processing and selection

**What the paper does.** Sec. V: half-period splitting, channel delays, block averaging, two-stage rejection on I-V mean-square distance.

**What standard practice requires.** Parameters and rejected fraction stated; result shown with and without selection.

**Assessment.** Gap for parameters; sound in design: integer samples per period, forward/backward comparison shown to agree (Figs. 6, 7).

**Claims affected.** C-03, D-04.

**What would close it.** D_crit values, channel shifts, rejected fraction, F without rejection.

## Topic 3: Tunnel-current electronics and control

**What the paper does.** Two-stage converter, Lambert-W linearized PI feedback, touch scanning (Secs. II-IV).

**What standard practice requires.** Measured transfer function, loop response and noise floor.

**Assessment.** Step response shown and consistent with 20 kHz; schematic capacitance inconsistent with it; loop time and current noise floor not shown. Whether V is corrected for the 100 kOhm bias resistor (about 1.4 mV at 14 nA, 8 % of 18.5 mV) is not stated; F, taken from S_I/2eI, is insensitive to this at high bias.

**Claims affected.** A-02, A-03, B-04.

**What would close it.** Built component values, loop step response, statement on the voltage correction.

## Topic 4: Imaging and positioning

**What the paper does.** Capacitive maps (Fig. 2), touch-scan topography (Fig. 3).

**What standard practice requires.** Length calibration and a measured resolution.

**Assessment.** Imaging is shown at three temperatures. Capacitive axes are in steps; Fig. 3(c) units are wrong; no resolution figure from an edge profile.

**Claims affected.** B-01, B-02, B-07, B-08.

**What would close it.** Axes in length units; edge-width analysis.

## Topic 5: Samples, statistics and replication

**What the paper does.** One noise curve on one Au junction; six consecutive traces on one Bi2212 junction.

**What standard practice requires.** Several junctions or resistances; uncertainties.

**Assessment.** Gap. The six traces show time stability, not independent junctions. Adequate for a demonstration of signal, not for an F value.

**Claims affected.** D-02, D-03, D-07.

**What would close it.** F against junction resistance over several sites and tips.

## Topic 6: Consistency of units and availability

**What the paper does.** Figures 3, 5; no data or code statement.

**Assessment.** Gap: Fig. 3(c) axes, Fig. 5(c) units, "Fig. 7(b)" for 7(c), NbSe2 panel b.3 (text) against b.2 (caption), Fig. 5(b) sweep frequency. No data availability statement. Recomputed F from Figs. 6(c) and 7(c) agrees with the printed values.

**Claims affected.** B-08, C-08, C-01.

**What would close it.** Corrected labels; data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on quantities | departs | D-02, D-03 |
| P-3 | calibration described | complies | C-04; Topic 1 |
| P-4 | control with known answer | departs | C-05 |
| P-5 | alternatives tested | departs | D-07 |
| P-6 | processing described, robust | not enough detail to tell | C-03; Topic 2 |
| P-7 | conclusions match results | departs | E-01, E-02 |
| P-8 | values against known limits | departs | D-02; departure from F = 1 is noted by the paper but not tested |
| P-9 | units and references consistent | departs | Topic 6 |
| P-10 | number of junctions, exclusions | departs | Topic 5 |
| P-11 | gain checked on F = 1 junction | departs | C-05 |
| P-12 | zero-bias or temperature check | departs | C-05 |
| P-13 | finite junction and series resistance | not enough detail to tell | C-07; Topic 3 |
| P-14 | resolution measured | departs | B-07, B-08 |

## Effect on verdicts

No verdict changed.
