# Group D: Gate control, latching and slew rate

### D-01: Gate lowers breakover voltage

**Claim (verbatim).** "Increasing CG (i) lowers the snapback voltage (VBO)" (p. 6, Figs 2a and 2e)

**Internal evidence.** VBO falls 54, 46, 37, 28, 23 V for gate 0 to 8 V in Fig. 2a. Medians in Fig. 2e fall 27, 22, 17, 12 V over about 15 devices, with wide overlap. The blocking branches of Fig. 2a differ from those of Figs 2f and 3a, so the problem described in D-02 does not remove this result. Fig. 2i shows 50 V at gate 8 V, more than twice the largest value in Fig. 2e (23 V), and this is not explained.

**Literature.** This is how a gated thyristor behaves.

**Alternatives.** A third contact injecting current can lower the voltage by other routes; that concerns mechanism.

**Standard practice.** Statistics are given (P-5).

**Strongest reading.** A positive control-gate voltage lowers the breakover voltage in the population measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 2e
- **Summary:** One device and statistics over about 15 devices both show breakover voltage falling with gate voltage.

### D-02: Gate lowers holding voltage

**Claim (verbatim).** "A positive CG voltage also reduces the band-bending and the potential barrier across J3, leading to a decrease in VH with increasing CG." (pp. 6-7, Fig. 2a)

**Internal evidence.** Reading eight current levels from 0.05 to 0.48 µA at 400 dpi, the five on-state branches of Fig. 2a (gate 0, 2, 4, 6, 8 V), the five of Fig. 2f (five slew rates) and five of the eight in Fig. 3a (RT, 40, 60, 80, 100 °C at gate +2 V) lie at the same voltages. The largest difference is 0.11 V over a 5.5-21 V range, about one pixel of Figs 2a and 2f (0.10 and 0.14 V); Fig. 3a was read from the vector paths in the PDF. At 0.4 µA they read 5.6/7.5/10.9/15.7/19.1 V, 5.5/7.4/10.8/15.7/19.1 V and 5.6/7.6/10.9/15.8/19.1 V. The same five traces therefore appear as the effect of gate voltage, of slew rate and of temperature. Only the parts below breakover differ. The paper does not say that a panel reuses data. No statistics of VH against gate voltage are given.

**Literature.** Not needed.

**Alternatives.** At most one of the three labels can describe these branches unless the coincidence is explained.

**Standard practice.** Separate measurements differ in their fine detail (P-2).

**Strongest reading.** None for VH until the source of the traces is known.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 2f; Fig. 3a
- **Would settle it:** The raw data files for Figs 2a, 2f and 3a.
- **Summary:** The on-state branches shown as gate dependence coincide with those shown as slew-rate and temperature dependence.

### D-03: Slew-rate dependence

**Claim (verbatim).** "reveals that both VBO and VH decrease with increasing dIAK/dt (Fig. 2f)" (p. 7, Figs 2f and 2g)

**Internal evidence.** VBO: medians in Fig. 2g fall from 55 to 18 V over about ten devices, and Fig. 2f shows 58 to 22 V. VH: the only evidence is the on-state branches of Fig. 2f, which coincide with those of Figs 2a and 3a to within 0.11 V (see D-02).

**Literature.** Not needed.

**Alternatives.** For VBO, incomplete charging of cable and pad capacitance: at 0.1 µA/s, 10 nA is reached in 0.1 s with 0.5 nC delivered, which charges only 23 pF to 22 V. Guarding is not described.

**Standard practice.** Capacitance of the set-up and a dwell test (P-9).

**Strongest reading.** The apparent VBO falls with faster current ramps; the VH trend is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f; Fig. 2g; Fig. 2a; Fig. 3a
- **Would settle it:** Raw data for Fig. 2f and a sweep on a known resistor at the same rates.
- **Summary:** The breakover trend has statistics; the holding-voltage trend rests on traces that also appear under other labels.

### D-04: Cause of the slew-rate effect

**Claim (verbatim).** "the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing" (p. 7)

**Internal evidence.** The ramps last 0.1 s to tens of seconds before breakover. A depletion edge that lags on that scale would need slow traps, which the text does not mention. No capacitance or transient is shown.

**Literature.** None cited.

**Alternatives.** Set-up capacitance (D-03); slow oxide or defect traps.

**Standard practice.** A transient measurement with known capacitance (P-9).

**Strongest reading.** Something in the device or set-up responds on a scale of 0.1-10 s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, asserted
- **Would settle it:** Breakover against ramp rate with added known capacitance.
- **Summary:** No evidence is offered, and the ramps are far slower than depletion-edge motion without traps.

### D-05: Slow ramps minimize the drop

**Claim (verbatim).** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)." (p. 7)

**Internal evidence.** The inset of Fig. 2f shows the opposite: ΔV is about 25 V at the slowest ramp and 6 V at the fastest. The caption and the preceding sentence also say that ΔV grows as the ramp slows. The on-state voltage is highest, 19 V, at the slowest ramp. No heating or stability data are shown.

