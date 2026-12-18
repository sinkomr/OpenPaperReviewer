# Group A: Platform, architecture and autonomy

Citation ids used: C-001 Arnold 2016; C-002 Guin 2019; C-003 Han 2020; C-004 Ma 2019; C-005 Boiko 2023 (all opened in this run).

### A-01: QUANTA as a framework for autonomous characterization

**Claim (verbatim).** "Here we introduce Quantum Agent (QUANTA), an agentic artificial intelligence (AI) framework for autonomous quantum-materials characterization." (Abstract)

**Internal evidence.** The architecture is shown in Fig. 1 and in SI Figs 2–3 and Table 1. The paper defines the scope of its autonomy in its own text: the agent proposes and revises measurements, deterministic software validates and executes them, and "human intervention [is] retained for physical operations" (p. 2). SI 1.2 (p. 2) adds that the system "is therefore persistent at the run level, but is not a generic unattended campaign scheduler" and that advancing a scientific stage "still requires the coordinator". The demonstrations show the agent choosing a revised lock-in range (Fig. 2a), choosing among human-defined analyses (Fig. 3 step 3, "from human-defined options") and sequencing Q1 to Q4 (Fig. 4). Humans selected the 2 K endpoint and exchanged the reference resistor and the sample (SI Figs 4a, 5a). The degree of autonomy is not quantified: the Methods list "operator interventions" among outcome measures (p. 10) but no count is reported.

**Literature.** The autonomy claim sits inside the self-driving laboratory framework [C-005 shows an earlier LLM-agent system that plans and runs experiments]. Human handling of samples is the norm for such systems; the paper says so (p. 7).

**Alternatives.** The loop could be a scripted sequence with an LLM narrating it. Nothing in the paper separates the two, since the decision records are not supplied (Q-17). This bears on A-07 and E-03, not on whether an agent-coordinated loop exists.

**Standard practice.** A claim of autonomy normally comes with the number and kind of human interventions (P-29) and a baseline (P-28). Neither is given. The claim does not need them to hold in the paper's own terms.

**Strongest reading.** A closed-loop framework in which an LLM coordinator plans, revises and interprets within human-set bounds and human-defined option menus, with electronic execution automated and physical operations done by a person, demonstrated in single campaigns on two samples. This is the claim as the paper defines "autonomous".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2 (Overview), SI 1.2 p. 2, Fig. 3 step 3
- **Summary:** autonomy is real but bounded, and the paper says so; its degree is unquantified.

### A-02: retrieval plus specialist agents

**Check.** Fig. 1, SI Table 1, SI Sec. 6 (333 .seq files plus manuals and literature) and SI Sec. 7 (the Codex coordinator and specialist agents; Fig. 8 shows token use by "specialist review" and "main-agent analysis") describe the combination. The paper calls the method RAG [22] but does not describe an index, embedding or ranking step; the SI describes retrieval of sequence files, manuals and records by the coordinator. No ablation shows that retrieval changed a decision (P-28), which the claim does not assert.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the components are described in enough detail; their effect on any decision is not tested.

### A-03: separate deterministic control layer

**Check.** Methods p. 9 and SI 1.2, 4.1 describe schema, unit, bound and state checks before dispatch, a persistent worker as sole hardware owner, a SQLite queue, plan and configuration hashes (SI p. 2), and Table 3 lists the envelopes. Fig. 2a shows a revised configuration checked and issued. No code is supplied, and no rejected request is shown (this concerns A-04). The claim says only that such a layer validates actions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the layer is described concretely, with its envelopes; its code is not available to check.

### A-04: hard limits so that the agent cannot issue out-of-envelope commands

**Claim (verbatim).** "Importantly, it also enforces deterministic safety constraints learned from instrument manuals, including hard limits on allowed set points, sweep ranges and instrument actions, so that the agent cannot directly issue commands outside a predefined safe operating envelope." (p. 2)

**Internal evidence.** SI Table 3 lists the envelopes (for example TaP I_peak ≤ 4.3 mA, "a conservative qualification boundary, not a demonstrated sample-safe limit"). SI p. 13 says a hard limit "is imposed by the deployed configuration, manufacturer constraint, user exclusion or verified sample/contact bound". The words "learned from instrument manuals" do not match this account, in which humans set the configuration. SI Fig. 2 (p. 5) carries the note "Shutdown attempts source-off; PPMS retains its last targets. Physical state requires verification. This is not an emergency-stop guarantee." No case of a request refused for being out of envelope appears in the paper (Q-15). SI Sec. 4.1 (p. 10) also states that "Physical wiring, contact continuity, sample mounting and the true sample current are not inferred from software telemetry."

**Literature.** The manuals [23, 24] are vendor documents; not opened.

