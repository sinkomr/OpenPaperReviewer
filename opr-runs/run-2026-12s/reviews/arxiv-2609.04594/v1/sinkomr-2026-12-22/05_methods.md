# Phase 5: Methods deep-dive

## Topic 1: Current-driven switching and Hall readout

**What the paper does.** Hysteresis in current at ±600 Oe (Fig. 1c), field loops with a 0.1 mA sense current (Fig. 1e).

**What standard practice requires.** Stated pulse width, sweeps and device count.

**Assessment.** Sound in showing deterministic, field-sign-dependent switching; gap in the unstated conditions.

**Claims affected.** A-02, B-03.

**What would close it.** Pulse widths, read delay, device and cycle numbers.

## Topic 2: Pulse-width fit and energy extrapolation

**What the paper does.** Logarithmic fit from 50 µs to 10 ms, extrapolated to 1 ns and to a 50 x 100 nm cell (p. 2).

**What standard practice requires.** A model valid at the quoted pulse width; short pulses enter a different regime [C-004].

**Assessment.** Gap: the Δ values disagree with the plot, no resistance is stated, and the range is not reached.

**Claims affected.** A-07, C-01, C-02.

**What would close it.** Nanosecond switching data, fit parameters with uncertainties, measured resistivity.

## Topic 3: Loop shift and mechanism

**What the paper does.** H_DMI^z from the loop shift versus H_x (Fig. 1e,f).

**What standard practice requires.** Loop-shift analysis normally compares the shift with current and in-plane field [C-011]; alignment should be checked.

**Assessment.** The odd-in-H_x shift is shown; gap in alignment, controls and quantitative link to the asymmetry.

**Claims affected.** E-07, E-06, A-05.

**What would close it.** Angle calibration, a low-DMI control, shift versus current.

## Topic 4: Logic demonstration

**What the paper does.** Summed currents of +4, -2, -8 mA at ±600 Oe, about 25 points per state (Figs. 2-4).

**What standard practice requires.** Every input from both prior states over cycles with error rates (unverified judgement).

**Assessment.** Figs. 2, 3 and the NIMP and RNIMP traces are consistent with Fig. 1c. The IMP and RIMP traces are not. No error rates, pulse width or two-source operation is stated.

**Claims affected.** B-01, B-04, B-05, B-02.

**What would close it.** Raw time sequences with write pulses and reads for all sixteen functions, from two sources.

## Topic 5: Proposed cascaded devices

**What the paper does.** Schematics and truth tables (Fig. 5).

**What standard practice requires.** A defined signal path between stages, and a simulation of at least the circuit [C-006].

**Assessment.** Gap: no interface stage, no simulation, conflicting encodings, margins at threshold.

**Claims affected.** D-01 to D-05, D-07.

**What would close it.** Circuit simulation with peripherals.

## Topic 6: Data availability

**What the paper does.** "All data are present in the paper."

**What standard practice requires.** Deposited numerical data (core card C-AVAILABILITY).

**Assessment.** Gap: only plotted points; no code or raw sequences.

**Claims affected.** none.

**What would close it.** Deposit of raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Same values and definitions | departs | A-05, B-06, D-03 |
| P-3 | Recomputable derived numbers | departs | A-07, C-01 |
| P-4 | Figures and panels agree | departs | B-04, B-05 |
| P-5 | Control without the effect | departs | E-06, E-07 |
| P-6 | Alternatives tested | departs | E-07 |
| P-7 | Evidence proportional to claim | departs | C-02, E-01, E-02 |
| P-8 | Conclusions traceable | departs | E-03, E-04 |
| P-9 | Uncertainties given | departs | A-07, C-01 |
| P-10 | Fitting steps described | not enough detail to tell | Topic 2 |
| P-11 | Cycle numbers and error rates | departs | B-01, Topic 4 |
| P-12 | Extrapolation to 1 ns | departs | C-01, C-02 |
| P-13 | Loop shift separates DMI | departs | E-07, Topic 3 |
| P-14 | Both prior states, many cycles | departs | B-03, Topic 4 |
| P-15 | Stage-to-stage signal path | departs | D-02, D-05 |

## Effect on verdicts

No verdict changed.
