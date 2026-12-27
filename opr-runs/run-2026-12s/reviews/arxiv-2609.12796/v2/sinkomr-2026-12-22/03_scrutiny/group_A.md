# Group A: System, bridge and safety layer

### A-01: Agent authored and submitted native recipes

**Claim (verbatim).** "The agent authored recipes in the magnetron sputtering system's native recipe language and submitted them through a Model Context Protocol bridge of 17 tools in three tiers, with enforcement in the control application." (Abstract)

**Internal evidence.** Table S1 lists 17 tools (12 Read, 4 Recipe, 1 Manual; 12+4+1 = 17, recomputed). Table S4 attributes layer times, layer order and strike sequence to the agent. Films with periods that follow the agent's dwells (Table 3) show that recipes ran. The recipe files, session records and logs are held privately, so authorship rests on the paper's account.

**Literature.** No outside source is needed for a description of the authors' own apparatus.

**Alternatives.** Human editing of recipes is the alternative; Table S4 and Sec. 8.2 list human actions and none is recipe editing. Nothing independent of the authors' record can exclude it.

**Standard practice.** Publishing the agent-written recipes would make this checkable (P-1).

**Strongest reading.** As written, on the authors' account.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Tool list, decision table and run outcomes support it; the recipes themselves are not published.

### A-02: Capability bounded by construction

**Claim (verbatim).** "The agent's capability is bounded by construction rather than by instruction." (Sec. 3)

**Internal evidence.** Five server-side mechanisms are described. Sec. 3 also says power-supply mode, ramp-rate limits, thickness and duration bounds and authorization for material changes are 'project policy rather than machine interlocks', and that nothing was tested against deliberate attempts.

**Literature.** The comparison system [C-001] reports an adversarial campaign; this paper states that it ran none.

**Alternatives.** The bound could be weaker than described through an untested bypass; the paper says so itself.

**Standard practice.** Adversarial or negative tests (call above tier, show refusal in log) are the normal evidence; only the notebook scope was tested (S6.4).

**Strongest reading.** The command set reachable through the API is restricted server-side by tier; process safety also depends on written rules and the operator.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3
- **Would settle it:** A log of refused above-tier and out-of-interlock calls, or a red-team test.
- **Summary:** Tiers bound which commands run, but several process limits are written rules applied by the operator, and no adversarial test was made.

### A-03: Scope confines the calibration record

**Check.** S6.4 reports that listing, searches and direct requests for reference items were refused with the agent's own credential, and repeated after the write update. The test output is not shown; the claim is routine access control.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** S6.4 reports refusal tests with the agent credential for both reading and writing.

### A-04: Agent could not alter its scoring measurements

**Claim (verbatim).** "so it could alter neither the calibration record nor the measurements that scored it" (Abstract; Fig. 4)

**Internal evidence.** Sec. 2.4: the agent owned one project, recorded specimens there, and measurement files 'were attached by a person'. S6.2 places both measurements beneath the specimen the agent creates. A project owner can write (Sec. 2.4: the server confines a user to projects the user 'owns or has explicit write permission on'). The paper does not say the server blocks the agent from editing files a person attached there. It does say every change is logged, and that reflectometry was measured outside the laboratory and fitted by the authors.

**Literature.** Not applicable.

**Alternatives.** Item-level write locks may exist and simply not be described.

**Standard practice.** Holding scored data outside the scored party's write scope, or showing file hashes, would close it (P-7).

**Strongest reading.** The agent did not produce the measurements or the fits, so the reported scores do not depend on its write access.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Fig. 4
- **Would settle it:** Statement of item-level permissions on attached files, or the notebook audit log for them.
- **Summary:** Scores come from fits made by people, but the measurement files appear to sit in the agent's own writable project.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
