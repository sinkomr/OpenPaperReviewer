# Group E: Tuning the corner response with loss

### E-01: Enhanced corner contrast at stronger loss

**Claim (verbatim).** "Comparing two finite-loss configurations, we observe enhanced corner contrast at stronger patterned loss within the same predicted phase." (Abstract)

**Internal evidence.** At omega_c the corner-to-noncorner ratio is 2.677 (R = 100 mohm) and 7.671 (R = 6.61 mohm), and 1.452 and 3.870 against ungrounded noncorner nodes (pp. 5-6, SM S5 for the latter). The ratios of ratios are 2.87 and 2.67. The maps agree: Fig. 4d corners ~33-52 ohm against ungrounded nodes ~5-20; Fig. 4c corners ~7-9 ohm against ungrounded nodes ~3-10, with several interior nodes at 9-10 ohm. The count of nodes (64 of 124 noncorner nodes grounded) explains why the all-noncorner ratios are about twice the ungrounded ones (7.671/3.870 = 1.98; 124/60 = 2.07 if grounded nodes were zero). Limits: one board and one measurement per condition, no uncertainty, a fixed frequency omega_c for both (the best corner frequency may differ), and loss values that are nominal (C-02).

**Literature.** None needed beyond [57], which also shows loss changing the visibility of corner modes.

**Alternatives.** The contrast could differ for reasons other than loss strength (different board population when resistors were swapped, solder or pad changes, tolerance); the factor of 2.7 is large against a 4% component tolerance. The ordering is the same for both ratio definitions.

**Standard practice.** A single comparison of two samples is adequate for the observed ordering (P-20). A trend needs more points (E-03). The "same predicted phase" part depends on the loss estimate (C-02); it is listed as a dependency, and does not change the observed contrast.

**Strongest reading.** At the design frequency, the board with the smaller grounding resistance (6.61 mohm) shows a corner contrast 2.7 to 2.9 times that of the board with 100 mohm, by both ratio definitions; whether both lie in the predicted quadrupole phase rests on the nominal estimates.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d; pp. 5-6
- **Summary:** Both ratio definitions and both maps show higher corner contrast at the smaller R; phase membership rests on nominal loss values.

### E-02: The contrast difference is consistent with Eq. (3)

**Claim (verbatim).** "The contrast difference between Figs. 4(c) and (d) is consistent with Eq. (3), although the measurements do not isolate a unique cause."

**Check.** The explanation offered (p. 6) is an induced damping proportional to lambda^2/gamma_bar in the retained subspace in the strong-loss limit (SM S6, not supplied). The paper states it is "a qualitative explanation, not a quantitative fit". The sentence is hedged and cannot be wrong from the data shown, which is why it carries little weight; no modal analysis is measured. This limitation is stated in the paper's text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; SM S6 not available
- **Would settle it:** a modal analysis of the measured response, or a sweep of R at fixed lambda compared with the lambda^2/gamma_bar scaling.
- **Summary:** The explanation is offered as qualitative and untested by the data; consistency is all that is claimed.

### E-03: Trend and the role of the bulk index

**Claim (verbatim).** "Along the present tuning path, stronger loss improves corner visibility within the same predicted phase; a nontrivial bulk index alone does not guarantee a corner-dominated response."

**Check.** The trend rests on two points (R = 100 and 6.61 mohm) and the Hermitian trivial point; "improves" is established between these two samples. The second clause is supported by Fig. 4c, where the nominal parameters are above gamma_bar_c yet the corner response is weak (ratio 1.452 against ungrounded nodes). A trend with loss needs at least three points; the narrower statement that the contrast is larger at the smaller of two R values is supported (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, 4d; p. 6
- **Would settle it:** a third and fourth value of R on the same board.
- **Summary:** The ordering is established for two samples; a monotonic trend is not.

### E-04: The corner-enhancement metric and its 1.1 threshold

**Claim (verbatim).** "Corner enhancement is quantified by the ratio of the mean impedance magnitude at the four corner nodes to the mean over all noncorner nodes, including edge nodes."

**Check.** In the lossy boards 64 of the 124 noncorner nodes are grounded through mohm resistors and have |Z_i| much smaller than ungrounded nodes. If the ungrounded nodes responded uniformly, with no corner effect at all, this ratio would equal 124/60 = 2.07. The reported 2.677 for Fig. 4c is therefore 1.3 times that null value, and the simulated threshold of "at least 1.1" (Fig. 1b diamonds) is passed by any strongly grounded circuit regardless of corner physics. The paper also gives the ratio against ungrounded nodes only (1.452, 3.870), which is the meaningful one, and says the criterion "characterizes response visibility, not the bulk topological invariant". The Fig. 1b filled marker for C (resolved) therefore relies on 1.452, a modest value without uncertainty. The simulated threshold curve was not examined further (SM not supplied).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, Fig. 1b, Fig. 4c; calculation 124/60
- **Would settle it:** define the criterion against ungrounded noncorner nodes only and redraw the Fig. 1b threshold with it.
- **Summary:** The metric as defined has a null baseline of about 2 for grounded circuits, so the 1.1 threshold is uninformative there; the ungrounded-node ratios fix this.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
