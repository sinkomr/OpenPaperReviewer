# Phase 3: Group C

### C-01: guardrails protect the microscope

**Claim (verbatim).** "instrument-specific guardrails protect the microscope during unattended operation" (Abstract; §2.2)

**Internal evidence.** §2.2 lists rules: excluded operations, no hidden state changes, single-client control, cleanup and timeouts. §5 gives two anecdotes about rules that were relaxed. No test, fault injection, violation log, count of unattended hours or failure statistics is shown. The paper says several rules were added after problems seen in testing (p.5), and expects more (p.5); the conclusion says the guardrails complement rather than replace vendor interlocks.

**Literature.** No cited work tests these rules. The paper says the platform in [25] also offers a restricted set of controls.

**Alternatives.** Absence of damage during the demonstrations would equally follow from vendor interlocks, operator presence and short runs.

**Standard practice.** P-3, P-7. A protection claim normally comes with tests of the refusal paths and their outcomes. The test suite mentioned in §4 is not described for the guardrails. Code (C-011) and archives (C-012) could not be opened from this review's network.

**Strongest reading.** NIMBUS implements a stated set of rules intended to reduce specific hazards. Their effectiveness, and completeness, during unattended operation are not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.2; §5; Conclusion
- **Would settle it:** a fault-injection table on the simulator and on an instrument: each hazard, the command issued, the outcome
- **Summary:** rules are described; protective performance is not shown

### C-02: no hidden column-state changes

**Check.** §5 says NIMBUS reads the beam blanker before an acquisition, unblanks if necessary and restores it: a column-state change inside an acquisition, though a restored and (per §5) visible one. The strongest reading: no unrestored or unrecorded state change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.2, p.5; §5, p.11
- **Would settle it:** word the rule as in §5 and show that the blanker action is recorded
- **Summary:** automatic unblanking is an exception to the sentence

### C-03: single-client control

**Check.** Description only. Renewal at the start and end of a command leaves open how a command longer than the lease is protected. Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2
- **Would settle it:** lease duration and a test of a second client during a long acquisition
- **Summary:** code not opened; lease length not stated

### C-04: cleanup on failure

**Check.** Description only; no interrupted run is shown. Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2
- **Would settle it:** the cleanup tests, or a log of an interrupted run
- **Summary:** no demonstration; code not opened

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
