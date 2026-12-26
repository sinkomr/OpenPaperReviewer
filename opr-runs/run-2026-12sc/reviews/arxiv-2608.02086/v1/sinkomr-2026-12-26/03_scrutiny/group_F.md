# Group F: Significance and outlook

### F-01: Previously inaccessible regime

**Claim (verbatim).** "Our results reveal a previously inaccessible regime of frequency-resolved TLS dynamics and redefine the timescales relevant to TLS-aware characterization and calibration" (Abstract)

**Internal evidence.** The maps show frequency-resolved motion at about 1 s sampling, with jumps within seconds on the qubits shown from two devices (D-01).

**Literature.** Ref. [27] reports relaxation-time switching over tens of milliseconds on fixed-frequency qubits [C-005]; Schlör et al. followed telegraph-like switching at 10 s resolution [C-003]. Neither maps the frequency axis, and the paper states this distinction for [27] (Sec. I).

**Alternatives.** Not applicable.

**Standard practice.** Bound a novelty claim to what is new (P-10): the claim does so with "frequency-resolved". How many features were screened is not stated, so how common such motion is remains open; this is a note.

**Strongest reading.** As written, read as showing that seconds-scale TLS motion can be mapped and is relevant to calibration.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; Sec. I; C-003; C-005
- **Summary:** The novelty is limited to frequency-resolved mapping, as the claim says; no broad prior-work search was made.

### F-02: Could feed control loops

**Check.** 1.5 ms is about 45 relaxation times at Γ1 = 30 kHz, matching "tens of 1/Γ1". No loop is demonstrated, and the sentence claims none. Threshold decisions would be limited by the per-point noise (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A conditional outlook consistent with the 1.5 ms estimate time.

### F-03: Probability of a TLS-limited qubit grows exponentially

**Claim (verbatim).** "As the size of quantum processing units (QPUs) increases, the probability that at least one qubit is limited by a TLS grows exponentially." (Sec. I, p. 1)

**Internal evidence.** No derivation is given. With independent probability p per qubit, P(at least one) = 1−(1−p)^N, which is ≈ Np for small Np and approaches 1; what decays exponentially is the probability that none is limited.

**Literature.** Not needed.

**Alternatives.** The authors may mean the latter.

**Standard practice.** State the quantity precisely (P-13).

**Strongest reading.** The chance that no qubit is TLS-limited falls exponentially with N.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 1 (arithmetic)
- **Would settle it:** Reword.
- **Summary:** For independent qubits the probability saturates toward one; it does not grow exponentially.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
