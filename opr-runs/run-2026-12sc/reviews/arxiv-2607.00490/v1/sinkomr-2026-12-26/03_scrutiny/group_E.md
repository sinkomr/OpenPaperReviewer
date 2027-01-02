# Phase 3: Group E, Scope, speed and prior work

### E-01: speed

**Check.** Closed-form evaluation is far cheaper than 3D FEM; no timing is reported, but [15] shows a 1000-fold gain even for 2D FEM. Evidence: text; no timing of the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. II
- **Summary:** Closed-form evaluation is far cheaper than 3D FEM; no timing is reported, but [15] shows a 1000-fold gain even for 2D FEM.

### E-02: description of [15]

**Check.** [15] fits end-correction coefficients of its circular structure to 3D FEM. Evidence: cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** [15] fits end-correction coefficients of its circular structure to 3D FEM.

### E-03: description of [14]

**Check.** [14] treats a planar CPW coupler with equal mode velocities. Evidence: cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002
- **Summary:** [14] treats a planar CPW coupler with equal mode velocities.

### E-04: planar and 3D versatility

**Claim (verbatim).** "Its versatility allows application to both planar and three-dimensional heterogeneous architectures" (Abstract)

**Internal evidence.** Every simulation and measurement uses the Table I flip-chip stack. Sec. II-D itself says the model 'shows potential extensibility'. No planar, backside-metal or broadside result is computed or compared; Fig. 5 shows only field plots. [14] already covers planar coupling analytically.

**Literature.** Besedin and Menushenkov treat the planar case [C-002].

**Alternatives.** Removing the top cover (h_s → ∞) is a benign limit and likely works; that is an expectation, not a demonstration.

**Standard practice.** One FEM comparison per claimed architecture (P-9).

**Strongest reading.** Demonstrated for one flip-chip stack; extensible in principle. Secs. II-D and V word it as extensibility, and Sec. II-D gives the formulas; the abstract states application without that qualifier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II-D, Sec. III
- **Would settle it:** Compare the planar and broadside forms with FEM.
- **Summary:** Only the top-grounded, edge-coupled flip-chip case is validated; planar, backside-metal and broadside variants are untested proposals.

### E-05: description of the method

**Check.** Describes what Sec. II does. Evidence: Sec. II.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II
- **Summary:** Describes what Sec. II does.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
