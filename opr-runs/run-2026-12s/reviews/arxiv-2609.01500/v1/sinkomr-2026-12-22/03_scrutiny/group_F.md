# Group F: Modeling, validation and significance

### F-01: Scarcity of open datasets

**Claim (verbatim).** "openly available large-scale memristor datasets remain scarce" (Abstract, p. 1)

**Internal evidence.** Asserted without a citation.

**Literature.** A web search in this run found only small open datasets [C-004]; search summaries, not opened.

**Alternatives.** A larger dataset may exist that the search missed.

**Standard practice.** A short survey of existing datasets would help.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** C-004
- **Summary:** No comparable open dataset was found, by search only.

### F-02: Querying and statistics

**Claim (verbatim).** "this resource supports provenance-aware querying, statistical analysis" (Abstract, p. 1)

**Internal evidence.** Fig. 5 shows filtering, export and linked metadata; Figs. 4 and S11-S21 are statistics drawn from the database.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Access for others is judged in A-02.

**Strongest reading.** As written, for whoever holds the file.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5
- **Summary:** Demonstrated by the interface and the statistics.

### F-03: AI-ready and downstream use

**Claim (verbatim).** "providing a provenance-aware, AI-ready resource for statistical and data-driven analysis and supporting upstream device-technology optimization and downstream circuit and system design applications." (Background, p. 1)

**Internal evidence.** No learning task, process optimisation or circuit design is shown; "AI-ready" is not defined.

**Literature.** None.

**Alternatives.** These may be intended future uses.

**Standard practice.** State criteria or show one use.

**Strongest reading.** The structured tables could serve as input to such work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1
- **Would settle it:** A defined readiness criterion and one worked downstream example.
- **Summary:** Stated as capability with no criterion or demonstration.

### F-04: Model fitting and validation

**Claim (verbatim).** "these views demonstrate how deposited records can be integrated into downstream model fitting and validation workflows, all while preserving strict traceability to their original measurement context." (Usage Notes, p. 9)

**Internal evidence.** Fig. 6 shows records passed to a surface fit with linked metadata. Its own fit summary reads R2 = 0.0153 (positive) and 0.0567 (negative), RMSE about 2.3e4 Ohm/s. The text does not mention this. The abstract advertises "examples of empirical modeling".

**Literature.** [22], [27] not opened.

**Alternatives.** One poor device or a too-noisy rate definition (E-02); only one example is shown.

**Standard practice.** Show an example that describes the data, or say it does not.

**Defence (Phase 7).** The sentence claims integration into fitting and validation workflows with traceability, not a good model, and p. 9 says the interface is for "exploratory fitting, diagnostics, and data review". Fig. 6 shows that. The low R2 is a note.

**Strongest reading.** As written. Note: the displayed example explains only 2-6% of the variance, so it is no evidence of a useful model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; p. 9
- **Summary:** The fitting workflow with traceability is shown; the example fit itself (R2 0.015-0.057) does not describe its data.

### F-05: Reliable feature space

**Claim (verbatim).** "The aim was not to identify a single mechanism or a single best-performing stack, but to confirm that the feature space provides a reliable basis for multidimensional comparison" (p. 6-7)

**Internal evidence.** The evidence is a correlation map and distributions. No repeatability, instrument accuracy, noise floor or reference-device check is given, and C-01, D-02, D-03, E-05 show features that can reflect the measurement or fit.

**Literature.** Trends are said to agree with prior work qualitatively.

**Alternatives.** Recipe-dependent distributions can come from artefacts that also differ by recipe.

**Standard practice.** Accuracy and repeatability validation (P-12).

**Defence (Phase 7).** Pages 21-27 call the features operational, descriptive summaries that noise and low-current limits can affect. The claim of a "reliable basis" (p. 7) goes beyond that caveat and no test supplies the reliability.

**Strongest reading.** The features vary with recipe and protocol.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Technical Validation; S4, S5
- **Would settle it:** Reference-resistor calibration, repeat measurements and a noise floor per feature.
- **Summary:** Variation is shown; reliability is not tested.

### F-06: Key to the correlation map

**Claim (verbatim).** "The mapping of numbered feature labels is provided in Supplementary Table S3." (p. 7)

**Internal evidence.** Read with Table S3, axis positions 38-41 of Fig. 4(a) (wordline, bitline, PF pulse width, pre-forming R) correlate at about 1 with each other, and die number (19) correlates strongly with |switching voltage| (18). The tested devices lie on both diagonals of the 32 x 32 array (Fig. S4b), where wordline and bitline are uncorrelated, and pulse width is set by protocol. The axis runs 0-45 in order although the map is cluster-ordered. So the key cannot be the one for this figure, or the features are misaligned.

**Literature.** Not applicable.

**Alternatives.** Numbers may be positions after reordering while Table S3 lists pre-ordering IDs; then the key is still not usable.

**Standard practice.** Labels that identify each row (P-5).

**Defence (Phase 7).** Panels 4(c)-(g), which p. 7 says "explicitly validate" the distributions and protocol dependencies, name their own quantities and do not use the key. A corrected key leaves the block structure and every other conclusion in place.

**Strongest reading.** Blocks of correlated features exist but cannot be named reliably.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Table S3; Fig. S4(b)
- **Would settle it:** Feature names printed on the axes, regenerated from the stated query.
- **Summary:** The key implies impossible correlations.

### F-07: Cohesive feature space

**Claim (verbatim).** "Figures 4(a) and (b) demonstrate that the extracted features are not isolated metrics, but rather interconnected descriptors that form a cohesive multidimensional space." (p. 7)

**Internal evidence.** Blocks exist, but Table S3 includes values with their absolute values, ratios with their parts, and nominal identifiers (recipe, die, wordline). Most other cells are near zero.

**Literature.** [33]-[35] are method references.

**Alternatives.** Definitional dependence explains strong blocks.

**Standard practice.** Remove derived duplicates and nominal variables first.

**Strongest reading.** Some features are correlated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b); Table S3
- **Would settle it:** Repeat the clustering on non-redundant, numeric features.
- **Summary:** Correlations partly follow from how features are defined.

### F-08: Panel 4(g)

**Check.** The panel's y-axis reads "Switching magnitude |dRsw|" but its curves match the volatility data of Fig. S20 (P-5). The caption is right and the axis label wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 4(g), S20
- **Would settle it:** Relabel the axis.
- **Summary:** Axis label of 4(g) is wrong.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none