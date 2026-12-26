# Phase 3: Group E, Scalability, novelty and outlook

### E-01: Selection of qubits and device

**Check.** Fig. S8 lists 20 qubits on lines 5-11. Why these 20 of 72 is not stated ("operational"). Ref. [28] (C-003) describes a 72-qubit tantalum processor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; C-003
- **Summary:** 20 qubits are shown; the selection rule is not given.

### E-02: Scalable, simple, reproducible

**Claim (verbatim).** "These results establish a simple, reproducible, and easy-to-integrate approach to dissipation engineering in superconducting quantum processors." (Abstract, sentence 8)

**Internal evidence.** Behaviour is similar across 20 qubits on seven lines. But the selection rule is absent; reset and readout are run in four groups 'to reduce crosstalk'; no simultaneous reset of all qubits, crosstalk, gate or coherence data with and without the architecture; no second device or cooldown.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Yield over all qubits, full-array simultaneous reset, coherence comparison, second device (P-3, P-7).

**Strongest reading.** On one processor, the design works similarly on 20 qubits sharing on-chip terminated lines.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Sec. V, Fig. S8
- **Would settle it:** Report all qubits on the chip with exclusion reasons, full simultaneous reset, and a second device.
- **Summary:** One chip with 20 of 72 qubits, grouped operation, no coherence-cost, crosstalk or repeat-device data.

### E-03: Prior integration-friendly demonstrations are limited

**Check.** Ref. [23] (C-010) uses on-chip resistors with resonators, not qubit reset. A concurrent preprint (C-009) resets a transmon with a thin-film resistor dissipator; "limited" still holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-009; C-010
- **Summary:** Fair and hedged; concurrent resistive-dissipator work exists.

### E-04: Outlook

**Check.** Forward-looking statement; refs [34]-[37] were record-checked only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: conclusion
- **Summary:** Stated as potential applications; cited reviews not opened.

### E-05: Suggested improvements

**Check.** Follows from the sensitivity to R0 (Fig. S1) and the g, kappa_r trade-off (Eq. 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1, Eq. (2)
- **Summary:** Reasonable proposal supported by the model.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
