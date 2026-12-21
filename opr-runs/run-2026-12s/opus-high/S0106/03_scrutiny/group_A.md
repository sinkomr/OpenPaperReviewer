# Phase 3, Group A: Model, synthetic data and training protocol

Passages re-read: Secs 2.1–2.7 (pp. 2–7), Figs 1–3, Table 1, Eqs 1–4, Table 2.

### A-01: 36 trainable quantum parameters

**Check.** Fig. 1 shows Rx, Ry, Rz on each of 6 qubits in each of 2 repetitions: 6 × 3 × 2 = 36. Fig. 3 states the same number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 6 qubits × 3 rotations × 2 repetitions = 36, as drawn in Fig. 1.

### A-02: 18-dimensional feature vector

**Check.** ⟨X⟩, ⟨Y⟩, ⟨Z⟩ on each of 6 qubits gives 18 values (Fig. 1, Fig. 3). Correct.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three Pauli expectation values on six qubits give 18 features.

### A-03: 2016 effective shots per pattern

**Check.** 18 × 28 = 504 per part; 504 × 4 = 2016 (Sec. 2.4, Fig. 2 caption). The arithmetic is right and the paper says these are pooled replica shots, not shots on one circuit. Fig. 2's boxes give a different number; that is A-04. Not stated: how the X, Y and Z bases are divided among the replicas or shots, so the shots per observable may be a third of 2016 (Q-12, Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 18 × 28 × 4 = 2016 is correct, and the pooling is described honestly.

### A-04: "2,048 effective shots" in Fig. 2

**Claim (verbatim).** "Same IBM QPU circuit 2,048 effective shots" (Fig. 2, Stage 4; also Stage 2, and Stage 1 "2,048 effective shots per circuit evaluation")

**Internal evidence.** Sec. 2.4 (p. 5) and the Fig. 2 caption give 18 × 28 × 4 = 2016 effective shots per pattern on hardware; Sec. 2.3 gives 2000 sampled measurements per observable in pre-training. Neither equals 2,048. The figure boxes contradict the text in both places.

**Literature.** Not applicable.

**Alternatives.** 2,048 = 2¹¹ may be an earlier protocol value; nothing in the paper says so.

**Standard practice.** One value per quantity throughout (P-16).

**Strongest reading.** The hardware protocol is 2016 pooled shots (text); the figure is mislabelled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, p. 5; Fig. 2 caption; Sec. 2.3, p. 5
- **Would settle it:** a corrected Fig. 2 giving the shot numbers actually used in pre-training and on hardware.
- **Summary:** Fig. 2 boxes say 2,048 shots; the text computes 2016 (hardware) and states 2000 (pre-training).

### A-05: pre-training takes about 2 hours

**Claim (verbatim).** "Executing 10 training epochs using this simulated noise environment requires approximately 2 hours on classical simulation hardware." (Sec. 2.3, p. 5)

**Internal evidence.** Table 2 gives 1 h 54 min for the battery model, consistent with "approximately 2 hours", but 9 h 09 min for the SOFC model on the same 200,000 patterns. The text does not say which model the 2-hour figure refers to, or why the SOFC model took 4.8 times longer.

**Literature.** Not applicable.

**Alternatives.** Different epoch counts, hardware or batch sizes between the two models; none is stated.

**Standard practice.** Consistent values with the conditions that produced them (P-16).

**Strongest reading.** About 2 h holds for the battery model only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, p. 9; Sec. 2.3, p. 5
- **Would settle it:** epoch count and hardware for each of the two pre-training runs.
- **Summary:** True for the battery model (1 h 54 min); the SOFC model took 9 h 09 min (Table 2).

### A-06: Pauli noise injection rates

