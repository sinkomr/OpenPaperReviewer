# Group F: Statements taken from the literature

### F-01: references for noise-aware training

**Claim (verbatim).** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (Sec. 1, p. 2)

**Internal evidence.** The statement rests entirely on the two references.

**Literature.** [10] recovers Hamiltonian models of a nitrogen-vacancy centre from experiments with unsupervised learning [C-004]. [11] corrects readout errors by classical post-processing based on detector tomography [C-005]. Neither trains a quantum neural network, pre-trains with simulated noise or fine-tunes on hardware features. Both were read in full as arXiv versions.

**Alternatives.** Other work may show this; these two do not.

**Standard practice.** A cited source should contain the result.

**Strongest reading.** [11] shows that classical post-processing can reduce readout error, a narrower and different point.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 1, p. 2; C-004; C-005
- **Would settle it:** References that report the training scheme described.
- **Summary:** Neither reference concerns noise-aware pre-training or fine-tuning of quantum neural networks.

### F-02: PQ-Net as the starting point

**Check.** The PQ-Net paper reports scale-factor, lattice-parameter and crystallite-size maps comparable with Rietveld for about 20,000 XRD-CT patterns [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited paper reports exactly this.

### F-03: reference for hybrid feature extraction

**Claim (verbatim).** "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]" (Sec. 1, p. 2)

**Internal evidence.** The statement rests on one reference.

**Literature.** [9] compares the effective dimension and trainability of quantum and classical networks, with a check on hardware [C-007]. In the arXiv version read here, it does not couple a circuit to a multi-layer perceptron head. The entry also gives the wrong journal and a DOI that does not resolve; the paper is in Nature Computational Science.

**Alternatives.** The published version may differ from the preprint read.

**Standard practice.** A source that contains the result.

**Strongest reading.** [9] supports the view that quantum networks can be expressive and trainable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1, p. 2; C-007
- **Would settle it:** A reference to a hybrid circuit-plus-MLP regression.
- **Summary:** The cited work studies effective dimension and trainability, not circuits feeding classical perceptrons.

### F-04: the problem addressed

**Check.** Uncontroversial in the field, and the introduction of the PQ-Net paper makes the same case about growing data volumes [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Accepted background, in line with the cited literature.

## Group F summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
