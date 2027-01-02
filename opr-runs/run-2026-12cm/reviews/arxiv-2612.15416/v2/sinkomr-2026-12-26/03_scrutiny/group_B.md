# Phase 3: Group B, Silicon membrane

### B-01: Point and line agreement

**Claim (verbatim).** "line- and point-shaped heaters on a 2 µm thick Si membrane yield diffusivities that agree to within 5 %" (Abstract; Sec. 4.1; Sec. 5)

**Check.** 76.2/73.7 = 1.034, within 5 %. The comparison excludes the low-frequency region of Fig. 2f, which the text states. The line value scatters more (±1.7). Both share the offset calibration and optics, so the agreement does not test a common offset-scale error (D scales as the square of the offset scale).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f
- **Summary:** 3.4 % difference, within the stated bound.

### B-02: Amplitude-phase validation

**Claim (verbatim).** "their independent extraction from amplitude and phase provides an internal validation" (Abstract; Sec. 2.1)

**Check.** D_A and D_φ are obtained separately and their disagreement does flag departures from the model in Figs. 2f and 3c. It cannot detect an offset-scale error, which shifts both equally; a note.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c,f, 3c
- **Summary:** The diagnostic works as described.

### B-03: Si membrane diffusivity

**Claim (verbatim).** "The obtained value corresponds to 83 % of the bulk silicon value and is in good agreement with previous reports." (Sec. 4.1)

**Check.** 73.7 mm²/s against a bulk value of about 89 mm²/s gives 83 %. [C-001] reports 71.5 mm²/s on a 2 µm membrane by the same group of techniques. The quoted ±0.7 does not include the offset calibration, whose uncertainty is not given (note).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** Consistent with the earlier measurement.

### B-04: Si heat losses negligible

**Claim (verbatim).** "this agreement indicates that heat losses are negligible under our measurement conditions" (Sec. 4.1)

**Check.** D_A, D_φ and D_product coincide down to 63 Hz. From the loss rate that would by itself produce the SiNx split, taken as an upper bound (Topic 2), scaling by the areal heat capacity (about 0.12 against 3.3 J m⁻² K⁻¹) gives Γ/ω < 0.01 for Si at 63 Hz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Agreement of D_A and D_φ supports it.

### B-05: Surface scattering size

**Claim (verbatim).** "as described, e.g., by the Fuchs-Sondheimer model (28 % reduction for a 2 µm Si membrane)." (Sec. 4.1)

**Check.** The paper measures a 17 % reduction and quotes a model value of 28 % without remarking on the difference. The abstract of [C-003] reports membranes from 9 nm to 1.5 µm and a Fuchs-Sondheimer explanation; a 2 µm value was not seen (full text not reached).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; C-003
- **Would settle it:** State how the 28 % was computed and why the measured 17 % differs.
- **Summary:** Mechanism is supported; the 28 % figure does not match the 17 % measured and was not verified.

### B-06: Single-frequency determination

**Claim (verbatim).** "if an appropriate frequency is selected, the thermal diffusivity can be obtained with good accuracy from a measurement at a single frequency" (Sec. 4.1)

**Check.** The per-frequency values in the plateau scatter by a few per cent about the mean.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f
- **Summary:** Shown by the flat plateaus.

### B-07: Sample edges ruled out

**Claim (verbatim).** "Finite-size effects arising from the sample boundaries can be ruled out as the cause of this artifact." (Sec. 4.1)

**Check.** The criterion gives f < 31 Hz (recomputed: μ > 873 µm at D = 73.7 mm²/s gives 30.8 Hz), below the lowest frequency, and the point-heater data on the same membrane are flat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.1, Fig. 2c
- **Summary:** Estimate and control agree.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
