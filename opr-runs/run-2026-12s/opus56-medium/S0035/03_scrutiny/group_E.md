# Group E: Temperature dependence

### E-01: Breakover falls with temperature under gate bias

**Check.** Fig. 3e gives medians falling from 57 V at 21 °C to about 11 V at 160 °C over about ten devices, and Fig. 3b shows the current at fixed voltage rising with temperature. The blocking branches differ from those of Fig. 2a, so the coincidence described in D-02 does not affect this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Fig. 3e
- **Summary:** Statistics over about ten devices show the fall, and blocking current rises with temperature.

### E-02: Linear blocking current

**Claim (verbatim).** "exhibiting a linear behavior up to 40 °C, followed by nonlinear deviation at higher temperatures" (Fig. 3 caption, p. 8; Fig. 3c)

**Internal evidence.** The shape is as described. The scale is not consistent: Fig. 3c, said to be the data of panel a, ends at 2.4 nA, while Figs 3a and 3b break over at about 24 nA with the same voltages (61, 54, 48, 40, 29 V).

**Literature.** Not needed.

**Alternatives.** A unit or factor-of-ten slip in one panel.

**Standard practice.** One scale per data set (P-4).

**Strongest reading.** The current is linear in voltage up to 40 °C, with an uncertain factor of ten.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. 3c
- **Would settle it:** State which current axis is right.
- **Summary:** The shape holds, but the current scale differs tenfold from panels a and b, said to be the same data.

### E-03: Space-charge-limited conduction

**Claim (verbatim).** "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction" (p. 8)

**Internal evidence.** No thickness, length or power-law analysis is shown. A linear dependence is what a resistor gives; the usual signature of space-charge-limited current is a square law (recalled, not checked in this run), so linearity alone does not point to it.

**Literature.** The abstract of reference 38 concerns blocking and forward drop of field-controlled thyristors from -30 to 200 °C; it does not mention this conduction law [C-007]. The full text was not read.

**Alternatives.** Ohmic leakage; velocity-saturated space-charge current.

**Standard practice.** Log-log slope and channel-length scaling.

**Strongest reading.** The low-temperature blocking current is linear in voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, no length scaling; C-007
- **Would settle it:** Channel-length dependence of the blocking current.
- **Summary:** Linearity alone does not identify space-charge-limited conduction, and no test is shown.

### E-04: On-state voltage falls with temperature

**Claim (verbatim).** "forward ON state voltage (Fig. 3d) and VBO (Fig. 3e) decrease with an increase in temperature" (p. 9, Figs 3a, 3d, 3e)

**Internal evidence.** VBO: supported by Fig. 3e. On-state voltage: Fig. 3d falls from 26 to 10.6 V, but the curves in Fig. 3a give 19 V at room temperature and 1.2 V at 160 °C, both far outside the error bars of Fig. 3d (about ±1.3 V and ±0.8 V). Five of the eight on-state branches in Fig. 3a also coincide with those of Figs 2a and 2f to within 0.11 V (see D-02). Within Fig. 3a, read from the vector paths of the PDF at 100 levels between 0.045 and 0.49 µA, neighbouring on-state branches differ by a constant voltage: 3.30 V (RT to 40 °C), then 3.30, 2.00, 1.10, 1.90 and 1.30 V (60 to 160 °C in 20 °C steps). Each offset varies by less than 0.04 V while the curves themselves fall by 2.5-3.2 V. Only 40 to 60 °C differs in shape. So heating is shown as a pure shift with no change of shape, which the paper does not mention or explain. At gate 0 V the on-state voltage rises with temperature (Fig. 1g).

**Literature.** Not needed.

**Alternatives.** A mislabelled or reused set of traces; an offset added in measurement or plotting. The figures do not decide between them.

**Standard practice.** Individual device points for Fig. 3d (P-2).

**Strongest reading.** VBO falls with temperature at positive gate voltage; the on-state trend needs its raw data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3d; Fig. 3e; Fig. 2a; Fig. 2f
- **Would settle it:** Raw curves for every device in Fig. 3d.
- **Summary:** The breakover trend stands; the on-state curves coincide with gate and slew-rate data and fall outside the statistics.

### E-05: Stable operation to 160 °C

**Claim (verbatim).** "The 2D thyristor continues to operate stably up to 160 °C, highlighting thermal resilience and electrical robustness." (Conclusion, p. 11)

**Internal evidence.** Sweeps up to 160 °C show snapback. The median VBO falls by about 80%, from 57 to 11 V, so blocking is largely lost. No dwell, cycling, or return to room temperature is shown.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Repeated cycles and a before-and-after comparison.

**Strongest reading.** The devices still show snapback at 160 °C, with a fifth of their room-temperature blocking voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3e
- **Would settle it:** Cycling at 160 °C and a repeat at 21 °C.
- **Summary:** Snapback persists to 160 °C, but blocking voltage falls about 80% and no stability test is shown.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
