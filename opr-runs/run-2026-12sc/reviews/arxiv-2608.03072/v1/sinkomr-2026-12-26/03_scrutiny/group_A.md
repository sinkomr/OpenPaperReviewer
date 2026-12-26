# Phase 3: Group A, Samples and set-up

### A-01: flake thickness

**Check.** Stated as approximate, from optical contrast calibrated by AFM on SiO2/Si (p. 3). No uncertainty or layer number is given; the transfer of the calibration to a flake on diamond is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** Approximate value with a stated route.

### A-02: sweeps coincide

**Check.** Fig. 1D shows the four branches overlying at 6.7 GPa. This is one loading; other pressures show only the outgoing branches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1D
- **Summary:** The four branches overlie in Fig. 1D.

### A-03: thermal effects negligible

**Claim (verbatim).** "indicating that the impact of thermal and capacitance effects [31,33] is negligible during the test" (II, p. 3)

**Internal evidence.** Fig. 1D shows no hysteresis between outgoing and return branches.

**Literature.** The paper cites refs 31 and 33 for capacitance effects. Ref 37, which the paper also cites, attributes a field-free diode in FeSe to a thermoelectric gradient [C-004].

**Alternatives.** Absence of hysteresis argues against history-dependent self-heating and capacitive (underdamped) effects. A heat source that is odd in current and reaches steady state faster than the sweep (Peltier at contacts, thermoelectric gradients) gives Ic+ ≠ |Ic−| with identical outgoing and return branches.

**Standard practice.** P-14 asks for pulsed or rate-dependent measurements, contact resistances or heater controls; none is shown. Currents are 3-4 mA with about 3 mV just above the step, so milliohm-to-ohm contact heating is not obviously small.

**Strongest reading.** Hysteretic heating and capacitance effects are not visible at 6.7 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1D; C-004
- **Would settle it:** Ic+ and |Ic−| with short pulses of varied width and duty cycle, plus an on-chip heater or thermometer test.
- **Summary:** Branch overlap excludes hysteresis, not current-odd heating.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
