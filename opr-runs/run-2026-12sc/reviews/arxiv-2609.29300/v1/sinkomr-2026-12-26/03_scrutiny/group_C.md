# Phase 3: Group C, Raw-bit statistics and correlations

### C-01: Raw entropy and min-entropy

**Claim (verbatim).** "the raw Shannon entropy reaches 0.9981 bit (99.8% of the theoretical maximum), with a min-entropy of 0.9271 bit." (Abstract; Sec. II B; III)

**Internal evidence.** H = 0.9981 and Hmin = 0.9271 follow from P(1) = 0.5259 alone (Eqs. 4-5; recomputed, agree). The same record has ρ(1) = 0.3195. Then P(1|1) = p + ρ(1−p) = 0.677 and P(0|0) = 0.642. Conditional entropy H(next|previous) = 0.923 bit, an upper bound on entropy per bit for any stationary source with these pairs. For a first-order Markov model the min-entropy rate is −log2(0.677) = 0.56 bit. Higher-order memory would lower both.

**Literature.** Min-entropy of the raw sequence limits the extractable bits [C-001].

**Alternatives.** Non-stationarity (B-03) would also inflate single-bit values.

**Standard practice.** Estimators that include dependence (P-12).

**Strongest reading.** The marginal single-bit probability of this record is close to one half; the information per bit is lower than stated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, P(1) = 0.5259, ρ(1) = 0.3195; C-001
- **Would settle it:** Entropy estimates on the raw record with estimators for non-independent data.
- **Summary:** These are single-bit marginal values; with the reported correlation the entropy per bit is at most 0.92 and the min-entropy estimate about 0.56.

### C-02: Entropy across the 14 conditions

**Claim (verbatim).** "In 12 of 14 cases, H(X) > 0.97 bits; in the remaining two, H(X) > 0.86 bits." (Sec. II B, p. 4)

**Internal evidence.** Table II: only 500 mK 1 kHz (0.8618) is below 0.97.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Correct the count; see C-01 for dependence.

**Strongest reading.** All 14 marginal entropies exceed 0.86.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** A corrected count.
- **Summary:** Table II has 13 of 14 above 0.97; these are marginal values.

### C-03: Two outliers at the boundaries

**Claim (verbatim).** "The pulse amplitude can be tuned to P(1) ≈ 0.5 for 12 of 14 conditions; the two outliers occur at the boundaries of the parameter space, not at any fundamental limit." (Sec. II B, p. 4)

**Internal evidence.** Off-target records: 100 mK 0.5 kHz (0.405), 500 mK 0.5 kHz (0.440), 500 mK 1 kHz (0.715). The range is 100 to 700 mK.

**Literature.** None.

**Alternatives.** Drift (B-03).

**Standard practice.** State the criterion for an outlier.

**Strongest reading.** Eleven of 14 records are within 0.025 of 0.5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** State the criterion and repeat the 500 mK runs.
- **Summary:** Three records are more than 0.05 from 0.5, two at 500 mK, which is not a boundary.

### C-04: Lower frequency reduces correlation at 100 mK

**Check.** Values and ratio agree with Table II at 100 mK. The two records also differ in P(1) (0.405 against 0.526).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** 0.3195/0.0764 = 4.2.

### C-05: Frequency controls correlation

**Claim (verbatim).** "the pulse frequency controls the correlation strength without degrading the entropy: higher frequency gives more bits and more correlation; lower frequency gives fewer bits and less correlation." (Sec. II B, p. 4)

**Internal evidence.** |ρ(1)| at 0.5 / 1 kHz: 500 mK 0.0226/0.0157; 600 mK 0.0535/0.0069; 700 mK 0.0272/0.0043. At 0.5 kHz and 700 mK ρ = −0.027, about 50 standard errors (1/√N = 0.0005) below zero.

**Literature.** None.

**Alternatives.** Temperature, drift or readout effects may dominate at higher temperature.

**Standard practice.** Repeat runs at both rates.

**Strongest reading.** The trend holds from 100 to 400 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, 500, 600 and 700 mK rows
- **Would settle it:** Repeated autocorrelation measurements at several repetition rates.
- **Summary:** At 500, 600 and 700 mK the 0.5 kHz records have the larger |ρ(1)|.

### C-06: Correlation time and RC recovery

**Claim (verbatim).** "The estimated correlation time τc ≈ 0.4 ms is consistent with the junction’s RC recovery time, confirming an electrical origin." (Sec. II B, p. 4)

**Internal evidence.** No RC value or estimate of τc is given. With R = 91.5 Ω and C of order 0.1 pF (the paper's reference [13] calculates 93 fF for 1.26 µm² [C-007]), RC is about 10 ps. 0.4 ms / 91.5 Ω = 4.4 µF.

**Literature.** [C-007] gives C = 93 fF for 1.26 µm².

**Alternatives.** Thermal recovery, quasiparticle heating as reported for pulsed switching [C-002], or a slow component of the bias line or amplifier. None is tested.

**Standard practice.** Measure P against the pulse gap with a controlled reset.

**Strongest reading.** Memory exists at the millisecond scale; its origin is not identified. An RC of the bias line or filters (for example a large series resistor with cable capacitance) could be electrical and slow, but it is not the junction’s RC and no value is given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: R = 91.5 Ω, Sec. IV B area; C-007
- **Would settle it:** Autocorrelation against off time, and the bias-line time constant measured.
- **Summary:** The junction RC time is picoseconds; 0.4 ms would need about 4 µF.

### C-07: Correlation is independent of device parameters

**Claim (verbatim).** "The correlation, like the entropy itself, is essentially independent of device parameters." (Sec. III, p. 5)

**Internal evidence.** Only one junction has data.

**Literature.** None.

**Alternatives.** The memory may depend on R, C, wiring and Ic.

**Standard practice.** A second junction (P-3).

**Strongest reading.** No statement about other parameter values follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III; data for one device only
- **Would settle it:** The same autocorrelation measurement on junctions with different Ic, R and C.
- **Summary:** No second device or parameter variation was measured.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-06
- Registry changes made in this phase: none
