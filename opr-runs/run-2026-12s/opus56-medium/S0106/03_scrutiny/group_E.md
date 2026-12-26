# Group E: Role of the quantum circuit, novelty and significance

### E-01: what the circuit encodes

**Claim (verbatim).** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets." (Sec. 4, p. 11)

**Internal evidence.** The heads do recover composition from the 18 features. What the trained circuit adds is not tested. For an amplitude-encoded pattern x and a fixed circuit U, each feature is x^T Re(U^+ O U) x, one quadratic form in the 64 bins. The network input is therefore 18 fixed quadratic forms, followed by two classical networks with tens of thousands of trainable weights, against 36 in the circuit.

**Literature.** The released training code computes these features exactly on a CPU [C-001]. In a broad benchmark, simple classical models beat quantum ones, and removing entanglement often did no harm [C-003].

**Alternatives.** An untrained circuit, 18 principal components, or 18 summed bins might feed the heads as well. Nothing in the paper excludes this.

**Standard practice.** The same heads on features from an untrained circuit, from a circuit without CNOTs, and from a classical compression of the same size (P-6, P-24). The claim needs at least one of these.

**Strongest reading.** Eighteen measured quadratic features are enough for approximate quantification. That the trained quantum circuit is what makes them so is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, pp. 2-3; Secs. 3 and 4, pp. 7-11; C-001; C-003
- **Would settle it:** Identical heads trained on 18 principal components and on an untrained circuit, scored on the same data.
- **Summary:** No baseline replaces or removes the circuit, so its contribution over any other 18-number compression is unknown.

### E-02: robust feature extractors

**Claim (verbatim).** "these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy physical hardware can serve as robust feature extractors for complex multiphase chemical imaging data" (Sec. 3.2, p. 9)

**Internal evidence.** That the circuit can serve as a feature extractor is shown by Fig. 5 and by the trends within Fig. 7. "Robust" is not: one scan per device, one run per scan, no repeat, no perturbation, and weak results for the electrolyte, graphite and Al (D-03, D-07).

**Literature.** See E-01.

**Alternatives.** See E-01.

**Standard practice.** Repeat runs and the comparison in P-25.

**Strongest reading.** A 6-qubit circuit on hardware can supply features good enough for approximate composition trends.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7, p. 10; Secs. 3.2 and 3.3, pp. 8-11
- **Would settle it:** Map-to-map scatter from two hardware runs of the same scan.
- **Summary:** Feature extraction works at a basic level; robustness was not tested by any repeat or perturbation.

### E-03: practical utility

**Claim (verbatim).** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets" (Abstract, p. 1; Sec. 3.3, p. 11)

**Internal evidence.** What is demonstrated is feasibility, and the introduction and conclusions say so, calling the work a "foundational demonstrator" that does not claim better speed or accuracy. The abstract and Sec. 3.3 go further and claim practical utility. The paper names no task the workflow does better, faster or cheaper than Rietveld or the group's own PQ-Net.

**Literature.** PQ-Net handled about 20,000 XRD-CT patterns and also returned lattice parameters, crystallite sizes and an uncertainty [C-006].

**Alternatives.** None needed.

**Standard practice.** A stated use and a comparison on it (P-24).

**Strongest reading.** It is feasible to run this workflow on present hardware for tens of thousands of measured patterns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2; Sec. 4, p. 11; Table 2, p. 9; C-006
- **Would settle it:** A like-for-like comparison with a classical network of the same size on the same 64-bin data.
- **Summary:** Feasibility is shown; usefulness over existing methods is neither shown nor, elsewhere in the paper, claimed.

### E-04: first application

**Claim (verbatim).** "it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data" (Sec. 1, p. 2)

**Internal evidence.** The claim is hedged and limited by "large-scale".

**Literature.** An earlier preprint (January 2026) evaluated quantum kernels on a trapped-ion processor for 20 measured XRD patterns [C-002]. It is not cited. No earlier work at the scale of thousands of patterns turned up in a short search.

**Alternatives.** None needed.

**Standard practice.** Citing the nearest earlier work.

**Strongest reading.** It appears to be the first at the scale of thousands of measured diffraction patterns. It is not the first use of quantum hardware on experimental diffraction data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, p. 2; C-002
- **Would settle it:** Citing C-002 and stating the priority claim in terms of scale.
- **Summary:** Holds only through "large-scale": an uncited January 2026 preprint already ran measured XRD patterns on quantum hardware.

### E-05: quantum devices execute the extraction

**Claim (verbatim).** "we have shown that contemporary gate-based quantum devices can execute quantitative parameter extraction on complex, multiphase physical systems" (Sec. 4, p. 11)

**Internal evidence.** The devices computed 18 features per pattern. The parameters come from classical heads, as the paper explains (p. 2: regression is left "to dedicated classical towers"). How quantitative the result is varies by phase (D-01, D-07).

**Literature.** See E-01.

**Alternatives.** See E-01.

**Standard practice.** The control in P-24.

**Strongest reading.** Quantum devices can carry out the feature-extraction step of a hybrid workflow whose output is semi-quantitative for these two samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, pp. 2-3; Figs. 7-9, pp. 10-11
- **Would settle it:** The baselines named in E-01.
- **Summary:** The devices compute 18 features; classical networks extract the parameters, with accuracy that varies strongly by phase.

### E-06: outlook

**Claim (verbatim).** "paving the way for using quantum computing hardware to analyse real-world materials characterisation data" (Abstract, p. 1)

**Internal evidence.** Too general to test. The registry does not mark it as headline because it is an outlook, not a result. Page 12 balances it well by saying that better hardware "alone may not guarantee provable quantum advantage".

**Literature.** None needed.

**Alternatives.** None needed.

**Standard practice.** A forward-looking statement needs a stated condition.

**Strongest reading.** The work gives others a starting point, with code.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, p. 1; Sec. 4, p. 12
- **Would settle it:** To be testable it would have to name a data size or accuracy at which a quantum step would be preferred.
- **Summary:** A forward-looking remark too general to test.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