**Alternatives.** The limits could be configured by people from manuals and then enforced by the validator. That is a sound design, but it is not "learned" by the system.

**Standard practice.** A safety claim is normally backed by a test that a violating request is rejected (P-6). It is not shown. The claim is about the path through the coordinator, and the paper states the limits of the layer itself.

**Strongest reading.** Proposals that pass through the coordinator are checked against limits that people configured from manuals and sample knowledge; the layer is not an emergency stop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 13 (three boundaries), SI Table 3, SI Fig. 2 note
- **Would settle it:** a log of requests the validator refused, with the limit that refused each.
- **Summary:** enforcement is designed and bounded; "learned from instrument manuals" and "cannot" are broader than shown.

### A-05: human confirmation for physical interventions

**Check.** SI Figs 4a and 5a mark the human steps (2 K endpoint, puck exchange pending, reference resistor connected, sample restored). SI Table 4: "Software cannot perform or verify rewiring, contact repair or sample exchange". The statement matches what the figures show.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the human steps in the demonstrations match the stated policy; no count is given.

### A-06: autonomous navigation with every action bounded, interpretable and traceable

**Claim (verbatim).** "QUANTA can autonomously navigate measurement workflows while keeping every action bounded, interpretable and traceable." (p. 2)

**Internal evidence.** "Bounded": by the configured envelopes (A-04). "Traceable": SI 1.2 lists five classes of durable record (plans, run state, raw readings, events, cached state) and hashes linking each run to its envelope; none is supplied. "Interpretable": SI 2.3 stores "structured decision summaries rather than an unrestricted narrative of private model reasoning". "Autonomously": see A-01 and SI 1.2.

**Literature.** None needed.

**Alternatives.** None specific.

**Standard practice.** Traceability is shown by providing the record or an example entry; the SI describes the schema but shows no entry.

**Strongest reading.** Runs are logged and bounded by configured limits, and rationale is kept as summaries; "every" action and "interpretable" go beyond what is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI 1.2 p. 2, SI 2.3 p. 8, SI Fig. 3
- **Would settle it:** an excerpt of a run record linking one plan, its hash, the raw readings and the decision summary.
- **Summary:** bounded and logged by design; "interpretable" rests on summaries, and no record is shown.

### A-07: decisions guided by incoming data

**Claim (verbatim).** "Guided by incoming data, QUANTA evaluates measurement quality, revises experimental plans and selects subsequent measurements." (Abstract)

**Internal evidence.** Quality evaluation: Fig. 2a–d (overload flag, three gates). Plan revision: Fig. 2a (new lock-in range), SI Fig. 4 (85 points to 25 × 6), SI Fig. 5 (reference-resistor test). Selecting next measurements: Fig. 3 step 4 (a menu entry), Fig. 4 (Q1 to Q4), SI Fig. 5. Each capability is shown in one to three instances. Several of the evaluations are threshold comparisons that a script could carry out (B-06, B-08); the gates were selected by operators or the agent (Q-9). The instances are those the authors chose to show (P-22).

**Literature.** [C-005] reports LLM agents that plan and revise experiments; the capability itself is not new.

**Alternatives.** A scripted rule set would give the same output for Fig. 2a–d. The claim concerns what QUANTA does, not that an LLM is necessary.

**Standard practice.** An existence claim is shown by instances, as here.

**Strongest reading.** Instances of each of the three capabilities are shown, within human-defined menus and thresholds.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, SI Fig. 4a, Fig. 4
- **Summary:** each capability appears in at least one documented instance; the number of instances is small.

### A-08: the agent chooses what to measure to maximize information gain

**Claim (verbatim).** "The main agent retains the scientific decision of what to measure next to maximize information gain, resolve ambiguity and advance the experimental objective." (p. 2)

**Internal evidence.** In Fig. 3 step 4 one of three listed follow-ups is checked; in Fig. 4 the order Q1 to Q4 follows the ambiguities left by the previous step. No information-gain quantity is computed; the alternatives are not scored. The choice "to maximize information gain" is a statement of purpose.

**Literature.** None needed.

**Alternatives.** The order could follow a standard checklist (current dependence, temperature, frequency) from the literature the agent retrieved.

**Standard practice.** A claim of maximizing information gain would show a utility or at least the options considered and rejected, with reasons.

**Strongest reading.** The agent chose the next step from a short list of options in a manner consistent with resolving the ambiguity it had just identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 step 4, Fig. 4 Q1–Q4
- **Would settle it:** the options the agent listed and rejected at one decision point, with its stated expected gain for each.
- **Summary:** sequencing is sensible and ambiguity-driven; no information-gain measure is shown.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04, A-07
- Registry changes made in this phase: none
