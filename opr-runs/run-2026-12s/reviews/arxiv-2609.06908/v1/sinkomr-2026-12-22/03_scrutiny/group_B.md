# Group B: Test set and pristine benchmark

### B-01: 130 experimental test patterns

**Check.** Fig. 2a gives 61 pristine and 69 stress patterns. Methods 8.3 says the 24 uniform-shift patterns were made by numerically shifting measured single-phase patterns (three of them unshifted copies). At most 106 are separate measurements. Mixture compositions and weighed fractions of the pristine set are not listed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods 8.3; Fig. 2a
- **Would settle it:** A table of every test pattern with composition, weighed fractions and whether measured or derived.
- **Summary:** 24 of 130 patterns are numerically derived.

### B-02: CNN-only performance

**Check.** 0.304, 0.975, 0.180 agree with Figs. 6a and S11 at 365 phases, and 2PR/(P+R) = 0.304. The per-phase-count recalls of Fig. S2 (1, 1, 1, 0.957) are hard to reconcile with a pooled 0.975 given the pattern counts, which is noted under B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a, S11
- **Summary:** Consistent with Figs. 6a and S11.

### B-03: Headline micro-F1 0.935

**Claim (verbatim).** "On a curated set of experimental patterns, GALAXI identifies the correct phases with a micro-F1 score of 0.935" (Abstract)

**Internal evidence.** Text p. 7 gives recall 0.929 and precision 0.941; Figs. 6a and S11 agree at 365 phases. Fig. S2 splits the same pristine set into one- to four-phase patterns and gives precision 0.930, 0.915, 0.931, 0.904 (read at 300 dpi, +-0.003). A pooled micro-precision is a weighted mean, P = sum(P_i n_i)/sum(n_i), with n_i the positive calls in class i, so it cannot exceed max(P_i) = 0.931. With R = 0.929 this bounds F1 at 2(0.931)(0.929)/(0.931+0.929) = 0.930. The reported 0.941 and 0.935 therefore do not follow from Fig. S2. The CNN-only recalls of Fig. S2 also need the four-phase class to hold 58 % of all true labels to pool to 0.975 (1 - 0.043 f = 0.975), more than the 14/16/17/14 pattern split suggests.

**Literature.** No outside source can check the number.

**Alternatives.** Different grouping or scoring between the two figures; a plotting error; a different run. The paper states none. A swap of the precision and recall labels (0.929 and 0.941, same F1) does not rescue it: weighting the Fig. S2 precisions by the Fig. 2a pattern counts times phase number (14, 32, 51, 56; an approximation) gives about 0.918. Separately, the score is at the level of 0.90-similarity groups (317 groups from 365 CIFs), on a curated 61-pattern set from 15 phases, inside one chemical space, and at least one test label is doubtful (B-09).

**Standard practice.** P-2: no uncertainty. A binomial estimate, treating about 150 phase calls as independent (an assumption), is sqrt(0.94 x 0.06/150) = 0.02. P-9: pristine ground truth is not tabulated.

**Strongest reading.** On the 61 pristine patterns, scored by similarity group within the 365-phase Fe-Mn-Ti-Li-P-C-O catalog, the pipeline reaches a micro-F1 of roughly 0.92-0.94.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. S2; Fig. 6a; Fig. S11; Methods 6
- **Would settle it:** Release per-pattern truth and predictions and recompute pooled and per-class scores from one file, with a bootstrap interval over patterns and the exact-CIF score.
- **Summary:** Holds approximately; Fig. S2 per-class precisions cap the pooled value near 0.930, and no uncertainty is given.

### B-04: Scores by number of phases

**Check.** Text values match Fig. S2 (0.962, 0.942, 0.941, 0.875 read from the plot). Classes hold 14-17 patterns, so one missed phase moves a class by a few hundredths. Fig. S2 and the pooled values disagree (B-03); which is wrong is not known.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2
- **Summary:** Matches Fig. S2.

### B-05: Top-10 ranking accuracy

**Check.** Fig. 3a: GALAXI about 0.67, XCA 0.39, peak search-match 0.33, the other two about 0.25 at k = 10. 41/61 = 67.2 %. The comparison inherits the limits of B-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Matches Fig. 3a.

### B-06: Baseline range at top-15

**Check.** Fig. 3a at k = 15: XCA 0.475, peak search-match 0.33, XRD-AutoAnalyzer 0.28, XQueryer 0.246. The range is about 24.6-47.5 %, not 32.8-47.5 %; p. 7 repeats it. The 82.0 % for GALAXI matches the figure. The correction widens GALAXI's lead.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** The top-15 values as a table.
- **Summary:** Two baselines lie below the stated lower bound in Fig. 3a.

### B-07: Outperforms search-match and prior deep learning

**Claim (verbatim).** "outperforming classical search-match and prior deep-learning models" (Abstract)

