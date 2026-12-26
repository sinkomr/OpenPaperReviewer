# Group A: dataset and surrogate model

### A-01: dataset counts

**Check.** Fig. 2A, D and G give 228 + 43 = 271 and 191 + 29 = 220; the bars of D (228), E (145), F (37), G (191), H (123) and I (25) sum as printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The counts are consistent across the Fig. 2 panels.

### A-02: coverage of five-element records

**Check.** The Fig. 2C column for five non-Na elements sums to 5 + 14 + 4 = 23; every AI-selected row of Table 1 has six or more non-Na elements with non-zero fractions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2C and Table 1 agree.

### A-03: CPP inputs raise cross-validated R2

**Claim (verbatim).** "Including processing and protocol descriptors increased the mean cross-validation R2 of LaSAN from 0.49 to 0.87 for discharge capacity and from 0.67 to 0.88 for cycle retention." (p. 7, Fig. 3A)

**Internal evidence.** Fig. 3A shows the retention pair (0.67 and 0.88). The capacity pair is only in figs. S2–S3, not supplied. The quoted gain for capacity, 0.87 − 0.49 = 0.38, is arithmetically right; for retention it is 0.21. Error bars on R2 are not defined.

**Literature.** Folds drawn record by record let records from one study, or one composition under several settings, fall on both sides of a split [C-002]. Fig. 2A shows 86 capacity and 43 retention records of compositions reported under more than one setting.

**Alternatives.** Processing and protocol values can identify the source study, so part of the gain may be recognition of the study rather than of the effect of processing. Nothing in the paper excludes this: no grouped or time-split comparison of the two input sets is given (P-25).

**Standard practice.** Grouped cross-validation by publication would settle it; it is needed for the size of the gain.

**Strongest reading.** Under record-wise 10-fold cross-validation, adding processing and protocol inputs raises retention R2 from 0.67 to 0.88.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A; paper: Fig. 2A; C-002
- **Would settle it:** cross-validation with folds grouped by source publication, for both input sets and both targets.
- **Summary:** Retention gain is shown under record-wise folds; capacity gain is in missing material and leakage is not excluded.

### A-04: LaSAN beats all baselines

**Claim (verbatim).** In the registry. (p. 8, Fig. 3A)

**Internal evidence.** Fig. 3A: LaSAN 0.88, next best CNN 0.73, then GPR 0.56. The MAPE of 5.8 % is in no main-text figure. The comparison is for retention only.

**Literature.** As for A-03 [C-002].

**Alternatives.** A flexible network can gain more than simpler models from study-level leakage. How the 16 baselines were tuned is not given.

**Standard practice.** Equal tuning budget and grouped folds (P-25).

**Strongest reading.** LaSAN has the highest mean retention R2 among the models shown, under the authors' folds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A; C-002
- **Would settle it:** the same ranking with grouped folds and stated baseline tuning.
- **Summary:** Ranking holds as plotted; tuning and fold construction are not given.

### A-05: representative-split scores

**Claim (verbatim).** In the registry. (p. 8)

**Internal evidence.** Fig. 3B labels, retention: train MAPE 2.6 %, R2 0.98; test MAPE 7.9 %, R2 0.94. Capacity: train 1.5 %, 0.99; test 2.6 %, 0.98. The text assigns MAPE 2.6 % to retention and 7.9 % to capacity; the validation values in the figure are 7.9 % for retention and 2.6 % for capacity. The R2 values match.

**Alternatives.** A transposition of the two MAPE values.

**Standard practice.** The split is called representative and its scores (R2 0.94) exceed the 10-fold mean (0.88), so it should not stand for typical performance (P-22).

**Strongest reading.** Test-split MAPE is 7.9 % for retention and 2.6 % for capacity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B; paper: p. 8
- **Would settle it:** a corrected sentence.
- **Summary:** The two MAPE values are swapped relative to Fig. 3B.

### A-06: external MAPE values

**Check.** From Table 1, the 12 measured and predicted pairs give MAPE 4.81 % (retention) and 5.17 % (capacity), matching 4.8 and 5.2. The values for the 29 and 43 new literature records appear on Fig. 3B; the records are not listed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 12-sample MAPE values are reproduced from Table 1.

### A-07: generalization to unseen samples

**Claim (verbatim).** "The CPP-based model ... generalizes to unseen samples." (Abstract)

