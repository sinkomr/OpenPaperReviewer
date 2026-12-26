# Phase 3: Group A, Devices and junction characterization

### A-01: No hysteresis

**Check.** Fig. 1 shows single-valued I-V curves that follow the overdamped RSJ form (268 ions/nm, 3.2 K: Rn sqrt(I^2-Ic^2) at 3.4 mA gives 3.04 mV against about 3 mV plotted). Sweep direction is not stated, so confidence is Medium.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** I-V curves in Fig. 1 show no hysteresis, consistent with a small Stewart-McCumber parameter.

### A-02: Exclusion of rounded I-V devices

**Check.** The rule is disclosed. The number irradiated, the number and doses excluded and the criterion for "rounded" are not given (methods list 153 to 421 ions/nm, results show three doses). The dose trends therefore rest on a selection whose size a reader cannot judge (P-11).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II and III A, p. 2-3
- **Would settle it:** A table of all irradiated bars with dose, I-V class and reason for exclusion.
- **Summary:** The exclusion rule is stated, but not the number or doses of excluded devices or a quantitative criterion.

### A-03: RSJ description

**Check.** Fig. 1 overlays agree at five temperatures per device. No residuals are shown, and thermal-noise rounding is not discussed although the Josephson energy approaches kT for the 421 ions/nm device at 63 K (Topic 2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Residual plots at all temperatures, with a fit that includes thermal noise for the smallest Ic.
- **Summary:** Fits look good at the five plotted temperatures; residuals and the other temperatures are not shown.

### A-04: Small excess current

**Check.** The RSJ expression has no excess-current term and follows the data to the largest bias (268 ions/nm, 3.2 K, recomputed 3.04 mV at 3.4 mA). No value of the excess current is quoted, so confidence is Medium.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An RSJ form without an excess-current term tracks the high-bias data in Fig. 1.

### A-05: RCSJ comparison

**Check.** No RCSJ fit, parameter table or capacitance value is shown. The value is consistent with the absence of hysteresis (A-01) but cannot be verified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III A, no figure
- **Would settle it:** The RCSJ fit results (beta_c, C, Ic, Rn) against temperature.
- **Summary:** The RCSJ fits are not shown, so the value cannot be checked.

### A-06: Shapiro steps at 268 ions/nm

**Check.** hf/2e = (6.626e-34 J s x 15e9 /s)/(3.204e-19 C) = 31.0 uV. Fig. 2(a), rendered at 400 dpi, has plateaus near 31, 62, 93 and 124 uV (+/- 3 uV reading).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plateaus in Fig. 2(a) sit at multiples of 31 uV, as expected at 15 GHz.

### A-07: Shapiro steps in all three devices

**Check.** Fig. 2 shows one device at one temperature. Steps for 382 and 421 ions/nm are stated but not shown. No magnetic-field pattern is given for any device (P-15). Sharp switching in Fig. 1 makes Josephson behaviour likely.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Shapiro or Ic(B) data for the 382 and 421 ions/nm devices.
- **Summary:** Microwave data are shown only for the 268 ions/nm device.

### A-08: Critical current densities

**Check.** A = 4 um x 25 nm = 1.0e-9 cm2. Ic(3.2 K) = 1.684, 0.198, 0.0676 mA (vector data of Fig. 3) give 1.68, 0.198, 0.068 MA/cm2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values follow from the plotted Ic and the 4 um x 25 nm cross-section.

### A-09: IcRn at 3.2 K

**Check.** Vector data of Fig. 3(d)-(f): 1.72, 0.601 and 0.287 mV at 3.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The values agree with the plotted data.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
