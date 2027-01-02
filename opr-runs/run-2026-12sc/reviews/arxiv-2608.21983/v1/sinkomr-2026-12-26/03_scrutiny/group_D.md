# Phase 3: Group D, Loss strength

### D-01: Sample mean span loss by group

**Claim (verbatim).** "reduces the ensemble-averaged span loss L by more than a factor of two, dropping from 6.9 kHz in untreated devices to 3.1 kHz in treated devices" (Sec. IV C, p. 7; Fig. 5)

**Internal evidence.** 6.9/3.1 = 2.2 and the means agree with Fig. 5. Values read from the image reproduce them approximately. Eq. 19 as written, sum of Gamma x delta-f, has units Hz^2, not kHz; the kHz values are consistent with that sum divided by the frequency span (Fig. 6: '1.504 kHz/span'). No uncertainty is given. This block is about the sample means; the effect of treatment is D-02.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Uncertainty missing (P-21); the unit of Eq. 19 needs correction.

**Strongest reading.** The two sample means of the (span-averaged) excess rate are 6.9 and 3.1 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** The means match the figure; Eq. 19 lacks a division by span.

### D-02: ABAA halves the integrated TLS loss

**Claim (verbatim).** "the frequency-integrated TLS-induced relaxation loss over the measured tuning span decreases by approximately a factor of two" (Abstract, p. 1; Secs. IV C, VI)

**Internal evidence.** The factor is a ratio of means of two different device sets, dominated by the upper tail. The untrimmed set includes one qubit at 76 kHz. Marker values read from Fig. 5 by this review give medians of about 2.8 kHz (untrimmed) and 2.5-2.7 kHz (trimmed), i.e. the typical qubit is about the same. A Welch t-test on the values read gives p of about 0.17-0.20 with all qubits and about 0.14-0.25 without the outlier; Mann-Whitney gives p of about 0.2-0.45. Under reading jitter of 0.3-0.5 kHz p stayed above 0.05. The paper gives no test, interval or uncertainty for the loss.

**Literature.** [C-002] and [C-003] report a smaller median loss-tangent reduction of about 18-25% after ABAA, for total qubit loss and other devices; [C-003] calls the T1 improvement 'less obvious within the error range'. These do not refute a TLS-specific change, and do not establish a factor of two.

**Alternatives.** Chance difference between two small, skewed samples; differences of chip, wafer, cooldown or time between groups (not stated); junction area (E-07); readout or span differences entering the threshold-based sum. The background T1 medians are similar (85 vs 91 us). None of these is excluded.

**Standard practice.** Before-and-after data on the same devices, or randomised split of one wafer, with an interval on the ratio (P-7, P-18, P-28).

**Strongest reading.** In this sample the mean is lower in the trimmed set by about a factor of two; the median is nearly the same and the difference is not statistically resolved.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. IV C footnote
- **Would settle it:** Measure the same qubits before and after ABAA, with untreated controls in the same cooldowns, and report the paired ratio with an interval.
- **Summary:** Difference of means not significant and medians nearly equal, on values read from Fig. 5.

### D-03: Significant reduction without the outlier

**Claim (verbatim).** "Excluding this single outlier yields a baseline mean of ≈ 4.5 kHz, maintaining a statistically significant loss reduction of over 30%" (Footnote 1, p. 7)

**Internal evidence.** From the printed means, (28 x 6.9 - 76.4)/27 = 4.33 kHz (4.4 within rounding), so the reduction to 3.1 kHz is about 28-31%, not clearly 'over 30%'. No test is named. On the values read from Fig. 5, Welch gives a two-sided p of about 0.14 (trimmed values scaled to the printed mean) to 0.25, Mann-Whitney about 0.3-0.45, and no jittered reading gave p below 0.05. Even a one-sided Welch test would not reach 0.05 at the central values.

**Literature.** None.

**Alternatives.** A difference of this size arises by chance at these sample sizes and spreads.

**Standard practice.** Name the test and give p (P-18).

**Strongest reading.** Without the outlier the trimmed mean is lower by about 30%, not significantly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; footnote 1
- **Would settle it:** State the test used and release the per-qubit values.
- **Summary:** Per-qubit values read from Fig. 5 give no significant difference.

### D-04: Both methods independently show count-loss decoupling

**Claim (verbatim).** "both methods independently reveal a count–loss decoupling under moderate annealing" (Abstract, p. 1; Sec. I)

**Internal evidence.** The integrated span loss is computed only with 1D-DRF (Fig. 5 caption and Eq. 19); no 2D-CV span loss is reported. The 2D-CV support is its histogram of fitted I, and those fits are made on the 1D spectrum (Sec. III D), so the two are not independent. The arXiv listing words the same sentence as 'span-integrated dielectric loss is reduced by approximately a factor of two'.

**Literature.** None.

**Alternatives.** A feature of the 1D spectrum or of the groups would appear in both.

**Standard practice.** Independent quantification is needed (P-11).

**Strongest reading.** The 1D-DRF mean span loss and both sets of fitted-I histograms differ in the same direction in the upper range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III D; Fig. 5 caption; Eq. 19
- **Would settle it:** Report a 2D-CV loss measure that does not use the 1D fits.
- **Summary:** Only 1D-DRF gives a span loss, and 2D-CV fits reuse its spectrum.

### D-05: High-loss tail depleted

**Claim (verbatim).** "the high-energy tail of the distribution (ITLS > 1011 Hz2 ) undergoes systematic depletion, shifting the defect ensemble toward lower coupling regimes" (Sec. IV C, p. 6; Figs. 4, 11)

**Internal evidence.** In the pooled histograms of Fig. 11 the untrimmed bins between about 10^11 and 10^12 Hz^2 exceed the trimmed ones by more than the 28:24 device ratio, in both pipelines; above 10^12-10^13 the sparse bins change sign. No test or per-qubit clustering is considered (peaks on one qubit are not independent). Fig. 4 and Fig. 11 are both described as distributions of I = pi A gamma, but disagree: in Fig. 4 the 1D bulk is at 10^10-10^11 Hz^2 and reaches about 5 x 10^13, in Fig. 11 (1D, n = 1994) the bulk is at 10^9-10^10 and ends near 5 x 10^12. A significance-cut subset (Fig. 4) cannot extend above the full set; Fig. 10, with the same 1994 values, also has a point near 5 x 10^13 that the 1D panel of Fig. 11 lacks. Fig. 4's weighting is undefined, so where the 10^11 boundary falls in the distribution is uncertain.

**Literature.** None.

**Alternatives.** A few lossy qubits, or group differences other than treatment, could give the excess.

**Standard practice.** Per-qubit resampling and one consistent histogram definition (P-6, P-17).

**Strongest reading.** Pooled Fig. 11 shows fewer fits per device in 10^11-10^12 Hz^2 in the trimmed set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 11
- **Would settle it:** Reconcile Figs. 4 and 11 and bootstrap the tail fraction by qubit.
- **Summary:** Visible in one decade of the pooled data; untested, and Figs. 4 and 11 disagree.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
