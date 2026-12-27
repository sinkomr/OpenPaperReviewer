# Group F: Interpretation, scope and significance

### F-01: Structure of UOTe at low pressure

**Claim (verbatim).** "At low pressure, the UOTe diffraction contains reflections associated with a monoclinically distorted, supermodulated structure. With increasing pressure below 10 GPa, these reflections evolve into those of a monoclinic structure with restored translational symmetry." (Sec. 3.2, p. 6)

**Internal evidence.** None in this paper. Fig. 3 shows unindexed 1D patterns whose peaks change with pressure (for example the doublet near 2θ ≈ 7.6°/7.8° at 1.0–3.9 GPa merges into one peak by 5.0 GPa); this is compatible with a structural change but is not an identification of a supermodulated or a monoclinic structure. The paper says the structural evolution "will be reported separately".

**Literature.** None cited.

**Alternatives.** Not weighed; the paper defers.

**Standard practice.** A structural assignment needs indexing and refinement (the paper says so itself in Sec. 4).

**Strongest reading.** The authors report a structural change below 10 GPa that is documented elsewhere.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2 p. 6; evidence in a separate study not available
- **Would settle it:** The companion study's indexing and refinement of the low- and high-pressure phases.
- **Summary:** The structural description rests on a separate study not available.

### F-02: Residual features are physically meaningful

**Claim (verbatim).** "The low-pressure subset also establishes that the residual features are physically meaningful rather than arbitrary unassigned peaks." (Sec. 3.2, p. 6)

**Internal evidence.** Fig. 3 does not mark residual features, assigned peaks or sample peaks, so it cannot show which features are "residual" and whether they are physical. The Fig. 4c clusters (the residual output) are not linked to the manual sample reflections in Fig. 3 (D-05). The claim uses "establishes"; the text then defers the structure to a separate study (F-01).

**Literature.** Not applicable.

**Alternatives.** Peaks of UOTe that the manual analysis found are physical by assumption; whether the software output includes them is C-01.

**Standard practice.** Show the residual features that correspond to known sample peaks (P-8, P-18).

**Strongest reading.** In the low-pressure frames, the patterns contain sample reflections found by the manual analysis; that the software's residual output isolates these reflections is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Sec. 3.2 p. 6; Fig. 3 p. 7 (no marking)
- **Would settle it:** Fig. 3 re-plotted with the residual-cluster peaks marked on the patterns, alongside the manual reflection list.
- **Summary:** Fig. 3 does not mark residual features, so physical meaning is asserted.

### F-03: Principal benefit

**Claim (verbatim).** "The principal benefit is therefore not simply faster peak fitting. It is the ability to reduce a large, sparse diffraction series to an auditable set of sample-associated and unexplained reflections that a scientist can inspect directly." (Sec. 5, p. 10)

**Internal evidence.** The reduction of a series to a short list is shown (D-06). That the set is "sample-associated" is not shown (D-05, F-02) and "auditable" rests on a record not displayed (D-06). The statement is a conclusion and inherits the limits of D-05, D-06 and C-01.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Conclusions should be stated no more strongly than their results (P-14).

**Strongest reading.** The workflow reduces a large series to a short list of assignments and residual groups for inspection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Sec. 5 p. 10; D-05; D-06
- **Would settle it:** The resolution of D-05 and an example of the audit record.
- **Summary:** Volume reduction is shown; "sample-associated" and "auditable" depend on D-05 and D-06.

### F-04: Scope statement

**Check.** The paper limits the program to screening and phase assignment and defers refinement to other tools (Intro, Sec. 2.5, Sec. 4). This is a statement of scope and is consistent with what is shown: no refinement is done.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The paper states and keeps to a screening scope.

### F-05: Generality "in principle"

**Claim (verbatim).** "Any diffraction experiment that produces a sequence of related patterns and contains repeated known contributions could in principle use the same approach, provided appropriate metadata and phase models are supplied." (Sec. 4, p. 9)

**Internal evidence.** Asserted. The same section says the validation is "specifically for high-pressure X-ray diffraction" and that other geometries must be tested separately. One dataset (one sample, one cell) was used.

**Literature.** None cited.

**Alternatives.** Not applicable to a hedged possibility.

**Standard practice.** A generality claim needs a second dataset or system; the paper does not claim it was done (P-20).

**Strongest reading.** The authors consider other related-pattern experiments possible targets; no test is shown, and the paper says so.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4 p. 9 (scope limited by the paper itself)
- **Would settle it:** A second dataset from a different cell, sample and (ideally) technique.
- **Summary:** A hedged generality statement with no test; the paper confines its validation to one dataset.

### F-06: The gap in existing tools

**Claim (verbatim).** "These tools are effective for individual patterns or for a series in which the user already knows which phases contribute to each frame. The remaining bottleneck is the series-level analysis" (Introduction, p. 1)

**Internal evidence.** The statement rests on pyFAI [1], DIOPTAS [2] and GSAS-II [3] only. The DIOPTAS abstract describes "on-the-fly data processing" and "batch post-processing of large numbers of images" ([C-006], abstract level), consistent with a tool for reduction and exploration, not with automated phase assignment; the paper's added statement that DIOPTAS offers "comparison with candidate phases" could not be checked at abstract level. No other automated powder-diffraction analysis work is cited, so the claim of a remaining gap is not tested against it; one example of such work is a neural-network classifier of powder patterns by crystal system ([C-004], abstract), a different task (symmetry classification of single patterns), so it does not contradict the gap. The statement that no tool does series-level phase tracking is unreferenced and a negative.

**Literature.** C-006 abstract-level consistent; C-004 shows the literature on automated pattern analysis is wider than three tools.

**Alternatives.** Other software or in-house scripts at beamlines (not named, not verified) may already do parts of the job.

**Standard practice.** A statement of the gap normally covers the closest prior automated work (P-14).

**Strongest reading.** Integration, exploration and refinement programs cited do not themselves identify series-level background phases; the paper does not survey other automated approaches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction p. 1; C-006 (abstract); C-004 (abstract)
- **Would settle it:** A short survey of automated or machine-learning phase-identification and series-analysis tools, with what each does on a background-dominated series.
- **Summary:** The three cited tools are fairly characterized; other automated analysis work is not discussed.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
