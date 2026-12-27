# Phase 3: Group D: Accuracy against time-of-flight thermometry

C-008 is the authors' own Zenodo dataset; recomputations below use its spreadsheets.

### D-01: Agreement with TOF

**Claim (verbatim).** "All three protocols agree with time-of-flight reference thermometry, up to a small systematic bias." (Sec. IV, p. 16)

**Internal evidence.** Deposited Fig. 5: mean offset (estimate minus TOF) 14 nK unoptimised (mean relative 1.6 %), 43 nK a priori (5.6 %), 134 nK adaptive (14 %), against posterior widths of order 1 % or less. The adaptive values at TOF = 1345(8) and 1421(25) nK are 1499.9(8) and 1500.0 nK: the prior upper limit, so they are bounds and not estimates [C-008].

**Literature.** [C-001], from the same group, reports TOF shot-to-shot fluctuations of 10-15 % for that earlier experiment.

**Alternatives.** Error in the TOF reference or in Nb, drift between TOF and probe runs, probe loss in the likelihood, initial-state error. None is tested for the adaptive runs.

**Standard practice.** An interleaved reference and a blind or null comparison (P-11, P-21).

**Strongest reading.** The unoptimised protocol agrees with TOF to a few percent and the a priori protocol to about 5 %; the adaptive protocol does not agree, with a 10-20 % bias.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; paper: Fig. 4(c); C-008
- **Would settle it:** Interleave a priori and adaptive shots on the same day with TOF, with a prior extending above 1500 nK.
- **Summary:** Adaptive estimates are 14 % high on average, two sit at the prior edge.

### D-02: Parallel offset lines

**Claim (verbatim).** "all estimates of a given protocol lie on a straight line parallel to the identity ϑ̃f = TTOF" (Sec. III B, p. 10)

**Internal evidence.** The sentence adds "Within the uncertainties attributed to the TOF reference measurements". For the adaptive set, chi-square of the offsets about their mean, using TOF and probe errors, is 25 for 10 degrees of freedom (p about 0.005); for a priori 13 for 7 (p about 0.07). Two of the eleven adaptive points are the prior limit, which cannot lie on a line by measurement. Without them the adaptive chi-square is 13.7 for 8 (p about 0.09), consistent with a parallel line, and the fitted adaptive slope with all points is 1.00(5) [C-008].

**Alternatives.** Underestimated TOF uncertainties would also raise chi-square, but would not explain the clipping.

**Standard practice.** Report the fit slopes and residuals (P-9).

**Strongest reading.** The unoptimised, a priori and unclipped adaptive estimates are roughly consistent with offset lines; the two clipped points are limits and cannot test the statement. The bias stays roughly temperature independent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c); C-008
- **Would settle it:** Slope, offset and reduced chi-square per protocol with clipped points removed.
- **Summary:** Holds within scatter for measured points; the two adaptive values at 1500 nK are prior limits, not points on a line.

### D-03: Cause of the adaptive bias

**Claim (verbatim).** "This offset is likely associated with its slower experimental repetition rate due to the additional time required for the adaptive calculations." (Sec. III B, p. 10)

**Internal evidence.** The adaptive runs are slower: deposited times give about 1.6 min per measurement against about 0.3 for a priori [C-008]. No TOF at the slow rate, no slow-rate a priori run and no size estimate are given. Sec. II C says T stays constant within TOF precision and Nb is re-measured every 50 shots. The text goes on to say the bias does not reflect a limitation of the adaptive strategy.

**Alternatives.** Posterior clipped by the prior; selection of tau by the running estimate amplifying model error; a session-dependent calibration (density, initial state); probe loss.

**Standard practice.** A control that changes only the repetition rate (P-10).

**Strongest reading.** The bias may be instrumental; the cause is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III B; paper: Sec. II C; C-008
- **Would settle it:** Run the a priori protocol at the adaptive repetition rate, and analyse a TOF series taken at that rate.
- **Summary:** No measurement links repetition rate to a bias of this size.

### D-04: Bias removable by calibration

**Claim (verbatim).** "As this bias is approximately temperature independent, such a systematic offset could be easily corrected by calibration." (Sec. III B, p. 10)

**Internal evidence.** Adaptive offsets range from 79 to 201 nK, s.d. 44 nK, far above the posterior widths of about 10 nK or less [C-008]. No held-out calibration test is shown.

**Standard practice.** Calibrate on a subset and test on the rest (P-10).

**Strongest reading.** Subtracting the mean offset would reduce the error to roughly 40-50 nK.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c); C-008
- **Would settle it:** A calibration fixed on one set of runs and applied to new runs.
- **Summary:** The offsets scatter by 44 nK and have no identified cause.

### D-05: Bayesian and chi-square agree

**Claim (verbatim).** "indicate that both inference methods yield consistent final estimates in the many-measurement limit." (Sec. III B, p. 10)

**Internal evidence.** Deposited pairs (Bayesian, chi-square): 630 nK 651/588; 765 nK 756/724; 825 nK 859/763, each with quoted errors of 6-15 nK; at 975 nK and above they differ by up to 73 nK (975 nK: 1041/968) [C-008]. The paper itself notes the steeper chi-square slope (1.10).

**Strongest reading.** The two methods agree to a few percent for hot baths and differ by up to about 12 % for cold ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(a); C-008
- **Would settle it:** Quote the differences with a joint uncertainty.
- **Summary:** Below 1000 nK the two methods differ by 32 to 96 nK, more than the quoted errors.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
