# Phase 5: Methods

## Topic 1: frequency-domain transmission and crosstalk removal

**What the paper does.** VNA transmission from an ohmic contact or gate to a downstream contact, with direct coupling measured at reversed field and subtracted (p. 2).

**What standard practice requires.** A null that keeps the electrical environment and removes the signal; a stated reference plane.

**Assessment.** Sound for the null: reversing chirality is a clean control. Gap: no line calibration, so only ratios are interpretable, and the two input lines are assumed equal.

**Claims affected.** A-05, C-02.

**What would close it.** Line transmissions to a common plane; raw and crosstalk traces shown.

## Topic 2: normalisation by ohmic excitation

**What the paper does.** T_r = T_gate/T_ohmic at the same V_off, with propagation taken as equal and its error bounded (Eqs. (1), (2)).

**What standard practice requires.** The ratio should follow from the same circuit that is later fitted, including what the gate does to the reference wave [C-001].

**Assessment.** Gap. The idea of using contact injection to remove the common chain is useful, and the propagation error is estimated. The gate, however, loads the reference path, and this does not cancel within the paper's own node model.

**Claims affected.** C-04, D-01, D-02, E-05.

**What would close it.** A joint model of gate and ohmic transmissions; the depleted-gate trace as an unscreened reference.

## Topic 3: circuit model and fitting

**What the paper does.** A two-parameter single-pole fit per field at +0.4 V, and a line at −0.4 V (Eq. (4), Fig. 3).

**What standard practice requires.** A lumped element only for small accumulated phase, otherwise a distributed one [C-001]; stated fit range; residuals and parameter correlation.

**Assessment.** Gap. The single pole describes the ratio well at 1–4 T. Its validity condition is not met across the range, the fit range is not stated, the 5 T fit is systematically off, and A and C_g each scatter by about 16 % from field to field in Fig. 3(c).

**Claims affected.** C-06, D-01, D-06.

**What would close it.** Distributed model with loss; fit ranges, residuals and covariances.

## Topic 4: capacitance benchmark

**What the paper does.** Compares C_g with a parallel plate over the whole gate (p. 4).

**What standard practice requires.** Capacitance per unit length from the edge-channel width, and a velocity check [C-001, C-002, C-003].

**Assessment.** Gap. The low-frequency slope does show a large coupling (A C_g about 630 fF), but the implied velocity, about 2 km/s, is very low for a gated edge mode and the way the interior charges is not discussed.

**Claims affected.** D-02, E-02.

**What would close it.** Length or width dependence, or a time-of-flight delay through the gate.

## Topic 5: time-domain measurement

**What the paper does.** 5 ns, 100 mV pulses on the gate at 1.5 K, amplified 20 MHz–3 GHz (p. 2).

**What standard practice requires.** The input waveform through the same chain, or a predicted waveform.

**Assessment.** Gap. The contrast between the two traces is clear. No input trace or prediction is given; the temperature and drive differ from the frequency-domain runs, and the amplifier cut-off is comparable to the fitted time constant.

**Claims affected.** B-07, E-03.

**What would close it.** Overlay of input, data and model for several offsets.

## Topic 6: statistics, uncertainty and availability

**What the paper does.** Means and standard deviations over ten fields; data on request; one device shown.

**What standard practice requires.** Uncertainty including systematic terms; number of devices and cooldowns.

**Assessment.** Gap, minor in itself. The reproducibility across fields is informative. The figures in the PDF are vector graphics, which made an independent refit possible.

**Claims affected.** D-01, D-06.

**What would close it.** Deposited traces and a systematic error budget.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6; data on request only |
| P-2 | Uncertainties and propagation | departs | D-01, D-06; Topic 6 |
| P-3 | RF calibration described | departs | C-02; Topic 1 |
| P-4 | Crosstalk and chain controls | complies | A-05; Topic 1 |
| P-5 | Ratios and fit choices justified | departs | C-04, D-01 |
| P-6 | Evidence proportionate to claims | departs | D-02, E-02, E-05 |
| P-7 | Text, figures, captions agree | departs | Fig. 2(b) and 2(c) offsets; C-05 |
| P-8 | Devices, repeats, scatter | not enough detail to tell | Topic 6 |
| P-9 | Lumped-element validity | departs | C-06; Topic 3 |
| P-10 | Edge width and velocity check | departs | D-02; Topic 4 |
| P-11 | Normalisation and gate loading | departs | C-04; Topic 2 |
| P-12 | Time traces against input or model | departs | B-07, E-03; Topic 5 |
| P-13 | Drive linearity near pinch-off | departs | E-04 |

## Effect on verdicts

No verdict changed.
