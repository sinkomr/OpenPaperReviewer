# Group C: Josephson voltage

### C-01: Array output

**Check.** f/K_J at 18.15 GHz is 37.53 µV per junction; 2.3 V needs 61 300 junctions ('over 60,000') and 75 µV is two junctions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 10
- **Summary:** Agrees with f/K_J and the junction count.

### C-02: Bias margin values

**Check.** Neither value has a figure, table or condition; 'see Methods' leads to a description of the flat-spot test but no result (P-13). The statement counts against the paper's own result, so it is plausible; it is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, p. 10
- **Would settle it:** The flat-spot curves in both configurations.
- **Summary:** No margin data are shown.

### C-03: Mean deviation

**Check.** Reading the ten points at 300 dpi (±0.2 nV) gives a mean of -0.73 nV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: ED Fig. 4
- **Summary:** The ten plotted points average -0.73 nV.

### C-04: Scatter of the ten points

**Check.** Values read: -2.5, -10.8, 10.3, 7.4, 9.9, 1.2, -3.3, -11.3, -7.2, -1.1 nV. s = 7.9 nV and s/√10 = 2.5 nV. Only three of ten points lie between the dashed lines. The Table 1 Type A term, 1.3×10⁻⁹ × 2 V = 2.6 nV, matches the standard error, so the budget is unaffected. About the mean, χ² ≈ 40 for 9 degrees of freedom if the bars are 1σ (they are not defined), so single-trial bars understate the trial-to-trial scatter (P-12).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Fig. 4
- **Would settle it:** Relabelling the lines as standard error and defining the error bars.
- **Summary:** The points have a standard deviation of 7.9 nV; 2.5 nV is the standard error of the mean.

### C-05: Voltage agreement

**Claim (verbatim).** "Under fully integrated operation, the Josephson and quantum Hall subsystems agree with their expected quantized values within relative standard uncertainties of 2.6×10-9" (Abstract)

**Internal evidence.** Josephson half of the abstract sentence (the Hall half is D-03). -0.7 nV / 2 V = -3.5×10⁻¹⁰, well inside 2.6×10⁻⁹ (5.2 nV). Budget: √(1.3² + 1² + 2²) = 2.59, taking the two upper limits at their bounds. The Type A term follows from the scatter in ED Fig. 4.

**Literature.** Differential comparison against a second PJVS is the direct test; no source is needed for the arithmetic.

**Alternatives.** Agreement by insensitivity is unlikely: a flux-trapped or off-step array gives offsets far above nanovolts. The voltage section and Methods do not say whether the magnet was at 6 T; the abstract and p. 5 say operation was fully integrated, and that statement is taken as given.

**Standard practice.** Number of readings per trial, the reference system's calibration and the magnet state (P-11).

**Strongest reading.** As written, on the paper's statement of the operating condition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; ED Fig. 4
- **Summary:** Deviation -0.7 nV against a 5 nV (k=1) combined uncertainty; magnet state not stated in the voltage section.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
