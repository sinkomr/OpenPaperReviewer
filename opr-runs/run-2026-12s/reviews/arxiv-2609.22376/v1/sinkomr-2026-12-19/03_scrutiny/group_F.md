# Group F: Interpretation, stability, novelty and significance

### F-01: "Ensuring stability against hardware decoherence"

**Claim (verbatim).** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence." (Abstract; Sec. 4, p. 11)

**Internal evidence.** What was done: a depolarising/Pauli noise model with fixed rates (p1q = 5 × 10⁻⁴, p2q = 5 × 10⁻³, Sec. 2.3) in simulated pre-training; features measured once on a device; heads refitted on the 16,000 hardware-measured simulated patterns (Sec. 2.5); maps made from one hardware run per system. What is missing for a stability claim: repeated runs (different days, calibrations or devices), a noise-strength sweep, a run without noise-aware pre-training, any run-to-run spread in the maps or in Figs. 5–6, or the cross-backend result mentioned in Sec. 2.7. The noise rates are not compared with the device's reported error rates, and the state-loading circuit is not in the stated noise model (B-03). Because the heads are refitted on the hardware's own features, the stability that is observed could come from that refit alone; the paper does not separate the contribution of noise-aware pre-training from the refit.

**Literature.** The two works cited for this idea ([10], [11]) concern Hamiltonian learning from NV-centre data and readout-error mitigation by detector tomography; neither concerns pre-training with simulated noise or QNN stability (C-001, C-002; F-11).

**Alternatives.** (i) The refit absorbs a fixed systematic distortion and the pre-training noise is irrelevant; (ii) the shot noise (about 0.02 per expectation value at 2016 pooled shots, B-05) is small against the signal, so little stability is needed in this task; (iii) the dominant peaks are robust to the noise. The paper tests none of these.

**Standard practice.** Stability is shown by repetition and by variation of the noise (P-5, P-6, P-12, P-13, P-27).

**Strongest reading.** With heads refitted on QPU-measured features, the experimental maps from one run on ibm_kingston agree with Rietveld for the dominant phases (D-05). That the procedure is stable against decoherence, or that noise-aware pre-training is what makes it so, is not shown. "Ensuring" is the strongest word for a result that has no replicate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3 p. 5; Sec. 2.5 p. 6; Sec. 2.7 p. 7; Figs. 5–9; C-001; C-002
- **Would settle it:** repeat the hardware run on other days and a second device, and run the same pipeline with and without noise-aware pre-training and at several noise strengths
- **Summary:** one run per system with refitted heads agrees with Rietveld for dominant phases; no repeat, noise sweep or ablation shows stability or that the pre-training causes it

### F-02: Avoiding "real-time backend error mapping" while "maintaining stability"

**Claim (verbatim).** "combining classical simulator pre-training under stochastic Pauli noise injection with fast classical fine-tuning on QPU-derived features avoids the computational burden of real-time backend error mapping while maintaining stability against experimental noise" (Sec. 4, p. 11)

**Internal evidence.** Sec. 2.3 says the noise is generic (p. 5: "without relying on static back-end error maps"). But Sec. 2.4 says "Hardware mapping prioritises connected subgraphs with low calibrated error rates", that is, backend calibration data were used to choose the physical qubits, and about 6 h were spent compiling (p. 5). The sentence does not compare the cost with any approach that does error mapping, and "burden" is not quantified. "Maintaining stability" is F-01.

**Literature.** None opened for this.

**Alternatives.** The statement can be read narrowly as "the noise model used in training is not derived from the backend's error map", which Sec. 2.3 supports.

**Standard practice.** A claim of avoiding a cost compares costs (P-5, P-27).

**Strongest reading.** The pre-training noise model is generic rather than device-specific, and no per-run error-characterisation step is part of the pipeline (Sec. 2.3, p. 5); that narrower statement is established. Hardware qubit selection still used the device's calibration data, the cost saved is not measured, and stability is not shown (F-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3 p. 5; Sec. 2.4 p. 5; Sec. 4 p. 11
- **Would settle it:** the cost of the paper's pipeline against an error-mapped or error-mitigated pipeline on the same task
- **Summary:** the noise model is generic and no error-mapping step is run, as Sec. 2.3 says; no cost comparison is made, hardware mapping used calibrated error rates, and stability is unshown (F-01)