**Internal evidence.** Fig. 3a,b show higher top-k accuracy from small k and higher F1@15 with DARA for two to four phases. Single-phase scores are nearly equal (0.963 vs. 0.928-0.929 for three baselines). The 0.935 headline is at the native threshold; no pooled baseline score on that footing is given.

**Literature.** XRD-AutoAnalyzer gets mixtures by iterating identification and subtraction [C-001]; only its first forward pass was used. XCA outputs a distribution over phases [C-002]. XQueryer is a structure identifier [C-008], here given a fixed composition prior. These are the paper's own departures (p. 28).

The authors may reply that iterating would duplicate DARA, which searches combinations (p. 28-29). DARA sees only the 15 candidates of one forward pass, though, so a minor phase that subtraction would have exposed cannot be recovered.

**Alternatives.** The margin may come from training data (GALAXI is trained with impurity mixtures), preprocessing, or tuning on 57 experimental patterns, not from the one-vs-all design. The paper does not give baseline training data or tuning. The search-match is a custom script without residual subtraction, not a standard package.

**Standard practice.** P-11: baselines not run as designed. P-3: no shared-backbone control. P-2: no intervals on 61 patterns.

**Strongest reading.** Against these retrained and partly truncated baselines and a custom peak matcher, on 61 patterns, GALAXI candidates followed by DARA give clearly higher scores for two to four phases.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 28; Fig. 3; C-001; C-002
- **Would settle it:** Run XRD-AutoAnalyzer with its iterative branching, a standard search-match package, and baselines trained on the same mixture-containing data with equal tuning; report pooled native-threshold F1 with intervals.
- **Summary:** Comparison is against truncated or single-label baselines without matched training or tuning.

### B-08: Top-15 scores versus native scores

**Check.** Fig. 3b versus Fig. S2, one to four phases: 0.963/0.963, 0.971/0.941, 0.930/0.941, 0.797/0.875. For two phases the top-15 score is higher, not lower.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. S2
- **Would settle it:** Correct the sentence or the figure.
- **Summary:** Two-phase top-15 score exceeds the native one.

### B-09: Cause of the four-phase failure

**Claim (verbatim).** "Their diagnostic peaks were heavily obscured by other phases" (Pristine samples, p. 9)

**Internal evidence.** Fig. S8 (MnO2 + LiFePO4 + LiMn2O4 + TiO2) shows no intensity above noise at 28.7 deg, the strongest MnO2 line, where no other listed phase has a reflection. LiFePO4 lines in clear regions (17.2, 29.7, 32.2 deg and its strongest, 35.6 deg) are also absent. Peaks appear at about 35.0 and 40.6 deg, matching the MnO (s.g. 225) sticks that the figure itself includes; MnO is not in the stated mixture. The text notes the MnO2 peak is nearly undetectable but attributes it to obscuring phases.

**Literature.** None needed.

**Alternatives.** Ordinary explanations: a wrong sample label or weighing (MnO in place of MnO2), very low fractions of two components, or reduction or loss during mixing. Overlap can explain only the LiFePO4 line near 25.6 deg, which sits under anatase. Preferred orientation would hardly remove every strong line of both powders. A weak feature near 20.6 deg leaves room for a small LiFePO4 content, far below that of an equal share.

**Standard practice.** P-9: the true composition is not independently checked.

**Strongest reading.** The CNN gave near-zero probability to two phases whose reflections are essentially absent from this pattern.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S8
- **Would settle it:** Re-measure or refine the retained powder, report weighed masses, and correct the ground truth; then rescore.
- **Summary:** The missing phases are not hidden by overlap; they are absent, and unlisted MnO lines appear.

### B-10: Fe3O4 dropped by DARA

**Check.** Fig. S9: the fit without Fe3O4 follows the data; the Fe3O4 main line coincides with an Fe2O3 line (and LiFePO4 near 35.6 deg). The overlap explanation is plausible, though no fit with Fe3O4 forced in is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S9
- **Summary:** Overlap is visible in Fig. S9.

### B-11: Spurious lookalike retained

**Check.** Fig. S10 shows the retained second phase; its main line coincides with a Li2TiO3 line. That adding a component can lower fit residuals without being real is well known [C-010]. The figure legend says Li2TiO2 where text and caption say LiTiO2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S10; C-010
- **Summary:** Consistent with Fig. S10 and known refinement behaviour.

### B-12: Failures caused by the DARA modification

**Check.** The original DARA penalises calculated peaks absent from the data [C-003]; the modification exempts overlapped ones (p. 27). No run with the modification off is reported, so its role in either failure is untested; a dropped phase (Fe3O4) is not obviously explained by a weaker penalty.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 18; Methods 4; C-003
- **Would settle it:** Rerun the test set with the original scoring and compare the errors.
- **Summary:** No ablation of the modification.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05
- Registry changes made in this phase: none