**Literature.** Not needed.

**Alternatives.** A slip of wording.

**Standard practice.** Not applicable.

**Strongest reading.** A lower dI/dt raises ΔV in Fig. 2f.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f inset; Fig. 2 caption
- **Would settle it:** Correct the sentence, or show the heating data.
- **Summary:** The inset of Fig. 2f shows the voltage drop growing, not shrinking, as the ramp slows.

### D-06: Latching after a gate pulse

**Claim (verbatim).** "The device remains ON even after removing the CG, establishing successful latching." (Abstract; p. 7, Fig. 2c)

**Internal evidence.** Fig. 2c plots traces for gate pulses of 0, 1 and 2 V, read after the pulse. They nearly coincide: the on-state voltages agree within about 0.2 V, breakover is at about 19, 18.5 and 17.5 V, and the breakover current is the same. The small shift in breakover voltage shows that the pulse has some effect, but there is no anode current at which the pulsed device is on and the unpulsed one is off. The trace with no pulse switches in the same way, so the figure does not show a state set by the gate and kept after it is removed. The anode is a current source, which by itself fixes which branch the device sits on above breakover. No time trace of voltage before, during and after a pulse is shown.

**Literature.** Not needed.

**Alternatives.** Switching by the anode current alone, as the 0 V trace shows.

**Standard practice.** Anode bias below breakover, a gate pulse, and a voltage-time trace that stays low afterwards, with a no-pulse control (P-7).

**Strongest reading.** The device is in its low-voltage branch above breakover whether or not the gate is pulsed; that is not latching by the gate in any form. Hysteresis under constant gate is a separate result and stands (D-07).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; p. 7
- **Would settle it:** Voltage against time at an anode current below breakover, with and without a gate pulse.
- **Summary:** The trace with no gate pulse switches like the pulsed ones, so gate-set latching is not shown; hysteresis is (D-07).

### D-07: Bistability under constant gate

**Claim (verbatim).** "a reduction in the IAK below the holding current prevents the device from returning to its non-conducting or blocking state" (Abstract; pp. 7-8, Fig. 2i)

**Internal evidence.** In the log inset of Fig. 2i the downward sweep stays at about 1-2 V from 500 nA to 1 nA, while the upward sweep needs about 5 V at 5 nA and 50 V at 10 nA. Two voltages at one current is bistability. It is one device at gate 8 V.

**Literature.** Not needed.

**Alternatives.** Trapped charge could also hold the low-voltage state; this affects the cause, not the observation.

**Standard practice.** Repeat cycles and more devices would be good to have.

**Strongest reading.** At gate 8 V the device has two states between about 3 and 10 nA, depending on history.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i
- **Summary:** The dual sweep shows two voltages at the same current, which is bistability, in one device at gate 8 V.

### D-08: Latching current exceeds holding current

**Claim (verbatim).** "the latching current exceeds the holding current, consistent with conventional thyristors" (p. 7, Fig. 2h)

**Internal evidence.** The text says the holding current is found by decreasing the current until the device turns off. The inset labelled holding current shows the same points as the lower part of the main panel, including the blocking branch and the 4.9 V breakover at 2.5 nA. Both currents, 5 and 3.2 nA, are marked on one curve. The 5 nA line marks no feature. A downward sweep would not retrace the blocking branch if the device were bistable, as in Fig. 2i.

**Literature.** Not needed.

**Alternatives.** Both values are arbitrary marks on one sweep.

**Standard practice.** An upward sweep with the gate removed, and a separate downward sweep.

**Strongest reading.** Breakover occurs at 2.5 nA and the low-voltage branch is reached near 3.2 nA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h and inset; p. 7
- **Would settle it:** The downward sweep used to find the holding current.
- **Summary:** The holding-current inset repeats the points of the main curve, so no separate downward sweep is shown.

### D-09: Constant snapback current as evidence

**Claim (verbatim).** "confirms the space-charge-modulation-induced snapback, wherein a threshold current density is required to collapse the J2 space-charge region" (p. 7)

**Internal evidence.** Breakover is at about 24 nA for every gate voltage in Fig. 2a, and also for every temperature from 21 to 160 °C in Fig. 3a. A constant current is observed. But the breakover current is 0.1, 2.5, 5.5, 10, 24 nA and 15 µA in different figures, which is hard to call "an intrinsic device property".

**Literature.** None cited.

**Alternatives.** A step or range change of the source meter at a fixed current; a threshold set by trap filling. This reviewer has no evidence for either.

**Standard practice.** Repeat with a different current range and step.

**Strongest reading.** In one data set the breakover current does not change with gate voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 3a; p. 7
- **Would settle it:** Breakover current density for devices of known width with two source-meter ranges.
- **Summary:** A constant current is compatible with the mechanism but does not confirm it; it varies over five decades between figures.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-07
- Registry changes made in this phase: none