### F-03: "Practical utility" demonstrated by deployment

**Claim (verbatim).** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer" (Abstract)

**Internal evidence.** The deployment is established (B-08). "Utility" needs something the approach does that is useful: faster, more accurate, cheaper or newly possible. The paper's own scope statement says the approach is not superior "in speed or raw numerical accuracy" (F-09), end-to-end throughput is hours (E-03), accuracy is good for the dominant phases and weak for others (D-05), and no classical or noiseless baseline is run (C-04). The paper calls itself "a foundational demonstrator" (p. 2) and "a foundational proof-of-concept demonstration" (p. 11), which is accurate; "practical utility" in the abstract is stronger.

**Literature.** C-006: the classical network of the same group does the same task on a classical machine.

**Alternatives.** "Utility" can be read as "feasibility" or "usability as a testbed", which the results support.

**Standard practice.** A utility claim names the benefit (P-14, P-25, P-27).

**Strongest reading.** A 6-qubit circuit can be run on IBM hardware on tens of thousands of experimental patterns and, with classical heads refitted on its features, give phase maps that agree with Rietveld for the dominant phases: a feasibility demonstration.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 1 p. 2; Sec. 3; Table 2; C-006
- **Would settle it:** a stated benefit and its measurement against a classical or noiseless baseline on the same task
- **Summary:** feasibility of the hardware run is shown; no speed, accuracy or capability benefit is shown, and the paper disclaims superiority

### F-04: "An essential baseline" showing hardware "already capable" of quantitative extraction on imaging streams

**Claim (verbatim).** "this study provides an essential baseline demonstrating that contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams." (Sec. 1, p. 2)

**Internal evidence.** The data were processed offline in batches, not as a stream; "quantitative" holds for the dominant phases only (D-05); a "baseline" is a reference result to compare later methods against, but the paper contains no classical comparison at all, no noiseless simulation, and no repeat. The hardware is one vendor, two devices.

**Literature.** C-009 on the role of baselines in QML studies.

**Alternatives.** "Baseline" may mean "the first reported result"; then it should be so worded. The paper itself uses the word in that sense: it calls the study "a foundational demonstrator" (Sec. 1, p. 2) and ends by saying it "establishes a practical baseline for how variational quantum circuits handle real-world experimental data, offering an empirical foundation to test and refine QML architectures" (Sec. 4, p. 12).

**Standard practice.** A baseline reports the quantities needed for comparison, with uncertainty (P-3, P-21, P-27).

**Strongest reading.** IBM hardware can run the 6-qubit circuit on the experimental patterns of two XRD-CT slices, in batch, and the features support phase maps matching Rietveld for the dominant phases.

**Severity (Phase 7).** The narrowing this sentence needs ("quantitative" for the dominant phases only; batch, not a stream) is the one already required by D-05 and F-03, and the paper defines "baseline" itself as a first empirical result, so no conclusion beyond those two is lost. Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1 p. 2; Sec. 2.4; Sec. 3.2–3.3; Sec. 4 p. 12; C-009
- **Would settle it:** agreement statistics for all phases and baselines on the same data
- **Summary:** batch runs on two slices give dominant-phase maps matching Rietveld; there is no stream and no comparison, so "essential baseline" and "quantitative" need narrowing

### F-05: First application of quantum hardware to large-scale experimental materials data

**Claim (verbatim).** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data." (Sec. 1, p. 2)

**Internal evidence.** The paper contains no survey of prior work and cites [14] (a quantum-volume paper, C-005) in a nearby sentence. "Large-scale" is not defined (the largest set is 18,343 patterns). The claim is hedged ("to the best of our knowledge").

**Literature.** I ran several keyword searches on arXiv (titles and abstracts: quantum hardware with diffraction, spectra or experimental materials data) and found no earlier application. Absence from a handful of searches does not establish priority.

**Alternatives.** None needed.

**Standard practice.** A priority claim rests on a systematic search.

**Strongest reading.** The authors know of no earlier case. This cannot be confirmed or refuted from the paper or from the limited search I made.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 1 p. 2; C-005
- **Would settle it:** a systematic literature search for prior hardware QML on experimental materials data
- **Summary:** a hedged priority claim with no literature survey; my limited arXiv searches found no earlier case, which does not settle it

