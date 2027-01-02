# Group E

### E-01: Mean diagonal of effective readout map

**Claim (verbatim).** "the mean diagonal probability increased from 53.3% for peak-amplitude thresholding to 80.6% for the NN readout, an increase of approximately 27.2 percentage points." (Introduction; Conclusion)

**Internal evidence.** Reviewer refit of Eq. (28) with non-negative, column-normalised T, on Π digitised from Fig. 4 (extended beyond n = 15), gives at η = 0.90: 0.535 (LP th), 0.810 (NN), 0.730 (SP), matching the paper. Over η = 0.85, 0.875, 0.90, 0.925, 0.95: LP th 0.585, 0.560, 0.535, 0.509, 0.485; NN 0.680, 0.754, 0.810, 0.844, 0.848. The gain runs from 10 to 36 points. NN at c = 6 runs from 0.33 to 0.81. The bootstrap intervals in Fig. 5(d) do not include this. Moreover, the NN F_m values of Fig. A5 (0.58 at m = 3, 0.48 at m = 4) exceed the largest value any readout placed after C(28, 0.90) can give (0.525, 0.405), so that reference cannot reproduce the measured (LP,NN) POVM with any T.

**Literature.** η = 0.90 is called manufacturer-provided; the device paper cited reports a maximum of 88 % [C-001], for a unit not identified with this one.

**Alternatives.** Higher efficiency, pixel re-firing, afterpulsing or calibration error would all change T_eff. The paper says deviations may be absorbed into T_eff, but only when discussing NN against SP.

**Standard practice.** P-2, P-5, P-12: a measured efficiency or a sensitivity analysis, and the residual of Eq. (28), are needed for numbers quoted to 0.1 points.

**Authors’ best reply.** The maps are stated to be relative to C_ref (Fig. 5, Sec. III.C), and Sec. III.C says deviations may be absorbed into T_eff. That caveat is raised for LP NN against SP, not for the 53.3 % to 80.6 % gain, which the Conclusion repeats without it.

**Strongest reading.** Relative to a fixed η = 0.90 reference, the NN map is more diagonal than the threshold map. The gain is positive over η = 0.85–0.95 but its size is not determined to better than roughly 10–36 points.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.C, Figs. 4, 5(d), A5
- **Would settle it:** Measure η for this detector and the calibration together; report T_eff over its uncertainty, with the fit residual.
- **Summary:** Values depend strongly on an unmeasured reference efficiency.

### E-02: NN diagonals above short-pulse thresholding

**Check.** True at η = 0.90. In the reviewer refit the order reverses at lower η: at 0.875, c = 6 is 0.48 (NN) against 0.64 (SP); at 0.85 the means are 0.68 against 0.87. The paper notes that physical-response differences may contribute.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C
- **Would settle it:** Same comparison with a measured efficiency for each configuration.
- **Summary:** Holds only for the chosen reference; the paper partly caveats it.

### E-03: Values at c = 6

**Check.** Read values agree with the text. NN exceeds LP th at all η tested, but T_66(NN) ranges from 0.33 to 0.81 over η = 0.85–0.95, far beyond the plotted interval.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d)
- **Would settle it:** Include reference uncertainty in the interval.
- **Summary:** Ordering holds; the value is reference-dependent.

### E-04: Differences are not intrinsic efficiency changes

**Check.** Correct: T_eff is defined relative to one fixed C, so its values cannot be read as efficiencies.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none (when Supported)
- **Confidence:** High
- **Summary:** Follows from the definition.

### E-05: Fit quality assessed

**Check.** No residual, figure or number is reported anywhere. The reviewer refit leaves a relative Frobenius residual of 7–14 % at η = 0.90, which is not negligible.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C
- **Would settle it:** Report the residual for each configuration.
- **Summary:** The assessment is announced and never reported.

### E-06: Recovery and afterpulsing raise outcomes

**Check.** Plausible: [27] reports fast recovery [C-001], and the text says "may". No measurement separates these from network over-reading of real waveforms, which is not discussed; (LP,th), from the same waveforms, does not exceed the model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C; C-001
- **Would settle it:** Vary pulse duration around the recovery time; measure afterpulse probability; test the network on data with known clicks.
- **Summary:** Hypothesis untested; a readout-bias explanation is omitted.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
