# Group E: Framing and significance

### E-01: The identification problem

**Check.** Wang et al. state that a clear observation is often hindered by additional low-lying bound states [C-001]; the alternatives in the paper's introduction are real.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** An established difficulty.

### E-02: Novelty of ML on intrinsic-TSC ZBP data

**Claim (verbatim).** "such approaches have not yet been established for experimental STM/S datasets of ZBPs in intrinsic topological superconductors." (p. 4)

**Internal evidence.** Asserted.

**Literature.** One web search in this review found Guo et al., who apply unsupervised ML to STM vortex-core spectra of an Fe-based superconductor to screen out disorder-affected vortices [C-009]. Their sample showed no zero-bias peak, so it does not contradict the narrow wording; it is relevant prior work that is not cited.

**Alternatives.** Not applicable.

**Standard practice.** Cite the closest prior work.

**Strongest reading.** No established method for this exact data type was found.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-009
- **Summary:** The narrow wording holds as far as one search shows; closely related ML work is uncited.

### E-03: Necessity of the data-driven analysis

**Claim (verbatim).** "necessitating the systematic, data-driven analysis to disentangle genuine MZM signatures in TSC." (Abstract)

**Internal evidence.** No comparison shows that simpler analysis (energy-window maps, manual fitting) would give a different classification.

**Literature.** Earlier work classified many vortices by Lorentzian fitting without ML [C-002].

**Alternatives.** Not applicable.

**Standard practice.** A baseline comparison (P-12).

**Strongest reading.** Local heterogeneity makes systematic analysis useful.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002
- **Would settle it:** Show a case where a simple energy cut misclassifies and the workflow does not.
- **Summary:** Necessity is not shown; no simpler analysis is compared.

### E-04: Objective, reproducible and advancing reliable detection

**Claim (verbatim).** "This objective and reproducible workflow advances reliable MZM detection in TSCs" (Abstract)

**Internal evidence.** Clustering is automatic, and code is linked. But the vortex classification that carries the MZM statement is by eye, the spot selection has no stated rule, the analysis parameters are not in the main text, data are "upon request" in this version, and no validation against known cases is shown. The published version reports a public data repository [C-010].

**Literature.** Not applicable.

**Alternatives.** Choices of window, peak number, features and clustering settings could change the result; none is varied.

**Standard practice.** Public data and parameters, and validation (P-1, P-12).

**Strongest reading.** The peak-clustering step is algorithmic and could be reproduced with the code and data. Objectivity of the vortex classes and gain in reliability are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9, p. 10; C-010
- **Would settle it:** A scripted vortex criterion, released data and parameters, and a validation test.
- **Summary:** Peak clustering is automated; vortex classification is visual and reliability gain is unvalidated.

### E-05: Code availability

**Claim (verbatim).** "Python scripts used for the analysis are available in Github" (p. 10)

**Internal evidence.** A URL is given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Code should be archived with a version (P-1).

**Strongest reading.** A link is stated; its contents were not inspected.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10
- **Would settle it:** Open the repository and run it on the released data.
- **Summary:** The repository was outside what this review session could open.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
