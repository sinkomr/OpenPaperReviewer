# Phase 3: Group D, calibration and validation

### D-01: span of the reference lattices

**Claim (verbatim).** "the reference lattices span angular orientational order parameters from 0.54 to 0.97" (Results, p. 9)

**Internal evidence.** S3 labels 0.90, 0.79, 0.66, 0.54; S2 labels 0.85 and 0.66. The number of lattices is never given.

**Literature.** Not applicable.

**Alternatives.** The 0.97 lattice may exist and be omitted.

**Standard practice.** P-10.

**Strongest reading.** References from 0.54 to 0.90 are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S2, S3
- **Would settle it:** Show the 0.97 lattice and list all references with their values.
- **Summary:** Lattices from 0.54 to 0.90 are shown; none near 0.97.

### D-02: calibration across the order range

**Claim (verbatim).** "Its metrics can be calibrated against the real-space bond-orientational order parameter across the full order range using lithographic reference lattices." (Abstract; p. 9)

**Internal evidence.** Only the two fitted equations are given: no data points, number of lattices, R², residuals or constants' uncertainties. Recomputed: F6 at the random baseline 0.18 gives 0.1289 + 0.91√0.18 = 0.515, so a structureless ring is assigned an order of about 0.52. The lowest reference, 0.54, corresponds to C6+C12 = exp((0.54 - 0.9978)/0.1763) = 0.075, below the median 0.097 read in the CoFeB stripe region of Fig. 4b. 'Full order range' is at most 0.54-0.97.

**Literature.** ⟨|ψ6|⟩ is defined as in [9] [C-001].

**Alternatives.** The monotonic trend may partly reflect differences in ring contrast or grain size between the patterns (C-01).

**Standard practice.** P-2, P-17: a calibration is normally shown with its points and uncertainty.

**Strongest reading.** For these lithographic patterns, visible sixfold modulation increases with their order between about 0.66 and 0.90.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9, Figs. S3, 2b, 4b; calculation in block
- **Would settle it:** Plot every reference point with error bars, the fits, residuals and noise floor.
- **Summary:** A qualitative monotonic response is shown from 0.54 to 0.90; no calibration data, fit quality or uncertainty, and the low end is at the noise floor.

### D-03: best metric is C6+C12

**Claim (verbatim).** "The sum of harmonics C6+C12 gives the strongest, monotonic correlation with" (Results, p. 9)

**Internal evidence.** Neither the main text nor S4 gives a coefficient or a scatter plot; S4 repeats the statement.

**Literature.** Not applicable.

**Alternatives.** With few references, several metrics may be monotonic.

**Standard practice.** P-6: the metric was chosen after seeing the data.

**Strongest reading.** Both metrics were calibrated and both equations are printed (p. 9, S4); no conclusion turns on which correlates best, so the gap is a missing statistic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: p. 9, S4
- **Would settle it:** Table of correlation coefficients for C6, C6+C12 and F6 on the references.
- **Summary:** No correlation data for any metric are shown.

### D-04: reference material does not matter

**Claim (verbatim).** "The material differs from the sample studied here, which does not affect the calibration, since only a periodic texture of known order parameter is required." (S4, p. 18)

**Internal evidence.** Etched Pt/Co/Ta dots diffract through their topography and material contrast, with MOKE at most a part; CoFeB domains only through MOKE near crossed polarizers. Signal level, and so the noise bias of C_n (C-03), differ. The exposure and analyzer settings used for the references are not stated.

**Literature.** Diffracted magneto-optic signal is set by the Fourier component of magnetization [C-010].

**Alternatives.** Not applicable.

**Standard practice.** P-17.

**Strongest reading.** The geometric pattern sets the positions of diffraction features whatever the material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: S4, p. 10 (calibration constants are pipeline-specific)
- **Would settle it:** Calibrate on a sample pair at matched signal-to-noise, or show C_n is independent of signal level.
- **Summary:** Noise bias and offsets depend on contrast and signal level, which differ between etched dots and magnetic domains.

### D-05: coefficients reported in the supplement

**Claim (verbatim).** "The correlation coefficients and the absolute agreement are reported in the Supplementary Information" (Results, p. 11)

**Internal evidence.** S1-S4, their three figures and references were read; none gives a correlation coefficient, RMS difference or comparison plot between Kerr and diffraction maps.

**Literature.** Not applicable.

**Alternatives.** An earlier or later supplement may contain them; the arXiv v1 file does not.

**Standard practice.** P-10.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Supplementary Information S1-S4
- **Would settle it:** Add the coefficients, residuals and the alignment used.
- **Summary:** The Supplementary Information contains no correlation coefficient and no agreement measure.

### D-06: diffraction can replace segmentation

**Claim (verbatim).** "Both harmonic metrics follow the real-space order, so the diffraction can stand in for the imaging-and-segmentation evaluation process." (Results, p. 10)

**Internal evidence.** Digitized from Figs. 2a and 5 on about 620 grid points (±50 µT, 30-49 °C): Kerr standard deviation 0.053. RMS difference 0.061 for the F6 estimate and about 0.11 (mean offset +0.10) for the C6+C12 estimate; with the offset removed, about 0.06, still above 0.053. Pearson r 0.24 and about 0.45-0.48. Grid points are correlated, so no significance is attached.

