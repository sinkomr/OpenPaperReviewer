# Phase 5: Methods deep-dive

## Topic 1: NMOS characterisation
**What the paper does.** Id-Vg and extracted Vth, SS, Ron, Id,sat on one reference and two processed dies (Fig. 2, Table I).
**What standard practice requires.** A reference die, several dies, stated floors.
**Assessment.** Sound as a survival test, with a reference die and three geometries. Gaps: one reference die, die-to-die spread unmeasured (stated), floor and extraction methods not given, no output curves shown although mentioned.
**Claims affected.** A-03 to A-07.
**What would close it.** Several dies and stated extraction and range settings.

## Topic 2: Conduction, area scaling and PUND
**What the paper does.** DC current density against area (Fig. 4a); PUND on one device (Fig. 4b).
**What standard practice requires.** Area scaling discriminates filaments, not ferroelectricity [C-004]; charge loops need separation from leakage [C-005].
**Assessment.** Using both PUND and area scaling is good practice. Gaps: 2.5× area range; PUND waveform, delays and device state not stated; one device; no diffraction.
**Claims affected.** C-01, C-02, C-04.
**What would close it.** Waveform, transients, frequency series, GIXRD.

## Topic 3: Pulsed weight update, retention and variability
**What the paper does.** Amplitude-ramped pulses with −0.5 V read, four or five cycles; 2 h retention on three devices (Figs. 3, 5, 6).
**What standard practice requires.** Defined metrics, device counts and pulse widths quoted with voltages.
**Assessment.** Sound in showing wake-up, four pulse widths and both anneal temperatures. Gaps: variability and ± undefined, device count at 500 °C not given, normalised w hides absolute conductance and on/off per device, Fig. 5(b) labels exchanged.
**Claims affected.** B-04, C-03, D-01 to D-04.
**What would close it.** A per-condition table with n, definitions and absolute conductance.

## Topic 4: Linearity comparison
**What the paper does.** Normalises each branch to its first and last pulse (Fig. 6b) and takes the derivative.
**What standard practice requires.** Windows chosen by one rule (unverified judgement, P-16).
**Assessment.** Gap: the measure depends on how much of the chosen range lies outside the transition. A trimmed-window re-analysis of the vector data (D-07) removes the 500 °C advantage. The 500 °C branches also have about 0.1 V spacing (13 points) against the 25 mV stated.
**Claims affected.** D-07, E-02, E-03.
**What would close it.** Matched-window fits and a nonlinearity metric.

## Topic 5: Training simulation
**What the paper does.** aihwkit PiecewiseStepDevice fits, MNIST, three seeds (Table II).
**What standard practice requires.** Device parameters are user inputs and need tracing to data [C-006].
**Assessment.** Holding noise equal to isolate curve shape is a clear design and is stated. Gaps: origin of the values, fits not shown, no code.
**Claims affected.** E-01 to E-04.
**What would close it.** Configuration file, fitted curves, per-chip noise.

## Topic 6: Availability
**What the paper does.** No data or code statement.
**What standard practice requires.** A repository or a reason.
**Assessment.** Gap; the digitisations in this review would be unnecessary with the data.
**Claims affected.** none directly.
**What would close it.** Deposit raw I-V, pulse data and simulation scripts.

## Checklist close-out
| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | B-04; Topic 5 |
| P-3 | Uncertainties defined | departs | D-03, D-04 |
| P-4 | Floors and calibration | not enough detail to tell | A-06 |
| P-5 | Controls present | complies | A-03; B-02 |
| P-6 | Alternatives tested | departs | C-05 |
| P-7 | Numbers consistent | departs | A-05, D-01, D-03 |
| P-8 | Numbers recomputable | departs | C-02, D-06 |
| P-9 | Figures match text | departs | A-06, C-03 |
| P-10 | Evidence proportionate | departs | C-04, E-03 |
| P-11 | Independent units stated | departs | D-05, E-03 |
| P-12 | Windows disclosed | complies | D-07 (ranges are given) |
| P-13 | Area scaling read correctly | departs | C-04 |
| P-14 | PUND fully specified | departs | C-02 |
| P-15 | Conductance tied to polarisation | departs | C-05 |
| P-16 | Matched windows | departs | D-07 |
| P-17 | Simulation parameters traced | departs | E-02 |

## Effect on verdicts
No verdict changed.
