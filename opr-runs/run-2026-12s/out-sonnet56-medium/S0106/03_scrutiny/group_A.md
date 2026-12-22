# Group A: Method and data

### A-01: Direct, non-iterative parameter extraction

**Claim (verbatim).** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement." (Abstract)

**Internal evidence.** Figs. 1-3 and Sec. 2 define a feed-forward circuit plus two MLP heads; Table 2 gives millisecond head inference. The released code defines the same architecture [C-004].

**Literature.** Direct regression from XRD patterns without refinement is established classically [C-005].

**Alternatives.** None relevant: this is a description of what was built.

**Standard practice.** Architecture is described well enough to follow; the experimental intensity and scale-factor normalisation is not (P-7).

**Strongest reading.** As written: a framework of this design exists and runs without iterative fitting. It says nothing about accuracy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2, Figs. 1-3; C-004
- **Summary:** Architecture and feed-forward inference are described and implemented in the released code.

### A-02: 36 trainable quantum parameters

**Check.** 6 x 3 x 2 = 36, matching Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic matches the circuit diagram.

### A-03: Experimental patterns not used as labels

**Check.** The released retraining script uses simulated samples only [C-004]. The simulation ranges were set from Rietveld fits of the mean experimental patterns (Sec. 3.1), so the experimental data inform the priors but not the labels.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, Sec. 3.1; C-004
- **Summary:** Labels come from simulation; experimental data only set the sampling ranges.

### A-04: Pure-phase libraries split before mixing

**Claim (verbatim).** "The pure-phase libraries were randomly divided 80:20 before mixture construction so that patterns used to generate held-out mixtures were not reused in the training pool." (Sec. 2.2)

**Internal evidence.** Stated once. Sec. 2.5 gives a 16,000/2,000/2,000 split of the calibration set.

**Literature.** The released generate_dataset() draws every mixture from the whole single-phase library and assigns train, validation and test by a permutation of the finished mixtures (0.8/0.1/0.1) [C-004]. No partition of library rows is made there. Also, 02_prepare_qpu_inputs.py takes the simulated hardware calibration rows from split 0, the split that the pre-training script trains on, and 03_retrain_hardware_heads.py divides them by position into 80/10/10 [C-004]. In the released pipeline the hardware test rows were therefore seen in pre-training, although they are excluded from head fitting.

**Alternatives.** The library may have been divided outside the released functions, or the paper's runs may have used a version of the code that differs from the release; the release also differs in backend and shot settings (F-07).

**Standard practice.** A held-out test at source-pattern level is the protocol the paper itself states (P-14).

**Strongest reading.** The test mixtures are distinct mixtures; in the released code their constituent single-phase patterns are not held out. With continuously sampled lattice parameters the numerical effect on R2 is probably small, but it was not measured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; C-004
- **Would settle it:** The code version and split indices used for Figs. 5 and 6.
- **Summary:** Released code splits finished mixtures, not the single-phase libraries.

### A-05: Rietveld reference fits

**Check.** Fig. 4 shows calculated curves following the main peaks, with visible residuals and an unindexed feature near 2.36 degrees in the battery pattern. Rwp alone does not establish model quality [C-007]; no uncertainty is given for Rietveld-derived values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-007
- **Summary:** The quoted fits are shown; their adequacy as ground truth is not quantified.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
