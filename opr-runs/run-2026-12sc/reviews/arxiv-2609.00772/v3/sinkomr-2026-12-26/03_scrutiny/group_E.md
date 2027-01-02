# Group E: Step sizes and design targets

### E-01

**Claim (verbatim).** "achieve within 10% targeting goal for JJ based memory and 30% for cryotron-based design" (Table 1 caption, p.4)

**Internal evidence.** Table 1: SJJ 4.63/5.2 = 0.890 (11.0% low); flux lock 20.8/22.5 = 0.924 (7.6% low); htron 43.8/62.5 = 0.701 (29.9% low). Figures: htron step 36.0 mΦ0 (42% low); SJJ step from Fig. 7a about 3.8 mΦ0 (27% low, conditional on f_max = 10.2 GHz and a symmetric transmon).

**Literature.** None needed.

**Alternatives.** The table may come from other devices or runs than the figures; the paper does not say.

**Standard practice.** Traceable extraction with uncertainties (P-1, P-2, P-4).

**Strongest reading.** Only the flux lock is shown to be within 10% of design.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 9b; paper: Fig. 7a
- **Would settle it:** Give the data, fit and uncertainty behind each table entry.
- **Summary:** SJJ is 11% off by the table itself; the htron figure data are 42% off.

### E-02

**Claim (verbatim).** "Single JJ 5.2 4.63" (Table 1, p.4)

**Internal evidence.** Using f = f_max·√|cos(πΦ/Φ0)| with f_max = 10.2 GHz and the Fig. 7a plateaus (9.557-9.850 GHz, 11 steps) gives 3.8 mΦ0 per step (calculation). Sensitivity: f_max = 10.1 gives 4.2, 10.3 gives 3.4; SQUID asymmetry would raise it, so 4.63 is not excluded.

**Literature.** None needed.

**Alternatives.** 4.63 may come from another device, or from a fit with asymmetry.

**Standard practice.** State how the step was extracted (P-4).

**Strongest reading.** The SJJ step is a few mΦ0, between about 3.4 and 4.6.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1; paper: Fig. 7a
- **Would settle it:** Publish the transmon fit parameters and the step extraction.
- **Summary:** The 4.63 mΦ0 step is not derived, and Fig. 7a suggests about 3.8 mΦ0.

### E-03

**Check.** Recomputed from Fig. 8a (20.4 ± 1 mΦ0) and the mean of Fig. 8c (about 21). No uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Fig. 8a gives 20.4 ± 1 mΦ0 and Fig. 8c a mean near 21 mΦ0.

### E-04

**Claim (verbatim).** "Htron 62.5 43.8" (Table 1, p.4)

**Internal evidence.** Dip centroids in Fig. 9b: two branches, six intervals each, mean vertical spacing 32.3 pixels at 0.898 pixels per mΦ0, giving 36.0 mΦ0 (both branches agree; ±1 mΦ0 for axis calibration). The table value is 22% larger. A 43.8 mΦ0 step would put steps about 8 mΦ0 further apart, about 47 mΦ0 over six steps, easily visible.

**Literature.** None needed.

**Alternatives.** Table value from a different htron or with a different flux calibration; neither is stated.

**Standard practice.** Table entries match the plotted data (P-4, P-13).

**Strongest reading.** The plotted htron step is 36 mΦ0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9b
- **Would settle it:** Identify the data behind 43.8 mΦ0, or correct the entry.
- **Summary:** Fig. 9b gives a step of 36 mΦ0, not 43.8.

### E-05

**Check.** No inductance or process data are given. The Table 1 caption says simulation omits kinetic inductance, a systematic alternative; all three steps are low, which suggests a systematic cause (hypothesis).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1 caption
- **Would settle it:** Measure inductance test structures from the same wafer and layer.
- **Summary:** No inductance measurement supports the attribution, and kinetic inductance was not modelled.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
