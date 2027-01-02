# Phase 3: Group B, Rate measurements

### B-01: Large gate-induced enhancement

**Claim (verbatim).** "this enhancement is present even at ≃ 20% of Ic (measured at VG = 0)" (Sec. II, p. 3)

**Internal evidence.** Fig. 2a: at 17 V a rate of about 5e-3 Hz at 3 µA; zero-gate switching spans 15.45-15.71 µA.

**Literature.** Gate-enhanced phase-slip rates are reported [C-001, C-010].

**Alternatives.** Heating or emission could cause it; that bears on mechanism, not on the observation.

**Standard practice.** Zero-gate control present (P-5). One device (P-14).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** At 17 V switching is recorded down to 3 µA, about 0.19 of the zero-gate switching current, where none is seen at 0 V.

### B-02: Not a rescaled zero-gate curve

**Check.** The gated curves have a different slope and curvature, with plateaus at 15 and 17 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 3c
- **Summary:** The gated curves have a different slope and curvature, with plateaus at 15 and 17 V.

### B-03: Exponential in gate voltage

**Claim (verbatim).** "the fits hold to high accuracy over six orders of magnitude." (Sec. II, p. 3; Abstract; Fig. 2b)

**Internal evidence.** Refit of the extracted Fig. 2b points (weights 0.15 decades above 0.02 Hz, 0.3 below): slopes 0.75-0.86 decades per volt, rms 0.21-0.26 decades, spans 5.2 to 7.0 decades.

**Literature.** Exponential gate dependence is reported for other gated weak links [C-010].

**Alternatives.** Other forms also describe the data (C-02).

**Standard practice.** Uncertainties on a are not quoted (P-3).

**Strongest reading.** An approximately exponential dependence, good to a factor of about 2.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** On extracted data the four exponential fits have rms residuals of 0.21-0.26 decades over 5-7 decades of rate.

### B-04: No systematic deviation

**Claim (verbatim).** "The lack of systematic deviation from this single-exponential form suggests that the gate acts smoothly on the escape process" (Sec. II, p. 3)

**Internal evidence.** A quadratic in VG fitted to each of the four extracted curves gives a negative second-order term (-0.036 to -0.049 decades per V²) and lowers the summed χ² from 84 to 30. The weights are my stand-ins, so the size of χ² is indicative; the sign is the same on all four and survives unweighted fits.

**Literature.** Not applicable.

**Alternatives.** Hysteresis or charging during the voltage sweep.

**Standard practice.** Show residuals (P-15).

**Strongest reading.** The gate dependence is smooth, with no threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Residual plots from the raw counts.
- **Summary:** All four curves show the same downward curvature, so there is a systematic deviation; the dependence is smooth.

### B-05: Present at all temperatures

**Check.** At 0.1, 0.5 and 1 K the 12 V data extend to I/Ic of about 0.72-0.74.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e
- **Summary:** At 0.1, 0.5 and 1 K the 12 V data extend to I/Ic of about 0.72-0.74.

### B-06: Exponential at all temperatures

**Claim (verbatim).** "This indicates that the smooth, single-exponential form of Γ(VG ) established above is preserved throughout the temperatures probed" (Sec. II, p. 5)

**Internal evidence.** Fig. 2f at 500 mK gives slopes 0.88-1.04 decades per volt, comparable with 100 mK. No Γ(VG) panel or fit exists at 1000 mK.

**Literature.** Not applicable.

**Alternatives.** Different behaviour at 1 K.

**Standard practice.** Add the 1 K panel.

**Strongest reading.** Approximately exponential at 100 and 500 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c-f
- **Would settle it:** Γ(VG) at 1000 mK.
- **Summary:** Γ against VG is shown at 100 and 500 mK only, not at 1 K.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
