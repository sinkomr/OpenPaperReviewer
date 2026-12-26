# Group D: Bias-dependent and thermoelectric response

### D-01: Faster response under forward bias

**Claim (verbatim).** "The decreased characteristic time indicated a faster transient thermal response in the presence of forward electrical bias." (Results, p. 21)

**Internal evidence.** Read from the figures, Si-heated unbiased (Fig. 4) against biased (Fig. 6): 45.0 vs 39.5 °C at 90 s, 62.6 vs 51.8 at 180 s, 65.6 vs 54.6 at 210 s, from starts of 24.4 and 24.2 °C. Time to reach 40 °C: 71 vs 93 s; 50 °C: 112 vs 158 s. The printed τ (71.7 vs 77.0 s) is the midpoint between each fit's own asymptotes, the lower near 12 °C, below the start. A free refit of points read from the figures gives growth constants of 0.018 (unbiased) and 0.016 /s (biased), both printed as 0.02, so the biased rise is not sharper. A plateau height alone does not change a time constant, so the fairer test is relative: half of each run's fitted rise above its measured start is reached at about 100 s unbiased and 104 s biased (final values 70.3 and 59.3 °C are extrapolated). The biased run is faster neither in K/s nor relative to its own final value.

**Literature.** None needed.

**Alternatives.** Different heater coupling or contact after remounting; a different run or specimen. Joule heating would raise, not lower, the temperature. None is tested.

**Standard practice.** Same heating power, same mounting, current switched on and off (P-5).

**Strongest reading.** The biased run heated more slowly and to a lower temperature than the unbiased run.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 17; Fig. 6, p. 22
- **Would settle it:** Switch the current on and off at steady state without touching the clamp, with heater and Joule power logged.
- **Summary:** The biased rear side is colder than the unbiased one at matched times and reaches each temperature later.

### D-02: Unbiased Al to Si 20% below biased Si to Al

**Claim (verbatim).** "the apparent thermal diffusivity for unbiased Al-to-Si heat transfer was ~20% lower than that measured for forward-biased Si-to-Al heat transfer" (Abstract, p. 2)

**Internal evidence.** 71.7/90.1 = 0.796 is arithmetic. The comparison changes heat direction, mounting and bias together, so it cannot isolate 'an additional reduction'. Against the same direction the biased τ differs by 7% (71.7/77.0 = 0.93), and D-01 shows that even this does not mean faster heating.

**Literature.** See C-03 [C-001].

**Alternatives.** As C-03 and D-01.

**Standard practice.** Change one variable at a time; bias in both directions (P-5).

**Strongest reading.** The two fitted midpoints differ by 20%.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Figs. 4, 6; C-001
- **Would settle it:** Bias on and off in both directions in one mounting.
- **Summary:** τ is not a diffusivity and the comparison changes direction and bias at once.

### D-03: Bias modulates the directional transport (bias-tunable rectification)

**Claim (verbatim).** "heat transfer with electrical bias provides an additional means to modulate this behavior" (Abstract, p. 2; title)

**Internal evidence.** One biased series, Si-heated, forward current only (p. 10). No Al-heated biased run, no reverse bias, no second current level, so no biased rectification ratio exists and nothing is shown to be tuned. The current and Joule power are not given. The run differs from the unbiased one (D-01) in a way neither Joule heating nor the paper's account explains.

**Literature.** Current-induced change of interfacial conductance has been reported at Ti/n-Si by photothermal radiometry [C-006]; that is a different measurement and metal and does not show it here.

**Alternatives.** Remounting and attaching the supply; heater differences; Peltier and Joule terms.

**Standard practice.** Current-dependence, polarity reversal and both heat directions (P-4).

**Strongest reading.** One run with current differs from one run without.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 10, Figs. 4, 6; C-006
- **Would settle it:** Rectification ratio against bias current of both polarities in one mounting.
- **Summary:** Only one direction and one unstated current were run under bias; rectification under bias was never measured.

### D-04: Bias voltage falls with heating

**Check.** Fig. 6 agrees with the values. The paper correctly says the change cannot be attributed to the junction alone. The current is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6 shows the fall from 277 to 152 mV.

