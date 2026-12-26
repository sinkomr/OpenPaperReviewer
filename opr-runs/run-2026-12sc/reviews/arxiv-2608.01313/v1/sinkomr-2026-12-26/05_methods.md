# Phase 5: Methods deep-dive

## Topic 1: DC interference and rectification

**What the paper does.** Current-biased dV/dI maps versus flux and gate, both sweep directions, square-wave rectification (Figs. 1, S1, S6).

**What standard practice requires.** Symmetry check at zero and half flux; both polarities.

**Assessment.** Sound. The diode effect vanishes where expected, sweep directions agree, and a second device repeats it. No switching statistics or uncertainties.

**Claims affected.** A-01, A-02, A-04

**What would close it.** Uncertainty on I_sw and eta.

## Topic 2: Shapiro maps and switching-current extraction

**What the paper does.** Maps versus generator power; I_sw of the zeroth step extracted (Figs. 2, 3, S4, S5).

**What standard practice requires.** Threshold, bias step and repeats stated; resolution carried into eta.

**Assessment.** Gap. Neither threshold nor step is given; where I_sw is small, eta takes simple-ratio values. Branches that should mirror each other differ at 7.0 and 9.4 GHz.

**Claims affected.** C-02, C-05

**What would close it.** State the step and threshold; error bars on eta; flux sweeps at 7 and 9.4 GHz.

## Topic 3: Power axis

**What the paper does.** Generator output power; coupling unknown (p. 13).

**What standard practice requires.** Calibrate drive at the device, or compare against a device-defined scale [C-005].

**Assessment.** Gap. Within one frequency the axis is usable; between frequencies it is not. The Methods give "29 dBm attenuation", which should be 29 dB.

**Claims affected.** C-08

**What would close it.** Calibrate by node position or step widths.

## Topic 4: CPR extraction

**What the paper does.** Simultaneous fit of four 9.2 GHz maps below 6 dBm with the fast-driving expression; second fit to the dc pattern started from the first (SI Sec. 3).

**What standard practice requires.** Method used inside its validity range [C-006]; independent starts; uncertainties; printed parameters reproduce the data.

**Assessment.** Gap. Outside the validity range by the paper's own f_J; printed Table 1 does not reproduce eta(Phi); the two fits are not independent; Fig. S9 labels swapped; no uncertainties or units for phases.

**Claims affected.** D-02, D-03, D-04, D-05, D-09

**What would close it.** Refit with time-dependent RSJ; publish code, units and spread of solutions.

## Topic 5: RSJ simulation

**What the paper does.** Eq. (1) with the extracted CPR, Omega = 0.1, 0.6, 0.8, free power offset (Fig. 4).

**What standard practice requires.** Inputs stated; overlay with data; sensitivity to free parameters.

**Assessment.** Gap. f_J assumed, I_c and R_n not stated, no overlay. The qualitative adiabatic and first-reversal behaviour is reproducible (I re-ran it); the post-reversal behaviour at 9.2 GHz does not match.

**Claims affected.** E-01, E-02, E-05

**What would close it.** State inputs, scan f_J, overlay.

## Topic 6: Alternatives and loop inductance

**What the paper does.** Heating and nonequilibrium discussed as possible causes of deviations; inductance estimated at 301 pH and neglected.

**What standard practice requires.** Test or bound each alternative [C-004].

**Assessment.** Gap, mild. Heating and nonequilibrium are stated as untested by the paper; the screening effect of L is not quantified.

**Claims affected.** D-08, E-05

**What would close it.** Temperature or duty-cycle dependence; fit including L.

## Topic 7: Data and code availability

**What the paper does.** Raw data and plotting code on reasonable request (p. 14).

**What standard practice requires.** Deposited data and analysis code.

**Assessment.** Gap. Fitting and simulation code are not mentioned.

**Claims affected.** D-03, E-02

**What would close it.** Repository with data, fit and RSJ code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | uncertainties | departs | Topics 1, 4 |
| P-3 | I_sw extraction and resolution | departs | Topic 2; C-05 |
| P-4 | symmetry nulls | complies | A-01; C-02 |
| P-5 | alternatives tested | departs | Topic 6 |
| P-6 | values consistent | departs | B-04; D-03; D-04 |
| P-7 | figures match text | departs | D-09 |
| P-8 | devices and repeats | complies | A-05; C-07 |
| P-9 | scatter against resolution | not enough detail to tell | C-05; Topic 2 |
| P-10 | conclusions match results | departs | E-02; F-01 |
| P-11 | independent lines of evidence | complies | C-04 |
| P-12 | fast-driving validity | departs | D-02 |
| P-13 | independent dc check of CPR | departs | D-04 |
| P-14 | coupling-independent power axis | departs | C-08 |
| P-15 | simulation inputs stated | departs | E-01 |
| P-16 | loop screening | not enough detail to tell | D-08 |

## Effect on verdicts

No verdict changed.
