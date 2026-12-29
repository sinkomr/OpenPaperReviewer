# Group B: ddPDF observations

### B-01: ~3 Å oscillation to ~10 Å

**Claim (verbatim).** "The measured ddPDFs exhibit a ∼3-Å wavelength oscillation that extends ∼ 10 Å." (abstract)

**Internal evidence.** Fig. 1c shows two cycles under a cosine fit from about 2.7 to 9.1 Å. Fitting a cosine to the red curve's pixels gives 2.75 ± 0.1 Å (reading uncertainty). Refitting the ddPDF digitized from Fig. 2b gives about 2.5-2.8 Å for windows within 2.5-10 Å, 2.5 Å for 3-11 Å and 3.2 Å for 3-12 Å. Fig. S3a shows the same in a second experiment.

**Literature.** Not needed for the observation.

**Alternatives.** Core residual (A-02) affects the origin, not the presence of the feature. Two cycles make the period weakly defined: the Fourier amplitude at 3.4 Å over 3-10 Å is still 0.8 of the peak value.

**Standard practice.** An uncertainty on the period and the fit range (P-2).

**Strongest reading.** As written, with "∼3 Å" meaning about 2.5-3.2 Å, depending on window.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The oscillation is visible in two datasets; its period is near 2.75 Å and loosely defined.

### B-02: features beyond 10 Å are artefacts

**Claim (verbatim).** "Beyond ∼10 Å, there are small peaks introduced from the finite Q-range of the Fourier transform or small residuals from the background subtraction." (p. 3)

**Internal evidence.** No test is given. In the digitized ddPDF the rms is 0.074 Å⁻² at 3-8 Å, 0.042 at 10-15 Å and 0.029 at 15-20 Å: reduced but not negligible. The paper's own NC + ligand model predicts Pb-Sn signal out to 30 Å (Fig. 2b-c; rms 0.042 at 10-20 Å), and its Pt model gives oscillations to the NC diameter (Fig. 3a).

**Alternatives.** The features may be surface correlations, core residual or termination ripple. If they are residuals, the same residuals may contribute below 10 Å.

**Standard practice.** Show that the features change with Qmax or subtraction parameters (P-6, P-11).

**Authors' best reply.** The paper claims oscillations only to about 10 Å (abstract; conclusions, p. 5), and no conclusion uses features beyond that. This answers the weight of the finding, not the missing test: the statement stays unsupported, but every conclusion stands with a caveat. Possible leakage of residuals below 10 Å is carried by A-02.

**Strongest reading.** The ddPDF weakens beyond about 10 Å; the cause of what remains is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Fig. 1c, Fig. 2b-c, Fig. 3a
- **Would settle it:** ddPDFs at several Qmax values and with a measured core reference.
- **Summary:** The long-range features are dismissed without a test, against the paper's own model.

### B-03: no change with added salt

**Check.** Fig. S3b overlays 0, 15 and 30 mM ddPDFs; they nearly coincide over 3-30 Å. The matching salt background is subtracted in each case, so this shows that no salt-dependent change in correlations is resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three traces nearly coincide.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
