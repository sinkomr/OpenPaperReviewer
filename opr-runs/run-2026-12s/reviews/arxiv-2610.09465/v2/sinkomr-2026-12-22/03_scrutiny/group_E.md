# Group E: Limits, significance and availability

### E-01: Surface plasmons bias EELS thickness

**Check.** Xin et al. abstract names the systematic error from surface-plasmon contributions to EELS thickness [C-013]; [55] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-013
- **Summary:** The Xin et al. abstract names surface-plasmon systematic error in EELS thickness.

### E-02: Loose bounds admit unphysical solutions

**Claim (verbatim).** "If the bounds are excessively broad, parameter combinations that reproduce the measured diffraction amplitudes without corresponding to the physical specimen geometry can become competitive." (Sec. 4, p. 15)

**Internal evidence.** No figure shows a competing solution; all bounds used (Table S3) give one minimum.

**Literature.** Not checked.

**Alternatives.** Not applicable.

**Standard practice.** Show one wide-bound run (P-7).

**Strongest reading.** A sensible caution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; Table S3
- **Would settle it:** One BO run with much wider bounds, showing the competing minima.
- **Summary:** No run with broad bounds is shown.

### E-03: Damage from the same lamella

**Claim (verbatim).** "Unlike those measurements, however, our approach determines the damage directly from the same lamella and the same reconstructed slice stack used for atomic-resolution structural analysis, without requiring a separately prepared cross-sectional reference specimen." (Sec. 5, p. 16; Abstract)

**Internal evidence.** t*, the reconstruction and the column profiles all come from one 4D-STEM dataset per region. No cross-section of the Si lamella enters the values.

**Literature.** No prior work opened here contradicts the workflow; BO of thickness with MEP appears in Karapetyan et al. [C-010], without this damage analysis.

**Alternatives.** Not applicable: a statement about procedure.

**Standard practice.** Accuracy is a separate question (P-8).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.6; Fig. 5
- **Summary:** The procedure as described uses only the lamella's own reconstruction; its accuracy is judged in D-04.

### E-04: Workflow requirements

**Claim (verbatim).** "Because it requires only the acquired diffraction data and a coarse prior estimate of the thickness, it can be incorporated into routine MEP workflows" (Sec. 5, p. 16)

**Internal evidence.** Sec. 2.3 adds separate scan-step and rotation sweeps, tilt from Kikuchi bands, per-dataset bounds on defocus and N, and about 7.7 h for one 2 kV area (longer for thicker ones).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the full inputs (P-4).

**Strongest reading.** Usable without a separate thickness measurement, at substantial compute cost.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, 2.3; Table S3
- **Would settle it:** State the full input list and cost in the conclusion.
- **Summary:** It also needs calibration sweeps, tilts, bounds on defocus and N, and hours of GPU time per area.

### E-05: Data and code availability

**Claim (verbatim).** "The 4D-STEM datasets, the reconstructed volumes, and the code used for the Bayesian optimization and the thickness analysis are available at https://doi.org/10.5281/zenodo.24739963." (Data availability, p. 17)

**Internal evidence.** A DOI is given and redirects to zenodo.org.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Deposit of raw data and code is good practice (P-1).

**Strongest reading.** A deposit is declared.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Data availability
- **Would settle it:** Open the record and list its files.
- **Summary:** The DOI resolves to Zenodo, which this environment could not open.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
