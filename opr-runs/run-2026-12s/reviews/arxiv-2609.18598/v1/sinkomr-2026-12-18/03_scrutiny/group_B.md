# Group B: Adaptive skill generation

### B-01: Adaptive generation of analysis skills from no predefined pipeline

**Claim (verbatim).** "Starting with no predefined analysis pipeline, SynAgent adaptively generates analysis skills for newly acquired data" (Abstract; Results p. 3, 5–6; Methods pp. 11–12)

**Internal evidence.** Fig. 2a and the Methods show two skills in one campaign. The XRD skill computes the objective: the target was fixed by the human ("The agent was asked to use the intensity ratio of the 003 and 006 reflections", p. 5), the skill is "pinned by name in the campaign configuration" and was generated at the first measurement from the measurement file and "the available reference files" (Methods pp. 11–12), which presumably give the reference peak positions; so the one XRD skill implements a specification given by people. The second skill (SEM bright-particle statistics) was requested by the agent in the first reflection, which is the one instance of agent-initiated analysis. The skills were run on one instrument type (XRD) and one SEM, on one material. The self-test only checks that the code runs on the measurement at hand (Methods p. 12); correctness "is currently verified only within the scope of their self-tests" (Discussion p. 10). No code is given.

**Literature.** The claim is about the authors' own system. Related agentic skill creation [31] is cited as background and was not opened.

**Alternatives.** The ordinary alternative is that the capability amounts to writing two short analysis scripts that a person could write in minutes, one to a specification and one a thresholded particle count. The paper does not claim more, but the abstract's wording suggests a general capability.

**Standard practice.** A demonstration of adaptive analysis would show the skill code, test it against hand-made reference values, and include at least one analysis the human did not anticipate that changes a decision (P-2, P-9).

**Strongest reading.** In one campaign, the agent generated one script computing a human-specified XRD peak ratio and requested and obtained one SEM particle-statistics script, both executing without error.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods pp. 11–12, p. 5, Discussion p. 10; Fig. 2a
- **Would settle it:** The code of both skills and a test of each against independent hand analysis on several films, plus further campaigns in which new skills are needed.
- **Summary:** One agent-initiated analysis (SEM) in one campaign shows the mechanism works once; the XRD skill implements a human-specified target.

### B-02: Agreement with manual analysis

**Check.** The sentence ("the values they returned agreed with manual analysis of the same data", p. 5) is asserted without evidence: the manual analysis, the number of images and the tolerance are not given anywhere, including the Supplementary Information (P-9, P-11). Fig. 2c shows the skill's output but nothing independent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** The manual measurements of bright-area fraction and particle count for several films alongside the skill values.
- **Summary:** An agreement is asserted; no comparison is shown.

### B-03: Skills are analysis tools, not ad hoc scripts

**Check.** The two skills were "reused without modification throughout the campaign" (p. 7), 17 further experiments of the same kind on one instrument. That shows that the code runs on later files of the same format and does not fail. It does not show that the outputs are correct (the XRD skill produced four identical values of 0.001, see C-03; the SEM skill is untested against manual values, B-02) or that the skill would transfer to another measurement. "Analysis tools" is a modest label; the evidence supports a narrower reading than the inference "not ad hoc".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7, 10; Table S1
- **Would settle it:** Validation of both skills against independent analyses.
- **Summary:** Unchanged reuse shows stability, not correctness or generality.

### B-04: The agent noticed and quantified the bright particles

**Check.** Results p. 5 and the iteration-1 reflection (Supplementary Note 2, p. 22: "Automated morphology analysis estimates about 6.3% bright-particle area fraction with 263 bright objects") show the agent noting the particles and the skill returning values; Fig. 2c shows iteration 1 at about 6.2 % and 263 particles, consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The process described is shown in the iteration-1 record and Fig. 2c.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (F-01)
- Registry changes made in this phase: none
