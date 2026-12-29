# Phase 3: Group B: Readout and single-qubit gates

### B-01: HPF readout fidelity

**Claim (verbatim).** "The HPF reaches an average readout fidelity of 99.46(4)% (up to 99.56%) with a 150-ns pulse" (Abstract; p. 4; Fig. 2b,c)

**Internal evidence.** Fig. 2c shows 99.56% with two well separated distributions on a log scale and a small population on the wrong side. The average over "the qubits of the 11-order devices" is text only. The number of qubits, shots, the meaning of (4), the integration window and the rule for |2> outcomes are not given. With F = 1/2[P(0|g)+P(1|e)], the average corresponds to 1 - P(e|g) - P(g|e) = 98.9% in the convention of Walter et al. [C-006].

**Literature.** The convention differs between papers [C-006]; the paper states its own.

**Alternatives.** Three-level classification can raise the number relative to two-level readout. The paper states that it is used (Fig. 2a), so it is part of the claim.

**Standard practice.** P-17: partly met.

**Strongest reading.** As written, for the stated protocol.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Best-qubit histogram is shown and separated; average is stated, without qubit count or uncertainty definition.

### B-02: LPF readout fidelity

**Claim (verbatim).** "the LPF reaches 99.49(3)% (up to 99.57%) with a 130-ns pulse" (Abstract; p. 4; Fig. 2e,f)

**Internal evidence.** Fig. 2f shows 99.57%. The LPF sequence includes a resonator reset before state preparation (Fig. 2a and p. 4), which removes thermal population from the error budget; the HPF sequence does not, so the two numbers are not like for like. The average and its (3) have the same gaps as B-01.

**Literature.** Same convention note as B-01 [C-006].

**Alternatives.** The initialization lowers the preparation error. It is disclosed in the text and figure.

**Standard practice.** P-17: partly met.

**Strongest reading.** As written, with initialization and multilevel classification.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Histogram for the best qubit is shown; the pre-readout reset is disclosed; qubit count and uncertainty definition are missing.

### B-03: Gate fidelities

**Claim (verbatim).** "The average single-qubit gate fidelities are 99.94% (HPF) and 99.93% (LPF)." (Abstract; p. 4; Fig. 2d,g)

**Internal evidence.** Check: with F_seq = A p^m + 0.5 and A about 0.49, H1-H3 read at m = 440 (0.715, 0.62, 0.675) give per-Clifford errors (1-p)/2 of about 0.09, 0.16 and 0.12%. Divided by 1.875 gates per Clifford this gives an average near 99.93%, agreeing with 99.94%. The LPF curves give about 99.93%. So the figures appear to be per physical gate (my inference; reading uncertainty about 0.02%).

**Literature.** Randomized benchmarking yields an average error rate from the exponential decay [C-007].

**Alternatives.** Coherence-limited gates would give the same numbers; this does not affect the claim.

**Standard practice.** P-18: gate length, per-gate convention and fit uncertainty are missing.

**Strongest reading.** As written, for three qubits per device, measured one at a time (inferred).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Read from the decay curves, the values are consistent with per-physical-gate error; convention and uncertainty are not stated.

### B-04: Compatibility with gates

**Check.** High fidelity on the filtered chips establishes compatibility. A filter-free control would be needed to show that the filter costs nothing; that is not claimed. Simultaneous gates and readout were not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Gates near 99.9% are reached on filtered devices; no filter-free reference was measured.

### B-05: Passband loss

**Claim (verbatim).** "the readout signal passes through the filter with little attenuation" (p. 4)

**Internal evidence.** Simulated S21 is near 0 dB in the passband. Measured traces are at +5 to +20 dB with no reference, so the filter's insertion loss cannot be read off. Passband ripple and tilt of order 10 dB are visible.

**Literature.** None needed.

**Alternatives.** Amplifier gain hides loss of several dB.

**Standard practice.** P-5: not met.

**Strongest reading.** Design and simulation give a low-loss passband, and high readout fidelity shows any loss is tolerable with a JPA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,h
- **Would settle it:** A normalized S21 or a fit of internal against external resonator loss.
- **Summary:** Shown by simulation; the measured traces include chain gain, so insertion loss is not determined.

### B-06: Multilevel classification

**Claim (verbatim).** "the qubit state was discriminated with the higher transmon levels included in the classification to suppress the assignment error caused by measurement-induced leakage46" (p. 4)

**Internal evidence.** Fig. 2a shows X01 and X12 pulses "or identity". Whether the excited state is the |1> or a shelved |2> preparation, and how outcomes are binned into 0 and 1, is not stated. The suppression of error is not quantified.

**Literature.** Not checked against Refs. [15], [20], [46].

**Alternatives.** If |2> is used as a shelving state for |e>, the gain comes mainly from reduced T1 decay, not from leakage accounting.

**Standard practice.** P-8: processing step not described well enough to repeat.

**Strongest reading.** A multilevel protocol was used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** The classification rule, with fidelities under two-level and multilevel analysis of the same data.
- **Summary:** No comparison with two-level classification is shown and the decision rule is not given.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other claims depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
