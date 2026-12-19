# Group E: Autonomy, generalization and significance

### E-01: A framework for autonomous characterization

**Claim (verbatim).** "an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization" (Abstract)

**Internal evidence.** The framework is described and used in two campaigns. What "autonomous" covers is bounded by the paper itself. Choices made by people: the objective, sample, limits and stop authority (SI Table 1); analyses selected "from human-defined options" (p. 4); the 2 K endpoint "selected by the researcher" (SI p. 10); physical operations (wiring, sample and resistor exchange, puck exchange) (p. 2, SI Sec. 3, 4.2). Execution: "The current implementation is therefore persistent at the run level, but is not a generic unattended campaign scheduler" and "Advancement to a new scientific stage still requires the coordinator" (SI p. 2); the Discussion says automation "ends at operations that can be controlled electronically" (p. 7). Within these limits the AI agent chose the next measurement in the shown examples (Fig. 2a, Fig. 4 Q1 to Q4, SI Fig. 4). The Fig. 3 loop is shown only as text (C-03, C-06).

**Literature.** Refs. 17, 20, 26 treat closed-loop self-driving laboratories as the comparison class; none opened (background).

**Alternatives.** The decisions shown could be produced by scripted rules (the Fig. 2 gates are fixed numerical rules), so autonomy of scientific choice is clearest for Fig. 4.

**Standard practice.** Report how many decisions were made by the agent, by rule and by a person (P-7, P-22).

**Defence pass (Phase 7).** The authors can reply that every bound listed above is stated by the paper itself, in the main text and not only in the SI: human confirmation "remains required for high-risk actions and physical interventions" (p. 2), analyses are chosen "from human-defined options" (p. 4), automation "ends at operations that can be controlled electronically" and "human researchers must remain responsible for the scientific interpretation" (p. 7), and the SI says the system is "not a generic unattended campaign scheduler" (SI p. 2). So "autonomous" in the abstract is used with its limits on display and does not ignore them. The first review rated this Partially Supported/Major; on the rubric's tests a limitation the paper states in its own text is at most Minor unless the conclusions ignore it, and for a headline claim that leaves the verdict Supported for the claim as written. What is not shown (that the agent, and not a fixed rule or a retrieved precedent, produced the decisions) is judged under E-04.

**Strongest reading.** A framework in which an AI coordinator proposes and sequences measurements inside a validator and a human-set envelope, with humans handling physical changes and choosing endpoints, is demonstrated on two samples.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 2, p. 4, p. 7; SI p. 2, SI Table 1, SI p. 10
- **Summary:** An agent-driven framework is demonstrated on two samples; the paper itself states that autonomy is bounded by human-defined options, endpoints and physical operations.

### E-02: Evaluates quality, revises plans, selects measurements

**Check.** Existence form. Evaluates quality: Fig. 2 gates (with the channel caveat, B-04). Revises plans: Fig. 2a (range), SI Fig. 4 (25 × 6 points). Selects subsequent measurements: Fig. 4 Q1 to Q4 in sequence. Each capability appears in at least one recorded example; the abstract does not claim that the choices were optimal or better than a fixed protocol.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 4, SI Fig. 4
- **Summary:** Each of the three actions appears in a recorded example; their quality is judged elsewhere.

### E-03: A generalizable framework

**Claim (verbatim).** "These results establish QUANTA as a generalizable framework for evidence-driven, safeguarded and closed-loop quantum-materials characterization." (Abstract)

**Internal evidence.** Two materials, one platform (PPMS transport with the same instrument rack), one Hall bar and one crystal. SI p. 13 to 16: the retrieval corpus holds 52 TaP and 8 Co2MnGa files so "the TaP and Co2MnGa measurements … cannot be presented as material-held-out tests of generalization" (E-07), and "The present archive does not contain a completed prespecified held-out evaluation". The three attributes are not equally supported: "safeguarded" is partly supported (A-02), "closed-loop" is shown in examples (E-02) but the TaP loop is text only (C-03), "evidence-driven" is shown in Fig. 4. "Generalizable" is not tested: no different material class, no different instrument, no held-out split, no human or fixed-protocol baseline. The Discussion extends this to dilution refrigerators, scanning probes and spectroscopies as possibilities (E-05).

**Literature.** None needed.

**Alternatives.** Performance on two materials with same-material precedents is also what a system tuned to those two campaigns would show.

**Standard practice.** A tier-3 claim of generality needs held-out samples and platforms and baseline comparison (P-12, P-24); the SI itself describes the split that would give it.

**Defence pass (Phase 7).** The authors can reply that "generalizable" refers to the architecture (validator, retrieval, specialist agents), which carries over between two materials and two measurement types (AC transport, 2ω), and that the SI itself says the archive "does not contain a completed prespecified held-out evaluation" and that the tests "cannot be presented as material-held-out tests of generalization" (SI p. 13). That second part is a stated limitation. It does not rescue the sentence: it sits in the SI, while the abstract goes on to say the results "establish" generalizability, which the rubric treats as ignoring the limit. Major stands, High confidence, for a tier-3 claim.

