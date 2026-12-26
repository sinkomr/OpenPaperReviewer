# Phase 3: Group B, Parallel ABAA

### B-01: Throughput gain at 9 channels

**Check.** Fig. 2(a) median reads 4.6 ± 0.3. Gain is defined as summed tuning time over the longest, so it measures annealing-time overlap, not wall-clock throughput.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** Fig. 2(a) shows the median near 4.6, with 224 touchdowns.

### B-02: Thirty-fold gain at 108 channels

**Claim (verbatim).** "we project that 108 parallel channels for ABAA, which is equivalent to a 36Q QPU (36 qubits plus TCs and IMCs) in a single probe card touchdown, would still give an approximately 30-fold gain in throughput" (Sec. III; Conclusion)

**Internal evidence.** Fig. 2(a) extrapolated median at 108 is about 31. The assumption of unchanged distance and speed distributions is stated. The extrapolation procedure is not. The listed 36Q device has 36 qubits, 48 TCs and 12 IMCs (96 elements), not 108; 108 = 4 × 27 presumably counts inter-module positions per chiplet, which is not explained.

**Literature.** None.

**Alternatives.** Touchdown, stepping, contact retries and multiplexing limits are not in the ratio; they would change the realized speed-up in either direction.

**Standard practice.** A measured or modelled cycle time is normal for a throughput claim (P-2).

**Strongest reading.** Under the stated assumptions, the ratio of summed to longest annealing time would be about 30 for groups of 108 components.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 2(a)
- **Would settle it:** A description of the resampling or extrapolation, and a measured wall-clock time per wafer in serial and 27-channel mode including stepping and contact.
- **Summary:** The 30-fold figure is an extrapolated annealing-time ratio, without overheads or a described extrapolation method.

### B-03: Serial and parallel precision equivalent

**Check.** 0.53 ± 0.06% against 0.50 ± 0.05%, and offsets 0.07 ± 0.32% against 0.13 ± 0.38%. No equivalence test is given and the groups were run at different times, but no degradation is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** Post-tuning spread and offset overlap across 10 serial and 14 parallel wafers.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
