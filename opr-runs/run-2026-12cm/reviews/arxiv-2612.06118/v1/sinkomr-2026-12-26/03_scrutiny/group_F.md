# Group F: Interpretation, significance and availability

### F-01: Observation of particle and bath relaxation

**Claim (verbatim).** "we observe and mathematically describe the non-equilibrium relaxation of both a Brownian probe particle and its surrounding bath" (Abstract)

**Internal evidence.** Fig. 3 shows motion that, with v(0) near 0 and position removed, is driven by the conditioned fluid memory.

**Literature.** Inferring a hidden bath from probe dynamics is the usual approach, as in [C-002].

**Alternatives.** See D-04.

**Standard practice.** The fluid is not measured directly; the word "observe" applies to it only indirectly.

**Strongest reading.** The particle's relaxation is observed and attributed to the bath's.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Particle relaxation is measured; the bath is inferred from it through the hydrodynamic model.

### F-02: Formalism applied to data

**Check.** Figs. 3-5 apply the conditional mean and variance to one trapped sphere in acetone. No mutual information is computed for these data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3-5
- **Summary:** The conditional mean and variance are applied to the record; the information measure is not (A-04).

### F-03: Validation of Muruga et al.

**Claim (verbatim).** "By conditioning at multiple times, we validate the work in [42], demonstrating the ability to access nontrivial bath states." (Sec. IV)

**Internal evidence.** The present work conditions on velocities in a Newtonian fluid.

**Literature.** [C-002] conditions on time-delayed position measurements of a colloid in a viscoelastic micellar solution and studies relaxation and work extraction. None of its quantities are re-measured here.

**Alternatives.** Not applicable.

**Standard practice.** Validation needs the same system or quantity.

**Strongest reading.** An independent system also shows that two measurements reach hidden bath states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV; C-002
- **Would settle it:** Reword as "is consistent with".
- **Summary:** Consistent with the general principle of [42], but does not test its results.

### F-04: What [42] is cited for

**Claim (verbatim).** "Recent results demonstrate that the equivalence of the two descriptions is a consequence of the fact that one cannot learn about the state of hidden degrees of freedom with a single measurement [42]." (Sec. II)

**Internal evidence.** The paper's own Eqs. 13-17 are what connect the two.

**Literature.** [C-002] states that a single measurement cannot access environmental memory; no GLE or initial-value representation appears in its text.

**Alternatives.** Not applicable.

**Standard practice.** Cite for what is shown.

**Strongest reading.** [42] shows that a single measurement reveals nothing about hidden states; the link to the equivalence is this paper's inference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: Sec. II
- **Would settle it:** Separate the cited result from the inference.
- **Summary:** [42] shows the single-measurement point but does not treat the two GLE representations.

### F-05: Second moments suffice

**Check.** For jointly Gaussian variables, means and covariances fix every conditional distribution. The paper rightly notes this limits the novelty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** Standard property of Gaussian variables.

### F-06: Better predictions from the past

**Check.** Figs. 4-5 show a positive variance reduction. It is at most about 8 % (this review's calculation).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4-5
- **Summary:** Shown for position at short and intermediate lags; the gain is a few percent.

### F-07: Data availability

**Check.** doi.org returns a redirect for the DOI; the Dryad host is blocked in this environment, so contents were not seen. The entry is titled for the earlier study [41].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Data availability
- **Would settle it:** Open the Dryad record and confirm the six records and analysis inputs.
- **Summary:** The DOI resolves, but the repository could not be opened from this run.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
