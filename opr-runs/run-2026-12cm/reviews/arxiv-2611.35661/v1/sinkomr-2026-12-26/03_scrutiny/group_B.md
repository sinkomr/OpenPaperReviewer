# Phase 3: Group B, Statistical detection of two components

### B-01: 61% of positions require two components

**Claim (verbatim).** "At 558 K, 61% of the positions require the two-component function even with this conservative criterion." (III A, p. 3; abstract; V)

**Internal evidence.** Table S1 gives 0.61 (BIC), 0.65 (F-test), 0.81 without the autocorrelation correction; 0.55-0.56 with half the frames. Sec. II and SM II define both fit functions, including the unequal baseline, and give the reason for it: a slow component much longer than the record cannot be told from a constant, so it is counted as a component. In Fig. 3(e) most slow times lie within a few times the 554 s window, where the slow term decays appreciably and is not a constant.

**Literature.** No outside source bears on this number.

**Alternatives.** These bear on what the count means (C-01), not on the count. (i) The one-component baseline is bounded to |B| <= 0.1 while a very slow second term can act as a constant, so one decay plus a large plateau is counted as two components. By a rough digitization of Fig. 3(e), about 16% of the plotted slow times exceed 3e3 s and 10% exceed 1e4 s (the paper states 4.0% above 1e5 s); a refit might move these, and the effect of a free constant on the count is not known. The "conservative" label refers to the autocorrelation correction, not to this choice. (ii) A rate that changes during the 1100 s record (SM III) averages into a non-KWW decay. (iii) Drift or beam-driven changes (not addressed). (iv) A continuous distribution of rates in one column.

**Standard practice.** The synthetic null (P-5) contains only stationary one-component KWW curves, so it tests noise, not these alternatives. No detection-power or bound-occupancy report (P-20). Fig. S3 shows many fits at gamma = 0.2 or 2.0. (items P-5, P-6, P-19, P-20)

**Strongest reading.** At 558 K, 61% of positions are classified as two-component by the stated comparison of the two fit functions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: II; III A; SM II; Table S1; Fig. 3(e)
- **Would settle it:** A refit with the same free constant in both models would show how much the count depends on the baseline choice.
- **Summary:** The count holds under the stated procedure; its unequal baseline freedom bears on the interpretation (C-01).

### B-02: False-positive rate excludes noise

**Claim (verbatim).** "The two-component relaxation at low temperatures therefore cannot be explained by noise." (III A, p. 3)

**Internal evidence.** False-positive rates 0.0-0.5% with noise of the measured amplitude and "serial correlation"; BIC uses lag-1 autocorrelation only.

**Literature.** None needed.

**Alternatives.** Two-time correlation noise is correlated over long lags; how the synthetic noise was generated beyond amplitude and serial correlation is not given.

**Standard practice.** A null built from the data (for example resampled frame blocks) would be stronger (P-20). (items P-5, P-20)

**Strongest reading.** Uncorrelated or short-range-correlated noise is very unlikely to produce a 61% fraction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III A; SM II
- **Would settle it:** State the noise generator and repeat the null with the full measured residual covariance.
- **Summary:** Excluded for noise of the simulated kind; longer-range correlation is not tested.

### B-03: Two-component residual is flat

**Claim (verbatim).** "the residual of the two-component fit is flat beyond the first two data points." (III A, p. 3)

**Internal evidence.** In Fig. 2(b), read at 400 dpi, the two-component mean residual is about +0.043 and +0.022 at the first two points, still about +0.01 at the third, crosses zero near 9 s, reaches about -0.009 near 15-25 s and about +0.004 near 85 s (reading error about 0.002). The standard-error band is too narrow to see at these excursions.

**Literature.** None.

**Alternatives.** The excursions may reflect a third timescale, a wrong functional form or the normalization of g.

**Standard practice.** The oscillation is about half that of the one-component fit (-0.018, +0.008), matching the paper's RMS ratio of 1.3-2.2. (items P-11)

**Strongest reading.** The two-component fit leaves a smaller, still systematic, residual.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Restate the sentence, or show residuals that are flat.
- **Summary:** Fig. 2(b) shows a dip of about -0.009 and a bump of about +0.004 after the first two points.

### B-04: F-test agrees

**Check.** 0.65, 0.31, 0.14, 0.08, 0.04 against 0.61, 0.27, 0.11, 0.05, 0.02. SM II says the two models are not nested, so the F-test label needs correcting; it is used for reference only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1; SM II
- **Summary:** Table S1 F-test fractions are close to BIC; the word "nested" conflicts with SM II.

### B-05: Early points do not matter; tau_fast to 30%

**Claim (verbatim).** "excluding these points changes neither the classification nor the conclusions (Sec. II of the Supplemental Material); we therefore include them and treat τfast as accurate to about 30%." (III A, p. 3)

**Internal evidence.** Fraction 0.62, 0.62, 0.61; median tau_fast 100 to 126 s. SM II also calls 0.62 the all-points value while the main analysis, which uses all points, gives 0.61.

**Literature.** None.

**Alternatives.** Bound-limited gamma, model form and drift also move tau_fast.

**Standard practice.** Refit on the two-component model only; no full error budget (P-4). (items P-3, P-7)

**Strongest reading.** Classification is insensitive to the first points; tau_fast shifts by 26% when they are removed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM II
- **Would settle it:** A per-position or ensemble uncertainty from refits under all analysis choices.
- **Summary:** Classification is unchanged; 30% reflects one systematic only.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