**Internal evidence.** Fig. 3B shows the new literature points following the diagonal over a wide range (retention about 45–100 %), with MAPE 11.5 % and 9.2 %. For the 12 new cathodes, recomputed from Table 1: retention R2 = −0.03 (Pearson r = 0.18), capacity R2 = −0.32 (r = 0.43). Predicting the mean of the 12 measured values for every sample gives MAPE 4.72 % (retention) and 4.76 % (capacity), no worse than the model's 4.81 % and 5.17 %. The low MAPE on the 12 reflects their narrow spread, not skill in telling them apart.

Table 1 also lists four compositions marked "OOD", which the text does not describe. On them the retention predictions follow the measurements (R2 = 0.78, same rank order, MAPE 10.2 % against 19.0 % for their mean); capacity does not (R2 = −2.2, MAPE 9.1 % against 5.4 %).

**Literature.** Comparison with a trivial baseline and attention to leakage are needed before claiming generalization [C-002].

**Alternatives.** The literature agreement may partly reflect records sharing compositions or laboratories with the training set.

**Standard practice.** R2 or rank correlation and a trivial baseline on the new samples (P-25).

**Strongest reading.** The model gives errors of about 10 % MAPE on later literature records; on the twelve selected cathodes it gives the right general level but does not rank them; on four simpler "OOD" compositions it follows the large retention differences but not capacity.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 3B
- **Would settle it:** R2 and rank correlation, against a mean-value baseline, on study-disjoint data and on a larger set of prospective syntheses.
- **Summary:** On the 12 selected cathodes the model does no better than a constant; four "OOD" rows show some skill for retention only.

### A-08: results show the model captures physical trends

**Claim (verbatim).** In the registry. (p. 8)

**Internal evidence.** The sentence cites Table 1. On the 12 selected cathodes R2 is negative for both targets (A-07): retention predictions span 83–90 % while measurements span 78–99 %. Table 1 also has four rows marked "OOD", not discussed in the text. For retention, predictions there follow the measurements (R2 = 0.78, rank order identical, MAPE 10.2 % against 19.0 % for the mean); for capacity they do not (R2 = −2.2, MAPE 9.1 % against 5.4 %). Four points are very few, and one low value (46.9 %) drives much of the retention agreement.

**Literature.** [C-002].

**Alternatives.** Predictions near the training mean give small MAPE for any set of similar, good samples.

**Standard practice.** A test of trend needs correlation on data with a spread of values (P-25).

**Strongest reading.** The retention model reproduces large retention differences among the four "OOD" compositions; it does not rank the 12 selected cathodes, and capacity trends are not shown on either set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** a larger prospective test including predicted-poor compositions, with rank correlation.
- **Summary:** Some retention trend shows on four OOD rows; not on the 12 cathodes, nor for capacity.

### A-09: ensemble uncertainties

**Claim (verbatim).** In the registry. (p. 8, Table 1)

**Internal evidence.** Table 1 gives an uncertainty per prediction. Recomputed (measured − predicted)/uncertainty exceeds 2 for R2-3 and R2-1 in capacity (3.3, 2.2) and for R2-3, R2-4 and R3-4 in retention (2.4, 2.2, 2.8): 5 of 24, against about 1 expected for calibrated Gaussian errors.

**Alternatives.** Non-Gaussian errors or cell-to-cell scatter not in the training data.

**Standard practice.** A calibration plot and a definition of the uncertainty (P-3, P-23).

**Strongest reading.** An ensemble spread was produced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** a calibration analysis on held-out data.
- **Summary:** Uncertainties are given but appear too narrow for the new samples.

### A-10: Ni-Fe-Mn score surfaces

**Claim (verbatim).** In the registry. (p. 8, Fig. 3C)

**Internal evidence.** Fig. 3C peaks near 1.71 and 1.85, about 8–9 % apart. The "score" is not defined, and the two background settings are not listed. These are model outputs, so they show how LaSAN responds, not how cells perform.

**Alternatives.** Extrapolation of the model to settings with little data.

**Standard practice.** Definition of the score and an experiment at both settings (P-2).

**Strongest reading.** The model predicts a higher composite score at the AI-selected settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Would settle it:** define the score and measure one composition at both settings.
- **Summary:** A model prediction with an undefined score.

### A-11: SHAP ranks Cu first

**Check.** Fig. 4C lists Cu first, with high values on the positive side. This describes the model's attribution, not a causal effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4C as a model attribution.

## Group A summary

- Verdicts: 4 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
