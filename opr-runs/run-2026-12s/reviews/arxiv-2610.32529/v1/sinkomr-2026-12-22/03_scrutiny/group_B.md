# Group B: Normal-state transport

### B-01: Resistivity rise

**Claim (verbatim).** "The normal-state resistivity rises by 21% (dc) and 25% (optical) with the plasma dose" (Abstract; Table I)

**Internal evidence.** Recomputed: 648/537 = 1.207; 266.9/213.2 = 1.252; both rise monotonically. One device and one film per dose, no uncertainties; dc uses nominal width, XRR thickness. Optical values come from unpublished [23].

**Literature.** [23] unavailable (C-014).

**Alternatives.** Geometry differences from unequal etch times (49 to 80 s) could move dc values; the separate optical trend does not depend on etching.

**Standard practice.** Replicate wires (P-7); optional for the direction.

**Strongest reading.** Both resistivities increase with dose by about these amounts in this series.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Both monotonic trends follow from Table I.

### B-02: Tc and width unchanged

**Claim (verbatim).** "while the critical temperature and the transition width are unchanged" (Abstract; Sec. V)

**Internal evidence.** Tc = 12.13, 11.77, 12.19, 11.77 K; widths 0.93-0.98 K. No dose trend. Spread 0.42 K against a stated accuracy of 0.01 K, so the films or devices differ by more than the instrument resolves; the untreated Hall bar of the same recipe gives 11.55 K.

**Literature.** No cited value.

**Alternatives.** Chip-to-chip variation could hide a shift of several tenths of a kelvin, the size of the supercurrent-endpoint effect the paper interprets.

**Reply from the paper.** The values are given (Table I), described as a narrow band with no degradation (Sec. III B 1), and Sec. IV B refers to sample-to-sample scatter. The abstract and Sec. V still say unchanged without that qualifier.

**Standard practice.** Several devices per dose (P-7).

**Strongest reading.** No monotonic change of Tc is resolved above about 0.4 K device-to-device scatter.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Appendix A
- **Would settle it:** Several bridges and chips per dose to measure the scatter.
- **Summary:** No trend, but only to about 0.4 K, comparable to the effect discussed later.

### B-03: Carriers and mobility

**Claim (verbatim).** "This increase is carried by a monotonic decrease of the carrier concentration by 14.2% and of the mobility by 7.0%" (Sec. III B 1)

**Internal evidence.** The product 1/((1-0.142)(1-0.070)) = 1.253 matches the 25.2% optical rise, so the numbers are consistent. The fits themselves are not shown.

**Literature.** [23] unavailable (C-014).

**Alternatives.** Fixed-thickness single-layer model can trade N against mobility when an oxide layer is added.

**Standard practice.** Fit parameters and correlations needed.

**Strongest reading.** The quoted changes are arithmetically consistent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III B 1; C-014
- **Would settle it:** Publish the ellipsometry model and data.
- **Summary:** Rests on unpublished ellipsometry.

### B-04: dc/optical ratio

**Claim (verbatim).** "Their constancy shows that they do not change with the O2 exposure. The dose effect resides in the material alone." (Sec. IV B)

**Internal evidence.** Ratios are 2.52, 2.47, 2.54, 2.43 (recomputed; mean 2.49). This limits net relative changes of the dc extras to a few percent, but several contributions can compensate, and a normal-state ratio says nothing about weak spots that limit supercurrent.

**Literature.** No cited value.

**Alternatives.** Etch damage, width and thickness error changing in opposite directions.

**Standard practice.** Measured widths (P-12).

**Strongest reading.** The net non-optical contribution to dc resistivity is constant to about 5%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** SEM widths of the four wires.
- **Summary:** Constant ratio bounds the net extra, not each contribution.

### B-05: RRR shift

**Claim (verbatim).** "The measured resistivity increase of 20.7% predicts RRR ≈ 0.92, in agreement with the observed values." (Sec. IV B)

