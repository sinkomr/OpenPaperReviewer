# Phase 3: Group B, Cross-method validation and sensitivity

### B-01: Pipelines agree on a global characterization

**Claim (verbatim).** "both pipelines converge on a consistent global characterization of the defect landscape" (Abstract, p. 1)

**Internal evidence.** Group mean counts agree (38.7 vs 40.8; 37.9 vs 40.1; Fig. 3) and both sets of histograms have similar shapes. Per qubit agreement, which Sec. I calls 'robust per-qubit count agreement', is not shown: no 1D-versus-2D count plot or correlation is given. The 2D-CV histograms contain 893 candidates (Figs. 10, 11) against about 2100 implied by the Fig. 3 means (28 x 40.8 + 24 x 40.1), while 1D keeps 1994 of about 1993; so most 2D-CV candidates get no accepted loss value, and the two 'landscapes' do not have matching numbers once a fit is required.

**Literature.** No outside source is involved.

**Alternatives.** Similar counts can arise from two thresholding rules tuned to give tens of hits per 700 MHz (A-04, A-05), and similar loss distributions from the shared fit (B-03).

**Standard practice.** Agreement of independent methods needs independent quantification and a candidate-by-candidate comparison, including unmatched ones (P-11).

**Strongest reading.** The two rules return similar mean numbers of candidates per qubit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3, 10, 11; Sec. III D
- **Would settle it:** Report per-qubit 1D and 2D counts against each other, and the matched, 1D-only and 2D-only totals.
- **Summary:** Mean counts agree; loss agreement is not independent and unmatched candidates are not reported.

### B-02: Correlation value for matched pairs

**Claim (verbatim).** "For consensus defects (n = 597 matched pairs within δf = 25 MHz), both independent pipelines exhibit near-unity correlation (r = 0.88)" (Sec. V, p. 8; Fig. 2)

**Internal evidence.** Fig. 2 shows the pairs and prints r = 0.88 on log values; the quoted number is consistent with the figure. No uncertainty is given and the per-pair values are not available to recompute it. 'Independent' and what the number means are judged in B-03.

**Literature.** None.

**Alternatives.** See B-03.

**Standard practice.** Value reported without interval (P-21).

**Strongest reading.** A Pearson r of 0.88 between the log loss values of 597 pairs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** The quoted r and n match the figure.

### B-03: Cross-validation establishes consistency of loss strengths

**Claim (verbatim).** "cross-validating 2d-cv against standard 1d-drf establishes both rigorous quantitative consistency and physical complementarity across distinct loss regimes" (Sec. V, p. 8; also Sec. VI and Sec. I)

**Internal evidence.** Sec. III D states that for both pipelines the same Lorentzian is fitted to the identical 1D-derived spectrum, with identical bounds and windows. A 2D-CV candidate only supplies a starting frequency. When it and a 1D candidate lead the optimiser to the same line, the two I values are one fit, not two measurements; Fig. 2 accordingly has many markers on the 1:1 line. Off-line points differ by up to about three decades. Matching is weak evidence: with a 25 MHz tolerance and about 40 candidates per 700 MHz, a randomly placed frequency has a partner with probability about 0.94 (0.71 with 17 candidates; uniform frequencies assumed). The paper gives about a MHz for the width of a chevron (Sec. III B 1). What does hold without the shared fit is that mean candidate counts agree (38.7 and 40.8; 37.9 and 40.1; Fig. 3).

**Literature.** No outside source is needed.

**Alternatives.** r = 0.88 can be expected from shared data and fit, and matched pairs by chance; the paper excludes neither with a shuffled-frequency control or separate quantification.

**Standard practice.** A validation needs independent estimates or known ground truth, and a chance-coincidence baseline (P-9, P-11).

**Strongest reading.** The two pipelines return similar mean numbers of candidates, and fits started at nearby candidates on the common spectrum often return the same line. Independent consistency of loss strengths, and complementarity in sensitivity (B-04), are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III D, p. 5; Sec. III C, Eq. 15; Figs. 2, 3
- **Would settle it:** Validate both pipelines on synthetic maps with known defects, and compare real-data matches with those from frequency-shuffled candidate lists.
- **Summary:** Mean counts agree; loss strengths share data and fit, and 25 MHz matching happens largely by chance.

### B-04: 2D-CV is more sensitive to weak coherent defects

**Claim (verbatim).** "demonstrating the enhanced sensitivity of 2D computer vision to coherent, low-dissipation defect structures" (Sec. VI, p. 8; also Abstract, Sec. V, Appendix E)

**Internal evidence.** The support is that detections by 2D-CV have longer median T1 (78/83 us) than 1D-DRF detections (63/71 us), and that the ratio to background peaks near 0.85-0.95. Fig. 9 shows all detections of each method, not the 2D-CV-exclusive subset that Secs. III C and V describe, and the 1D curves also put many detections near 0.8-0.95 (peaking near 0.81-0.85, against 0.94-0.98 for 2D). No exclusive detection is shown individually to be a defect, no coherent oscillation is demonstrated, and there is no injected-defect recovery test, although synthetic map generators are said to exist.

**Literature.** No outside source establishes it.

**Alternatives.** Candidates whose T1 is close to background are exactly what false positives look like. By construction 2D-CV accepts columns near the average occupancy (A-04), which predicts a higher median T1 without any greater sensitivity.

**Standard practice.** Sensitivity is established by recovery and false-positive rates against ground truth (P-25).

**Strongest reading.** 2D-CV candidates include more frequencies where the fitted T1 is close to background.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 9; Secs. III B, III C; Appendix E
- **Would settle it:** Injection-recovery curves against coupling strength, and a strain or electric-field test of a sample of 2D-only candidates.
- **Summary:** Longer T1 at detections does not distinguish weak defects from false positives.

### B-05: Median lifetimes at detections

**Claim (verbatim).** "As a consequence, 2d-cv successfully captures weakly dissipative fluctuators and coherent avoided crossings whose lifetimes remain close to the background baseline (T1TLS /T1bg ≈ 0.85–0.95), yielding higher median peak lifetimes (78 µs untrimmed, 83 µs trimmed)" (Appendix E, pp. 11-12)

**Internal evidence.** The medians 78 and 83 us, against 63 and 71 us for 1D-DRF, agree between text, caption and Fig. 9. The attribution of these to real weak fluctuators is judged in B-04; this block concerns the stated medians.

**Literature.** None.

**Alternatives.** See B-04.

**Standard practice.** Medians without intervals.

**Strongest reading.** The medians are higher for 2D-CV detections than for 1D-DRF detections.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Would settle it:** Restrict the statement to the medians.
- **Summary:** The medians are shown; the capture of real weak fluctuators is not.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