### D-05: Negative effective Seebeck coefficient of about -12 µV/K

**Claim (verbatim).** "The heterostructure also exhibited a negative effective Seebeck coefficient of ~-12 μV/K" (Abstract, p. 2)

**Internal evidence.** The fit of the read points gives -12.4. Local behaviour: -17 µV/K over the first three points and -2.5 over the last three, ΔV flat at 100 µV for the last two. The scatter about the line is systematic (curvature), and ΔV is 590 µV at ΔT=0. ΔT is between the Cu plates, mostly across contacts (C-05), so the specimen ΔT is smaller by an unknown factor and the value per specimen kelvin is unknown. No uncertainty is given.

**Literature.** Seebeck metrology requires the temperatures and voltage to be taken at the same points [C-014].

**Alternatives.** Offsets drifting in time (ΔT increases with time, so drift and Seebeck voltage are confounded); contact and lead thermoelectric voltages.

**Standard practice.** Stepped ΔT with reversal, thermometry on the specimen (P-16).

**Strongest reading.** The voltage fell by about 490 µV as plate ΔT rose to 40 K, an average of -12 µV/K of plate ΔT.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 23-24; C-014
- **Would settle it:** Quasi-static ΔT steps of both signs with contact thermometry on the die.
- **Summary:** -12 µV/K is the average slope of one curved six-point data set against plate ΔT, not a Seebeck coefficient of the specimen.

### D-06: Response consistent with heavily doped n-Si

**Claim (verbatim).** "consistent with a heavily doped n-type-Si-based thermoelectric response" (Abstract, p. 2; p. 23)

**Internal evidence.** The negative sign matches electron transport given the lead convention. Doping is never measured. Bulk Si at 300 K spans -1252 to -679 µV/K for 1.6e17 to 7e18 cm⁻³ [C-002], about 55 times the reported magnitude at the upper end; a degenerately doped substrate would be lower (recalled), but no value near 12 is shown. The small plate-referenced value (D-05) may be a diluted larger one.

**Literature.** [25] concerns lightly doped nanowire arrays and is cited with a wrong author list [C-004]; it does not support the magnitude.

**Alternatives.** Contact and wiring voltages of either sign; an unknown specimen ΔT.

**Standard practice.** Measure carrier density and S of the bare die (P-17).

**Strongest reading.** The sign is that expected for n-type Si.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 23; C-002; C-004
- **Would settle it:** Hall or C-V carrier density and a calibrated Seebeck measurement of the die.
- **Summary:** The sign fits n-type conduction; the magnitude is not shown to fit Si and the doping is unknown.

### D-07: Offset attributed to the measurement system

**Claim (verbatim).** "The nonzero intercept at ΔT=0 is attributed to a small constant offset in the measurement system, lead-related thermoelectric offset, or baseline voltage in the wiring" (Results, p. 23)

**Internal evidence.** The measured ΔT=0 value is 590 µV, larger than the total change of 490 µV, so it is not small relative to the signal.

**Literature.** None.

**Alternatives.** Junction photovoltage, meter offset, drift.

**Standard practice.** A blank and reversed-lead reading.

**Strongest reading.** There is a non-zero voltage at zero plate ΔT.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Blank run with the specimen replaced by a shorting piece.
- **Summary:** No zero or blank measurement is shown, and the offset is as large as the whole signal.

### D-08: Flattening as approach to steady state

**Claim (verbatim).** "the scatter and partial flattening of the response at larger temperature differences indicated that the system was approaching a steady-state plateau under conditions where both the Seebeck response and ΔT vary only weakly" (Results, p. 23)

**Internal evidence.** In a ΔV-ΔT plot, a common slowing in time only crowds points along the same curve; curvature means dΔV/dΔT changes.

**Literature.** None.

**Alternatives.** Temperature-dependent offset or S, drift.

**Standard practice.** Time-resolved ΔV.

**Strongest reading.** The slope magnitude falls at large ΔT.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Plot ΔV and ΔT against time with a long hold.
- **Summary:** Flattening of ΔV against ΔT is a change in slope, which slow time variation of both does not explain.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
