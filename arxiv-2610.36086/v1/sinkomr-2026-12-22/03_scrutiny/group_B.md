# Group B: Metadata processing and statistics

### B-01: Session definition

**Check.** The definition is explicit, with its merge rules in Fig. A.3. Its accuracy as a proxy for real sessions is judged under A-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rule is stated and drawn out in Fig. A.3.

### B-02: Trajectory extraction

**Claim (verbatim).** "We extract microscope control trajectories by comparing metadata between sequential images" (Abstract; Sec. 2; Sec. 4)

**Internal evidence.** Sec. 2 gives the rule (consecutive images and SI; default 1 hour or 50 microns) and calls the thresholds arbitrary and adjustable. Table 2 and Fig. 2e report 3,191 trajectories.

**Literature.** Not applicable.

**Alternatives.** Other thresholds give other trajectories; the paper says so.

**Standard practice.** A sensitivity table would be good but is not needed for this claim (P-7).

**Strongest reading.** As written, as a description of what was computed. What the trajectories contain is judged under C-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; Table 2; Fig. 2e
- **Summary:** The procedure and thresholds are stated and trajectory statistics are shown.

### B-03: Element label audit

**Claim (verbatim).** "A set of 100 randomly chosen samples with 214 inferred element labels was audited and the element label F1 score was calculated at 93.3%" (Sec. 3; Table A.1)

**Internal evidence.** 203 correct of 214 inferred = 94.9%; 203 of 221 true = 91.9%; F1 = 406/435 = 93.3%. 95% Wilson intervals are about 91-97% and 87-95%, before allowing for clustering within samples.

**Literature.** Not applicable.

**Alternatives.** The sample was drawn only from samples that had labels, so samples where parsing found nothing are not tested and recall over the dataset is probably lower. Auditor and ground truth are not stated; agreement with names is not measured composition.

**Standard practice.** State the ground truth and draw from all samples (P-11).

**Strongest reading.** As written, for the audited set.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table A.1
- **Summary:** The element-level numbers are reproduced by integer counts 203/214 and 203/221.

### B-04: Sample-level metrics

**Check.** The harmonic mean of 93.3 and 94.1 is 93.7%, not 89.7%. An average of per-sample F1 values can give 89.7%, but the paper does not define the sample-level metrics.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table A.1
- **Would settle it:** The definition and counts behind the sample-level row.
- **Summary:** Sample-level F1 89.7% lies below both precision 93.3% and recall 94.1%, and no definition is given.

### B-05: Images per session

**Claim (verbatim).** "Images per session 1499 0 27.85 13 516" (Table 2)

**Internal evidence.** 37,921 / 1,499 = 25.30; 27.85 x 1,499 = 41,747, an excess of 3,826 (10%). Rounding cannot explain it. Fig. 2b, a histogram of the same quantity, permits at most about 38,900 (mean 26.0).

**Literature.** Not applicable.

**Alternatives.** Sec. 3 says survey images saved with spectrum images "are not included in the overall count of STEM images". Table 2 may count some of them (about 3,800 of roughly 6,900 would be needed). The paper does not say that it does, and Fig. 2b then shows a different population under the same label.

**Standard practice.** One population per statistic (P-9).

**Strongest reading.** The mean describes a different set of files from the headline count, possibly including survey images. Correcting or labelling it changes no conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Sec. 3; Fig. 2b
- **Would settle it:** Recomputing Table 2 from the released database, stating whether survey images are counted.
- **Summary:** 27.85 x 1499 = 41,747 images against 37,921 stated; survey images, excluded from the total, may explain it.

### B-06: Session length shares

**Check.** 591 + 863 + 45 = 1,499 reproduces the three percentages, and they agree with the shape of Fig. 2b and the median of 13.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The shares correspond to 591, 863 and 45 sessions, which sum to 1,499.

### B-07: SI-only sessions

**Check.** 80 / 1,499 = 5.34%. "Minor" refers to the share of sessions; their share of spectra is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 80/1499 = 5.34%.

### B-08: Trajectory statistics

**Check.** 13.12 x 3,191 = 41,866 transitions, inside the 36,900-44,200 allowed by Fig. 2e, and 45,057 nodes. 37,921 images plus about 6,940 acquisitions give 44,861. The 0.4% gap may come from what counts as a node; given B-05 it cannot be settled here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; Fig. 2e
- **Would settle it:** Recomputing from the released database, with the node definition.
- **Summary:** Fig. 2e is compatible, but the node total implied (45,057) is about 190 above images plus SI acquisitions.

### B-09: Sample mix

**Check.** Pt, Cu, Au and Pd lead Fig. A.2, consistent with many catalyst samples; Li appears in about 69 of 1,095. No sample is classified by application, so "predominantly" for the two classes together is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. A.2
- **Would settle it:** A count of samples by application class.
- **Summary:** Element counts suit catalysts, but no count by application is given.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
