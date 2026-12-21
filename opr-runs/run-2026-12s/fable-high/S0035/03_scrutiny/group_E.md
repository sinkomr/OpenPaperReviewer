# Group E: Temperature dependence at positive gate bias

### E-01: VBO falls with temperature at CG = +2 V

**Check.** Fig. 3a and 3b show breakover moving from 61.2 V at room temperature to 53.8, 48.0, 39.8 and 29.2 V at 40 to 100 °C and lower above that. Fig. 3e gives medians of 57, 45, 35, 27, 22, 16, 12 and 10 V for 21 to 160 °C over about 10 points each. The fall is monotonic in the single device and in the medians. The order of temperatures and a return to 21 °C are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Breakover at CG = +2 V falls monotonically from about 57 V to 10 V between 21 and 160 °C in one device and in the medians of about ten points.

### E-02: The fall is caused by thermally induced leakage

**Claim (verbatim).** "However, with CG> 0V, VBO decreases as the thermally induced anode leakage current increases." (p. 8)

**Internal evidence.** Fig. 3c shows that at a given blocking voltage the current is higher at higher temperature (for example about 1.0 nA as printed at 23 V at 21 °C against about 2.2 nA at 80 °C), and E-01 shows the breakover voltage falling. Both parts are seen; that one causes the other is the usual account for a gated four-layer device and is not tested here. The paper does not explain why 2 V on the gate reverses the sign seen at CG = 0 V, where VBO rises by a factor of 2.4 over the same range (C-06), or show both signs in one device. The current axis of Fig. 3c appears to be a factor of ten below that of Fig. 3a and 3b: Fig. 3c reaches 61 V at 2.4 nA, Fig. 3a at about 23 nA.

**Literature.** None cited.

**Alternatives.** A change of the sample on heating in air (as in C-07) would also move VBO, in whichever direction the doping shifts.

**Standard practice.** Both gate conditions on the same device over one temperature cycle, with a return to the start (P-8, P-30).

**Strongest reading.** At CG = +2 V the blocking-state current rises and the breakover voltage falls with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a to 3c, 3e, Fig. 1g
- **Would settle it:** VBO against temperature at CG = 0 V and +2 V on one device in one cycle, with the 21 °C curves repeated at the end.
- **Summary:** Leakage rises and VBO falls with temperature at CG = +2 V; the causal link and the sign reversal relative to CG = 0 V are not tested.

### E-03: The on-state voltage falls with temperature

**Claim (verbatim).** "Device-to-device statistics showing the variation in forward ‘ON’ state voltage with increasing temperature, demonstrating a decreasing trend." (Fig. 3d caption; Fig. 3a)

**Internal evidence.** Fig. 3d shows 25.9, 22.6, 20.2, 16.9, 14.9, 13.8, 11.9 and 10.5 V for 21 to 160 °C with error bars of ± 0.7 to 1.3 V, a monotonic fall. The curves of Fig. 3a sit at 19.2, 15.9, 10.9, 7.6, 5.6, 4.5, 2.6 and 1.3 V at 0.45 µA. Read at the foot of the conducting branch (0.028 µA) they give 25.7, 22.5, 20.2, 16.7, 15.1, 13.6, 12.0 and 10.4 V, within 0.2 V of Fig. 3d at every temperature. The two panels therefore agree with each other, and the points of Fig. 3d coincide with the one set of curves in Fig. 3a. The current at which the on-state voltage is read, the number of devices and what the bars average are not stated. What weakens the claim is that the first five branches of Fig. 3a coincide within 0.2 V with the branches of Fig. 2a and 2f, labelled as gate-voltage and sweep-rate series (D-03); the curves at 120 to 160 °C appear only here. At CG = 0 V the on-state voltage rises with temperature (Fig. 1g, about 1.5 to 12.5 V), the opposite trend.

**Literature.** Not applicable.

**Alternatives.** As for D-03.

**Standard practice.** Separate data for separate measurements, and a stated definition and sample size for a plotted statistic (P-19, P-23, P-2); Fig. 2d shows VH scattering over 17 to 28 V between devices at one temperature.

**Strongest reading.** One set of curves at CG = +2 V shows the on-state voltage falling with temperature, in Fig. 3a and again in Fig. 3d. For RT to 100 °C the same branches carry other labels in Fig. 2a and 2f, and separate device statistics are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3d, Fig. 2a, Fig. 2f, Fig. 1g
- **Would settle it:** The per-device on-state voltages behind Fig. 3d with the definition used, and the source data of Fig. 3a.
- **Summary:** Fig. 3a and 3d agree and show a falling trend, but five of the eight branches coincide with those labelled as gate and sweep-rate series in Fig. 2a and 2f.

### E-04: Linear blocking characteristic from space-charge-limited conduction

**Claim (verbatim).** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38." (p. 8; Fig. 3c)

**Internal evidence.** Fig. 3c shows the 21 °C and 40 °C blocking branches as straight lines of current against voltage (21 °C: from 10 V, 0.58 nA to 61 V, 2.44 nA as printed). The quantity on the axis is the blocking voltage, not VBO. A straight line with an intercept is an ohmic leakage path with an offset.

**Literature.** Space-charge-limited current in a solid follows the Mott-Gurney law, J = (9/8) µ ε V²/D³ [C-006]: quadratic in voltage, not linear. Reference 38 could be confirmed only as a record [C-009]; its text was not reached, so what it says about linear characteristics is not known.

**Alternatives.** Ohmic leakage through the channel or along the surface in air.

**Standard practice.** A log-log plot of current against voltage, whose slope identifies the regime (P-8).

**Strongest reading.** Below about 40 °C the blocking-state current is linear in voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-006
- **Would settle it:** The blocking branch on log-log axes, with the fitted exponent.
- **Summary:** The blocking branch is linear, while space-charge-limited current is quadratic in voltage; the cited source could not be read.

### E-05: Stable operation up to 160 °C

**Claim (verbatim).** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness." (Conclusion, p. 11)

**Internal evidence.** Snapback curves are shown up to 160 °C at CG = +2 V (Fig. 3) and up to 120 °C at CG = 0 V (Fig. 1g). Over that range the breakover voltage changes by a factor of five (57 to 10 V) or 2.4 (29 to 71 V). No measurement of stability is reported: no repeated cycles, no time at temperature, no return to the initial curve, no count of devices that failed. All measurements were made in air.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Stability is shown by repeated switching at temperature and by recovery of the initial characteristics (P-14, P-30).

**Strongest reading.** Snapback curves could still be recorded at 160 °C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1g, Fig. 3
- **Would settle it:** Repeated switching cycles at 160 °C and the room-temperature curve after cooling.
- **Summary:** Snapback is recorded up to 160 °C, but no cycling, duration or recovery data support "stably" or "robustness".

### E-06: VBO can be precisely tuned by temperature

**Check.** The medians of Fig. 3e fall smoothly with temperature, so the breakover voltage can be shifted by heating. "Precisely" is not supported: at each temperature the points spread widely (45 to 69 V at 21 °C, 32 to 48 V at 60 °C) and neighbouring boxes overlap, and no repeatability on one device is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Would settle it:** Repeated temperature cycles on one device, giving the reproducibility of VBO at each temperature.
- **Summary:** Temperature shifts the breakover voltage smoothly, but the spread at each temperature does not show precise tuning.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
- Changed in Phase 7: E-03 rewritten; Fig. 3d agrees with Fig. 3a when the on-state voltage is read at 0.028 µA, so the mismatch first reported is withdrawn. Verdict and severity unchanged.