**Check.** A description of what was done; the rates (5 × 10⁻⁴ single-qubit, 5 × 10⁻³ two-qubit) are of the order of published superconducting-device error rates (recollection, not verified here). Whether the model covers the amplitude-encoding circuit and readout, and whether it matches the hardware, is not stated; that bears on F-02, not on this description (Topic 2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The noise-injection procedure is stated clearly; its adequacy is judged under F-02.

### A-07: weight fractions from effective scale factors

**Check.** Eq. 2, w_i ∝ m_i s_i V_i M_i with M the unit-cell mass, is the Hill–Howard relation W ∝ S·Z·M·V with Z·M (formula units × formula mass) equal to the unit-cell mass [C-003]. With m_i s_i the effective scale factor, the label is the standard quantitative-phase-analysis weight fraction and sums to 1 by construction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 2, p. 5; C-003
- **Summary:** Eq. 2 is the standard Hill–Howard weight-fraction relation.

### A-08: 80:20 library split before mixing

**Check.** Splitting the single-phase libraries before forming mixtures prevents a test mixture from sharing a component pattern with a training mixture; this is the right way to hold out data here (P-7). The split proportions for the 20,000 hardware patterns (16k/2k/2k) are also given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Component-level split before mixing avoids leakage between training and test mixtures.

### A-09: experimental patterns used only for inference

**Check.** Stated three times (pp. 4, 5, 6), and the PMN statistics are taken from the hardware training subset only (Eq. 3). Nothing in the paper contradicts it. The Rietveld maps therefore act as an independent reference for the experimental data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Experimental data are kept out of all fitting, including normalisation statistics.

### A-10: pattern maximum only in the scale-factor tower

**Check.** Consistent in Sec. 2.1, Sec. 2.7 and Fig. 3. It also means the weight-fraction tower sees only the 18 circuit features, so its test results (Fig. 5) do measure what passes through the circuit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The architecture is described consistently in text and figure.

### A-11: circuits as compact non-linear feature extractors

**Claim (verbatim).** "Parametrised quantum circuits serve as compact, non-linear feature extractors, mapping normalised spectral vectors into a compressed quantum state space [5]." (Sec. 2.1, p. 2)

**Internal evidence.** The paper gives no analysis of what the circuit computes. From its description (calculation): amplitude encoding puts the unit-norm real 64-vector x̂ into the 2⁶ = 64 amplitudes; the circuit applies a fixed unitary U; each feature is ⟨x̂|U†PU|x̂⟩ = x̂ᵀ Re(U†PU) x̂. So the 18 noiseless features are fixed quadratic forms of the normalised pattern, defined by 36 angles. They are non-linear (quadratic) and "compact" (6 qubits hold 64 amplitudes), but the state itself holds the full 64-dimensional vector; the reduction to 18 numbers happens at measurement.

**Literature.** [5] was not opened in this run and is not relied on.

**Alternatives.** An 18 × (64 × 64) set of classical quadratic forms computes the noiseless features exactly, in about 18 × 64² ≈ 7 × 10⁴ multiply-adds per pattern.

**Standard practice.** Characterising the feature map and comparing it with a classical one of the same form (P-8, P-24) [C-001].

**Strongest reading.** The circuit maps each pattern to 18 quadratic features; "compressed quantum state space" describes the measurement, not the state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Fig. 1, Eq. 4; C-001
- **Would settle it:** a statement of the feature map the trained circuit realises, compared with a classical quadratic-feature baseline.
- **Summary:** The 18 noiseless features are fixed quadratic forms of the 64-bin pattern; compression happens only at measurement.

### A-12: cited support for noise-aware pre-training plus QPU fine-tuning

**Claim (verbatim).** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]." (Sec. 1, p. 2)

**Internal evidence.** References only.

**Literature.** [10] (full text read, C-004) learns Hamiltonian models of an NV-centre spin from experimental data with a Bayesian agent; it contains no QNN, pre-training or fine-tuning. [11] (full text read, C-005) mitigates readout errors by detector tomography and classical post-processing; it contains no QNN or pre-training either. Neither supports the sentence (Phase 4: ref_10, ref_11).

**Alternatives.** The statement may be true of other work; it is not shown by these references.

**Standard practice.** A cited premise should be in the cited work.

**Strongest reading.** Readout errors can be mitigated by classical post-processing [11]; nothing further.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-005
- **Would settle it:** a citation to work that actually pre-trains a QNN under simulated noise and fine-tunes on hardware observables.
- **Summary:** Refs [10] (Hamiltonian learning) and [11] (readout mitigation) do not report the scheme they are cited for.

### A-13: cited support for circuits as feature extractors with MLPs

**Claim (verbatim).** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]." (Sec. 1, p. 2)

**Internal evidence.** Reference only.

**Literature.** [9] (full text read, arXiv version, C-006) studies QNNs made of a feature map, a variational circuit and a classical post-processing of measurement outcomes (parity), comparing their effective dimension with classical networks and training one on hardware. It does not couple circuits to multi-layer perceptrons as feature extractors. The bibliographic entry is also wrong (venue, volume, pages, DOI; ref_9).

**Alternatives.** Other hybrid-pipeline papers may show this; none is cited.

**Standard practice.** As A-12.

**Strongest reading.** QNNs with classical post-processing can be expressive and trainable [9].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** a citation to a study of circuit features feeding classical MLPs.
- **Summary:** Ref [9] supports QNNs with classical post-processing, not circuits as feature extractors for MLPs.

### A-14: mean-pattern Rietveld fits, Rwp 13.6 % and 28.1 %

**Check.** Fig. 4 shows both fits with difference curves; the values are reported, not derived here. An Rwp of 28.1 % for the battery mean pattern is high for a refinement used as a reference, and the mean of a heterogeneous jelly roll is a mixture of very different voxels, so a high Rwp is unsurprising; the per-pixel refinements behind the reference maps are not characterised at all (P-28, Topic 5) [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, p. 7
- **Summary:** The fits and their Rwp values are shown; their adequacy as a reference is discussed in Topic 5.

## Group A summary

- Verdicts: 9 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-06, A-07, A-08, A-10, A-12
- Registry changes made in this phase: none
