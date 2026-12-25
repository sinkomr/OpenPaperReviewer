# Group A

### A-01: Agents add little for many physical-experiment tasks

**Check.** The cited works concern grade-school mathematics [C-005], planning benchmarks [C-004] and non-determinism of code generation [C-006]; abstracts read. They support brittleness and run-to-run variation of language models, not a finding about physical experimentation or low-level spatial tasks. The narrower statement, that language models are unreliable on some reasoning, planning and code tasks, is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-006
- **Would settle it:** A source or test on instrument-control tasks.
- **Summary:** Cited support is from non-experimental tasks.

### A-02: Hierarchical division of labour

**Claim (verbatim).** "Agentic components interpret scientific intent, construct task-dependent experimental representations, evaluate accumulated evidence, and select high-level actions, whereas deterministic algorithms perform numerical analysis, coordinate selection, validation, and physical execution." (Abstract; Sec. 2, 6.2)

**Internal evidence.** Figs. 1 and 2 and Sec. 6.2 describe the split; Table S10 shows the agent choosing criterion and strategy while pixels come from the picker. One agentic step writes the criterion-computing code (Sec. 6.2), so the numerical definition of each score is generated, not fixed.

**Literature.** Tool-using agent systems for instruments exist, for example AFM agents with tool and multi-agent structure [C-003]; the paper cites this work.

**Alternatives.** Not an interpretive claim.

**Standard practice.** P-2: score definitions are not given in the paper.

**Strongest reading.** As a description of the design, the claim stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 6.2, Table S10; C-003
- **Summary:** The design is documented; code was not inspected.

### A-03: Agent layer is superficial for well-defined operations

**Check.** No agent-versus-algorithm comparison, timing or cost figure appears anywhere. The paper itself lists such comparisons as future work (Sec. 4). The statement is plausible but not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1, Sec. 4
- **Would settle it:** The same operations run by an agent and by code, with error rate and cost.
- **Summary:** No comparison of reproducibility or efficiency is reported.

### A-04: Route toward autonomy with reproducible, bounded acquisition

**Claim (verbatim).** "These results demonstrate a route toward scientific autonomy in which agents determine what evidence is required while algorithms determine how that evidence is acquired reproducibly and within validated physical constraints." (Abstract)

**Internal evidence.** One run on one 15 um frame of one ceramic (S4). The bounds and validated calls are described but not shown (D-08). The run picked sites from one named criterion at a time times the validity map (Sec. 6.2). Across four image-branch runs the wall-proximity criterion has mean pairwise r = 0.42 (range 0.09 to 0.81) and the validity map 0.13 to 0.26 outside commonly excluded regions (Table S4); the other two criteria of the run are not compared. The selector reimplementation matched 11/13 picks (D-06). The autonomous trajectory itself was never repeated.

**Literature.** AILA's authors report that LLM agents stay sensitive to small changes of instruction [C-003], which bears on reading one run as reproducible.

**Alternatives.** A different run could generate different criteria, sites, waveform and stopping point; Table S4 shows that maps of this kind differ numerically between runs. The paper lists consistency across repeated runs as future evaluation (Sec. 4), but the abstract's claim carries no such limit.

**Standard practice.** P-5, P-16, P-22: no repeated end-to-end run and no scripted or random baseline.

**Strongest reading.** One end-to-end run shows that such a workflow can be executed. Reproducibility holds for loop scalarization and, mostly, for coordinate selection given fixed maps, not for the experiment as a whole.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S4, Sec. 3.4, S4; C-003
- **Would settle it:** Repeat the whole autonomous run several times from the same start, with a non-agentic baseline.
- **Summary:** Feasibility shown once; reproducibility of the experiment not tested.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
