# Phase 3: Group A, Measurement circuit and current separation

### A-01: Five values are listed

**Check.** The median and range recompute. 10 V / 26.39 H = 0.379 A/s matches the measured 0.378-0.379 A/s (§3.3). The range is repeatability only; channel gain errors would not show in it (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §4.2, Fig. 3b
- **Summary:** Five values are listed, their median and range recompute, and the method uses no switch model.

### A-02: The value equals the sum of the separately obtained cable an

**Check.** 2.24 + 2.56 to 2.59 = 4.80 to 4.83 mΩ, which contains 4.802. The agreement of 0.001 mΩ is stated without a figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §3.2
- **Summary:** The value equals the sum of the separately obtained cable and lead resistances; the three episodes are not shown.

### A-03: The falling-edge

**Check.** Each of (a)-(c) is a difference or a tail integral, so the unknown constant drops out. Fig. 3 shows each on real records. Method (a) and (b) rest on I_sw → 0 as V_node → 0, argued for h = 1 only, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §4.1, Fig. 3
- **Summary:** The falling-edge, two-window and decay methods each cancel the initial coil current by construction.

### A-04: Rlead divided by the power-law resistance gives 0.55% at 0.8

**Check.** With R = 0.648 V^1.5 and R_lead = 2.56 mΩ the ratios are 0.55% and 21%. §7.5 calls these the upper and lower ends of the characteristic; see A-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.2
- **Summary:** Rlead divided by the power-law resistance gives 0.55% at 0.8 V and 21% at 0.07 V.

### A-05: The measured range runs to 0.025 V and 2.4 V

**Claim (verbatim).** "For the characteristic studied here, the relative distortion is about 0.5% at the upper end of the range and reaches 21% at the lower end." (§7.5, p.32)

**Internal evidence.** §5.3 gives the h = 0 range as 0.025-2.4 V. At the lowest point R_sw = 0.025/8.76 = 2.85 mΩ, so R_lead/R_sw = 2.56/2.85 = 0.9.

**Literature.** No outside source needed.

**Alternatives.** None.

**Standard practice.** The statement is right for 0.07 and 0.8 V (§3.2) but not for the ends of the range.

**Strongest reading.** The distortion is 0.5% at 0.8 V and 21% at 0.07 V, and larger below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: §5.3 table; §5.4
- **Would settle it:** State the voltages in place of "upper end" and "lower end".
- **Summary:** The measured range runs to 0.025 V and 2.4 V; at 0.025 V the same ratio is about 90%.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
