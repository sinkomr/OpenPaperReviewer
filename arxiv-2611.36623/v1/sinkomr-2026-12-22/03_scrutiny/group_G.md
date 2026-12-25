# Phase 3: Group G

### G-01: common foundation with interpretable records

**Claim (verbatim).** "NIMBUS provides a common foundation for automated electron microscopy in which every measurement leaves an interpretable record and a unified basis on which agentic control can be built." (Abstract; §5)

**Internal evidence.** The demonstrations show data from two vendors and a detailed JEM-F200 record. 'Every measurement' is not borne out for the data shown: the ThemIS records depend on values the operator supplied afterwards, including high tension, camera length, convergence angle and probe current (p.6), and the tilt series records only what v1 could read (p.7). §5 states that agentic operation was not evaluated.

**Literature.** Related platforms [25,26] (C-006, C-016) address agent control; the record layer is the distinguishing element.

**Alternatives.** Interpretability of the ThemIS records may come from the operator's memory, which the paper itself (§4) calls unreliable for unattended work.

**Standard practice.** P-5.

**Strongest reading.** NIMBUS offers a design, demonstrated in part on one JEOL microscope, for a vendor-independent control and record layer; its use under agents is a proposal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.1; §3.2; §5
- **Would settle it:** v2.0.0 runs on both vendors with complete acquisition-time records, and one agent-driven run
- **Summary:** demonstrated only in part; agentic use untested

### G-02: excluding risky operations can create failures

**Check.** Two anecdotes (HAADF retraction, beam blanking). The blanked-frame case shows a failure the exclusion left possible; no record or data are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §5
- **Would settle it:** the test log
- **Summary:** anecdotal account of testing

## Group G summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
