# Group A: Premise: conventional evaluation

### A-01: Population estimates hide single-shot error

**Claim (verbatim).** "a population estimate that converges to the correct answer however badly neighboring photon-number peaks overlap, so a detector can be certified as accurate even though any single trial may be more likely wrong than right" (Abstract, p. 1; p. 5)

**Internal evidence.** The argument on p. 5 is correct under its stated condition: with known, distinct Gaussian components the mixture weights are estimable with error falling to zero as N grows. Two assumptions are implicit: the component shapes are right, and the fitted shape parameters are known or identifiable. With heavy overlap the variance at finite N is large, but that does not affect the asymptotic statement. "May be more likely wrong than right" is possible in principle (error above 50 % at large overlap); no measured example is given.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** A misspecified response shape would bias the estimate; the paper assumes Gaussians (p. 6).

**Standard practice.** Checklist items P-10 apply.

**Strongest reading.** Under a correct response model, population weights converge while per-event error does not fall with N.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Summary:** Component weights of a correctly specified mixture with distinct centres are consistently estimable; per-event error is set by overlap.

### A-02: Single-shot error bounded by overlap

**Check.** This is the Bayes error of a classification problem with overlapping class-conditional densities; it does not depend on the number of events classified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard Bayes-error statement.

### A-03: Conventional fidelity ignores resolution

**Claim (verbatim).** "conventional fidelity is defined as the overlap between measured data and a theoretical model that accounts for detection-efficiency loss alone; finite energy resolution – single-shot misidentification caused by the overlap of adjacent peaks – enters neither the reference model nor the evaluation procedure." (Introduction, p. 2)

**Internal evidence.** No source is cited for the definition called conventional.

**Literature.** Humphreys et al. define a confidence built from p(s|n), which contains the finite resolution of a TES, and apply post-selection [C-004]. Morais et al. report a TES confusion matrix Pr(m|n) and a readout fidelity averaging its diagonal [C-005]. Jonsson and Bjork define a figure of merit for the probability of a correct prediction [C-006]. Ding et al. and Schapeler et al. report tomography diagonals [C-003, C-002].

**Alternatives.** The paper itself cites Morais et al. as single-shot evaluation and presents its method as a generalisation (p. 3), which narrows but does not remove the objection. The statement may be meant for one community's habit of fitting peaks and comparing with a loss model; the text does not restrict it so.

**Standard practice.** Checklist items P-8 apply.

**Strongest reading.** Some reports compare fitted populations with a loss-only model and so omit per-event resolution error.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-004; C-005; C-006
- **Would settle it:** Citations showing which studies use the loss-only overlap, and a statement of what is new relative to [C-004] to [C-006].
- **Summary:** Earlier work already evaluates detectors with resolution-inclusive single-shot measures.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
