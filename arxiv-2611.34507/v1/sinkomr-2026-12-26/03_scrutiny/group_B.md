# Phase 3: Group B

### B-01: deconvolution removes the tip impact

**Claim (verbatim).** see registry (Sec. 2).

**Internal evidence.** Fig. 2 shows raw and corrected profiles; the space widens by 5.5-7 nm.

**Literature.** Reconstruction yields an upper bound on the specimen, needs the tip shape, and cannot recover regions the tip did not touch [C-001].

**Alternatives.** Residual error from an imperfect tip model or unreached regions.

**Standard practice.** State the tip shape and mark uncertain regions (P-17).

**Strongest reading.** Deconvolution reduces tip broadening where the tip touched the surface, given an accurate tip shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 2
- **Would settle it:** The tip shape used, with a map of pixels where the surface is not determined.
- **Summary:** Tip effects are reduced, not in general removed.

### B-02: deconvolved lateral dimensions are accurate

**Claim (verbatim).** see registry (Fig. 2 caption).

**Internal evidence.** Only raw and corrected profiles are shown, with a representative probe (Fig. 1, SEM and 3D profile). The trench widens by 5.5-7 nm (Fig. 2, +-1 nm), several times the paper's 1.24 nm largest difference, and about the probe's width near its apex (about 6 nm), as expected where walls are touched near the apex. No algorithm, deconvolution tip shape, wear check or reference value is given. Calculation from Fig. 1 (+-3 nm, includes SEM blur): width about 9, 13, 18 and 22 nm at 30, 100, 190 and 280 nm above the apex, a flank half-angle near 1.5 degrees; Fig. 6b sidewalls are 1.6-2.0 degrees from vertical (atan((53-37)/2/240) = 1.9 degrees). With the apex at the floor, the corrected trench (Fig. 2) is about 8.5, 13 and 17 nm at the first three heights: the probe fills it to within reading error. Deep walls may therefore be set partly by the tip flank. Assumption: the probe used resembles Fig. 1.

**Literature.** The reconstruction needs a tip model and contains the true surface; what the tip did not touch cannot be recovered [C-001]. With a correct model, reconstructed gate widths are upper bounds.

**Alternatives.** A wrong or worn tip model would shift every CD. Differences between regions partly cancel; where the tip limits the profile, regions may also agree because the same tip sets it. Nothing in the paper bounds either effect.

**Standard practice.** Tip characterization before and after, and a reference cross-section (P-17, P-19, P-20). The first is needed for the accuracy claim.

**Strongest reading.** Deconvolution removes several nanometres of tip broadening; the accuracy of the result is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2 and caption; C-001
- **Would settle it:** TEM or calibrated CD-AFM CDs at several depths on the same structures.
- **Summary:** No reference or tip-shape information supports "accurate". The abstract does not state accuracy, so this is a supporting claim.

### B-03: trench depth of 300 nm reached

**Claim (verbatim).** see registry (Sec. 3). The text adds that a uniform depth with multiple floor pixels is seen.

**Internal evidence.** Figs. 2 and 4 show floors near -300 nm in both cross-section directions; Fig. 5 gives 302 nm with sigma 1-3 nm over ten segments.

**Literature.** Regions a tip cannot enter read shallow [C-001], so agreement with the design depth is meaningful.

**Alternatives.** A tip wedged at a fixed depth would give depth that varies with opening width; the floors are uniform and match the expected value. The floor is narrow (raw about 0-3 nm) and the expected depth is a design figure, not a measurement.

**Standard practice.** Independent depth reference (P-19): optional for reaching the floor, needed for absolute accuracy.

**Strongest reading.** The tip reaches the floor at about 300 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4, 5
- **Summary:** Uniform floors at the expected depth in two cross-section directions.

### B-04: gate heights, device and dummy

**Check.** Fig. 5 labels match the text; the region means differ by 0.1 nm, well inside sigma. Bar tops read from the chart are consistent with the labels within about 1 nm. The dummy value is one line, sigma is not defined as spatial or repeat spread, and Z calibration is not stated: caveats on precision, not on the agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Text and figure agree; region means coincide within their spread.

### B-05: gate-only height uncertainty

**Claim (verbatim).** see registry (Sec. 3, p. 4).

**Internal evidence.** The text gives 302.1 +- 1.2 nm; the Fig. 5 label gives 302.1 nm +-1.6 nm(sigma). Estimate from the five bars and their error bars read from the chart: sqrt(mean within-segment variance + variance of segment means) is about 1.8 nm, closer to 1.6.

**Literature.** No outside source involved.

**Alternatives.** A typing error copying the device value is the likely ordinary explanation.

**Standard practice.** One value per quantity (P-13).

**Strongest reading.** The gate-only mean height is 302.1 nm; its spread is as plotted in Fig. 5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5 label against Sec. 3 text, p. 4
- **Would settle it:** A corrected value with the definition of sigma.
- **Summary:** The text's +-1.2 nm conflicts with +-1.6 nm in the figure.

### B-06: height from gate top to nanosheet top

**Check.** Fig. 5 labels and bars agree with the text (device four lines, dummy one). Precision only: sigma undefined and no reference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Matches Fig. 5.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