**Internal evidence.** With a constant added resistivity r = 0.207 of the untreated 300 K value, RRR = 1.207/(1/0.904 + 0.207) = 0.919, matching 0.916-0.921.

**Literature.** Not cited.

**Alternatives.** None that changes the conclusion.

**Standard practice.** Adequate.

**Strongest reading.** Observed RRR is consistent with added temperature-independent scattering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Estimate reproduces.

### B-06: Disorder-induced Tc shift

**Claim (verbatim).** "Extrapolating that suppression to the 20.7% increase observed here predicts a shift of about 0.06 K, well below the sample-to-sample scatter." (Sec. IV B)

**Internal evidence.** The paper states that nearly an order of magnitude in resistivity lowers Tc from 11.7 to 5.4 K (6.3 K). For a factor N = 8, linear scaling in relative resistivity gives 6.3 x 0.207/7 = 0.19 K; logarithmic scaling gives 6.3 x ln1.207/ln8 = 0.57 K. 0.06 K would need a factor near 23 if linear. A curve from [21] that is flat at small resistivity increases could give 0.06 K; the text does not show its shape or the resistivities.

**Literature.** Only a secondhand summary of the abstract of [21] was seen, with no values (C-008).

**Alternatives.** A non-linear interpolation of the data in [21] (not read).

**Standard practice.** State the data points and the interpolation.

**Strongest reading.** The size of the expected shift cannot be checked from the material available. Table I itself shows no resistive Tc shift in C_40s despite 19% higher dc resistivity.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV B; paper: Table I; C-008
- **Would settle it:** The resistivity values from [21] and the interpolation used.
- **Summary:** The 0.06 K value depends on data in [21] that were not read.

### B-07: Saturation with thickness

**Claim (verbatim).** "The dc resistivity saturates together with the film thickness, consistent with the surface oxide as the source of the added scattering." (Sec. IV B)

**Internal evidence.** dc: 639 to 648 while thickness 12.8 to 12.9 nm. Optical resistivity rises 251.9 to 266.9 over the same step, and between 20 and 40 s thickness jumps 1.0 nm while dc rises less than in the first 20 s.

**Literature.** Not cited.

**Alternatives.** dc plateau from device geometry scatter.

**Standard practice.** Replicates (P-7).

**Strongest reading.** dc resistivity changes little from 40 to 60 s.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: p. 3
- **Would settle it:** Replicate devices and longer doses.
- **Summary:** Only dc shows the plateau; optical keeps rising.

### B-08: Grains well connected

**Claim (verbatim).** "The grains in our films are therefore well connected, and the boundary oxide adds a series resistance rather than isolating them." (Sec. IV B)

**Internal evidence.** Resistance rises only 8-11% from 300 K to Tc and the transition is one step of 0.94 K. R(T) curves of the wires are not shown.

**Literature.** [30] not opened.

**Alternatives.** Percolating good paths.

**Standard practice.** Show R(T) (P-4).

**Strongest reading.** A continuous metallic path with modest barriers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Table I; paper: Sec. IV B
- **Summary:** Weak negative TCR and one transition step fit connected grains.

### B-09: Films equal before treatment

**Claim (verbatim).** "Ellipsometry before the plasma step confirms that the four films had nearly the same optical and free-carrier response, so the differences after treatment are caused by the treatment alone" (Sec. IV B)

**Internal evidence.** No pre-treatment values are given. Optical equality would not cover the later, chip-by-chip etching that affects the wires.

**Literature.** [23] unavailable (C-014).

**Alternatives.** Etch-time differences (49 s against 70-80 s) enter after this check.

**Standard practice.** Show pre-treatment values.

**Strongest reading.** Cannot be judged; at most applies to unpatterned optical properties.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV B; C-014
- **Would settle it:** Pre-treatment ellipsometry table.
- **Summary:** Data are only in the unpublished companion.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
