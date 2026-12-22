# Group A: Data, labels and reference analysis

### A-01: library split before mixing

**Claim (verbatim).** "The pure-phase libraries were randomly divided 80:20 before mixture construction so that patterns used to generate held-out mixtures were not reused in the training pool." (Sec. 2.2, p. 5)

**Internal evidence.** Stated once, with no numbers. The Fig. 2 caption also calls the 20,000 calibration patterns "A separate calibration set".

**Literature.** The released code does something else [C-001]. `sample_mixture` in `data.py` draws rows from the full valid library for every mixture, and `generate_dataset` then splits the finished mixtures 80:10:10. `02_prepare_qpu_inputs.py` takes the 20,000 hardware patterns from split 0, the pre-training training split, so the 2,000 "independent" test patterns would have been seen in pre-training. The code was committed five weeks after v1 and may not be the version that was run.

**Alternatives.** The published run may have used an earlier script with the split described. Nothing public shows it.

**Standard practice.** A test set should share neither mixtures nor source patterns with training (P-22).

**Strongest reading.** The 2,000 test patterns were left out of head retraining. That they are new to the frozen circuit, or built from unseen library rows, is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2, p. 5; Fig. 2 caption, p. 3; C-001
- **Would settle it:** The script and row indices that produced the reported 20,000 patterns.
- **Summary:** The released code samples every mixture from the whole library and draws the calibration patterns from the pre-training split.

### A-02: quality of the baseline fits

**Check.** The fits are shown and the larger Rwp for the battery fits the misfit seen at the 2.05 and 4.64 degree peaks. Computed positions at 73.3 keV (LCO 003 at 2.05, graphite 002 at 2.89, Al 111 at 4.14, Cu 111 at 4.64 degrees) match the ticks. Rwp cannot be recomputed from the figure. What the fit quality means for the reference maps is taken up in D-01 and Topic 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fits are shown and peak positions check out; Rwp itself cannot be recomputed from the figure.

### A-03: experimental data kept out of training

**Check.** Stated consistently on pp. 4, 5 and 6, and the released head-retraining script reads only simulated labels [C-001]. This concerns training. Whether the Rietveld result enters the published maps afterwards is a separate matter (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent throughout the text and with the released retraining script.

### A-04: weight-fraction labels

**Claim (verbatim).** "Weight-fraction labels were calculated from the effective scale factor rather than directly from the mixture coefficient" (Sec. 2.2, Eq. 2, p. 5)

**Internal evidence.** Eq. 2 is the standard s V M relation. Checking the cell masses in the released configuration against cell volumes from Table 1 gives sensible densities for six phases (LCO 5.0, Al 2.7, Cu 8.9, LSM 6.6, YSZ 6.1, NiO 6.8 g/cm3). Graphite does not: 96.086 u in a cell of 2.455^2 x 6.715 x sin 120 = 35.05 A^3 gives 96.086 x 1.6605 / 35.05 = 4.55 g/cm3, twice the density for the four-atom cell (2.28 g/cm3) [C-001].

**Literature.** None needed: the density follows from the cell.

**Alternatives.** The structure file may list eight carbon sites for this cell, in which case the refined scale factor would absorb part of the difference. The released files do not show it.

**Standard practice.** Mass and volume in Eq. 2 must describe the same cell (P-17).

**Strongest reading.** The relation used is right. For graphite, the mass in the released configuration is twice that of the cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, p. 5; C-001
- **Would settle it:** The graphite structure file and the mass used for both the labels and the Rietveld maps.
- **Summary:** Eq. 2 is standard, but the graphite cell mass in the released configuration implies twice the real density.

### A-05: no iterative refinement

**Check.** The architecture maps a 64-bin pattern to weight fractions and scale factors in one pass (Figs. 2 and 3), and the released model code does the same [C-001]. Refinement is still used once per system to set the synthetic ranges (p. 7).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The described and released model is a single-pass regression from pattern to parameters.

### A-06: number of trainable circuit parameters

**Check.** 6 qubits x 3 rotations x 2 repetitions = 36, as drawn in Fig. 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 6 x 3 x 2 = 36, as drawn.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
