# Group E: Emulated pulse

### E-01: Pulse decay time

**Claim (verbatim).** "an emulated detector pulse is recovered with a decay time of 14.65 µs (standard uncertainty 0.04 µs), within 0.7% of the expected value" (Abstract; Sec. 7.6; Fig. 8)

**Internal evidence.** (14.75 - 14.65)/14.75 = 0.68%. The 95% interval 14.55-14.70 excludes 14.75, and the 2 and 5 us runs are also low by 0.7% and 0.5% (5 and 7 standard uncertainties). The uncertainty is Type A only, as Sec. 6.3 says, and the expected value has none.

**Literature.** Not needed.

**Alternatives.** Phase-shifter law error, settling after each code, or the fit window could give the offset.

**Standard practice.** A systematic term or an explanation of the offset (P-7); the 0.7% statement itself stands.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 7.6
- **Summary:** Stated numbers are consistent; a 2.5-standard-uncertainty offset is left unexplained.

### E-02: Scaled pulses

**Claim (verbatim).** "Sending the same code sequence with 2 and 5 µs per code gives τ = 29.50 and 75.80 µs (standard uncertainties 0.04 and 0.06 µs), against 29.70 and 76.20 µs expected" (Sec. 7.6)

**Internal evidence.** The same code sequence stretched in time should give expected values 2 x 14.75 = 29.50 and 5 x 14.75 = 73.75 us; the paper gives 29.70 and 76.20 (+0.7% and +3.3%). The measured values are 2.01 and 5.17 times 14.65, so a window-dependent fit of a non-exponential profile may explain both, but no window or procedure is stated and no profiles are shown (P-5).

**Literature.** Not needed.

**Alternatives.** Different fit windows; a different sequence or record length.

**Standard practice.** State how the reference value is computed.

**Strongest reading.** Expected values do not scale with the code period and their computation is not described.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 7.6
- **Would settle it:** The fit window and procedure used for measured and expected values, with the two other profiles plotted.
- **Summary:** Expected values do not scale with the code period and their computation is not described.

### E-03: Phase noise

**Check.** sqrt((0.555/472.9)^2 + (0.553/794.7)^2) = 1.36 mrad = 0.078 deg; 0.085 deg = 1.48 mrad.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (7) recomputes to 0.078 deg.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
