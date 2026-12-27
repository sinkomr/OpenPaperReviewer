# Group B: Simulated test sets

### B-01: SOFC simulated-test accuracy figures

**Claim (verbatim).** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively." (Sec. 3.1, Fig. 5)

**Internal evidence.** R2 = 1 - MSE/Var gives Var = RMSE^2/(1-R2). LSM: 9.9^2/0.037 = 2649, SD = 51.5 wt% (at least 50.9 within rounding). Any variable confined to 0-100 has SD <= 50, since Var <= E[(x-50)^2] <= 2500. The LSM pair is therefore impossible under this definition. NiO implies SD = 22.8 wt%, YSZ 34.7 wt%; the stated sampling treats the phases alike and a simulation of it (scale-factor weighting ignored) gives SD 34.9 wt% for each. The first panel of Fig. 5 is labelled LCO, a battery phase.

**Literature.** The evaluate() function in the released pre-training script uses R2 = 1 - SSres/SStot [C-004]; no released code computes the Fig. 5 test metrics.

**Alternatives.** R2 defined as squared correlation would escape the bound, but the paper calls it the coefficient of determination and the code does not use it. A scoring set unlike the plotted one, or transposed values, could also explain it.

**Standard practice.** R2 and RMSE computed from the same predictions on the same set.

**Strongest reading.** Fig. 5 shows a clear correlation between prediction and target for all three phases, with scatter of order 10 wt%. The six quoted numbers cannot all be right. Severity is Minor: the Fig. 5 parity plots (Sec. 3.1) themselves show the correlation for all three phases, so the paper's conclusion stands once the numbers are corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5, Sec. 3.1; C-004
- **Would settle it:** The test-set predictions and targets, with R2 and RMSE recomputed per phase.
- **Summary:** LSM R2 and RMSE together imply a standard deviation above the 50 wt% maximum.

### B-02: Features preserve subtle signatures despite noise

**Claim (verbatim).** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution" (Sec. 3.1)

**Internal evidence.** Fig. 5 shows that compositional information survives hardware execution. Errors are several wt% to about 10 wt%, and points near 0 wt% target scatter upward, so trace phases are poorly resolved.

**Literature.** No outside source bears on this run.

**Alternatives.** The softmax constraint and the strong, mostly separated SOFC peaks may make the task easy for almost any feature map.

**Standard practice.** Comparison with noiseless features or a classical 18-feature map (P-5, P-15) would show what noise costs; none is given.

**Strongest reading.** Hardware-measured features retain enough information for major-phase wt% on simulated SOFC mixtures at roughly 10 wt% accuracy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Same test set scored with noiseless simulator features and with hardware features.
- **Summary:** Information survives, but subtle-signature preservation and noise tolerance are not isolated or measured.

### B-03: Identical battery scale-factor metrics

**Claim (verbatim).** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%." (Sec. 3.1, Fig. 6)

**Internal evidence.** The Fig. 6 clouds differ markedly: a pixel-based estimate from the panels gives rms residuals of about 0.10 (LCO), 0.21 (graphite), 0.16 (Al) and 0.07 (Cu) in scale-factor units (biased, as overlapping points count once). Identical per-phase R2 and RMSE are incompatible with this. On a 0-1 axis an RMSE of 0.1% would be 0.001, far below the visible scatter.

**Literature.** The evaluate() function in the released pre-training script pools RMSE over all phases and averages R2 over phases [C-004]. The released retraining script computes no test-set metrics.

**Alternatives.** The figure most likely prints one aggregate R2 and RMSE on every panel; the plotting code is not released, so this is an inference.

**Standard practice.** Per-phase metrics, as the caption says they are.

**Strongest reading.** An aggregate R2 near 0.94 and RMSE near 0.1 in scale-factor units (not percent) may describe the four phases together; phase-wise performance is unequal and worse for graphite and Al.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-004
- **Would settle it:** Per-phase R2 and RMSE with units.
- **Summary:** Visibly different scatter cannot give identical phase metrics, and 0.1% does not fit the plotted scatter.

### B-04: Circuit encodes spectral features, per scale factors

**Claim (verbatim).** "This confirms that the parameterised quantum circuit successfully encodes essential structural spectral features into low-dimensional observable space" (Sec. 3.1)

**Internal evidence.** The scale-factor head also receives the pattern maximum, a classical input. No run removes the circuit or replaces it.

**Literature.** Benchmark studies find that classical models often match or beat small quantum models and that removing entanglement often does not hurt [C-009].

**Defence.** The weight-fraction head receives only the 18 circuit observables (Sec. 2.1) and still recovers major phases (Figs. 5, 7, 8), so the observables do carry phase information. That does not come from Fig. 6, and it does not show that the circuit's transformation matters.

**Alternatives.** Peak maximum plus any 18 linear or quadratic summaries of the 64 bins may give the same performance.

**Standard practice.** An ablation with classical features of equal number (P-15).

**Strongest reading.** The 18 observables retain enough spectral information to recover major-phase weight fractions. Fig. 6 does not show what the circuit adds, since its head also receives the pattern maximum.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. 2.1, 3.1, Figs. 5, 7, 8; C-009
- **Would settle it:** Retrain the heads on a classical 18-feature projection, and on pattern maximum alone.
- **Summary:** The observables carry phase information; the circuit's own contribution is not isolated.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
