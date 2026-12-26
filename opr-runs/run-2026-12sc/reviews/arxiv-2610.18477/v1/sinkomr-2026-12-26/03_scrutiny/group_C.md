# Group C: Single-qubit gates

### C-01: X fidelities above 99.7%

**Claim (verbatim).** "simultaneous single-qubit interleaved randomized benchmarking yields X-gate fidelities above 99.7%" (Abstract)

**Internal evidence.** Fig. 3(a,b): 99.711(32)% and 99.826(56)% with reference and interleaved decays. Both central values exceed 99.7%; Qubit 1 does so by only 0.3 standard deviations. Error bars and bootstrap-like bands are shown; numbers of sequences and shots are not stated (P-16).

**Literature.** Standard IRB [C-001].

**Alternatives.** IRB carries a systematic bound beyond the statistical error [C-001].

**Standard practice.** As done, apart from P-16.

**Strongest reading.** As written, for the central IRB estimates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fitted IRB values are above 99.7%, Qubit 1 marginally.

### C-02: Consistent with individual operation

**Claim (verbatim).** "consistent with individual operation" (Abstract)

**Internal evidence.** Simultaneous minus individual error: 0.048 ± 0.041 and 0.010 ± 0.063 percentage points (recomputed by adding the stated errors in quadrature). Neither is resolved, as the paper says. The test would miss an added error below about 0.1 percentage points.

**Literature.** Simultaneous RB is the standard addressability test.

**Alternatives.** Only X is interleaved; phase errors from ZZ on other gates enter the reference decays only.

**Standard practice.** P-6 satisfied.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Differences are within the stated uncertainties.

### C-03: T1 share of the single-qubit error

**Check.** 20 ns/(3 × 17.50 µs) = 0.038% and 20 ns/(3 × 25.17 µs) = 0.027%, that is 13% and 15% of 0.289% and 0.174%. The arithmetic follows; dephasing is not included and T2 is not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values agree.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
