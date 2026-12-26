# Group F: Neural networks and generality

### F-01: Models trained only on simulation

**Check.** Described in S5 with simulation parameters; the OOD threshold of the score was, separately, calibrated on experimental images (S2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent throughout; the OOD threshold is not a network weight.

### F-02: Regime classifier accuracy 92%

**Claim (verbatim).** "184 of the 200 images (92%) are assigned the correct regime among ‘Left Dot’, ‘Right Dot’ and ‘Both Dots’." (S6, S-32)

**Internal evidence.** 184/200 = 0.92. The same 200 images were used to set the OOD threshold, which scales the score and not the class. Device and tile of origin and the labeller are not stated; images that could not be confidently labelled were omitted.

**Literature.** Not applicable.

**Alternatives.** Easy-case selection could raise the figure; the stated omission discloses it.

**Standard practice.** Independent test set with stated origin (P-12).

**Strongest reading.** 92% on 200 hand-labelled experimental images.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6; Fig. S14 caption
- **Summary:** Arithmetic agrees; selection is disclosed.

### F-03: Absent line families handled

**Claim (verbatim).** "In all 40 cases where a transition line family is absent, the model correctly predicts a single dot regime and di ≈ 1." (S6, S-32)

**Internal evidence.** The same section counts 55 images labelled 'Left Dot' or 'Right Dot'. A single-dot image has one line family absent by definition (S5), so the number of absent-family cases should be 55 unless 15 were excluded, which is not said.

**Literature.** Not applicable.

**Alternatives.** Distances may have been left unlabelled for 15 images: only 240 distances are labelled for 200 images, so distance labels evidently cover a subset.

**Standard practice.** Counts should reconcile.

**Strongest reading.** At least 40 single-dot cases were handled correctly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S6, S-32; S5, S-27
- **Would settle it:** State the labelled counts per class.
- **Summary:** 40 and 55 single-dot cases are not reconciled.

### F-04: Triple-point precision and recall

**Claim (verbatim).** "Precision and recall at a detection threshold of 0.540 are 0.980 and 0.964, respectively." (S6, S-32)

**Internal evidence.** The threshold 0.540 maximises F1 on the same 30 images (605 points) used to report the values (Fig. S15 caption). Points within one image are not independent.

**Literature.** Not applicable.

**Alternatives.** Threshold tuning on the test set biases the values upward, probably slightly given the flat operating range a high precision and recall suggests.

**Standard practice.** Threshold fixed on separate data.

**Strongest reading.** About these values on these 30 images at a threshold chosen on them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S15 caption
- **Would settle it:** Evaluate on new images at the fixed threshold.
- **Summary:** Threshold chosen on the test images.

### F-05: Methods extend to other geometries

**Claim (verbatim).** "our methods are immediately extensible, provided the measurements supplied for scoring retain the same dimensionality." (Discussion, p. 11)

**Internal evidence.** One gate geometry and one tile are shown.

**Literature.** No source.

**Alternatives.** Other geometries change line shapes and cross-capacitances beyond the training ranges of Table S4.

**Standard practice.** A second geometry.

**Strongest reading.** The optimisers accept more variables; performance elsewhere is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10-11
- **Would settle it:** A run on a different geometry.
- **Summary:** Untested generality.

### F-06: FPGA implementation feasible

**Claim (verbatim).** "the use of computationally efficient models means that ANITA could be readily implemented on field-programmable gate arrays, enabling low-latency control in the future." (Discussion, p. 11)

**Internal evidence.** Parameter counts (0.67-2.17 M) are given; no inference time, operation count, memory or FPGA mapping. The pipeline also contains Gaussian-process and swarm steps. The paper notes data acquisition dominates one stage (S2).

**Literature.** No source.

**Alternatives.** Deformable attention is not a routine FPGA primitive.

**Standard practice.** Resource estimate.

**Strongest reading.** The networks are small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S5; p. 11
- **Would settle it:** An FPGA resource and latency estimate.
- **Summary:** No resource or latency evidence.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
