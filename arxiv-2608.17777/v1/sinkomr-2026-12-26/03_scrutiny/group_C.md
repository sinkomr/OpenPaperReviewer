# Scrutiny, group C: Frequency mapping

### C-01: Weakly varying linear map between frequencies

**Check.** Fig. 7a and its inset show a stable slope; the residual B (Fig. 7b) is concentrated along the transitions and is smaller than the signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II B, Fig. 7
- **Summary:** The two datasets track each other with A(T) = 0.051 to 0.059 and a structured but smaller residual.

### C-02: Filter preserves shape

**Check.** B and BF look alike by eye, but the difference on which the statement rests is not plotted, and the Savitzky-Golay parameters are absent (P-7, P-9). B is sharp along the transitions, where smoothing acts most. Fig. 7b, c also label a temperature residual in entropy units.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III B
- **Would settle it:** Plot B - BF and give window and order.
- **Summary:** B - BF is not shown and no filter window or order is given.

### C-03: Mapped data combine accuracy and signal-to-noise

**Check.** Eq. 5 takes fine structure from 613 Hz and the smooth correction from 10 Hz. Figs. 6 and 8 agree in scale and features. The gain in resolution near transitions depends on the unstated filter (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III B, Fig. 8
- **Summary:** Fig. 8 is visibly less noisy than Fig. 6 and shows the same structure.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
