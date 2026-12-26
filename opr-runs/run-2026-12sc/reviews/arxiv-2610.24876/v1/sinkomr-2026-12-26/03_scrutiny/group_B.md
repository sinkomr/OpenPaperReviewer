# Phase 3: Group B, Experiment and validation

### B-01: Uniform-tube agreement

**Claim (verbatim).** "For a 100-kPa vacuum breach, the calculated transient wall-temperature responses closely reproduce the measurements at the sensor locations along the uniform tube" (p. 3, Fig. 1c)

**Internal evidence.** Fig. 1c,d follow each other closely over 0-1.2 s. Read from the panels, the second sensor arrives at about 0.065 s measured against 0.040 s simulated, and the last at about 1.11 s against 1.19 s (7 percent). One run is shown, without uncertainties.

**Literature.** Earlier 1D fits of the same apparatus reach comparable agreement [C-002].

**Alternatives.** The agreement is partly by construction, because h was chosen to minimise it (B-02).

**Standard practice.** P-3, P-14: no run-to-run spread is given.

**Strongest reading.** With h fitted, the simulation follows the measured arrival curve to about 0.1 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d
- **Summary:** Close agreement to within about 0.1 s after fitting one exponent.

### B-02: Stage one as validation with fitted h

**Claim (verbatim).** "We validated the model in two stages, beginning with the extensively characterized uniform-tube configuration" (p. 3)

**Internal evidence.** The same section says h = 1.3 'was obtained by minimizing the overall discrepancy between the measured and calculated arrival times' and calls this setting one for 'constraining the cryocondensation model'. So stage one is a calibration. The discrepancy measure, the range of h and the sensitivity to h are not given. The condensation closure also differs from the one the group used before (coefficients 0.95 with a Schrage factor [C-002]) and the change is not discussed.

**Literature.** [C-009] distinguishes calibration from validation.

**Alternatives.** Other adjustable quantities (evaporation coefficient, frost density, wall thickness) could compensate; their values or effects are not shown.

**Standard practice.** P-15, P-16 not met for stage one.

**Strongest reading.** Stage one calibrates h; only the tube-cell stage is an out-of-sample test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; C-002; C-009
- **Would settle it:** The objective function, t_r for several h, and a run at another tank pressure without refitting.
- **Summary:** Stage one is a calibration of h, not a validation.

### B-03: Arrival inversion measured

**Claim (verbatim).** "Experimentally, the gas front reaches the downstream sensor S6 before the lateral-wall sensor S5 (see Fig. 2), even though S6 lies farther from the cell inlet." (p. 3)

**Internal evidence.** Both series of Fig. 2d show S6 before S5: 0.475 against 0.535 s in one, 0.473 against 0.514 s in the other. The ordering therefore holds whichever series is the measurement. One run, no uncertainty.

**Literature.** The group reported the same ordering in an earlier preliminary run [C-007], which supports its reproducibility; the present paper does not mention it.

**Alternatives.** A slow or poorly bonded side-wall thermometer would give the same order; nothing shows a swap or calibration test.

**Standard practice.** P-14, P-20 not addressed.

**Strongest reading.** The downstream sensor crosses 4.7 K before the side-wall sensor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-007
- **Summary:** Both plotted series show the order; earlier run reported it too.

### B-04: Inversion shows central penetration

**Claim (verbatim).** "The distinct time scales of axial penetration and radial filling provide direct experimental evidence of multidimensional SLV propagation." (p. 3)

**Internal evidence.** The side-wall sensor crosses the threshold after the downstream one. That cannot happen in a one-dimensional front.

**Literature.** The earlier review drew the same reading from a preliminary run, 'gas propagates through the cavity before completely filling it' [C-007], and is not cited.

**Alternatives.** Lower condensation flux per area on the large side wall would delay the 4.7 K crossing; this is itself a multidimensional effect. Thermometer response differences are not excluded.

**Standard practice.** One sensor on the cell and one run are enough for the qualitative statement; it is not a new observation.

**Strongest reading.** The ordering indicates non-one-dimensional filling of the cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; C-007
- **Summary:** Qualitative reading holds; previously reported by the group.

### B-05: Tube-cell arrival times match

**Claim (verbatim).** "The calculated wall-temperature traces at the sensor locations recover the S4 → S6 → S5 arrival sequence (Fig. 2c), while the arrival times extracted from these traces closely match the measured values at the corresponding positions (Fig. 2d)." (p. 4)

**Internal evidence.** Fig. 2d's legend draws 'Exp' as a blue line with squares and 'Sim' as a red line with circles; the data are blue with circles and red with squares. The crossing times of the traces in Fig. 2c, captioned 'Simulated' (above 6 K: 0.000, 0.154, 0.420, 0.456, 0.477, 0.535 s for S1, S2, S3, S4, S6, S5), match the blue series (0.000, 0.152, 0.418, 0.455, 0.475, 0.535 s) within 2 ms and not the red one (0.030, 0.176, 0.431, 0.457, 0.473, 0.514 s). So either the colours in the legend are swapped or Fig. 2c is not the simulation. The two series differ by up to 30 ms (S1) and 24 ms (S2); the S5−S6 gap is 60 ms in one and 41 ms in the other. Which is measured cannot be told from the figure: Fig. 1d draws measurements as blue circles, which favours the colours over the markers.

**Literature.** No outside source bears on this.

**Alternatives.** The mislabel is in the legend or in the panel; either way both series of Fig. 2d show S4, S6, S5 and are close compared with 0.5 s (inset), so the reported agreement survives a corrected legend or caption.

**Standard practice.** P-13 not met; no measured traces are overlaid in Fig. 2c, unlike Fig. 1c.

**Strongest reading.** The two series agree to about 30 ms and share the S4, S6, S5 order; the stated correspondence of figure, legend and text is not established.

- **Headline:** no (the abstract's validation statement is A-02; this is the body sentence reporting one comparison, like B-02)
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, 2d
- **Would settle it:** Corrected legend and an overlay of measured and simulated T_w(t) for the six tube-cell sensors.
- **Summary:** Agreement to about 30 ms, but the figure does not say consistently which series is measured.

### B-06: Model captures the coupled transport without tuning

**Claim (verbatim).** "This agreement demonstrates that our model captures the coupled axial and radial transport responsible for the observed arrival-time inversion, without any geometry-specific adjustment." (p. 4)

**Internal evidence.** h was carried over unchanged, and both series of Fig. 2d show the inversion. No simulated flow field for the tube-cell is shown, so the transport responsible is not displayed.

**Literature.** None needed.

**Alternatives.** Matching six arrival times does not by itself identify the flow pattern; a model with different radial transport but similar mass removal might also match.

**Standard practice.** P-3: no tolerance for 'captures' is stated.

**Strongest reading.** Without refitting h, the model reproduces the arrival order and approximate times.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Tube-cell flow and wall-flux fields, and the S5−S6 gap with its measurement uncertainty.
- **Summary:** Order reproduced without refit; the transport mechanism itself is not shown.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
