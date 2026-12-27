# Phase 3: Group E, Scope and significance

### E-01: A single bad element can corrupt an array silently

**Check.** He et al. state that any minor imperfection in one Hall bar is detrimental to array accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** He et al. state that any minor imperfection in one Hall bar is detrimental to array accuracy.

### E-02: Testing every element is unfeasible for large arrays

**Check.** He et al. state the same for large arrays.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** He et al. state the same for large arrays.

### E-03: A long-sought solution to array verification

**Claim (verbatim).** "these self-diagnostic device topologies offer a long-sought solution to the issue of QHARS verification" (p. 3)

**Internal evidence.** No demonstration of detection.

**Literature.** Poirier et al. inferred constituent longitudinal resistance from the array equivalent circuit [C-004]; He et al. verified arrays by comparing two subarrays [C-001].

**Alternatives.** Existing comparison methods may already meet the need.

**Standard practice.** Compare with those methods.

**Strongest reading.** Narrower statement established: cyclic comparison of rotationally equivalent pairs is a cheap consistency check for unequal faults above the noise (Sec. III; Fig. 4(c)). It is not shown to solve array verification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** C-001; C-004; paper: Sec. III
- **Would settle it:** Head-to-head fault-detection comparison with subarray comparison.
- **Summary:** A partial consistency check is established; a solution is not: fault sensitivity is undemonstrated and existing array checks (circuit analysis, subarray comparison) are not compared.

### E-04: Potential uses in quantum computing and chip testing

**Claim (verbatim).** "has potential uses in quantum computing and semiconductor testing" (Abstract; Sec. V)

**Internal evidence.** Asserted.

**Literature.** None cited.

**Alternatives.** Fault models in those fields differ from resistive arrays.

**Standard practice.** A worked example.

**Strongest reading.** An idea for future work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, pp. 3, 19
- **Would settle it:** One worked example in either field.
- **Summary:** Offered as possibility only; no model, example or data for qubits or semiconductor faults.

### E-05: Validation strictly through outer terminals

**Claim (verbatim).** "a mathematical framework that statistically assures such validation strictly through outer terminal measurements of Cn-symmetric designs" (Abstract)

**Internal evidence.** p. 12 and Sec. V concede systematic and common-mode terms.

**Literature.** Poirier et al. support external circuit analysis as a diagnostic in arrays [C-004].

**Alternatives.** Faults below ε pass. Equal faults and shared-shunt faults leave pairs equal and need the comparison with nominal (p. 10).

**Standard practice.** Add an absolute comparison with nominal or a second standard.

**Strongest reading.** Rotationally equivalent outer-terminal readings give a consistency check for unequal faults larger than the measurement noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Eqs. 1–8; p. 12; Sec. V
- **Would settle it:** Fault-injection test plus a stated list of undetectable fault classes.
- **Summary:** Outer-terminal pairs can expose unequal faults above the noise; common, shared-shunt and small faults pass, and the statistical assurance is not established.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
