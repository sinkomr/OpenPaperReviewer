# Group B: Hold time and thermal validation

The 69 measured points and the model curve of Fig. 2a were read from the vector paths. The digitized holdout RMSE is 0.0144 kg against the quoted 0.014 kg, which validates the reading.

### B-01: the endurance record

**Check.** Fig. 2a shows the record; (1.318 − 0.330) kg / 0.807 kg/L = 1.224 L, as stated. One vessel, one run (stated in Sec. 3.2). Scale model and probe loading are not given.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The record is shown and the volume follows from it.

### B-02: the model reproduces the holdout

**Claim (verbatim).** "A thermal model calibrated over the first 40 h reproduced the remaining 97.3 h." (Abstract)

**Internal evidence.** The RMSE of 0.014 kg is confirmed, about 2 % of the holdout's mass range. The residuals are not scatter: measured minus model runs −0.015 kg (6 h), +0.017 kg (64 h), −0.028 kg (136 h). The loss rate from the measured points over 116–136 h corresponds to 0.323 W against 0.270 W for the model at the same times, a ratio of 1.2 (it is 0.99 over 0–20 h and 1.17 over 100–120 h). Plot: figures/holdtime_residuals.png.

**Literature.** None needed.

**Alternatives.** (i) A heat path that does not fall with liquid level (the probe, dry-wall radiation conducted to the liquid, gas conduction): making 27 % of the sidewall radiation level-independent fits the whole record with RMSE 0.008 kg. That is a two-parameter fit made after seeing the holdout, so it shows the form is not unique and nothing more. (ii) Room temperature or pressure drift: no log is given. (iii) Idealised vapour cooling of the neck makes the tail fit slightly worse, so it alone does not explain the drift.

**Standard practice.** Residuals should be shown and examined before extrapolating (P-13); heat paths bounded (P-12) [C-006].

**Strongest reading.** A one-parameter model fitted to 40 h follows the later mass curve within about 0.03 kg, far better than an exponential fitted to the same 40 h (holdout RMSE 0.058 kg); it increasingly underestimates the boil-off rate late in the run.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; paper: Sec. 3.2
- **Would settle it:** the raw weighing record with residuals, and a run continued to the 10 mm endpoint.
- **Summary:** Holdout mass agrees to 0.014 kg RMSE, but residuals drift and late boil-off is about 20 % above the model.

### B-03: average heat load

**Check.** 0.988 kg × 199 kJ/kg / 494 280 s = 0.398 W; model mass at 137.3 h (0.361 kg) gives 0.385 W. Both agree with the text. The average hides the opposite-sign errors early and late.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both averages recompute.

### B-04: the 224 h hold time

**Claim (verbatim).** "predicting 224 h hold time from a body-only initial fill to a residual liquid depth of 10 mm." (Abstract)

**Internal evidence.** The model does give 224 h (re-implementation: 224.3 h). It is an extrapolation of 87 h, 63 % beyond the record, by a model whose late-time loss rate is about 16 % low (measured 1.2 times the model, B-02). Starting from the last measured point (0.339 kg at 135.9 h) and integrating to 0.038 kg: with the model's own rate, about 218 h; with the model rate scaled by the 1.2 late-time ratio, about 204 h; with the load held at the late measured 0.32 W, 188 h. The level-independent-radiation variant gives 202 h. Not every variant goes down: idealised vapour cooling (conduction × 0.67, refitted) gives about 237 h, but misses the last measured point by more (−0.039 against −0.029 kg). No uncertainty is quoted.

**Literature.** None needed.

**Alternatives.** The late drift could be a disturbance of this run (room conditions) that would not persist; nothing in the paper shows this.

**Standard practice.** An extrapolated value needs a range from model-form uncertainty (P-2, P-13). The paper does say 224 h is model-defined and specific to the reference geometry (Sec. 3.2); it does not say the model is drifting.

**Strongest reading.** The one-parameter model predicts 224 h; the measured tail suggests roughly 190–220 h. This range is this review's estimate, not a confidence interval.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2a; paper: Sec. 3.2
- **Would settle it:** one run to the 10 mm endpoint.
- **Summary:** Extrapolating from the measured tail gives about 190–220 h; 224 h carries no range.

### B-05: model heat loads

**Check.** Fig. 2b shows these values (0.584 W at 0 h, 0.164 W at 224 h). They are model output and labelled as such; the measured late-time load is higher (B-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted model curves.

### B-06: why the model load falls

**Check.** Follows from Eqs. 6–8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A correct description of the model.

### B-07: fidelity for comparing geometries and projecting

**Claim (verbatim).** "Its agreement with the long-duration inventory measurement shows that the overall thermal behavior can be represented with sufficient fidelity to compare candidate geometries and project the usable cryogenic duration beyond the measurement window." (Sec. 4)

**Internal evidence.** One vessel of one geometry cannot test how the model changes with R or r. The fitted scale absorbs vapour cooling, foam, gas conduction, neck radiation and wiring (Sec. 2.3 says so), and these do not all scale with geometry as the modelled terms do. The projection is affected by B-02.

**Literature.** A published LN2 Dewar model for HTS SQUIDs includes conduction through glass, probe rod and wiring, radiation and gas, and was compared with three Dewars [C-006] (abstract).

**Alternatives.** The corner ranking survives the variants tried (A-05), so the qualitative choice may well be right.

**Standard practice.** Test on at least a second geometry (P-10).

**Strongest reading.** The model represents this vessel's mass curve to about 0.03 kg over 137 h.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.3, 3.2; C-006
- **Would settle it:** an endurance run on a vessel with a different R or r, predicted beforehand.
- **Summary:** Geometry dependence is untested and the projection drifts from the data.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
