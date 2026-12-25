# Group C: Measured cumulants against the model

### C-01: Sign-rule violation in the data

**Claim (verbatim).** "there is a pronounced violation of the sign rule for some of the higher-order factorial cumulants, which is the main experimental result of our work." (Sec. V, p. 4; Fig. 3b-d)

**Internal evidence.** Fig. 3b: m=2 reaches -0.05 ms^-1 with a band near ±0.001; Fig. 3c the same; Fig. 3d: m=2 and m=3 negative. The record holds 6.5e4 to 1.1e5 discharge events at these fields (computed from Table I).

**Literature.** Sign rule as in [C-002].

**Alternatives.** Slow drift would give -C_F,2/t that keeps growing with t; the data saturate, as the Markov model predicts. Missed events change size, not the sign of m=2 (ideal and binned model both negative). Sampling noise is far smaller than the m=2 signal.

**Standard practice.** Model-based bands are given; no error bars from data splitting (P-11).

**Strongest reading.** As written; note that the clearest violation is in m=2, the Fano-factor level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d
- **Summary:** Large negative values well outside statistical bands at three fields.

### C-02: Sign rule at 0 and 10 T

**Check.** Fig. 3a all positive; Fig. 3f positive within scatter, with a few negative m=4 points about zero.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** No significant violation at the end fields.

### C-03: Good agreement at all fields but 6 T

**Claim (verbatim).** "For all magnetic fields, except for B = 6 T, experimental data and theory in Fig. 3 show a good agreement" (Sec. V, p. 5)

**Internal evidence.** At 2 T, m=4 data lie between about -0.01 and -0.045 ms^-1 for t = 4-10 ms while the model is +0.001 with a band of ±0.008: the data violate the sign rule at fourth order and the model does not. Smaller misses lie outside the bands too: 3.25 T m=2 (-0.053 vs -0.050, band about ±0.0006), 0.5 T m=3 (0.042 vs 0.050 ± 0.003), 2 T m=3 (0.031 vs 0.025 ± 0.002), 10 T m=2 (0.0038 vs 0.0045 ± 0.0002). Rebuilding Eq. D1 with Table I reproduces the plotted lines, so these are not plotting slips in this review's reading.

**Literature.** None needed.

**Alternatives.** Rate uncertainties (none given) or imperfect time-resolution modelling could account for some: the 2 T m=4 data lie between the binned (+0.001) and ideal (-0.053) predictions. Points at different t are correlated, so the excess is a few standard deviations, not independent points.

**Standard practice.** Residuals with a band that includes rate uncertainty (P-2, P-11).

**Strongest reading.** Good agreement holds in a narrower form: the model reproduces the signs and rough sizes of m=2 and m=3 at 0-3.25 and 10 T to within about 25%, and m=4 at 0, 3.25 T; it misses m=4 at 2 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d, f
- **Would settle it:** Fit or residual analysis including rate and time-resolution uncertainties.
- **Summary:** Agreement holds for most low orders, but not at 2 T fourth order, where the data's sign differs from the model's.

### C-04: Quantitative reproduction (abstract)

**Claim (verbatim).** "provide theoretical modeling that can quantitatively reproduce the experimental data" (Abstract)

**Internal evidence.** See C-03. At 6 T the disagreement is in sign for m=4 (stated by the paper).

**Literature.** None needed.

**Alternatives.** The 6 T case is set aside as an artefact (C-08).

**Standard practice.** The abstract should carry the exceptions (P-6).

**Strongest reading.** Rate-equation modelling with rates taken from waiting times reproduces the main trends and the m=2 violations semi-quantitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** A stated agreement measure per field and order.
- **Summary:** Agreement holds for trends and most low orders, not for 6 T or 2 T fourth order.

### C-05: Justification of the three-state reduction

