# Group A: Protocol and fluctuation statistics

### A-01: Simultaneity of the interleaved protocol

**Check.** Fig. 2a and Table II show T1 and T2E shots alternating with a per-shot time of about 1 ms (1e-3 s delay, 2e-5 s readout, 2e-5 s reset), so both averages sample the same wall-clock interval. The paper also states that this does not improve time resolution. Schlör et al. used the same kind of time-multiplexing [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shot-level interleaving follows from the sequence and time budget shown.

### A-02: T1-limited gate fidelity fails 45.5 % of the time

**Check.** 20 ns/(3 x 667 us) = 1.0e-5, so the quoted threshold matches a T1-only coherence limit. The caption states the assumption that relaxation dominates. Including dephasing could only raise the error, and the scatter of single 300-shot fits adds some spread to the histogram, but the threshold sits near the middle of the distribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic agrees with the stated T1-only model.

### A-03: T1 distribution is non-Gaussian with long excursions

**Check.** Figs. S3 and S4 show low-value periods lasting from many minutes to hours. Table III gives small p-values for T1; the tests assume independent samples, which the 34 min autocorrelation violates (P-7), so the p-values are not meaningful as numbers, but the structure is evident by eye.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Excursions are visible directly in the time series.

### A-04: T1 autocorrelation time of 34 minutes

**Check.** Table IV gives 33.9 min for dataset 1 at c = 5, stable to a few percent for c from 4 to 6. No statistical uncertainty is given; other datasets range up to about 169 min, so the number is specific to dataset 1, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table and method are consistent with the value.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
