# Group D: Field-swept FMR and damping

### D-01: H along e.a.

**Check.** The fitted points lie about 1-4 GHz above the plotted line over 0-0.7 T (±1 GHz reading), most at the higher fields; slope and trend agree.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Residual plot.
- **Summary:** Trend agrees; systematic offset of a few GHz.

### D-02: H along c

**Check.** The softening near 0.9 T is reproduced in form; points deviate from the plotted line by up to about 2 GHz (near 0.65-1.05 T and above 1.7 T). The plotted minimum (about 9 GHz) requires a few degrees of misalignment that the paper does not state (this review's estimate: about 3°).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** State the field angle used and show residuals.
- **Summary:** Qualitative agreement, local deviations and unstated field tilt.

### D-03: Anisotropy field 0.28 T

**Claim (verbatim).** "the data indicate that an anisotropy field of approximately µ0Hani ≈ 0.28 T is necessary to accurately model the data" (Fig. 3c, p. 4)

**Internal evidence.** The plotted line has its minimum near 0.28 T, where there are no data (H∥h.a. points start at 0.45 T). The points lie above the line at 0.45 T and 2-3 GHz below it above 0.75 T. Solving the stated expression point by point (other parameters fixed) gives Hani from about 0.23 T at 0.45 T to about 0.4 T at 1.35 T; H∥e.a. points give 0.31-0.47 T. A joint least-squares fit of both sweeps gives 0.34 ± 0.01 T (c-axis field 0.92 T).

**Defence.** Every point in both sweeps asks for more than the 0.206 T shape value (Fig. 3a, c), so the paper's inference that more than the assumed shape field is needed survives; only the value and "accurately" are overstated. Whether the shape value is right is C-08.

**Standard practice.** Parameters were varied by hand; no fit or uncertainty (P-18, P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, c, p. 4
- **Would settle it:** Global least-squares fit with uncertainties and correlations.
- **Summary:** A field above the shape value is favoured; 0.28 T is not determined, fits prefer about 0.34 T.

### D-04: Consistent description

**Check.** In the field sweeps the data differ from the plotted lines by up to about 4 GHz, with sign changing between geometries (D-01 to D-03); angle scans differ by more, especially near c (C-02, C-04). rms of the stated parameters against the two in-plane sweeps is about 2 GHz; a refit lowers it to 1.5 GHz.

**Defence.** The lines follow the trends of all three sweeps (Fig. 3a-c) and the c-axis constant agrees with magnetometry (p. 5). The description is consistent at the level of a few GHz; "excellent" should be withdrawn and uncertainties given, after which the conclusions stand.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-3, p. 5
- **Would settle it:** Global fit with residuals.
- **Summary:** Semi-quantitative rather than excellent agreement; constants are hand-tuned without uncertainties.

### D-05: Gilbert damping

**Claim (verbatim).** "yielding a Gilbert damping parameter of α = (0.113 ± 0.002)" (p. 3; SI)

**Internal evidence.** SI Fig. 1 shows oscillations of about ±0.6 GHz around a one-parameter line. The quoted ±0.002 is what such a fit returns with zero inhomogeneous width imposed. Allowing an offset gives α = 0.066 ± 0.015 with 1.4 GHz offset (this review's fit to the plotted points). The line shape and whether Δf is half or full width are not stated; the fitted formula equals α times sqrt(f² + f_M²) form appropriate to a half width, so for a full width α would be about half.

**Literature.** Linewidth analyses normally include an inhomogeneous term [C-005] [C-008].

**Strongest reading.** α of order 0.05-0.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 1; C-005
- **Would settle it:** Fit with free offset, define Δf, quote uncertainty including the oscillation.
- **Summary:** Value depends on imposing zero offset; uncertainty far too small.

### D-06: Damping similar to other metals

**Check.** No comparison is offered. Reported values for metallic ferromagnets opened in this review are 0.007 (Permalloy) [C-008] and 0.0005 intrinsic (Co25Fe75) [C-005]; 0.11 is more than ten times Permalloy. Some metals, for example rare-earth-doped ones, can be strongly damped, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-005
- **Would settle it:** Name the metals compared.
- **Summary:** No comparison given; common metals are far less damped.

### D-07: Wavy linewidth from setup

**Check.** Asserted; standing waves are a plausible cause but derivative divide [C-009] is meant to remove frequency-dependent transmission, and no reference sample or repeat is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI text
- **Would settle it:** Repeat with a different waveguide or reference film.
- **Summary:** Cause is not demonstrated.

## Group D summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