### F-06: "Robust feature extractors" on noisy hardware

**Claim (verbatim).** "Overall, these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy physical hardware can serve as robust feature extractors for complex multiphase chemical imaging data." (Sec. 3.2, p. 9)

**Internal evidence.** The sentence follows the SOFC discussion (Fig. 7). Robustness would need repeats or noise variation (F-01) and a result on the more demanding battery system, where Al and Cu are poorly reproduced (D-09). No comparison with other feature extractors.

**Literature.** C-009.

**Alternatives.** As F-01 and C-04.

**Standard practice.** P-6, P-12, P-27.

**Strongest reading.** A 6-qubit circuit on noisy hardware produced features from which the SOFC maps agree with Rietveld to about 5–12 % at the median. That is the narrower statement the data establish: a circuit on hardware can serve as the feature extractor of a working pipeline. "Robust", and "confirm" for complex multiphase data, are not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Figs. 8–9; Sec. 3.2 p. 9
- **Would settle it:** as F-01 and C-04
- **Summary:** SOFC maps from hardware features agree with Rietveld to about 5–12 % at the median; one run and no baseline cannot show robustness, and the battery maps are worse for Al and Cu

### F-07: The circuit "effectively encodes non-linear structural relationships"; a "lightweight" MLP

**Claim (verbatim).** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets." (Sec. 4, p. 11)

**Internal evidence.** There is no test of non-linearity (for example a comparison with a linear projection), no analysis of the features, and no ablation. "Lightweight": the heads have about 3.7 × 10⁴ (three phases) to 4.7 × 10⁴ (four phases) weights per tower, against 36 trainable circuit parameters (B-08), roughly a thousand times more; the heads are where almost all of the fitted capacity lies. The accuracy statements the sentence relies on are D-05 and C-01.

**Literature.** C-009.

**Alternatives.** The heads alone, given any informative 18-number input, can fit the data; the pattern maximum also enters the scale-factor tower.

**Standard practice.** An ablation (P-27, P-8).

**Strongest reading.** Features produced by a 36-parameter circuit and fitted by roughly 4 × 10⁴ classical weights give the results of Figs. 5–9. The share due to the circuit is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1 pp. 2–3; Figs. 5–9; C-009
- **Would settle it:** refit the heads on an 18-dimensional classical projection (linear and non-linear) of the same patterns
- **Summary:** no ablation or feature analysis shows the circuit encodes non-linear relationships; the heads hold about 1,000 times more fitted weights than the circuit

### F-08: "Paving the way"

**Claim (verbatim).** "paving the way for using quantum computing hardware to analyse real-world materials characterisation data" (Abstract)

**Internal evidence.** A forward-looking statement too vague to test as written. The conclusions (Sec. 4) themselves state that hardware maturation "may not guarantee provable quantum advantage" and cite barren plateaus, kernel concentration and dequantisation. What the paper does show is that the circuit can be run on real data (B-08). The statement is not tied to any criterion, so the verdict follows the rubric's rule for statements too vague to test.

**Literature.** None needed.

**Alternatives.** None needed.

**Standard practice.** None.

**Strongest reading.** The paper shows that a small circuit can be run on experimental data on current hardware.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. 4 p. 12
- **Would settle it:** a later result on a stated metric (accuracy, time or cost) where the quantum route matches or beats a classical one
- **Summary:** a vague forward-looking statement; testable only by a later result on a stated metric, and the paper's conclusions disclaim any advantage

### F-09: The paper does not claim superiority to PQ-Net or Rietveld

**Check.** The results agree: head inference is fast only after hours of other work (E-03), accuracy for several phases is below the Rietveld reference (D-05), and the paper's conclusions repeat the statement (Sec. 4, p. 11). C-006 (PQ-Net, full text) is a classical network for the same task, as described. The scope statement is borne out by the paper's own data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 2 and Figs. 5–9 are consistent with the paper's statement that it makes no claim of superiority

### F-10: "over 38,000 combined simulated calibration and experimental patterns within practical timeframes … evidence towards the utility"

