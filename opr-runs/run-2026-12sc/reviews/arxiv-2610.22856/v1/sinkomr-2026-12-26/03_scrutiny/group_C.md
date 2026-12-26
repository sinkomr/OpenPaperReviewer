# Scrutiny, group C: Pulses and spectra

### C-01: AJA pulses decay more slowly

**Check.** Digitized from Fig. 6, the templates fall to one third of peak at about 1.6 ms (AJA) and 1.1 ms (SEGI), and the area from 0 to 8 ms is about 1.45 times larger for AJA. Neither returns to zero by the end of the record.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows it clearly.

### C-02: AJA amplitude spectrum lies higher

**Claim (verbatim).** "The AJA spectrum is shifted toward larger reconstructed amplitudes, indicating a larger measured signal response." (Fig. 7 caption; Sec. 7; Sec. 9)

**Internal evidence.** Fig. 7: the AJA upper edge is near 3.8e-8 a.u. and SEGI near 2.1e-8 a.u. The two pulse-integral histograms of Fig. 8, digitized here, hold 6748 (AJA) and 6747 (SEGI) records, which indicates one common set of triggers. About three quarters of the SEGI records lie below 0.2e5 a.u., against about one tenth of the AJA records. The paper gives a 30 mV threshold but not which channel it was applied to (P-4). Inference: the records were probably triggered mainly by AJA; then SEGI appears only in coincidence.

**Literature.** None needed.

**Alternatives.** Different source and cosmic-ray flux at the two positions; readout gain; bias voltage (see D-02); trigger selection.

**Standard practice.** Each detector self-triggered with a stated threshold and live time, and a noise or source-off run (P-4, P-5).

**Strongest reading.** For the records taken, AJA channel C produced larger optimal-filter amplitudes than SEGI channel C. Whether SEGI's own events would reach higher is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 7 and 8; Sec. 5.2
- **Would settle it:** Spectra from self-triggered data on each channel, with trigger channel and live time.
- **Summary:** True of the plotted readout units, but the recorded event sample appears to favour AJA and the trigger is not described.

### C-03: Median amplitudes

**Claim (verbatim).** "The median amplitudes were 3.454 × 10−8 a.u. for AJA channel C and 1.639 × 10−8 a.u. for SEGI channel C." (Sec. 7)

**Internal evidence.** Digitizing Fig. 7 (bin counts read from the embedded 3000 x 2400 image) gives 6496 AJA and 4815 SEGI entries in the plotted range, with medians 3.06e-8 and 0.02e-8 a.u. (bin width 0.04e-8 and 0.03e-8). The SEGI value 1.64e-8 is recovered only by discarding entries below about 1e-8, about 84% of them. The AJA value 3.45e-8 needs a cut near 3.1e-8, which discards over half. Sec. 7 says the distributions are 'selected' but no section states the selection (P-4).

**Literature.** None needed.

**Alternatives.** The selection may act on another variable (pulse shape, coincidence, chi-square), which would allow these medians; the paper does not say.

**Standard practice.** Selection criteria, counts before and after, and the selected spectra (P-4, P-10).

**Strongest reading.** Some undisclosed subset of the records has these medians.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; Sec. 7
- **Would settle it:** The selection rule and the histograms of the selected events.
- **Summary:** Fig. 7 as plotted has medians near 3.06e-8 and 0.02e-8; the selection that gives the quoted values is not described.

### C-04: Response ratio and its interval

**Claim (verbatim).** "Their ratio was 2.108, with a 95% paired-bootstrap confidence interval of [2.060, 2.156]." (Sec. 7)

**Internal evidence.** 3.454/1.639 = 2.107, consistent with 2.108. From the digitized Fig. 7, one common amplitude cut on both channels gives ratios of about 2.35 (cut 0.1e-8), 2.10 (0.5e-8) and 1.93 (1.0e-8). The pairing used by the bootstrap is not defined. The interval reflects resampling only, not selection, trigger, gain or bias.

**Literature.** None needed.

**Alternatives.** Bias-voltage and operating-point differences (D-02).

**Standard practice.** State the pairing, selection and systematic terms (P-3, P-10).

**Strongest reading.** For events above a common threshold, AJA amplitudes are typically about twice SEGI amplitudes in readout units, with a threshold-dependent spread of roughly 1.9-2.4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Sec. 7
- **Would settle it:** The selection rule, the pairing definition, and the ratio across thresholds.
- **Summary:** A ratio near two holds for common thresholds, but the three-digit value and interval depend on an unstated selection and omit systematics.

### C-05: Integration window effect

**Claim (verbatim).** "Increasing the integration window extended the AJA spectrum toward larger pulse-integral values, whereas the SEGI spectrum remained approximately unchanged." (Sec. 6.1; Fig. 8)

**Internal evidence.** Fig. 8 shows a single 6 ms window. No shorter window is plotted or quantified anywhere.

**Literature.** None needed.

**Alternatives.** Baseline drift also changes long-window integrals.

**Standard practice.** Show at least two windows (P-10).

**Strongest reading.** With a 6 ms window the AJA integrals reach higher than SEGI's.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 6.1; Fig. 8
- **Would settle it:** The same spectra at two or more windows.
- **Summary:** Only the 6 ms window is shown, so no change with window can be seen.

### C-06: Late-time contribution to AJA

**Check.** The statement follows from the longer AJA tail of Fig. 6 (C-01), although the window comparison offered for it is not shown (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows more AJA pulse area at late times, independently of the window comparison.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
