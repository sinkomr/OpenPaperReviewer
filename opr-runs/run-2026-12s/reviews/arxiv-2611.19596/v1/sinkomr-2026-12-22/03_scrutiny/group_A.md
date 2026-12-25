# Phase 3: Group A: Platform and dataset

### A-01: throughput

**Check.** 384 spots in 580 min is 384 x 1440 / 580 = 953 per day of continuous running, consistent with "up to 1,000".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.1
- **Summary:** Cycle time gives about 950 per 24 h.

### A-02: 11,520 coatings over nine parameters

**Claim (verbatim).** "we develop an automated platform that produced and optically characterized 11,520 radiative-cooling coatings spanning nine material and processing parameters" (Abstract)

**Internal evidence.** Fig. 2a shows 30 substrates; 30 x 384 = 11,520, and the same number appears in the abstract, results, methods and conclusion. Seven volumes and two casting settings are listed in Sec. 2.2.

**Literature.** No outside source is needed.

**Alternatives.** The count could include failed spots: it does (Fig. 2b caption names 27 failed cases), and the paper says so.

**Standard practice.** Unit of replication: the spots come from 96 mixtures per substrate, so there are at most 2,880 distinct compositions, each cast at four process settings (derived from Sec. 4.4). The claim as written is about coatings and stands; the smaller number matters for train/test splitting (C-02). "Radiative-cooling" names the intended use, judged under D-08 (P-17).

**Strongest reading.** 11,520 spots were cast and measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Sec. 4.5
- **Summary:** The counts agree everywhere and the photograph shows the 30 substrates.

### A-03: non-ideality retained in training

**Claim (verbatim).** "including poorly formed coatings—and we retain this variability in training rather than curating it away" (Introduction, p. 2)

**Internal evidence.** Fig. 2b excludes 27 "failed process cases" (mean IR reflectivity above 90%) from the plotted mean. The text does not say whether those cases, or others, were in the training or test sets.

**Literature.** None cited.

**Alternatives.** The exclusion may apply to the plot only; nothing says so.

**Standard practice.** An exclusion rule should be stated for the model data as well as the figure (P-18). The count is small (0.23%), so conclusions are unlikely to change.

**Strongest reading.** Poorly formed coatings exist in the dataset.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b caption
- **Would settle it:** A statement of which spots entered training and testing.
- **Summary:** Whether the 27 excluded failed cases were trained on is not stated.

### A-04: WR and RV excluded after SHAP

**Claim (verbatim).** "SHAP analysis showed that their contributions to the measured spectra were limited" (Sec. 4.5)

**Internal evidence.** Sec. 2.4 and 4.5 refer to a SHAP analysis. No figure, table or value from it appears, and there is no supplement. The same unshown analysis is used to say DS contributes only weakly.

**Literature.** None.

**Alternatives.** Drift with casting order (WR) or tip volume (RV) could be absorbed as noise; without numbers it cannot be bounded.

**Standard practice.** Attribution values per parameter would normally be reported.

**Strongest reading.** The authors ran an analysis and dropped two variables.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4.5; Sec. 2.4
- **Would settle it:** The SHAP values for all eleven candidate variables.
- **Summary:** No SHAP result is shown anywhere.

### A-05: open question for experimental data

**Claim (verbatim).** "Whether machine learning models trained on such non-ideal experimental data retain the systematic, predictable improvement with dataset size that scaling laws describe remains an open question." (Introduction, p. 1)

**Internal evidence.** The paper argues that earlier evidence is "almost exclusively" from computed or curated data.

**Literature.** Zhang and Ling (2018) fitted a power law to cross-validated error against data size for experimentally measured band gaps [C-006]. Those values were compiled from handbooks, so they fall under the paper's "carefully curated" category; no prior study of a self-generated, uncurated experimental set was found in the searches made, which were not exhaustive.

**Alternatives.** Not applicable.

**Standard practice.** A novelty statement should cite the nearest prior work.

**Strongest reading.** Open for large, uncurated, process-dependent data from one platform, as far as the searches show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** A systematic literature search for learning curves on laboratory-generated data.
- **Summary:** Power-law learning curves on experimental materials data had been reported; not on robot-made coatings of this kind.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
