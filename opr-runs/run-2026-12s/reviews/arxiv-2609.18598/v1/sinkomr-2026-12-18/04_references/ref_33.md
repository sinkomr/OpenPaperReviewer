# Reference [33]: Yanguas-Gil, Performance of AI agents based on reasoning language models on ALD process optimization tasks, J. Vac. Sci. Technol. A 44 (2026)

**Why it is on the reading list.** High priority in Phase 1: sole support for the statement "anchoring on early exploration choices [33]" (G-02) and part of the motivation for the verify–falsify scheme (D-02).

## 1. Record

Record check: matches (doi:10.1116/6.0005313; first author, year and title agree).
Notices on the source: none found.

## 2. Access

Level reached: full text (the arXiv version, arXiv:2601.09980v1). Read at: https://arxiv.org/pdf/2601.09980v1. The arXiv version, not the journal version, was read; the paper cites the journal version.

## 3. What the source reports

- System, material or population: AI agents (o3 and GPT-5) optimising atomic-layer-deposition dose times on a simulated ALD reactor.
- Method: repeated independent agent runs on simulated processes, with analysis of the agents' reasoning traces.
- Conditions or regime: simulation, not a physical laboratory.
- Main results: the agents completed the optimisation in nearly all runs; there was significant run-to-run variability; the reasoning was judged sound; the agent can be misled by its own earlier choices, in particular on processes with a non-self-limited component.
- Limitations its authors state: the focus is deliberately a "worst case" baseline agent without prior information and with an under-specified prompt.

Supporting quotation: "the agent can sometimes be misled by its own prior choices when exploring the optimization space." (abstract). Also: "we observed significant run-to-run variability due to the non deterministic nature of the model's response." (abstract).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2: "LLM reasoning is prone to biases, such as anchoring on early exploration choices [33]" | LLM agents anchor on early exploration choices | G-02 |
| p. 2: "Many agentic frameworks have been validated only against simulated experiments or computational tasks [33–35]" | [33] is a simulation study | background |
| p. 10: failure modes "reported for simulated campaigns [33, 34]" | same | D-02 |

## 5. Alignment

- Same system, material or population? No: simulated ALD, not a physical sputtering campaign. The paper says so itself ("reported for simulated campaigns").
- Same regime? Not applicable; it is a statement about LLM agent behaviour.
- Same quantity? The source says "misled by its own prior choices"; the paper calls it "anchoring". Close in meaning; "anchoring" is the paper's word.
- Experiment or theory, and does the paper treat it as the right one? A simulation study, used as evidence of a general tendency; the paper marks it as simulated.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Supports: the source reports that the agent can be misled by its own earlier choices, in a simulation, which is what the paper cites it for.

## 7. Consequence

None for G-02 (Supported). The same source also records significant run-to-run variability of such agents, which is the benchmark used in checklist item P-28 and which bears on D-02, D-04 and E-01 (one campaign, no repeat).

Citation id in the citations table: C-001
