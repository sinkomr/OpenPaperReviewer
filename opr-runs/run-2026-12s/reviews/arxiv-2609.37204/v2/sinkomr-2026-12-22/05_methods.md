# Phase 5: Methods deep-dive

## Topic 1: Pulsed depression measurements
**What the paper does.** 100 ms identical pulses, 100 mV read, initial state re-prepared by a loop sequence (pp. 5-6, 11). Six trains per device.
**What standard practice requires.** Repeated trains and several devices, with the measurement protocol fully stated [C-007].
**Assessment.** Sound: non-volatile read after each pulse, both polarities, raw G(N) plotted. Gap: one train per condition, order not stated, pulse interval not stated, no repeat.
**Claims affected.** C-03, C-04, C-08, D-01.
**What would close it.** Interleaved repeats of the three amplitudes on several devices with equal pulse numbers.

## Topic 2: Normalization and pulse windows
**What the paper does.** Each trace is normalized to its own last point; windows run from 4 to 130 pulses (p. 14).
**What standard practice requires.** Comparison over a common window or to a common saturated value.
**Assessment.** Sound for the main device, where every trace reaches the same 9-10 mS floor and the SI repeats the widths at a common reference conductance. Gap for the second device (10 against 90-100 pulses, not saturated) and for the model.
**Claims affected.** D-01, D-02, E-01, E-02.
**What would close it.** Equal pulse numbers at every amplitude.

## Topic 3: Coupled-state model
**What the paper does.** Ten parameters per device fitted jointly, with penalty terms on N50, W10-90 and D5 (SI p. S6); leave-one-out and held-out tests; single-state baseline.
**What standard practice requires.** A state model should reproduce the measured observable, not only a rescaled version.
**Assessment.** Sound: held-out tests and a baseline are shown, and limits are stated. Gap: the fitted model moves conductance by 1-8 % of its range at 1.5-1.7 V against 100 % at 1.3 V (review calculation from Table S1), opposite to the data. The metric penalties act on rescaled curves. Several second-device parameters sit at their bounds (stated).
**Claims affected.** E-01, E-02, E-03.
**What would close it.** A fit to G(N) with common Gmin, Gmax and beta.

## Topic 4: Electrical circuit
**What the paper does.** Two-probe pulsed measurement with Pt electrodes; low-resistance state 25-40 Ω; currents up to about 0.1 A (Figs. 3, S1).
**What standard practice requires.** Statement of compliance and series resistance [C-007].
**Assessment.** Gap: neither is stated. At tens of ohms, electrode and lead resistance may take part of the applied voltage, by a state-dependent fraction, and heating is possible (stated by the paper).
**Claims affected.** C-08, F-02, F-05.
**What would close it.** Measure series resistance on a shorted structure and report the voltage across the junction.

## Topic 5: Controls and structural characterization
**What the paper does.** Masked same-film reference; STEM-HAADF/EDS on pristine devices.
**What standard practice requires.** A control differing only in the factor under test; post-operation analysis for claims about what moves during operation.
**Assessment.** Sound: same-film reference is a good design. Gap: it also differs in sputter exposure and oxide stoichiometry, and no cycled device is analysed.
**Claims affected.** A-05, B-09, F-01, F-03, F-04.
**What would close it.** Plasma-exposed Ag-free control; post-cycling EDS.

## Topic 6: Neural-network simulation
**What the paper does.** 784-100-10 network, Manhattan-type updates, fitted 100-entry tables, 100 realizations, window-matching control (pp. 19-22, SI III-IV).
**What standard practice requires.** Tables tied to measured data and a control isolating the variable.
**Assessment.** Sound: spread reported, window control done, limits worded as simulation. Gap: some fit constants differ from the measured curves (G-01); no device noise.
**Claims affected.** G-01 to G-08.
**What would close it.** Release code and tables; use measured cycle-to-cycle statistics.

## Topic 7: Data and code availability
**What the paper does.** No availability statement was found.
**What standard practice requires.** Data and code with an identifier or a reason.
**Assessment.** Gap.
**Claims affected.** E-01 to E-03, G-02 to G-06.
**What would close it.** Deposit the G(N) traces, fit code and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on derived values | departs | A-05, C-10; Topic 5 |
| P-3 | Matched control without Ag | departs | F-01; Topic 5 |
| P-4 | Processing disclosed and robust | complies | Topic 2 (disclosed; not all features survive) |
| P-5 | Conclusions match results | departs | C-04, D-01 |
| P-6 | Consistency across sections | departs | C-02, H-01 |
| P-7 | Devices and repeats | departs | Topic 1 |
| P-8 | Repeated, ordered pulse trains | departs | C-04; Topic 1 |
| P-9 | Equal windows or saturation | departs | D-01; Topic 2 |
| P-10 | Voltage across active region | not enough detail to tell | Topic 4 |
| P-11 | Model reproduces conductance | departs | E-01, E-02; Topic 3 |
| P-12 | Simulation isolates variable | complies | G-05, G-08; Topic 6 |

## Effect on verdicts

No verdict changed.
