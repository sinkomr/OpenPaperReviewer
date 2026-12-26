# Group E: variability and uncertainty

### E-01: probe-to-probe uncertainty

**Claim (verbatim).** "The standard uncertainty associated with the above variation is estimated to be 10–20% for RqLSP ." (App. F.1)

**Internal evidence.** No data or calculation is given. Fig. 3h differences between probes (devices 8, 9) correspond to relative standard deviations near 20%.

**Literature.** None.

**Alternatives.** Device position may differ between probe runs.

**Standard practice.** State the data behind a budget entry (P-2, P-15).

**Strongest reading.** Fig. 3h is consistent with about 20% or more.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. F.1, Fig. 3h
- **Would settle it:** A designed multi-probe repeatability study.
- **Summary:** Range asserted without a calculation.

### E-02: residual variation 4.1%

**Claim (verbatim).** "represents a conservative upper limit for the contribution from each individual source of variation, including probe-to-probe variation, probe degradation, experimental parameters, and data processing" (App. G)

**Internal evidence.** App. G: s = 4.1% from '10 measurements performed with three different probes on four different samples' of Fig. 3(h). Read from Fig. 3h: device 8 9.3, 10.5, 6.9 nm (relative SD 21%); device 9 8.7, 12.9, 12.1 (20%); device 11 6.9, 6.4 (5%); device 12 10.6, 11.4, 11.0, 11.0 (3%). Mean of the four is about 12%. Devices 8 and 9, the only ones measured with two probes, give about 20%. The paper does not name the four samples. Devices 8, 10, 11 and 12 are the one set with four samples, three probes and 10 points; its three repeated samples give a mean of about 10% (21, 5, 3%).

**Literature.** Not needed.

**Alternatives.** 4.1% is close to what Probe 3's own repeats give (devices 9, 11, 12: about 4.5, 5, 3%), which would be same-probe scatter. Table II's mitigation is a single probe, but App. G says three probes and includes probe-to-probe variation. No exclusion is stated.

**Standard practice.** Repeatability and probe reproducibility must be separated and the data used listed (P-9, P-15).

**Strongest reading.** With one probe in one session (device 12) scatter near 3-5% is seen. Probe-to-probe is nearer 20%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3h, App. G, Table II
- **Would settle it:** The list of the 10 values and the formula, plus a multi-probe series.
- **Summary:** The plotted probe-to-probe scatter is about 20%, not below 4%.

### E-03: particle influence

**Claim (verbatim).** "it is estimated that the influence of particles and contamination on the images shown is close to zero %" (App. G)

**Internal evidence.** Stated as 'not shown' for the residual 1-2%; Table II says < 2%. Fig. 4a device 6 shows large bumps in the substrate region and on top.

**Literature.** None.

**Alternatives.** Some bumps may be particles.

**Standard practice.** Report exclusions (P-5).

**Strongest reading.** The authors judge the shown images clean.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. G, Fig. 4a
- **Would settle it:** Show the particle-removal comparison.
- **Summary:** No data shown.

### E-04: calibration below 3%

**Claim (verbatim).** "Based on calibration measurements using certified reference standards, this contribution is estimated to be below 3%." (Sec. IV.B)

**Internal evidence.** No standard, date or result is named.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Name the standards and results (P-2).

**Strongest reading.** A routine and plausible figure.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B
- **Would settle it:** The calibration record.
- **Summary:** Calibration data and standards are not given.

### E-05: combined uncertainty

**Claim (verbatim).** "the combined measurement uncertainty (k = 1) for the morphological descriptors investigated in this work is estimated to be in the range of 15-30%" (Sec. IV.B)

**Internal evidence.** No combination is shown. Root-sum-square of Table II and calibration: the stated lower ends alone give √(10² + 5²) = 11%; upper ends without particles √(20² + 15² + 20² + 10² + 3²) = 34%; with particles at 50%, 60%; the mitigated values (4, 4, <2, 4, 4, 3) give about 9%. For Rρ the probe term of 5-8 nm on 35-151 nm is 3-23%, and the 6.3 nm radius uncertainty is not propagated to any Rρ value. Spatial inhomogeneity (5-15%) is excluded.

**Literature.** GUM-type combination is standard; not opened in this run.

**Alternatives.** Which mitigations applied to the reported data is not said.

**Standard practice.** A budget with inputs, sensitivity and combination (P-2, P-3).

**Strongest reading.** The uncertainty is of order tens of percent, depending on which mitigations were applied.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV.B, Table II, App. F
- **Would settle it:** A propagated budget for each descriptor and each plotted value.
- **Summary:** 15-30% is not derived from the budget given and is not propagated to results.

### E-06: same-probe precision

**Check.** Fig. 3h device 12 repeats with one probe scatter by about 3%, against about 20% between probes. This is also the usual behaviour. Device 8 probe-1 repeats differ by 12%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Same-probe repeats scatter less than probe changes in Fig. 3h.

### E-07: bias as part of method

**Claim (verbatim).** "a possible bias associated with the AFM approach using an AFM probe and the associated data-processing procedure is regarded as part of the measurement method and is therefore not treated as a separate uncertainty contribution" (Sec. IV.B)

**Internal evidence.** A method-defined measurand is legitimate, but Rρ is corrected for the probe radius and reported as a property of the surface, so the probe-radius uncertainty does enter.

**Literature.** Analogy with stylus roughness; no source opened.

**Alternatives.** Not applicable.

**Standard practice.** Either define the descriptor as probe-convolved or propagate the correction (P-3).

**Strongest reading.** Valid for uncorrected Rq measured with a specified probe class.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.B, App. B.3
- **Would settle it:** A clear definition of each measurand as corrected or not.
- **Summary:** Consistent for Rq, not for the probe-corrected Rρ.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-05
- Registry changes made in this phase: none
