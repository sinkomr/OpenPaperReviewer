# Group B: Raman thermometry

### B-01: A1g linear above 100 K

**Claim (verbatim).** "the out-of-plane A1g Raman mode shifts linearly with temperature above 100 K" (Abstract; Conclusion)

**Internal evidence.** Fig. 2(c), digitized: bare data exist only at 298–1223 K, so nothing shows linearity from 100 K for that sample. The encapsulated series has no points between 373 and 923 K, 550 K of the 100–1273 K range. Below about 100 K the shift is not monotonic. In the bare series, linear residuals run +0.32 cm−1 at 298 K, −0.48 at 573 K, +0.58 at 1223 K; a quadratic halves the rms (0.27 to 0.14 cm−1) and gives local slopes from −0.0167 (298 K) to −0.0109 cm−1/K (1223 K).

**Literature.** [12] (C-002) reports a nonlinear A1g dependence for monolayer WS2 on quartz.

**Alternatives.** The curvature may be anharmonicity, strain from the membrane, or heating-calibration nonlinearity; none is excluded.

**Standard practice.** Data across the claimed range and a residual plot (P-9). (P-9, P-10, P-14)

**Strongest reading.** A linear calibration to within about ±0.6 cm−1 (±40 K): 298–1223 K bare; 100–373 and 923–1273 K encapsulated, with the gap interpolated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** A1g positions for the encapsulated sample at 373–923 K (off-resonance laser) and for the bare one at 100–298 K.
- **Summary:** Bare data start at 298 K; encapsulated has no points from 373 to 923 K; residuals are structured.

### B-02: Bare slope

**Claim (verbatim).** "a slope of −0.0138 cm−1 /K in non-encapsulated WS2 (fitted over 298–1223 K)" (Abstract; p. 3, Eq. (1))

**Internal evidence.** Refit of the 20 digitized points gives −0.01382 ± 0.00022 cm−1/K and ω0 = 417.95, as printed. The figure and text agree.

**Literature.** Values from other samples span −0.006 to −0.0149 [C-002].

**Alternatives.** As a chord over a curved dependence the value depends on range (see B-01).

**Standard practice.** Calibration uncertainty is not included (P-4), a caveat on transfer, not on the fit. (P-3, P-13)

**Strongest reading.** The average slope of this sample over 298–1223 K is as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Refit of the digitized points gives −0.01382 ± 0.00022 cm−1/K.

### B-03: Encapsulated slope

**Claim (verbatim).** "a measurably smaller slope of −0.0121 cm−1 /K in an hBN-encapsulated sample (fitted over 100–1273 K)" (Abstract; p. 5)

**Internal evidence.** Refit of the digitized points from 150 K upward gives −0.01214 ± 0.00016 cm−1/K; restricting to T ≥ 298 K gives −0.01213. Restricted to 923–1273 K it is −0.0118 ± 0.0009.

**Literature.** No outside test.

**Alternatives.** Chip-to-chip calibration differences affect the comparison (B-05).

**Standard practice.** Data gap at 373–923 K is judged in B-01. (P-3, P-13)

**Strongest reading.** The fit slope of this sample over its points is as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Refit (T ≥ 150 K) gives −0.01214 ± 0.00016 cm−1/K.

### B-04: Anti-Stokes value

**Claim (verbatim).** "the same dataset analysed with the anti-Stokes A1g line included gives −0.0134 cm−1 /K [7]" (Results, p. 3)

**Internal evidence.** Only asserted here.

**Literature.** [7] (C-001) states a linear shift of −0.0134 cm−1/K "up to 950 °C". Its main text does not mention anti-Stokes lines; its supplement was not available.

**Alternatives.** The two values could come from different chips or ranges.

**Standard practice.** State the analysis behind both numbers (P-12). (P-12)

**Strongest reading.** [7] reports −0.0134 cm−1/K for a WS2 A1g series on a calibrated membrane.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** The supplement of [7] or the Zenodo data.
- **Summary:** [7] quotes −0.0134 cm−1/K, but its text does not show the anti-Stokes analysis or identify the dataset.

