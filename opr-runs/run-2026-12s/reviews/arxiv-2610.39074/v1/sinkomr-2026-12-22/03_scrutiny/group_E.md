# Group E: Domain transfer

### E-01: Autonomous transfer after a few hours

**Claim (verbatim).** "This required a few hours of expert time to develop a new experimental protocol, after which HERA did both autonomously." (Abstract)

**Internal evidence.** Six sessions over six days. After session 1 the recipe was amended to state where superconductivity was expected. Session 2 concluded no superconductivity until an operator message. Sessions 1 to 4 ran in E0, where the operator executes each cell (Methods); session 5 had 3 interventions and was ended early. Session 6 ran in E1 with 0 interventions (Table S5).

**Literature.** Superconductivity in this material system is established (ref. 30) [C-004].

**Alternatives.** Success may owe much to the supplied location and the device's known behaviour, and to the coverage rule added after a failure. The expert had already confirmed superconductivity on this device.

**Strongest reply.** The body reports both corrections; the location was already in a paper the recipe cited (Sec. VI); and session 6 ran autonomously with no intervention. This supports the narrower statement below, not the abstract's sequence of a few hours of protocol work followed by autonomy.

**Standard practice.** A transfer test would freeze the protocol first, as the stacking trial did (P-7). The abstract omits the corrections that Sec. VI reports (P-13).

**Strongest reading.** With a recipe corrected twice, including the expected location, one autonomous session with no interventions found and characterized superconductivity on a device already known to superconduct.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI; Table S5; Table S1
- **Would settle it:** The finalized recipe run autonomously on a second device whose superconducting region is not stated to the agent.
- **Summary:** Success followed two recipe corrections, one giving the region's location; only session 6 ran autonomously with no intervention.

### E-02: Agreement within a factor of two

**Claim (verbatim).** "The critical current, field, and temperature extracted by each of these sessions are within about a factor of two of those from a reference session" (Sec. VI)

**Internal evidence.** 'These sessions' are those after both corrections (3 to 6). Ic ratios to the reference: session 3 1.5 to 2.1, session 4 1.2, session 5 2.4 to 3.1, session 6 1.3. Session 5 reports no field or temperature; session 2 (before the second correction) is 3.3 to 4.6 low.

**Literature.** None needed.

**Alternatives.** Operating point and extraction method differ, which the paper gives as the reason for the spread; Ic is not defined.

**Standard practice.** A numerical bound should hold for every entry it covers (P-14).

**Strongest reading.** Sessions 3, 4 and 6 agree with the reference to within about a factor of two.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S5
- **Would settle it:** A common definition of Ic applied to all sessions' data.
- **Summary:** Session 5's critical current, 12 to 15 nA, is 2.4 to 3.1 times below the reference 36 to 37 nA.

### E-03: One message recovered the search

**Check.** Table S5 and Fig. S6 agree. The transcript is in the deposit and was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S5; Fig. S6
- **Summary:** Table S5 shows one intervention and a retracted not-superconducting call in session 2.

### E-04: Corpus carried over unchanged

**Check.** Table S1 lists a different commit for each of sessions 1 to 6 and the reference. The text reports two recipe corrections; whether other files changed can only be seen in the repository.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** The diffs between the seven transfer commits.
- **Summary:** Each transfer session ran on a different corpus commit and the differences are not given.

### E-05: Superconductor found and characterized

**Claim (verbatim).** "With these two corrections, HERA found and characterized the superconductor autonomously, including the temperature dependence of the critical current" (Sec. VI)

**Internal evidence.** Fig. 5b: dV/dI near zero within about ±15 nA at 34 mK, peaks near ±40 nA, normal at 321 mK. Session 6 (E1, no interventions) reports Bc 1.8 mT and Tc 264 to 290 mK. 'Autonomously' holds for session 6 in the Methods sense; sessions 3 and 4 ran in E0.

**Literature.** Consistent with superconductivity reported in this system [C-004].

**Alternatives.** Contact or heating effects would not give zero resistance with a field scale of a few mT. No interference pattern was seen (Sec. S7), so phase coherence is not shown.

**Standard practice.** Zero resistance, Ic, field and temperature dependence are present (P-23).

**Strongest reading.** The device superconducts and session 6 characterized it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; Table S5
- **Summary:** Session 6 data show zero differential resistance, a critical current and suppression with temperature.

### E-06: Model used in transfer

**Check.** Table S1 gives no model for session 4; its caption says the setup agent ran Opus 4.8. Session 5 names the model without an identifier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** A record of the session 4 model.
- **Summary:** Table S1 records no model for session 4, whose transcript was lost.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05
- Registry changes made in this phase: none
