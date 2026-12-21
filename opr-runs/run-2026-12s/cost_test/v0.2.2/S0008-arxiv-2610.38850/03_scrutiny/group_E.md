# Group E: Evaluation, generalization and significance

### E-01: QUANTA established as a generalizable framework

**Claim (verbatim).** "These results establish QUANTA as a generalizable framework" (Abstract)

**Internal evidence.** The results are three campaigns on one platform (a PPMS DynaCool with the same external electronics): AC transport on one TaP sample (Figs 2–3), a Hall measurement and a second-harmonic study on one Co2MnGa film (Fig. 4, SI Figs 4–5). The paper's own audit of the retrieval corpus (SI Sec. 6, p. 13) finds 52 TaP and 8 Co2MnGa sequence files among 333 and concludes that "The TaP and Co2 MnGa measurements therefore have direct same-material precedents and cannot be presented as material-held-out tests of generalization." It adds that indirect leakage through protocols from other materials is not excluded, and that "The present archive does not contain a completed prespecified held-out evaluation; consequently, the sequence analysis documents coverage and leakage risk rather than establishing a generalization score." SI 7.1 repeats that "the corpus audit identifies same-material leakage but does not substitute for a prospective held-out benchmark". The Methods (p. 10) describe an agent-against-human comparison (E-05) with no results. No second platform, no third material, no repeated agent runs and no baseline are reported. The decisions shown in Fig. 2 are threshold comparisons (B-12). The Discussion states that the same architecture "could extend far beyond PPMS-based transport" (E-07), a prospect.

**Literature.** None needed to judge this claim; [C-005] shows that LLM agents running instruments is an established direction, which makes a generality claim more, not less, in need of a held-out test.

**Alternatives.** Performance on TaP and Co2MnGa could come from the retrieved same-material sequences (52 and 8 files), from the human-defined option menus, or from the thresholds chosen by the operators. The paper excludes none, and its SI says so. Reply considered: the authors could read "generalizable" as "applied unchanged to two material classes and three kinds of task", and note that the SI states the limits openly. The SI limit does not answer the objection, it confirms it: with same-material precedents in the corpus the demonstrations cannot separate generalization from retrieval, and no other passage claims or tests generalization (the Discussion, p. 7, says only "Across the topological materials TaP and Co2 MnGa, QUANTA performs adaptive transport characterization"). The abstract states the conclusion without the limit, so the rule that a stated limitation is at most Minor does not apply.

**Standard practice.** A claim of generality for a method is normally shown on cases not used to build or retrieve from it, against a baseline, with repeated runs (P-12, P-13, P-20, P-28). The authors name this design in SI 6 and say it was not done.

**Strongest reading.** QUANTA ran three campaigns on two materials on one PPMS platform, with decisions logged; transfer to other materials or instruments, or independence from same-material precedents, was not tested.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: SI Sec. 6 p. 13, SI Sec. 7.1 p. 16, Methods p. 10
- **Would settle it:** a pre-registered evaluation with a material-held-out and a protocol-held-out retrieval split, human and scripted baselines, and repeated agent runs, reported with and without same-material precedents (the design SI 6 describes).
- **Summary:** the paper's own leakage audit says the two cases cannot show generalization.

### E-02: evidence-driven, safeguarded and closed-loop characterization

**Claim (verbatim).** "…for evidence-driven, safeguarded and closed-loop quantum-materials characterization." (Abstract)

**Internal evidence.** Evidence-driven: each decision shown is tied to data (Figs 2–4; A-07). Safeguarded: a deterministic validator and human control of physical steps (A-03, A-04, A-05), with limits the SI states in full (not an emergency stop; limits are campaign-specific). Closed-loop: results return to the agent, which proposes the next step, at the level of a run, with stage advance through the coordinator and humans at physical steps (SI 1.2). These three words are what the paper demonstrates, in its own terms.

**Literature.** None needed.

**Alternatives.** Not applicable beyond A-07.

**Standard practice.** The claim's adjectives are demonstrated by designed behaviour and instances; tests of the safeguards (A-04) would strengthen "safeguarded".

**Strongest reading.** The claim as written, for the platform demonstrated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, SI 1.2, Figs 2–4
- **Summary:** the three properties are shown for this platform, with limits stated in the SI.

### E-03: advances beyond predefined measurement routines

**Claim (verbatim).** "These demonstrations show how agentic AI can advance quantum-materials characterization beyond predefined measurement routines, combining scientific reasoning, evidence-guided adaptive measurements and safeguarded experimental control to enable more systematic exploration of complex quantum phenomena." (p. 2)

