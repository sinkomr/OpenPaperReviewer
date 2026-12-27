# Group G: Comparison with Bayesian optimisation and background statements

### G-01: The same optimum as the BO campaign

**Claim (verbatim).** "The LiCoO2 task, the temperature grid, and the objective were the same as those of the BO-driven campaign reported previously on this platform [14], and SynAgent likewise arrived at the optimal condition." (Discussion, p. 9)

**Internal evidence.** The paper gives no numbers from [14]: no optimum temperature, best ratio or number of experiments. Elsewhere it says that "a controlled comparison with BO would likewise require re-running both decision layers under matched budgets, which the sequential nature of the physical experiments precluded here" (p. 10), and calls the framework complementary. The evidence for the comparison is in [14], which could not be opened (C-002, metadata only).

**Literature.** C-002 not read.

**Alternatives.** Whether the optima agree within the 10 °C grid, and how many runs each used, cannot be judged.

**Strongest reading.** The paper states that the same optimum was reached; it cannot be checked here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9–10; C-002
- **Would settle it:** The optimum temperature, maximum ratio and number of experiments of the BO campaign in [14], set beside Table S1.
- **Summary:** The evidence is in a source that could not be read, and the paper gives no numbers.

### G-02: Anchoring on early exploration choices [33]

**Check.** Opened the arXiv version of [33]: the abstract states that "the agent can sometimes be misled by its own prior choices when exploring the optimization space" (C-001); the study is a simulation, which the paper itself notes. "Anchoring" is the paper's term for the same effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The source reports agents misled by their own earlier choices, in simulation.

### G-03: Overtrust of prior knowledge [34]

**Check.** Only the abstract of [34] was reached; it describes LLMs as optimisers on simulated problems and says nothing about overtrust of prior knowledge (C-004). The statement cannot be judged from what was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** The full text of [34], searched for statements on reliance on prior knowledge.
- **Summary:** The full text of the cited source was not reachable.

### G-04: Most SDLs use Bayesian optimisation

**Check.** The cited works [8, 9, 11–13] were not opened. From the field, the mobile robotic chemist, thin-film and perovskite SDLs and the authors' own platform use BO or similar optimisers, so the statement is plausible, and "typically" is a hedge. This judgement rests on recollection (Low confidence).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Plausible and standard; the cited sources were not opened.

## Group G summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
