# Phase 5: Methods

## Topic 1: The reference measurement

**What the paper does.** Compares |V_DS| below and above 6 mV on one circuit at 0.6 T (Sec. IV, Fig. 3).

**What standard practice requires.** Comparison with the sensor's own best conventional operation [C-002].

**Assessment.** Gap. The within-circuit comparison is clean in that device and field are fixed, and the step at threshold is visible; but the comparator is undercoupled and below threshold, and bias, current and drive headroom change together.

**Claims affected.** C-06, E-06, C-04.

**What would close it.** t_min at matched bias with the transition suppressed, and an optimised zero-field rfSET on the same device.

## Topic 2: rf readout settings and calibration

**What the paper does.** IQ traces at t_int = 637 µs; no drive power, frequency, demodulation settings or bias definition.

**What standard practice requires.** Stated and matched drive for each mode [C-002].

**Assessment.** Gap. The off-state IQ point differs by about 1.7 V between the -4.5 and -7.5 mV insets, and 200 kΩ filters cannot be reconciled with the quoted bias and current (B-08).

**Claims affected.** C-04, C-11, B-08.

**What would close it.** A settings table, a wiring diagram and the definition of V_DS.

## Topic 3: Sensitivity extraction and statistics

**What the paper does.** SNR from blob centres and widths; t_min = t_int/SNR; no repeats or error bars.

**What standard practice requires.** SNR against integration time, as in the earlier study of this platform [C-001].

**Assessment.** Gap for absolute values; ratios are less exposed. The inset separations and the quoted t_min are of a consistent order.

**Claims affected.** C-11, C-03, C-05.

**What would close it.** SNR(t_int) with repeats.

## Topic 4: Switching behaviour and dynamics

**What the paper does.** One-branch I-V; static gate points; no sweep direction.

**What standard practice requires.** Hysteresis, reset and response time for a switching detector (unverified judgement).

**Assessment.** Gap, partly acknowledged in Sec. VI. The dc switching data themselves are clear.

**Claims affected.** E-01, E-03, E-04, E-05, C-05.

**What would close it.** Up/down sweeps and pulsed-gate time traces.

## Topic 5: Circuit model

**What the paper does.** Linear two-state QUCS model with zero-field L_K, fitted R_parasitic, equal P_r (Sec. V).

**What standard practice requires.** A model that reproduces the measured resonance and respects each element's limits [C-002].

**Assessment.** Gap. The analytic forms of Eqs. 1 and 6 are sound; the inputs and drive constraint are not those of the device.

**Claims affected.** D-02, D-05, E-08.

**What would close it.** Fit at 0.6 T and include the film's critical current.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A repository or a stated reason.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit of Fig. 2 and 3 data and the netlist.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on values | departs | Topic 3 |
| P-2 | Calibration and definitions | departs | Topic 2; B-08 |
| P-3 | Control without transition | departs | Topic 1; C-06 |
| P-4 | Alternatives tested | not enough detail to tell | C-04 |
| P-5 | Processing described | not enough detail to tell | B-05 |
| P-6 | Conclusions match results | departs | E-01, E-06 |
| P-7 | Internal consistency | departs | B-04, B-08, D-04, D-07 |
| P-8 | Repeats and sample size | departs | Topic 3 |
| P-9 | Data and code | departs | Topic 6 |
| P-10 | SNR against integration time | departs | C-11 |
| P-11 | Drive and matching | departs | D-02, D-05 |
| P-12 | Benchmark against tuned rfSET | departs | C-06 |
| P-13 | Hysteresis, reset, speed | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
