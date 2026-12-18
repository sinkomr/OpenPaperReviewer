# Group A: Architecture and safeguards

### A-01: A separate deterministic control layer validates instrument actions

**Claim (verbatim).** "A separate deterministic control layer validates instrument actions." (Abstract)

**Internal evidence.** The design is described in detail: structured plans validated against a schema and numerical limits, a SQLite queue, a persistent worker that alone owns the instruments, configuration hashes, fault classes with responses (SI Sec. 1.2, 4.1, Tables 3 and 4, Fig. S3). Fig. 2a shows a revised range proposal passing through the "Execution coordinator" ("Validate + dispatch") before the retest, and the worker recording "Source off confirmed" after the overload. The description is internally consistent and the SI states its limits openly (SI p. 5 figure note: "This is not an emergency-stop guarantee"). What is not shown: any record of a rejected request, a count of validated and rejected plans, or the code.

**Literature.** Refs. 23 and 24 (vendor manual and MultiPyVu note) are cited for the instrument limits; they are vendor documents and were not opened.

**Alternatives.** The only alternative to "the layer validates" is that it is described but is not what ran. Nothing in the paper excludes this beyond the run-record description; the Fig. 2a sequence is consistent with validation having taken place.

**Standard practice.** For a software-control claim a careful paper shows a test: a deliberately out-of-range request refused, or a log of accepted and rejected requests (P-25). That would be good practice; the existence claim itself is satisfied by the description plus the Fig. 2a sequence.

**Strongest reading.** A deterministic validation layer exists and operated in the shown fault-recovery sequence; its coverage is as described in the SI.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 1.2 and 4.1; Fig. 2a
- **Summary:** The validation layer is described in detail and appears in the Fig. 2a sequence; no rejection log or code is shown.

### A-02: The agent cannot issue commands outside the safe envelope

**Claim (verbatim).** "Importantly, it also enforces deterministic safety constraints learned from instrument manuals, including hard limits on allowed set points, sweep ranges and instrument actions, so that the agent cannot directly issue commands outside a predefined safe operating envelope." (p. 2)

**Internal evidence.** The design is specified: "The execution coordinator checks types, numerical bounds, requested command order and current instrument state before dispatch" and "records both accepted and rejected requests" (p. 9); the worker is "the sole owner of the live hardware sessions" (p. 9); structured requests pass "application-level validation and a durable queue" before the worker, which "maintains exclusive instrument ownership" (SI Fig. 3, SI p. 5); the validated plan is "the only representation accepted by the validator and worker" (SI Table 1). SI Table 3 lists the envelopes (TaP: 2 to 301 K, |B| ≤ 9 T, I_peak ≤ 4.3 mA). The SI states its limits: the current ceiling is "not a demonstrated sample-safe limit" (Table 3); "the true sample current" is "not inferred from software telemetry" (SI p. 10); source-off attempts "do not constitute an emergency stop" (SI p. 16). No test is reported in which an out-of-envelope proposal is refused, and no count of rejected requests is given. The coordinator reaches the measurement computer by "MCP stdio over SSH"; the SI Fig. 2b caption says it "communicates with the MCP service over SSH", which describes a service, and nothing says the agent has a shell.

**Literature.** Refs. 23 and 24 (vendor documents) were not opened; "learned from instrument manuals" is unchecked.

**Alternatives.** "Cannot directly issue" holds if the validator is the only path and is correct; the paper specifies that path and does not test it.

**Standard practice.** A fault-injection log with refusal counts and a statement of the agent's tool permissions (P-25). Optional for a design claim, needed for a tested guarantee.

**Defence pass (Phase 7).** The authors can reply that the claim describes a design, specified above, and that the limits of "safe" are stated by the paper itself. The first review rated this Partially Supported/Major. The limits are stated caveats, the missing refusal test is a missing optional test, and the SSH concern is conjecture, so on the rubric's tests the verdict is raised to Supported for the claim as written, with the gaps kept as notes.

**Strongest reading.** Agent requests are checked against numerical bounds and instrument state before dispatch; the bounds are campaign choices, not demonstrated damage limits; no out-of-envelope test is reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; SI Fig. 3 (SI p. 5); SI Table 1 (SI p. 6); SI Table 3
- **Summary:** The validator-and-worker design that bounds agent requests is specified; no refusal test is reported and the SI states the envelope's limits.

### A-03: Human confirmation for high-risk actions

**Check.** The Methods and SI Sec. 3.2, 4.2 and Fig. S5 show humans connecting the reference resistor and restoring the sample; SI Fig. 4 shows the researcher selecting the 2 K endpoint and a pending puck exchange. The statement is procedural and the paper's examples agree with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** SI Fig. 4 and 5 show human steps for wiring and sample exchange as stated.

### A-04: Decisions, actions and results are recorded

**Check.** SI Sec. 1.2 lists five classes of durable record and Sec. 2.3 and Table 2 show structured decision summaries. The records themselves are not supplied, so what is checked is the described design and four example summaries; the quoted values in Table 2 agree with Fig. 2 and SI Eq. S4 to S8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The record structure is described and four sample entries are consistent with the figures; the records are not available.

### A-05: Retrieval used

**Check.** Fig. 1 and SI Sec. 6 describe the knowledge store; the .seq corpus is quantified (333 files). Literature and manual retrieval are described as part of the operating guide (SI Sec. 2.1) but no retrieval log or example retrieved passage is shown. The claim as written is that the framework employs RAG; the contribution of retrieval is judged under E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A retrieval corpus is described and quantified; the effect of retrieval is not tested.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03
- Registry changes made in this phase: none