**Internal evidence.** The demonstrations show adaptive steps (A-07); no comparison against a predefined routine or a human shows an advance. Methods p. 10 describes such a comparison with no results (E-05). "More systematic exploration" has no measure behind it. The decisions in Fig. 2 are what a rule set would produce (B-12); in Fig. 3 the follow-up is chosen from a human menu; in Fig. 4 the outcome is "inconclusive".

**Literature.** C-005 reports earlier LLM-agent experiments; the paper cites [33] and the self-driving laboratory literature.

**Alternatives.** A scripted adaptive routine (for example, gates that raise the lock-in range or drop a current) would do Fig. 2.

**Standard practice.** An advance over a baseline is shown against the baseline (P-6, P-28).

**Strongest reading.** The demonstrations show adaptive behaviour in single campaigns; an advance over predefined routines is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 10, Figs 2–4
- **Would settle it:** the same campaign run by a scripted routine and by the agent, with outcomes compared.
- **Summary:** adaptive behaviour is shown; an advance over predefined routines is not measured.

### E-04: extends self-driving laboratory concepts toward open-ended scientific reasoning

**Check.** The statement is placed after refs [17], [20], [26] with a pointer to "Supplementary Information Section 4", which holds the safety rules and contains no comparison with self-driving laboratories (the pointer is mistaken; Cosmetic). "Open-ended" is stronger than the demonstrations, in which choices are made from human-defined menus and bounded envelopes (A-01, C-03). The extension from rule-based closed-loop systems to an LLM coordinator is documented in the paper and in C-005.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 4, Fig. 3 step 3
- **Would settle it:** a statement of what is open-ended in the agent's choices, with a count of the options it generated beyond the menu.
- **Summary:** the extension to an LLM coordinator is real; "open-ended" and the SI pointer are not borne out.

### E-05: the human-versus-agent quantitative comparison

**Claim (verbatim).** "A quantitative comparison defines the same starting information, sample access and stopping criterion for agent-guided and human-operated campaigns." (Methods, p. 10)

**Internal evidence.** The paragraph lists outcomes (elapsed instrument time, number of transitions, rejected windows, operator interventions, agreement on extracted quantities) and a rule for counting completion. No result for any of them appears in the main text, the figures or the SI, and SI 6 says there is no completed held-out evaluation. The present tense reads as a protocol; it could also be read as a description of work done (Q-14).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A comparison is reported with its results.

**Strongest reading.** A design is described; no comparison is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 10, SI Sec. 6 p. 13
- **Would settle it:** the comparison's results, or a statement that none exists.
- **Summary:** the paragraph describes a comparison for which no result is given.

### E-06: same-material path-name matches in the retrieval corpus

**Check.** SI Fig. 7c shows 52 TaP and 8 Co2MnGa matches, and the text agrees. SI Fig. 7a gives 119 + 97 + 59 + 56 + 2 = 333 files, matching the text. The counts are consistent between figure and text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** figure and text agree, and the sum of the contributor counts is 333.

### E-07: the architecture could extend far beyond PPMS transport

**Claim (verbatim).** "The same architecture of QUANTA could extend far beyond PPMS-based transport." (p. 7)

**Internal evidence.** A prospect, hedged by "could". No evidence is offered for any other instrument; refs [29]–[33] concern other systems and are adaptive-experiment work by others. The architecture's hardware dependence is on the PPMS, MultiPyVu, GPIB instruments and SQLite queue (SI 1).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** A prospect needs no evidence if it is labelled as one; it is, by "could". Plausibility goes in the confidence.

**Strongest reading.** A plausible future direction, untested here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, SI Sec. 1
- **Would settle it:** a second instrument type run through the same coordinator and validator.
- **Summary:** a labelled prospect with no evidence offered.

### E-08: token usage totals

**Check.** SI Fig. 8c lists 2.753 B cached, 64.78 M uncached and 7.00 M output tokens, which add to 2.825 B; the shares are 97.46 %, 2.29 % and 0.25 %, matching 97.5 %, 2.3 % and 0.2 %. The task bars of Fig. 8a add to 2824.5 M. The text says "approximately 2.75 billion tokens" in total, which equals the cached-input count alone; the total is about 2.82 billion (calculation). Campaign shares 72.4 + 18.2 + 9.4 = 100.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI Fig. 8, SI p. 16
- **Summary:** the shares are right; the total should read about 2.82 billion, not 2.75.

### E-09: motivation

**Check.** The statement that quantum-materials characterization needs extensive expertise and accumulated, hard-to-document knowledge is the paper's framing and is consistent with ordinary practice (the Introduction gives examples with refs [12]–[15], for instance contact geometry and current jetting, supported by C-001). The paper does not test that the knowledge is "difficult to document and transfer".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a reasonable framing, backed by the examples given.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
