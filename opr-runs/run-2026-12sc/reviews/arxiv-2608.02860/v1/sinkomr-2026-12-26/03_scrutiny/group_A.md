# Group A: Requirements

### A-01: noise requirement

**Check.** 2 K gives kT = 2.8e-23 W/Hz = −195.6 dBm/Hz. A −90 dBm tone with a 5 dB dip leaves −95 dBm, so the LNA sits at −100.6 dBc/Hz: the arithmetic agrees (P-10). Sayers et al. quote the same 2 K and −195 dBm/Hz [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated inputs.

### A-02: sampling rate

**Check.** With 1.5 deg/s and a 0.089 deg Gaussian beam the signal transfer at 20 Hz is exp(−(π·0.089·20/1.5)²/(4 ln 2)) ≈ 0.7 %, so a 20 Hz band and 40 samples/s follow. Both inputs agree with Sayers et al. [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from scan speed and beam width.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
