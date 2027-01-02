# Group C: System-identification model and timescales

### C-01: Filter bank plus static nonlinearity describes the response

**Claim (verbatim).** "We further show that the reservoir is fully described by a compact phenomenological model consisting of a bank of independent linear filters" (§1, p. 3; Abstract)

**Internal evidence.** Fig. 3D shows XGBoost predictions close to the diagonal for the chronological last 10% of one 60 h run; this is a sound test. No R², RMSE or residual-versus-time plot is given. Fig. S3 reports R² ≈ 0.998 at full feature set, but over all samples, so 90% are training data. Only illuminated points at least 2 µs after a switch are modelled; the dark state and the first 2 µs are excluded. Long filters (to 5×10⁵ s, beyond the 2×10⁵ s record) absorb drift, which §2.3 says is of undetermined reversibility.

**Literature.** Filter-bank plus static-nonlinearity models are a standard way to identify fading-memory systems [39, 40 of the paper, not opened].

**Alternatives.** A flexible tree model on 40 correlated features can interpolate a slow drift through the long filters; test points from the final 6 h share the drift trend.

**Standard practice.** Test-set error against the instrument noise floor, residual autocorrelation and a test on a second film or run would be expected (P-2).

**Strongest reading.** On the run used, the model predicts on-state PL on a chronologically held-out final segment closely (Fig. 3D). The dark state emits no signal to model and the 2 µs exclusion is stated (§4.5), so the claim stands for the run and input range tested; the missing hold-out error value calls for a number, not a narrower conclusion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D; Fig. S3; §4.5
- **Summary:** Held-out on-state PL is predicted closely (Fig. 3D); no hold-out error value is quoted and only one run is modelled.

### C-02: Interactions beyond second order

**Claim (verbatim).** "find high-order interactions beyond first- and second-order expansions" (Abstract; §2.3)

**Internal evidence.** Fig. 3D shows the tree model tighter than the quadratic ridge. No numbers compare them; Fig. S3 compares only linear with XGBoost. The quadratic model uses differences of adjacent features with a ridge penalty, the trees use the raw averages, so features and regularisation differ as well as model order.

**Literature.** No outside source settles this for this data set.

**Alternatives.** A higher-order nonlinearity of single features, or a saturating function of one linear combination, would also favour trees over a quadratic without requiring interactions among many timescales. Ridge penalty choice (unstated) also limits the quadratic fit.

**Standard practice.** An additive (depth-1 trees) model, a cubic model and a tuned penalty on the same features would separate these.

**Strongest reading.** The history-to-PL mapping is nonlinear in a way the fitted quadratic ridge does not fully capture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D; Fig. S3; §4.5
- **Would settle it:** Compare hold-out error of depth-1 boosted trees, depth-5 trees and quadratic/cubic ridge on identical features.
- **Summary:** XGBoost beats a quadratic ridge by eye; that does not isolate interactions from other nonlinearity.

### C-03: No low-order kernel can capture the mapping

**Claim (verbatim).** "the mapping from history (excitation) to signal (PL) is strongly nonlinear and cannot be captured by any low-order kernel" (§2.3, p. 9)

**Internal evidence.** Only linear and quadratic ridge models were fitted. Fig. S3 gives R² ≈ 0.89 for linear and 0.998 for trees, so the linear term already explains most of the variance.

**Literature.** None needed.

**Alternatives.** A cubic kernel may suffice.

**Standard practice.** P-6.

**Strongest reading.** A first-order kernel is insufficient; a quadratic fit as implemented leaves visible residual.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3; Fig. S3
- **Would settle it:** Fit third- and fourth-order models.
- **Summary:** Only first and second order were tried.

### C-04: Deterministic fading memory

**Claim (verbatim).** "This confirms that the device behaves as a deterministic system with fading memory whose response is well described by a number of relaxation channels." (§2.3, p. 8)

**Internal evidence.** History features predict the hold-out PL (Fig. 3D). §2.3 states that components beyond 1000 s mostly reflect drift of unknown reversibility.

**Literature.** None needed.

**Alternatives.** Irreversible photo-ageing fitted by slow filters is not fading memory.

**Standard practice.** P-2.

**Strongest reading.** The fast and intermediate response is a reproducible function of recent illumination within one run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.3
- **Would settle it:** Show recovery of the initial state after a long dark period.
- **Summary:** Holds for reversible timescales; slow drift is also in the fit, as the paper says.

