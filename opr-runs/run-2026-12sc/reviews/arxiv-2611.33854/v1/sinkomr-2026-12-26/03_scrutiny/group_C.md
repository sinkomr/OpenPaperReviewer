# Group C: Bandwidth and repeatability

### C-01: Equal points and time

**Check.** Stated on p. 2: 3,000 points per experiment, interleaved. Equal time follows if delays and shots are equal, which is implied. The duration itself and the shots per delay are not given (P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Procedure statement; duration undisclosed.

### C-02: Broadband CDFs overlap most

**Check.** Fig. 2b shows the eight broadband CDFs nearly coincident, the narrowband and single-frequency ones spread. The three columns have visibly different data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in Fig. 2b.

### C-03: Median spreads

**Check.** Medians read from Fig. 2c give single-frequency 2.32 − 0.78 = 1.54 M; divided by the median of the eight (2.07) this is 74 %. Broadband 0.07/1.2 = 6 %. The paper does not say what the percentage is relative to, or give uncertainties on each median.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from Fig. 2c.

### C-04: Order of magnitude less spread

**Claim (verbatim).** "In contrast to repeated measurements at a single frequency, the medians of the broadband Q distributions spread by an order of magnitude less over 3 days." (Abstract)

**Internal evidence.** Spreads are 1.54 M and 0.07 M (Fig. 2c): a factor of 22 absolute and 74/6 = 12 relative. Text, figure and abstract agree. The eight repeats of the three experiments were interleaved, which controls for drift.

**Literature.** Averaging over frequency reducing variability agrees with [C-001].

**Alternatives.** Part of the single-frequency spread is the particular TLS near 5.47 GHz during these 3 days; another qubit or window could give a different factor. Averaging alone would reduce the spread; that is the claim.

**Standard practice.** One qubit, one 3-day window, one single-frequency point (P-16). The claim is worded about this comparison and needs no more.

**Strongest reading.** As written, for the qubit measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Recomputed factor of 12 to 22 on one qubit.

### C-05: Median KS distances

**Check.** Fig. S3a–c shows medians 0.57, 0.17 and 0.03. They are computed on points passing the filters in all eight sweeps (S3); how many points that removes is not stated, and it removes places where a fit fails in only some repeats (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figures agree with the values; selection fraction undisclosed.

### C-06: Only broadband nears the floor

**Claim (verbatim).** "The distance between the cumulative distributions of repeats comes close to its sampling floor only for the broadband sweeps." (Abstract)

**Internal evidence.** Median D is 26, 8.3 and 1.4 times the permutation floor of about 0.02 (Fig. S3). The broadband median stays above its floor at full sampling, so repeats are still distinguishable, which 'comes close' allows.

**Literature.** Permutation resampling is cited to ref. 24, not opened.

**Alternatives.** (i) Restricting to points that pass in all eight sweeps removes some disagreement. (ii) Permuting labels point by point ignores correlation between neighbouring frequencies, strongest in the 17 kHz narrowband step, so the floor is likely too low there (P-26). Neither is large enough to close gaps of 8 to 26 times.

**Standard practice.** A floor from block permutation would handle correlation; D on all passing points of each sweep would test the selection. Both are refinements.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, Sec. S3
- **Summary:** Ratios of 1.4 against 8 and 26 are robust to the noted choices.

### C-07: Coarser steps raise the floor faster

**Check.** Fig. S3f: from about 3,000 to 100 points the broadband median D rises from 0.03 to 0.12 (4 times) and the floor from 0.02 to 0.10 (5 times), so their ratio falls toward 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** True in ratio, as read from Fig. S3f.

### C-08: Floor below Kolmogorov value

**Check.** σ0 = √(2/3000) = 0.0258, so 0.77 σ0 = 0.020, matching the plotted floor, below 0.83 σ0 = 0.021. A point-by-point permutation keeps the frequency dependence in both samples, which gives a floor below the independent-draw law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic and reading are consistent.

## Group C summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05
- Registry changes made in this phase: none
