# Group F: Reservoir computing

### F-01: Device-calibrated features

**Claim (verbatim).** "Device-calibrated simulations show that memristive dynamics generates history-dependent features for reservoir computing." (Abstract; Sec. V)

**Internal evidence.** Sec. VII F gives drive, timing and initial state but no V_t, β, resistance limits, fit or comparison with data. Simulated currents are 2.5-4.5 mA (Fig. 6e) near 5 V; Fig. 2c reaches 4.5×10^-2 with no unit printed (Fig. 1 labels current in A, which would be tens of mA). The column time is 2 µs; the measured loop is at 1 kHz.

**Literature.** Du et al. measure their memristors' temporal response and use it for reservoir computing [C-004].

**Alternatives.** The units may differ, in which case the current mismatch disappears; the missing fit remains.

**Standard practice.** P-2, P-21.

**Strongest reading.** A numerical threshold-memristor model produces features that depend on earlier columns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VII F; Fig. 6e; Fig. 2c
- **Would settle it:** Show the fitted parameters and the model overlaid on measured responses at the simulated drive and time step.
- **Summary:** History-dependent features are simulated, but no calibration of the model to the hardware is shown.

### F-02: Reservoir accuracy

**Check.** Figure and text agree (93.11%). No standard deviation is quoted for the bars; not reproducible without model parameters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6h; Sec. VII F
- **Summary:** Protocol and number of runs are stated; no spread is given in Fig. 6h.

### F-03: What the OFF control shows

**Claim (verbatim).** "This reduction shows that the time-dependent conductance evolution transforms the column sequence into discriminative final-state features." (Sec. V)

**Internal evidence.** With g fixed, I_end = g·V(t_end) depends only on A_i(18), from column 18 (Eqs. 57-60). Computed here on the MNIST test images resized to 18×18 bilinearly: column 18 is entirely zero in 98.6%. The features are then constant and the classifier can only predict one class; the frequency of digit 1 is 11.35%, against 11.43% reported.

**Literature.** Du et al. attribute reservoir performance to short-term memory [C-004].

**Alternatives.** The drop needs no nonlinearity or particular device physics: any memory that carries earlier columns would remove it. The sentence does not claim more than that: it says the state evolution is what turns the column sequence into discriminative final-state features, and the paired runs (Sec. VII F) with 93.11% against chance show it.

**Standard practice.** P-21: the control does not isolate what the dynamics add.

**Strongest reading.** As written. The control says nothing about what nonlinear device dynamics add beyond memory, and its outcome follows from the protocol.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. VII F; Fig. 6h
- **Summary:** State evolution is what carries earlier columns into the final read; the frozen-state control is at chance by construction and does not isolate nonlinearity.

### F-04: Comparable to raw pixels

**Check.** 93.11% (reservoir) against 92.35% (324 pixels), 92.14% (PCA-120) and 91.31% (RP-120). 'Comparable' is what the numbers support; no spreads are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6h
- **Summary:** 93.11% against 92.35% with the same readout.

### F-05: Size scaling

**Check.** Fig. 6i shows ten-run means with a one-standard-deviation band rising to about 94-95%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6i
- **Summary:** Fig. 6i shows the rise and saturation.

### F-06: Timing as design parameter

**Check.** The text says timing was optimised on validation data and gives the chosen values, but shows no dependence of accuracy on them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; Sec. VII F
- **Would settle it:** Plot validation accuracy against T_col and carrier phase.
- **Summary:** No accuracy-versus-timing result is shown.

## Group F summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
