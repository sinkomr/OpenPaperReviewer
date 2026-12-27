# Group B: Model, noise model and hardware execution

### B-01: Six qubits, 36 trainable parameters

**Check.** Fig. 1 shows 6 qubits, two repetitions, three rotations (Rx, Ry, Rz) per qubit per repetition. 6 × 3 × 2 = 36, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 gives 6 qubits × 3 rotations × 2 repetitions, which is 36

### B-02: Pattern maximum goes to the scale-factor tower only

**Check.** Stated on p. 3 and again on p. 6; Fig. 3 draws it the same way. The consequence is that scale-factor predictions receive a classical, directly intensity-related input in addition to the 18 quantum features. That matters for how C-03, C-05 and D-07 are read, not for this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** pp. 3 and 6 and Fig. 3 agree that the maximum is classical input to the scale-factor tower only

### B-03: Amplitude encoding of the 64-bin pattern

**Claim (verbatim).** "the resulting unit-norm vector was amplitude-encoded into the six-qubit circuit." (Sec. 2.7, p. 6)

**Internal evidence.** The statement is repeated in the Fig. 3 caption. Fig. 1 draws only the variational layers and the measurement; no state-preparation block appears. Sec. 2.3 injects noise "following each single-qubit gate" and for "two-qubit CX operations", and does not say whether the loader is included. The gate count of the loader is not given.

**Literature.** Loading an arbitrary n-qubit state takes a number of CNOT gates that grows as 2^n; Plesch and Brukner reduce the leading term to (23/24)·2^n (C-010, full text: it "reduces the total number of C-NOT gates from 2^n to (23/24) 2^n in the leading order for even number of qubits"). For n = 6 that is about 61 CNOT gates at leading order (calculation: (23/24) × 64 = 61.3). For comparison the variational part has 2 × 6 = 12 CX gates. This count is for a general state; a non-negative real vector needs fewer, but I have not opened a source for how many, so that is unverified recollection.

**Alternatives.** (i) The loader is a cheap special circuit and the noise model includes it; (ii) the loader is compiled by the transpiler (a standard initialise instruction) and its noise on hardware is larger than in the simulator. The paper does not say which. With the paper's own p2q = 5 × 10⁻³ a 61-gate loader would carry an expected 0.3 CX errors per circuit against 0.06 for the ring (calculation: 61 × 5 × 10⁻³ = 0.31; 12 × 5 × 10⁻³ = 0.06), so its treatment decides how much of the hardware signal is noise.

**Standard practice.** The cost and noise of data loading is the first thing to state for an amplitude-encoded model (P-28). It is not stated. Code not opened.

**Strongest reading.** A 64-amplitude vector was loaded into 6 qubits by a procedure the paper does not describe.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1; Sec. 2.3 p. 5; Sec. 2.7 p. 6; C-010
- **Would settle it:** the transpiled circuit (gate counts, depth) and the noise model used in pre-training
- **Summary:** no loader circuit, gate count or noise treatment is given for the amplitude encoding

### B-04: Noise injected during pre-training