**Literature.** Not applicable.

**Alternatives.** Noise per point, different prepared states in the two instruments, axis misalignment.

**Standard practice.** P-11, P-12.

**Strongest reading.** C6+C12 has a moderate positive correlation with Kerr order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 2a, 5 (digitized)
- **Would settle it:** Point-by-point scatter plot with uncertainties on independent data.
- **Summary:** Point by point the calibrated estimates predict the Kerr value no better than, or worse than, a constant.

### D-07: validation against Kerr microscopy

**Claim (verbatim).** "A validation against Kerr microscopy on a CoFeB multilayer confirms that the diffraction reproduces the field and temperature dependence of the ordering." (Abstract; p. 10)

**Internal evidence.** Digitized colour values, about 620 points: r with the Kerr map is 0.25 (F6) and 0.48 (C6+C12); outside the hatched stripe region, roughly 0.16-0.25 and 0.27-0.34, depending on how its outline is traced. A rigid field shift within ±5 µT gives 0.15-0.32 (F6) and 0.34-0.56 (C6+C12). Averaged over temperature (a field profile) r is 0.61 and 0.63; averaged over field, 0.21 and 0.75. So C6+C12 recovers part of the dependence, chiefly in averages; the point maps do not look alike. The comparison uses an alignment shift chosen after the fact (p. 10), 'averaged maps' that are not shown, and a Kerr instrument with its own coil and heater. C6+C12 in the stripe region is lower than in the lobes (about 0.10 against 0.14), which drives much of the agreement.

**Literature.** The Kerr order parameter follows [9] [C-001].

**Alternatives.** Part of the common trend can come from signal strength: domain contrast and ring intensity vary with temperature and field, and so does the noise bias of C_n.

**Standard practice.** P-6, P-12: no uncertainty, repeat or statistic is given.

**Strongest reading.** The summed C6+C12 map is positively correlated with the Kerr order map (r about 0.5), with lower values around zero field. The F6 map reproduces it only weakly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 2b, 4b, 5 (digitized)
- **Would settle it:** Stated correlation statistics, repeat maps and simultaneous or same-area Kerr and diffraction.
- **Summary:** C6+C12 follows broad trends of the Kerr map with moderate correlation; F6 barely does.

### D-08: F6 gives absolute order

**Claim (verbatim).** "while F6 maps onto the absolute order parameter through its calibration" (Results, p. 10)

**Internal evidence.** The means agree (difference 0.000), which follows partly from the baseline: F6 median 0.175 maps to about 0.51, the Kerr median. In the stripe region the estimate is 0.50 against Kerr 0.45-0.46; in the lobes 0.53 against 0.57. The estimate barely changes where Kerr order does.

**Literature.** Not applicable.

**Alternatives.** Coincidence of the baseline value with the sample's typical order.

**Standard practice.** P-2.

**Strongest reading.** The F6 estimate has the right average for this sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Figs. 2a, 5b (digitized); p. 9
- **Would settle it:** Residuals against Kerr values with the noise baseline accounted for.
- **Summary:** Its RMS error (0.06) exceeds the spread of the Kerr values themselves (0.05).

### D-09: sensitivity floor

**Claim (verbatim).** "below about 0.5, as estimated from the maps, the angular modulation of the ring drops into the noise of the present, unoptimized setup" (Results, p. 11)

**Internal evidence.** The paper states a floor near 0.5. From its own numbers the F6 floor is 0.515; the C6+C12 estimate in the Kerr stripe region is about 0.58 ± 0.05 (Kerr 0.46). The sample's Kerr values span about 0.40-0.60. The paper itself states the limit (p. 11), but goes on to say the method resolves the ordering "across the range probed here" (pp. 11-12), so the limit is not carried into the conclusions.

**Literature.** Not applicable.

**Alternatives.** The stripe region may not be a perfect null.

**Standard practice.** P-14.

**Strongest reading.** There is a noise floor, and it is not below 0.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9 equations, S3 baseline; Figs. 4, 5 (digitized)
- **Would settle it:** Measure the metrics on isotropic references and repeated frames.
- **Summary:** Values up to about 0.58 are what a ring without order returns, so most of the sample range is at the floor.

### D-10: performance on better ordered lattices

**Claim (verbatim).** "the agreement with Kerr microscopy found here is a conservative indication that the method performs even better on more ordered lattices" (Results, p. 11)

**Internal evidence.** Fig. S3 shows strong six-spot patterns at 0.79 and 0.90, which supports better signal for single-orientation patterns. A hexatic or solid lattice broken into many random grains would still average out (C-01).

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Strongest reading.** Signal is stronger for well-ordered, singly oriented patterns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Fig. S3; derivation under C-01
- **Would settle it:** A Kerr-validated magnetic sample with order above 0.7.
- **Summary:** Sharper peaks in oriented references do not show better agreement for multigrain magnetic lattices.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-06
- Registry changes made in this phase: none