**Check.** Waiting times (Fig. 4) and m=2 support it; the residual misses of C-03 leave room for an ingredient not in the model. The reduction itself is standard (B-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Agreement supports the reduction only as a first approximation.

### C-06: Cause of the 10 T deviation

**Claim (verbatim).** "indicates that the assumption of instantaneous spin relaxation may not be fully justified." (Sec. V, p. 5; Fig. 3f)

**Internal evidence.** Fig. 3f m=2 is about 15% low. No test of finite spin relaxation is made.

**Literature.** None.

**Alternatives.** Uncertainty of the two fitted rates, non-stationarity, or detector errors could also give a 15% offset.

**Standard practice.** Evaluate the three-state model with a finite Γ↑↓ (P-4).

**Strongest reading.** A possible explanation, worded as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f
- **Would settle it:** Show a three-state calculation that removes the deviation.
- **Summary:** The proposed cause is not tested.

### C-07: Model fulfils sign rule at 6 T

**Check.** Recomputed with the 6 T rates: m=2-4 positive for t up to 10 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Confirmed by recomputation.

### C-08: 6 T data dismissed as artefact

**Claim (verbatim).** "We consider the deviation between experimental data and modeling, including the observed sign change of the fourth factorial cumulant, as an artifact of the measurement." (Sec. V, p. 5)

**Internal evidence.** The data show m=4 turning negative (to about -0.6 ms^-1 at 10 ms) and m=3 falling well below the model. The paper cites a bistability of about 100 ms from "A direct inspection of the telegraph signal"; no trace, histogram, split-record analysis or model with the bistability is shown.

**Literature.** [C-007] shows that slow switching between configurations produces anomalous counting statistics, so the explanation is plausible.

**Alternatives.** Plausible: a slow mixture grows with t, as the 6 T m=3, m=4 data do. Not excluded: a real feature of the dot missing from the model, or the same instability at other fields.

**Standard practice.** Show the bistability, its absence elsewhere, and a model or cut that restores agreement (P-8, P-9).

**Strongest reading.** A slow instability is a reasonable hypothesis for the 6 T deviation. The paper discloses it, excludes 6 T from its agreement claim, and rests no violation on 6 T, so its conclusions stand.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 3e
- **Would settle it:** Cumulants from time segments of the 6 T record sorted by the bistable state, and the same test at 0.5-3.25 T.
- **Summary:** The bistability is neither shown nor tested, though it bears on how violations are read.

### C-09: Example in Ref. [20]

**Check.** The arXiv version [C-009] shows biexponential waiting times (Fig. 5) and factorial cumulants of alternating sign (Fig. 6, plotted as -C2, C3, -C4) at 4 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited figures show this.

### C-10: Time resolution causes no qualitative change

**Claim (verbatim).** "the missed events due to the finite time resolution leads to small quantitative but not to any qualitative changes of the factorial cumulants." (App. D, p. 9; Fig. 5)

**Internal evidence.** Shown only for 3.25 T (Fig. 5). Recomputing Eqs. 10 and D1 at t = 10 ms: at 0.5 T, m=3 is 0.097 (ideal) vs 0.050 (60 µs) and m=4 is -0.105 vs -0.033; at 2 T, m=3 is 0.084 vs 0.025 and m=4 is -0.053 vs +0.001, a change of sign. Even at 3.25 T, m=3 changes from -0.0012 to -0.0062.

**Literature.** [C-010] treats detection errors; it does not say time resolution is negligible for these rates.

**Alternatives.** ΓA = 5-9 kHz means occupied times of 0.1-0.2 ms, only two to three bins, so large effects are expected at 0.5 and 2 T.

**Standard practice.** Show ideal and corrected curves at every field (P-10).

**Strongest reading.** The sentence follows the 3.25 T comparison of Fig. 5. At 3.25 T, and for the m=2 violation at all three fields, the qualitative signs survive.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 10, D1, Table I, Fig. 5; recomputation
- **Would settle it:** Plot both model versions for all fields.
- **Summary:** With the paper's own model, Holds for signs at 3.25 T; elsewhere higher cumulants change two- to over threefold and one sign flips at 2 T.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
