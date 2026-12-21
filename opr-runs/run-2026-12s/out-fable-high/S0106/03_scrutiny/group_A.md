# Group A: Architecture and training design

Passages re-read for this group: Sec. 2.1 (pp. 2–3), Sec. 2.3–2.5 (pp. 5–6), Sec. 2.7 (pp. 6–7), Figs. 1–3 and their captions, and the Introduction (p. 2).

### A-01: 36 trainable circuit parameters

**Check.** 6 × 3 × 2 = 36, and Fig. 1 draws 36 rotation gates and 12 CX gates in two rings. Fig. 1 does not draw the amplitude-encoding circuit that precedes these gates (P-23); that omission is taken up in `05_methods.md`, Topic 2, and does not change the count.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Fig. 1
- **Summary:** The count follows from the stated design and matches the circuit drawn in Fig. 1.

### A-02: 18 Pauli-expectation features

**Check.** Text, Fig. 1 and Fig. 3 agree: three single-qubit Pauli expectation values on each of six qubits give 18 features. The paper does not say how the three non-commuting measurement settings are scheduled over the replicas and shots (P-23); that affects the statistical error of each feature (A-03), not the dimension stated here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1; Figs. 1 and 3
- **Summary:** The feature vector is described consistently in the text and in Figs. 1 and 3.

### A-03: 2016 effective shots per pattern

**Claim (verbatim).** "Pooling the 18 replicas therefore provides 504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)." (Sec. 2.4, p. 5)

**Internal evidence.** The arithmetic is right: 18 × 28 = 504 and 504 × 4 = 2016. The same number appears in the Fig. 2 caption and in Sec. 2.7. The Fig. 2 graphic, however, prints "2,048 effective shots" in three boxes (pre-training, the IBM processor, and experimental inference), and Sec. 2.3 gives "2000 sampled measurements per observable" for pre-training. Three values (2000, 2016, 2,048) are therefore given for what the text treats as matched shot budgets (P-15). The paper itself cautions that the 2016 are pooled over replicas on different physical qubits and are not shots on one circuit instance.

**Literature.** Not applicable.

**Alternatives.** The 2,048 in the graphic may be a nominal setting; nothing in the paper says which figure describes the runs.

**Standard practice.** A hardware study normally states the shots behind each estimated observable (P-23). ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ on one qubit need three measurement settings, and the paper does not say whether each replica is measured in all three or whether the 18 replicas are divided among them. In the first case each expectation value rests on 2016 records, with a standard error of at most 1/√2016 = 0.022; in the second, on 672 records and 1/√672 = 0.039.

**Strongest reading.** With the settings given in the text, 2016 pooled measurement records are taken per pattern; how many of them inform each feature is not determined by the paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4; Fig. 2 graphic against its caption; Sec. 2.3
- **Would settle it:** A statement of the measurement settings per replica, and a corrected Fig. 2 or text so that one shot count is given.
- **Summary:** 18 × 28 × 4 = 2016 is correct, but the Fig. 2 graphic prints 2,048 and the shots per observable are not stated.

### A-04: Cited basis for the pre-train and fine-tune strategy

**Claim (verbatim).** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (Introduction, p. 2)

**Internal evidence.** The sentence rests only on the two references.

**Literature.** Both were opened in full (`04_references/ref_10.md`, `ref_11.md`). [10] [C-002] is about learning Hamiltonian models of a quantum system from experiments, demonstrated on a nitrogen-vacancy electron spin. [11] [C-003] is about correcting read-out errors by classical post-processing after detector tomography. Neither contains a quantum neural network, simulator pre-training with injected noise, or fine-tuning of a classical head on processor-derived features; a text search of both for "pre-train", "fine-tun", "neural network" and "QNN" found nothing relevant. The title of [11] is also given wrongly in the reference list.

**Alternatives.** The sentence may have been meant for other references; none of the other 29 entries has a title that fits it.

**Standard practice.** A citation offered as showing a result should contain that result.

**Strongest reading.** The strategy is plausible and is tried in this paper; the cited works do not show that it stabilises QNN inference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** References that actually report noise-aware pre-training with head fine-tuning on hardware features, or removal of "recent studies show".
- **Summary:** Refs [10] and [11], read in full, concern Hamiltonian learning and read-out error mitigation; neither shows what the sentence says.

### A-05: Cited basis for circuits as feature extractors with MLPs

**Claim (verbatim).** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]." (Introduction, p. 2)

**Internal evidence.** The sentence rests on [9] alone.

**Literature.** [9] was opened in full as its arXiv version [C-001] (`04_references/ref_09.md`). It defines an effective dimension from the Fisher information, proves a generalisation bound, and reports that certain quantum neural networks reach a higher effective dimension and train faster than comparable classical networks, checked on hardware. It does not couple a circuit to a classical multi-layer perceptron or study circuits as feature extractors in a hybrid pipeline. The reference is also cited to the wrong journal, volume, pages and DOI (Phase 1).

**Alternatives.** None.

**Standard practice.** As for A-04.

**Strongest reading.** [9] supports the narrower statement that some quantum neural networks have favourable capacity and trainability measures.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A reference that reports a circuit used as a feature extractor ahead of an MLP, and the corrected record for [9].
- **Summary:** Ref [9], read in full, is about effective dimension and trainability, not circuits coupled to MLPs; its record is also miscited.

### A-06: Experimental patterns kept out of training

**Check.** Sec. 2.2, 2.4 and 2.5 and Fig. 2 all say the same thing: labels exist only for simulated patterns, the heads are fitted on hardware features of simulated patterns, and experimental patterns are used for inference only (P-7). Nothing in the paper conflicts with this. One qualification belongs with the reader: the synthetic libraries are centred on parameters refined from each dataset's own mean pattern (Sec. 3.1), so the training distribution is tuned to the experiment, which is normal for this kind of surrogate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.2, 2.4, 2.5; Fig. 2
- **Summary:** The separation of labelled synthetic data from experimental inference data is stated consistently throughout.

### A-07: Stored statistics allow quick transfer between processors

**Claim (verbatim).** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining." (Sec. 2.5, p. 6)

**Internal evidence.** No transfer result is shown. Sec. 2.7 says the SOFC calibration corpus ran on ibm_boston while "the SOFC cross-backend calibration subset and experimental XRD-CT inference" ran on ibm_kingston, which implies a transfer was made, but the size of that subset, what was refitted, how long it took and how accuracy changed are not given. The same section of the paper says the PMN statistics are "calculated once from only the hardware-derived simulated training subset" and "used without modification", which is the opposite of adapting them.

**Literature.** None cited.

**Alternatives.** The SOFC maps of Fig. 7 could have come from heads refitted on a small ibm_kingston subset, from heads fitted on ibm_boston features and applied unchanged, or from a pooled fit; the paper does not say (C-04).

**Standard practice.** A claim about transfer needs a before-and-after comparison on the second device (P-6), ideally more than once (P-19).

**Strongest reading.** Head retraining is fast (Table 2: 9.45 s to 2 min 24 s), so recalibrating heads on a new device is cheap in classical time; that the stored statistics make transfer work is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5; Sec. 2.7; Table 2
- **Would settle it:** Test-set metrics on ibm_kingston before and after recalibration, with the size of the cross-backend subset.
- **Summary:** No transfer experiment is reported; the cross-backend subset is mentioned once without size, procedure or results.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02 (F-01); A-03 (C-01); A-04 (F-02)
- Registry changes made in this phase: none