**Check.** Sec. 2.3 describes Pauli errors after single-qubit gates (5 × 10⁻⁴), depolarising errors after CX (5 × 10⁻³), resampled each forward pass, with 2000 shots. It is a description of the simulation and nothing in the paper contradicts it. How close it is to the device is a separate question (F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sec. 2.3 describes the injected noise; as a description of what was simulated it stands

### B-05: Effective shots

**Claim (verbatim).** "Pooling the 18 replicas therefore provides 504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)." (Sec. 2.4, p. 5)

**Internal evidence.** The arithmetic is right: 18 × 28 = 504 and 504 × 4 = 2016. Three things are not consistent or not stated. (1) Fig. 2 prints "2,048 effective shots" in three boxes, and Sec. 2.3 uses 2000 shots per observable in simulation. (2) Measuring ⟨X⟩, ⟨Y⟩ and ⟨Z⟩ of the same qubit needs three measurement settings; the paper does not say whether each setting got 2016 pooled shots or whether they share them (if shared, 2016/3 = 672 per setting, a calculation). (3) The shot-noise standard deviation of one Pauli expectation value is at most 1/√N: 0.022 for N = 2016 and 0.039 for N = 672. The heads were retrained on the hardware features, so a modest mismatch with the simulator is absorbed; no uncertainty on the features is reported.

**Literature.** None needed.

**Alternatives.** The "2,048" in Fig. 2 may be a leftover label from an earlier design; no alternative changes the arithmetic of the sentence.

**Standard practice.** State shots per basis and the value used in every stage (P-5, P-16, P-17).

**Strongest reading.** 2016 pooled samples (18 × 28 × 4) were used per pattern on the hardware; how they divide between measurement bases is not stated and Fig. 2 gives 2,048.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.4 p. 5; Sec. 2.3 p. 5; Fig. 2
- **Would settle it:** shots per measurement basis and the shot value used for each stage
- **Summary:** 18 × 28 × 4 = 2016 holds, but Fig. 2 says 2,048 and the split between bases is not given

### B-06: Saved statistics allow quick transfer to another device

**Claim (verbatim).** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining." (Sec. 2.5, p. 6)

**Internal evidence.** No transfer result is shown. Sec. 2.7 says ibm_kingston "was used for the SOFC cross-backend calibration subset", with no size and no result. Sec. 2.5 describes freezing the circuit and fitting new PMN statistics and heads, which is a retraining on the new device's features (16,000 patterns of QPU time), not an adaptation by saved statistics alone.

**Literature.** None opened.

**Alternatives.** The statement may describe an intended use; it is written as a property.

**Standard practice.** A transfer claim needs a result on a second device or after recalibration, with the amount of data needed (P-6, P-13).

**Strongest reading.** The pipeline can be re-run on another device by repeating the feature acquisition and the head fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.5 p. 6; Sec. 2.7 p. 7
- **Would settle it:** the cross-backend result: the same maps from a second device, with the data used to adapt
- **Summary:** no transfer or recalibration result is shown; the cross-backend subset is mentioned but not reported

### B-07: Extraction of quantitative parameters from 1D patterns without iterative refinement

**Check.** At inference each pattern goes through one pass: QPU features and a feed-forward head (Sec. 2.1, 2.5, Table 2 steps 2 and 4); no per-pattern refinement loop. The model outputs weight fractions and scale factors (Figs. 5–9). The accuracy that "quantitative" requires is judged in C-01, D-05. The cited classical network [15] has the same property (C-006). The abstract says "designed to", a statement of design, which the paper's Sec. 2 supports. The training itself is iterative; the sentence is about use.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, 2.5; Figs. 5–9
- **Summary:** one forward pass per pattern, with no per-pattern refinement; the accuracy of the numbers is judged in D-05

### B-08: Deployment on an IBM quantum computer

**Check.** Sec. 2.4 and 2.7 name two IBM processors (ibm_boston, ibm_kingston), the shot protocol and Qiskit Runtime; Table 2 gives QPU times (47 min 13 s and 64 min). What runs on the QPU is the 6-qubit circuit (36 parameters); the classical heads, about 3.7 × 10⁴ weights for three phases and 4.7 × 10⁴ for four (calculation from the layer sizes on pp. 2–3: shared layers 18·64 + 64 + 64·64 + 64 = 5,376, each phase branch 4,160 + 4,160 + 2,080 + 33 = 10,433), run on a classical computer. The abstract's wording "deploying the trained network onto an IBM quantum computer" compresses this; the body states the split clearly (Sec. 2.1 and 2.5, Figs. 2 and 3), so the abstract is a loose summary of what the body describes plainly. The experimental data were processed by the circuit as described.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, 2.7, Table 2
- **Summary:** the 6-qubit circuit ran on two IBM processors for 38,343 battery and 27,879 SOFC patterns; the heads run classically, as the body says

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05, B-08
- Registry changes made in this phase: none