### C-05: SHAP peaks and their assignment

**Claim (verbatim).** "SHAP analysis of the XGBoost model[42] (Fig. 3I) reveals a peak at 10⁻⁵ s, consistent with defect screening by photogenerated carriers." (§2.3, p. 9)

**Internal evidence.** Fig. 3G has a strong excursion near 10⁻⁵-10⁻⁴·⁵ s and an equally strong one of opposite slope near 10 s; the text describes a second peak at 10⁻² s, where the values are modest, and does not mention 10 s. SHAP on 40 strongly correlated averages divides credit among neighbours, so individual peak positions are not stable quantities without a robustness check. "Fig. 3I" does not exist.

**Literature.** Long-lived trapped carriers affect perovskite PL [C-006]; this does not identify "screening" at 10 µs here.

**Alternatives.** Correlated-feature attribution; regularisation; instrument term (Fig. S5D shows interaction at 10⁻⁶-10⁻⁵ s).

**Standard practice.** P-6.

**Strongest reading.** The model uses history at ~10 µs and ~10 s more heavily than at some other timescales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E, 3G
- **Would settle it:** Repeat SHAP across train folds and filter-bank spacings, and vary intensity and temperature.
- **Summary:** A feature near 10⁻⁵ s is visible; its assignment is not tested and a large 10 s feature is not mentioned.

### C-06: Off-diagonal weights are even

**Claim (verbatim).** "The off-diagonal terms are distributed evenly across timescales, consistent with broadband nonlinear reservoir behavior." (§2.3, p. 9)

**Internal evidence.** Fig. 3F shows its strongest weights for τ above about 10³ s and, to a lesser degree, at 10⁻⁶-10⁻⁵ s; the middle block is pale. Figs. S4D and S5D show the same clustering.

**Literature.** None needed.

**Alternatives.** Weights at τ near the record length reflect drift fitting.

**Standard practice.** P-5.

**Strongest reading.** Non-zero off-diagonal weights occur at many timescale pairs, with very unequal magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3F
- **Would settle it:** Plot summed absolute weight per decade pair.
- **Summary:** The weights concentrate at long and at very short-long combinations.

### C-07: History information from 1 µs to 1000 s

**Claim (verbatim).** "these findings establish that the material's state carries information about the illumination history at every accessible timescale from 1 microsecond to 1000 seconds, spanning nine orders of magnitude" (§2.3, p. 9; Abstract; Conclusions)

**Internal evidence.** Direct recovery of past input (Fig. 2F) spans bit durations 1 µs to 100 ms, words up to 0.5 s: about six decades at most. Fig. S3 carries the longer range: R² rises with τmax to about 0.96 at 10² s and 0.985 at 10³ s, then flattens. The linear model, unlikely to overfit with 40 features, also gains (≈0.79 at 10 s, 0.85 at 10² s, 0.88 at 10³ s), so history at these scales does add explanatory power. These R² values are still over all samples, mostly training data, from one run, with no mirror version of the analysis. Fig. 6D shows lifetime changes following LED dwells of minutes, which supports history effects at long times.

**Literature.** The paper cites refs 15 and 37 for ion migration (not opened).

**Alternatives.** Slow irreversible drift; thermal or LED-power drift on long scales (the mirror runs last 1 h).

**Standard practice.** A step-and-recovery or paired-pulse measurement with 1-1000 s delays would show the long memory directly (P-3).

**Strongest reading.** History affects the PL from microseconds to at least ~0.5 s by direct decoding, and a model fit indicates contributions out to 10²-10³ s.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; Fig. S3; §4.4, §4.5
- **Would settle it:** Paired-pulse or step-recovery measurements at 1-1000 s delays, with a mirror control, and Fig. S3 recomputed on held-out data.
- **Summary:** Memory is decoded directly up to about 0.5 s; longer scales rest on an in-sample model fit and coarse lifetime traces.

### C-08: Filter time range

**Check.** §4.5 and the SI give 40 features from 5×10⁻⁷ s to 5×10⁵ s; the figure axes are consistent with that. The range on p. 8 differs by a factor of two at each end.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: §4.5; SI p. 24
- **Summary:** Methods and SI say 5×10⁻⁷ s to 5×10⁵ s.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
