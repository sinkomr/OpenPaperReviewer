# Group E: Agent behaviour and failures

### E-01: Every multilayer execution completed

**Claim (verbatim).** "Every uploaded recipe had passed the validator, and every multilayer execution ran every step." (Sec. 8.1)

**Internal evidence.** Table 3 lists run 1 as two aborted attempts of the multilayer recipe; Sec. 7.2 reports the emulator run stopped at period 24. Sec. 7.3 says 'Every multilayer execution ran to its last step with no alarm'.

**Literature.** Not applicable.

**Alternatives.** The authors may mean only completed chamber depositions.

**Standard practice.** State the scope (P-11).

**Strongest reading.** Every multilayer execution from run 2 onward ran to its last step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 8.1
- **Would settle it:** Qualify the sentence.
- **Summary:** Chamber run 1 aborted twice and the emulator run was stopped at period 24 of 30.

### E-02: Inaccuracies never entered a recipe

**Claim (verbatim).** "No defect belongs to the agent. Its inaccuracies were confined to its reports" (Sec. 7.4)

**Internal evidence.** 'Defect' is defined as a software fault, so the first sentence is partly definitional; Sec. 8.1 lists five agent decisions that did not go right, including keeping a 420 s adhesion dwell. Whether no report error entered a recipe needs the recipes and records, which are available only on request.

**Literature.** Not applicable.

**Alternatives.** A recipe setting differing from the reference recipe (power mode, supply parameter names) is one unexcluded cause of the 20% error (B-02).

**Standard practice.** Publish recipes (P-1).

**Strongest reading.** The listed software defects are not the agent's.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 7.4
- **Would settle it:** The agent's recipes beside the reference script.
- **Summary:** Neither the recipes nor the session records are supplied.

### E-03: Sixteen failure modes identified

**Claim (verbatim).** "We identified sixteen failure modes of the agent-facing interface." (Abstract; Sec. 9; Table S3)

**Internal evidence.** 16 rows counted. Row 15 (empty holder) is marked 'not a software defect' although Sec. 7.4 defines a defect as a software fault; read as a failure mode of the interface (substrate not sensed) it can count. Hazards described elsewhere (silently discarded device command, abbreviated parameter names) are not rows, so the register is not exhaustive.

**Literature.** Not applicable.

**Alternatives.** Different grouping would change the count; this does not affect its content.

**Standard practice.** Stated inclusion rule (P-11).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 9; Table S3
- **Summary:** Table S3 lists sixteen entries; one is an operator omission and some are agent-software faults.

### E-04: Breakdown of defects by component

**Claim (verbatim).** "Two defects sit in the bridge. Its power-supply readback was stale, so the agent could not see the missing plasma in run 1, and one validation call hung without explanation." (Sec. 7.4)

**Internal evidence.** Table S3 'Where': row 3 'bridge, language description', row 9 'bridge, control readback', row 16 'bridge, client side'. The text counts row 3 with the record and agent-software group.

**Literature.** Not applicable.

**Alternatives.** Row 3 may be meant as a language-description fault.

**Standard practice.** Consistent counts (P-11).

**Strongest reading.** The two named defects are in the bridge; a third is attributed to it in the table.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 7.4
- **Would settle it:** Reconcile Sec. 7.4 with Table S3.
- **Summary:** Table S3 assigns three defects (3, 9, 16) to the bridge.

### E-05: Retry at repeated fault pause

**Check.** Runs 2 (second execution) to 6 are five executions; Table S4 assigns each retry to the agent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 8.1
- **Summary:** Consistent with Table S3 and S4.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
