# Phase 3: Group F, Significance

### F-01: First large-scale evidence of defect engineering

**Claim (verbatim).** "provides the first large-scale statistical evidence of post-fabrication defect engineering" (Sec. VI, p. 8)

**Internal evidence.** Rests on D-02. Priority was not searched exhaustively.

**Literature.** [C-002] reports coherence for about 70 qubits and TLS signatures on a few treated devices; [C-003] reports coherence on tuned and untuned qubits. Neither gives large-scale TLS statistics; this review found no earlier one but did not search systematically.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A 52-qubit comparison of TLS statistics between treated and untreated devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Sec. VI; C-002
- **Would settle it:** Establish the effect (D-02) and state the search behind 'first'.
- **Summary:** The evidence of engineering it refers to is not established.

### F-02: Framework and baseline established

**Claim (verbatim).** "These results establish an automated, non-parametric analysis framework for high-throughput hardware diagnostics and provide a statistical baseline for post-fabrication defect engineering" (Abstract, p. 1)

**Internal evidence.** An automated pipeline exists and was run on 52 qubits. Loss quantification is parametric (Sec. III D), no accuracy, false-positive or repeatability figure is given (B-03, B-04), and the 'baseline' counts depend on self-normalising thresholds (A-04, A-05).

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Validation against truth would be needed.

**Strongest reading.** An automated candidate-finding procedure, applied to 52 qubits, whose accuracy is not yet measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. III, IV
- **Would settle it:** Publish validation on synthetic data and repeatability on real qubits.
- **Summary:** Automation is shown; validation and a threshold-independent baseline are not.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