**Strongest reading.** QUANTA, as demonstrated, is a working agent-plus-validator control system for AC transport and 2ω measurements in a PPMS on two samples, with the stated safeguards and limits.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: SI p. 13 (Sec. 6); SI Fig. 7c; SI p. 16
- **Would settle it:** The held-out evaluation the SI describes, on a material and a measurement type absent from the corpus, with a fixed-protocol baseline.
- **Summary:** The SI says no held-out evaluation exists and the two materials have same-material precedents, so only a narrower claim stands.

### E-04: Advance beyond predefined routines

**Claim (verbatim).** "These demonstrations show how agentic AI can advance quantum-materials characterization beyond predefined measurement routines" (p. 2)

**Internal evidence.** The demonstrations show data-dependent adjustments (range, current, sampling, test sequence). No comparison with a predefined routine or human-operated campaign is reported; the Methods paragraph "Evaluation of autonomous decisions" (p. 10) defines such a comparison and reports none (E-06). The retrieval corpus includes 333 laboratory sequences with same-material precedents, so sequences resembling the agent's plans may have been retrieved (SI p. 13). The agent's gating of 3 mA and 0.5 mA applies preset numerical criteria (B-09). Fig. 4's sequence Q1 to Q4 is the best candidate for "beyond routine" reasoning; it ends inconclusive and the order of tests is a standard one for nonlinear-transport work (C-004 describes quadratic I-V, frequency and phase tests).

**Literature.** C-004 (Ma et al.) documents the standard protocol; it is not cited by the paper.

**Alternatives.** The shown behaviour could be reproduced by a scripted protocol with the same gates and test order.

**Standard practice.** Compare against a fixed protocol and a human operator with the same objective and stopping criterion (P-7, P-24).

**Defence pass (Phase 7).** The authors can reply that "show how agentic AI can advance" is a capability statement, and that the demonstrations are adaptive: a range revised after an overload (Fig. 2a), sampling revised from 85 to 25 points with repeats (SI Fig. 4), a four-step test sequence in Fig. 4. No passage of the paper answers the baseline point: the Methods define a human-versus-agent comparison and report no result (p. 10), and the SI says no held-out evaluation exists (SI p. 13). Major stands, since "beyond predefined routines" is a comparison that none of the examples makes.

**Strongest reading.** The demonstrations show an agent making data-dependent choices in a bounded envelope; they do not show an advance beyond what a predefined routine or operator would do.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 10; SI p. 13; Fig. 2, Fig. 4; C-004
- **Would settle it:** A matched human-operated or fixed-protocol campaign on the same samples with the paper's own prespecified outcomes.
- **Summary:** Data-dependent choices are shown, but no baseline shows they go beyond predefined routines.

### E-05: Extension beyond PPMS transport

**Check.** A prospective statement ("could") with no evidence; no second platform, only a list of possible couplings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** A demonstration on a second platform.
- **Summary:** A stated possibility with no test.

### E-06: The human-versus-agent comparison design

**Check.** The Methods paragraph (p. 10) describes how a comparison "defines" the same start, sample access and stopping criterion, and lists outcomes (elapsed time, transitions, interventions, agreement). No outcome of any such comparison appears in the main text or SI. The SI says the token counts "should not be interpreted as independent scientific reasoning steps, unique input content, or direct measures of experimental efficiency" (p. 16) and that no held-out evaluation exists (p. 13). Read as present-tense fact, the sentence suggests a comparison was run; no evidence says so.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; SI p. 13 and 16
- **Would settle it:** The comparison results, or a sentence that the design is prospective.
- **Summary:** A comparison is defined but no result is reported.

### E-07: Same-material precedents

**Check.** SI Fig. 7c (viewed): path-name matches TaP 52, Co2MnGa 8, CrSBr 0, bilayer graphene 0; Fig. 7a sums to 333 (119 + 97 + 59 + 56 + 2 ✓). The conclusion that the two measurements have same-material precedents follows from the counts. The caption refers to "the four manuscript examples" while the manuscript shows two materials (Q-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The counts show 52 and 8 same-material sequences, as stated.

### E-08: Deliberately conservative

**Check.** The Fig. 3 step 6 text and the Fig. 4 conclusion hedge. Two instances of hedging do not show a property of the system: no case where the evidence is decisive is shown, so over-conservatism is untested, and the paper itself says in the next sentence that it "can also make it reluctant to formulate bold hypotheses". "Deliberately" refers to instructions (SI Sec. 2.1, 2.3), which are described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 step 6; Fig. 4; p. 7
- **Summary:** Hedged outputs appear in two examples, but conservatism is not tested against a decisive case.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
