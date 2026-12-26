# Group A: Method, training and validation

### A-01: Library grows without retraining

**Check.** Follows from the design: one independent binary network per phase (Fig. 1, pp. 3-4). Adding a phase adds a network. It says nothing about accuracy at large library size (see E-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; Methods 3.3
- **Summary:** True by construction.

### A-02: Expansion without retraining (abstract)

**Claim (verbatim).** "because the phase-specific models are independent, GALAXI can expand to large reference libraries without retraining existing models" (Abstract)

**Internal evidence.** Same design fact as A-01, stated in the abstract and Discussion.

**Literature.** No outside source needed.

**Alternatives.** None: this is a property of the architecture, not a measurement.

**Standard practice.** P-6: proportionate; no experiment is required for the statement as written.

**Strongest reading.** Existing networks need no retraining when a phase is added. Retrieval quality at large size is a separate claim (E-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1; Methods 3.3
- **Summary:** True by construction of independent classifiers.

### A-03: Shared classifiers limit specialization

**Check.** Hedged motivation with no XRD comparison: no multilabel network with a shared trunk is trained on the same data (P-3). The two cited works concern image classification and could only be seen as records [C-011, C-012].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-011; C-012
- **Would settle it:** A one-vs-all versus shared multilabel comparison with identical training data, parameter budget and tuning.
- **Summary:** Motivation rests on unread image-domain citations; no XRD ablation.

### A-04: Benefit of mask-modulated attention

**Claim (verbatim).** "This demonstrates that mask-modulated attention helps the CNN focus on informative diffraction peaks rather than treating the entire angular range equally" (Note S3.5)

**Internal evidence.** Note S3.5 and Table S1.3: F1 0.770 with mask versus 0.680 without, on 57 patterns. The two models differ in two ways: the no-mask baseline was trained on 10-80 deg, the mask model on 5-105 deg with random masking.

**Literature.** None needed.

**Alternatives.** The gain may come from the broader, randomly cropped training range (an augmentation) with attention contributing little. Nothing separates the two. No seed-to-seed scatter is given, and other one-factor changes move F1 by several hundredths.

**Standard practice.** P-3: the control changes two factors at once.

**Strongest reading.** The mask model trained with random angular masking scores higher on the 57-pattern set than the model trained on 10-80 deg without it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Note S3.5; Table S1.3
- **Would settle it:** Train both architectures with the same range and masking augmentation, several seeds each.
- **Summary:** The ablation changes training range and attention together.

### A-05: Model size

**Claim (verbatim).** "Each phase-specific model is relatively lightweight, containing approximately 0.46 million trainable parameters and occupying 1.83 MB of disk space." (Public models, p. 17)

**Internal evidence.** p. 17 gives 0.46 million parameters and 1.83 MB (0.46e6 x 4 bytes = 1.84 MB, self-consistent). Methods 3.2 and Fig. S17 give 8 channels, pooling 2, 2, 1 and a fully connected layer of 8 on a 7001-point input. Count (same-padding assumed): features 8 x 1750 = 14000; dense 14000 x 8 + 8 = 112008; convolutions, batch norm, attention and output about 2200; total about 0.11 million. With a dense layer of 32 the total is about 0.45 million. In Fig. S1 the [8,8,8]/32 cell is in the 0.34-0.56 M bin and [8,8,8]/8 is below 0.33 M.

**Literature.** None needed.

**Alternatives.** The deployed models may use a 32-unit layer, or no pooling. Either way one stated description is wrong. The F1 of the [8,8,8]/8 cell in Fig. S1 (about 0.736, from the colour scale) also differs from the 0.770 baseline of Table S1.

**Standard practice.** P-7: the numbers cannot be reproduced from the stated architecture.

**Strongest reading.** The models are small (about 0.1-0.5 million parameters).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods 3.2; Fig. S17; Fig. S1
- **Would settle it:** The layer-by-layer summary of a released checkpoint.
- **Summary:** Stated architecture gives about 0.11 M parameters, not 0.46 M.

### A-06: Uniform-shift range optimum

**Check.** Table S1.1: F1 0.731, 0.733, 0.770, 0.738, 0.607 at ranges 0.05, 0.10, 0.30, 0.50, 1.00 deg. Matches the text. Single training run per point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1.1
- **Summary:** Matches Table S1.1.

### A-07: Sharp degradation on any mistuning

**Check.** Table S1.2 does not show this for several stages: SNIP window 6, 12, 36 give F1 0.769, 0.774, 0.791 against 0.770; noise sensitivity 9 and 15 give 0.773 and 0.774; gate sharpness 1 gives 0.791. Smoothing window and magnification exponent do show clear losses.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1.2
- **Would settle it:** Repeat-seed scatter for the sweeps, then restate which parameters matter.
- **Summary:** Several off-baseline settings match or beat the frozen values.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