**Claim (verbatim).** "By scaling this hybrid execution to process over 38,000 combined simulated calibration and experimental patterns within practical timeframes, this study provides evidence towards the utility of physical quantum processors for processing large chemical imaging datasets." (Sec. 4, p. 11)

**Internal evidence.** 38,343 is the battery total: 20,000 simulated calibration patterns (52 %) and 18,343 experimental (Sec. 2.4). The simulated patterns are not imaging data. "Practical" and "utility" are addressed in E-03 and F-03. The wording "combined" discloses the mix.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** 38,343 battery patterns (18,343 experimental) were run on a QPU in 64 minutes of QPU time, with hours of other processing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.4 p. 5; Table 2
- **Would settle it:** as E-03
- **Summary:** 38,343 counts 20,000 simulated patterns; "practical timeframes" and "utility" are not shown (E-03, F-03)

### F-11: Cited studies "show that" noise-aware pre-training with fine-tuning stabilises QNN inference

**Claim (verbatim).** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]" (Sec. 1, p. 2)

**Internal evidence.** The sentence is the literature premise for the method (F-01). Nothing in the paper supports it other than the two citations.

**Literature.** [10] (C-001, arXiv preprint full text): "we propose and demonstrate an approach to retrieving a Hamiltonian model from experiments, using unsupervised machine learning"; a search of the text finds no mention of neural networks, pre-training or fine-tuning. [11] (C-002, arXiv preprint full text): a readout-error reduction scheme "relies on performing classical postprocessing which is preceded by Quantum Detector Tomography"; no QNN, no pre-training, no fine-tuning. Neither reports the cited result. Both are real works with correct records apart from [11]'s title (printed title differs from the record). I read the arXiv versions, not the journal versions.

**Alternatives.** The claim might be supported by other literature not cited; I found none and did not look for it.

**Standard practice.** Cite the studies that show the result.

**Strongest reading.** The idea is plausible; the cited works do not show it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1 p. 2; C-001; C-002
- **Would settle it:** a citation of a study that pre-trains a QNN with simulated noise and fine-tunes it on QPU observables
- **Summary:** [10] is Hamiltonian learning from NV-centre data and [11] is readout-error mitigation; neither studies QNN pre-training or fine-tuning

### F-12: Parametrised circuits as feature extractors with classical MLPs, cited to [9]

**Claim (verbatim).** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]." (Sec. 1, p. 2)

**Internal evidence.** Only the citation. The reference as printed (Nature Machine Intelligence 3, 786, doi:10.1038/s42256-021-00367-x) does not exist: Crossref has no record for the DOI; the work by that title and authors is in Nature Computational Science 1, 403 (2021), doi:10.1038/s43588-021-00084-1 (C-003).

**Literature.** C-003 (arXiv full text): the paper defines an effective-dimension measure of expressibility and relates the Fisher information spectrum to barren plateaus; "hybrid" appears only in the reference list and there is no result on feature extraction with MLPs. The claim as a generality may be true elsewhere; this source does not show it.

**Alternatives.** None.

**Standard practice.** Cite a source for the statement.

**Strongest reading.** A background statement that the cited paper does not itself demonstrate, with a wrong DOI and venue.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1 p. 2; reference [9] p. 12; C-003
- **Would settle it:** a source showing hybrid feature-extractor pipelines, and the corrected record for [9]
- **Summary:** [9] studies expressibility and trainability, not feature extraction with MLPs, and its DOI and venue are wrong

### F-13: Quantum autoencoders for data compression, cited to [12]

**Claim (verbatim).** "Exploring how such hybrid QNN architectures can manage high-throughput data streams and execute data compression [12]" (Sec. 1, p. 2)

**Internal evidence.** The citation is to Romero et al. (C-004), whose autoencoder compresses quantum states, "where a classical compression algorithm cannot be employed". The paper uses it as background for compressing classical diffraction data. The sentence is a statement of what is worth exploring; [12] is related but not on the same data type.

**Literature.** C-004.

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** A loosely related background citation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Sec. 1 p. 2; C-004
- **Summary:** [12] compresses quantum states, not classical data streams; a loose background citation

## Group F summary

- Verdicts: 1 Supported, 7 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
- Phase 7: F-02 and F-06 re-judged from Unsupported to Partially Supported; F-04 severity lowered from Major to Minor (see `07_verification.md`, section 5)