### B-05: Controlled comparison

**Claim (verbatim).** "the two configurations measured here were acquired on the same platform with identical excitation and fitting procedures, making the difference between them, quantified below, a controlled comparison." (Results, p. 3)

**Internal evidence.** Methods: the encapsulated stack was placed "onto a second membrane chip". Each chip has its own current–temperature calibration of unstated accuracy. n = 1 per type. The encapsulated series lacks 373–923 K. Fitting the bare series to the same windows (298–373 and 923–1223 K) gives −0.0140 ± 0.0002, so the sampling gap does not remove the difference; at 923 K and above alone the slopes are −0.0123 ± 0.0007 and −0.0118 ± 0.0009, indistinguishable.

**Literature.** None needed.

**Alternatives.** Chip calibration error, sample strain, or laser heating could each produce a 12% slope difference; none is excluded.

**Standard practice.** Both samples on one chip, or a chip swap; several flakes (P-6, P-15). (P-6, P-15)

**Weight.** The Introduction (p. 2) lists an assessment of robustness "across different encapsulation conditions" as part of what is new, so the confound narrows that conclusion.

**Strongest reading.** The two samples, as measured, have different full-range slopes; the cause cannot be assigned to encapsulation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods, p. 2; Fig. 2c
- **Would settle it:** A bare and an encapsulated region measured on the same membrane, repeated on several flakes.
- **Summary:** Two different membrane chips, one sample each, different temperature sampling.

### B-06: Scale-combination check

