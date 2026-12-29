# Group C: Flux lock

### C-01

**Check.** Fig. 8a shows about 20 mΦ0 steps above a threshold and Fig. 8c shows monotonic states against α pulse number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Fig. 8 shows stepping by the Δ sweep and by α pulses.

### C-02

**Check.** Fig. 8a shows a threshold near a Δ bias of 155 (axis labelled mA). No junction Ic, SQUID inductance or calculation links it to 0.86×2Ic; it may be a simulation value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** Give Ic, the loop inductance and the derivation or simulation behind 86%.
- **Summary:** Neither Ic nor the loop current is given, so 86% cannot be checked.

### C-03

**Check.** Five steps from about 0.385 to 0.283 Φ0 give 20.4 ± 1 mΦ0, agreeing with the table's 20.8 and within 10% of 22.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; paper: Table 1
- **Summary:** The Fig. 8a staircase has about 20 mΦ0 steps, near the 22.5 mΦ0 design.

### C-04

**Check.** The lower trace reaches 0.395 Φ0 at pulse 12 and is flat afterwards apart from a one-pixel change near 19-20. One run; step heights are addressed in A-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c
- **Summary:** The plateau starts at 12 to 13 pulses and stays flat to 20.

### C-05

**Check.** Fig. 3 simulates the SJJ only. No flux-lock simulation or comparison is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8
- **Would settle it:** Show the flux-lock simulation against Fig. 8.
- **Summary:** No simulation of the flux lock appears in the paper.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