**Check.** Reproduced from the digitized points (−0.01213 ± 0.00022). It addresses the two temperature scales, not the difference between chips (B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Refit gives −0.01213 ± 0.00022 cm−1/K.

### B-07: Transfer error

**Claim (verbatim).** "using one sample’s slope to read the other’s temperature leaves a systematic error of 12%, or ∼120 K at 1000 K." (Discussion, p. 8)

**Internal evidence.** 12% × 1000 K holds if the reading is anchored at 0 K, the intercept form of Eq. (1): the encapsulated A1g at 1000 K (407.45 cm−1) read with its own intercept (419.55) and the bare slope gives 877 K (−123 K); the reverse case gives 1140 K (+140 K). With a room-temperature reference, a shift of −0.0121 × 702 K read with −0.0138 gives 913 K: error about −87 K (or +98 K the other way), so the stated "floor" (p. 8) is not general. Using the full bare calibration (ω0 = 417.95, −0.0138) on the encapsulated A1g at 1000 K (407.45 cm−1) gives 761 K: error about −240 K, because the two lines are offset by about 1.6 cm−1.

**Literature.** Not a literature question.

**Alternatives.** The paper means a slope-only comparison, as p. 8 says the slope is a differential quantity; the anchor is not stated.

**Standard practice.** State the reference and include the offset (P-4). (P-4, P-13)

**Strongest reading.** A slope-only transfer errs by about 85–140 K at 1000 K depending on the anchor; 12% (~120 K) is the value for a 0 K anchor. B-08 holds at any of these.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Eq. (1)
- **Would settle it:** A stated transfer procedure and its error evaluated on the two datasets.
- **Summary:** The ~120 K figure assumes a 0 K anchor; a room-temperature anchor gives about 85–100 K, a whole-calibration transfer about 240 K.

### B-08: Not transferable

**Claim (verbatim).** "A Raman calibration obtained on a bare monolayer therefore cannot be carried over to an encapsulated heterostructure without re-calibration." (Discussion, p. 8)

**Internal evidence.** The two fitted lines differ by about 1.6 cm−1 at 0 K and more at high T; one counterexample suffices for "cannot be assumed to carry over".

**Literature.** [12] (C-002) also finds sample- and substrate-dependence among reported coefficients.

**Alternatives.** Whether encapsulation itself or chip/flake variation causes it is open (B-05); either way re-calibration is needed.

**Standard practice.** Replication would size the spread. (P-10)

**Strongest reading.** A calibration from one flake and chip must not be assumed valid for another.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Summary:** These two samples differ in offset (~1.6 cm−1) and slope, so one calibration does not serve both.

### B-09: Small curvature

**Check.** The bare-sample quadratic differs from the line by at most 0.44 cm−1 (reproduced). At 0.0138 cm−1/K this is about 32 K, larger than the ~13 K Raman uncertainty quoted on the same page, so "small" holds in wavenumber, not for thermometry. Would settle it: quote the curvature error in kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Reproduced (0.44 cm−1 for bare), but that is about 30 K, more than the quoted thermometer uncertainties.

### B-10: Spread of coefficients

**Check.** [12] (C-002) gives −0.006 and −0.0149 cm−1/K as the reported minimum and maximum for A1g.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** [12] states that minimum and maximum.

### B-11: Huang wrinkling

**Check.** [12] (C-002) did restrict A1g to below 380 K, but says the anomaly "may be explained by possible forming of wrinkles". The paper states it as fact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Summary:** [12] offers wrinkling as a possible explanation, not an established cause.

### B-12: Intrinsic softening

**Check.** Both samples soften by a similar amount; [12] (C-002) attributes the WS2 A1g shift to thermal expansion and anharmonic decay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-002
- **Summary:** Both samples soften with temperature, as anharmonicity and expansion predict.

### B-13: hBN constraint

**Claim (verbatim).** "This difference is in the direction expected if the hBN layers mechanically constrain the monolayer" (Results, p. 5)

**Internal evidence.** Only a sign argument; no strain estimate.

**Literature.** [21] (C-007) was not opened.

**Alternatives.** Chip calibration, flake strain and self-heating are not excluded (B-05). The A1g mode is out of plane and is expected to couple weakly to in-plane strain (recollection, unverified).

**Standard practice.** An estimate of strain times Grüneisen response. (P-7)

**Strongest reading.** A conjecture consistent with the sign of the difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Residual strain from E2g or exciton position on the same spots, with a numerical estimate.
- **Summary:** No strain measurement; the paper says the test is left for future work.

### B-14: Overall intensity

**Check.** Fig. 2(b) has a colour scale up to 3000 and reaches it near 200 K; Fig. 2(a) stops near 340, and at room temperature (b) is still brighter. The claim may hold after normalizing to integration time and power, which are not given. Would settle it: counts per second per mW for both at 298 K and 1000 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Summary:** Fig. 2b shows larger counts (scale to 3000) than Fig. 2a (~340); no normalization or integration time is given.

### B-15: Resonance explanation

**Claim (verbatim).** "This redistribution is consistent with a change in resonance condition." (Results, p. 4)

**Internal evidence.** The main text gives a narrative: intensity peaks near 225 K where B crosses 2.410 eV. No B-exciton energy is shown.

**Literature.** Not checked.

**Alternatives.** Cavity interference varying with temperature; fit failure at low signal.

**Standard practice.** Measured B-exciton energy against intensity. (P-7)

**Strongest reading.** The intensity changes strongly with temperature; the cause is not testable from what was supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; SI S7 not available
- **Would settle it:** SI S7, or reflectance spectra of the B exciton against temperature.
- **Summary:** The analysis and the B-exciton position are in the missing supplement.

### B-16: Unambiguous A1g

**Check.** True for the bare series. For the encapsulated sample p. 4 reports "gaps in the extracted peak positions" and Fig. 2(c) has none between 373 and 923 K. Would settle it: restrict the statement to the bare sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 2c
- **Summary:** The paper itself reports gaps in the encapsulated A1g positions at intermediate temperatures.

### B-17: Raman low-temperature limit

**Check.** Fig. 2(c) shows positions flat or falling on cooling below about 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Encapsulated points are flat or non-monotonic below about 100 K.

## Group B summary

- Verdicts: 7 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
