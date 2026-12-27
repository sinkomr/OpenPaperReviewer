# Phase 3: Group C: Learning curves and scaling

### C-01: predictions improve with D except DS

**Check.** In Fig. 4a the clouds narrow about the diagonal from D = 10 to 10,000; DS stays at about 0.5 for the Inverse NN. The DM panel at D = 1,000 shows an offset for Pv and Dm, so the trend is not uniform, which "most parameters" allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** The parity plots tighten with D, with DS as the stated exception.

### C-02: power-law scaling in all models

**Claim (verbatim).** "All models exhibited power-law scaling, with prediction errors decreasing with dataset size." (Abstract)

**Internal evidence.** Four points per model. My log-log refit gives slopes -0.206 +- 0.004 (forward, from the heights plotted in Fig. 4c,d; the rounded bar labels give 0.197 +- 0.012), -0.194 +- 0.010 (inverse) and -0.195 +- 0.023 (DM), standard errors on two degrees of freedom. Successive DM slopes are -0.26, -0.21 and -0.11: the curve flattens. No test set is described (size, selection, whether fixed across D), and no repeats or error bars are reported.

**Literature.** Learning curves in general show a small-data region, a power-law region and an error floor [C-005]; the DM points are compatible with the onset of a floor.

**Alternatives.** (1) Spots sharing a mixture on both sides of a split would lower errors; nothing excludes it. (2) At D = 10 the inverse net returns near-constant Pv and DV, so the first point reflects collapse, not a power-law regime. (3) DS is essentially unpredictable: a constant 0.5 guess for a uniform normalized variable gives MAE 0.25, contributing about 0.25/9 = 0.028 to the nine-parameter mean, a floor a pure power law cannot respect (calculation, assuming uniform DS).

**Standard practice.** Standard: a held-out set fixed beforehand, several random training draws per D, intermediate sizes, and a trivial-predictor baseline (P-19, P-6). The repeats and the split are needed for the claim; extra sizes are desirable.

**Strongest reading.** Errors of all three models decrease monotonically from D = 10 to 10,000, roughly linearly on log-log axes, for the forward and inverse nets.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d; Sec. 4.7; C-005
- **Would settle it:** Refit on a mixture-grouped held-out set with at least five training draws per size and more sizes, against a constant-predictor baseline.
- **Summary:** Errors fall steadily over four sizes, but no repeats or test set are reported; the DM curve bends.

### C-03: linear relationship wording

**Claim (verbatim).** "In each case, MAE exhibited an approximately linear relationship with dataset size, indicating power-law scaling" (Sec. 2.4)

**Internal evidence.** Fig. 4c values (0.31, 0.18, 0.12, 0.08 over three decades) are far from linear in D; the caption of Fig. 4 says linear on the log-log plot, which is what is meant.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Wording only.

**Strongest reading.** Linear on log-log axes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Add "on log-log axes".
- **Summary:** MAE against D is not linear; only the log-log plot is.

### C-04: exponents nearly identical

**Claim (verbatim).** "The scaling exponents were nearly identical across model architectures and prediction directions" (Introduction, p. 2)

**Internal evidence.** Fig. 4d gives 0.195, 0.194 and 0.206; my refit of the printed and plotted values reproduces them. 95% intervals from four points (t = 4.3) are about +-0.015 (forward), +-0.045 (inverse) and +-0.10 (DM), before any run-to-run scatter, which is not reported.

**Literature.** Method-independent slopes have been seen in other problems, and also broken by some architectures [C-002].

**Alternatives.** The DM exponent depends on the range fitted: about 0.26 for the first decade and 0.11 for the last. Forward errors are in absorptivity units and inverse errors in normalized parameter units, so only slopes, not sizes, can be compared.

**Standard practice.** Exponents should carry uncertainties from repeated training (P-20). The authors can reply that the fitted values do agree; but the paper draws architecture independence from that agreement (C-05), which needs their uncertainties.

**Strongest reading.** The three fitted exponents are close; a difference of order 0.05 to 0.1 between DM and the others is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d
- **Would settle it:** Exponents with intervals from repeated draws on a fixed test set.
- **Summary:** Fitted values agree (0.19 to 0.21) but are too loosely set to show equality.

### C-05: performance governed by data, not architecture

**Claim (verbatim).** "model performance is governed primarily by the quantity of experimental data" (Introduction, p. 2; also Sec. 2.4, 3)

**Internal evidence.** Within one architecture, error falls by about a factor of four over three decades of D. At fixed D, the two spectrum-to-parameter models differ by about 8 to 25% (0.31/0.38, 0.08/0.10).

**Literature.** Exponents often stay fixed across learning algorithms on one dataset, but equivariant networks changed the slope in a published case [C-002].

**Alternatives.** Similar slopes could come from the shared data limits: a label-noise or identifiability floor (DS), the composition constraint, or the common preprocessing. No experiment varies architecture, capacity or regularisation (P-8). "Quality" of data, which other passages add, is never varied.

**Standard practice.** An architecture sweep and a data-quality manipulation would be needed for the general form. Sec. 2.4 hedges ("suggest", "appears"), but the Introduction says "indicating".

**Strongest reading.** For these three models on this dataset, adding data lowered error at similar rates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d; C-002
- **Would settle it:** Learning curves for several architectures and capacities, and for data with controlled added noise.
- **Summary:** Data quantity matters strongly here; three untuned models cannot show architecture does not.

### C-06: scaling persists in non-ideal experimental data

**Claim (verbatim).** "demonstrating that scaling laws established for computational data persist in noisy, process-dependent experimental datasets" (Introduction, p. 2)

**Internal evidence.** Fig. 4 shows the trend on the measured data. The non-ideality is described qualitatively (inset of Fig. 2a); no replicate spread, failed fraction beyond the 27, or noise level is quantified, so how non-ideal the data are cannot be judged.

**Literature.** Power-law improvement is reported for computed materials data [C-001, C-003] and for experimental band gaps [C-006].

**Alternatives.** Much of the variation may be reproducible (process dependence the inputs capture) with little random noise; the paper does not separate them. The test-set questions of C-02 apply.

**Standard practice.** Repeating a few dozen nominal recipes would give the irreducible scatter and show where the curve must flatten.

**Strongest reading.** On this platform's data, error decreased with D in roughly power-law form over 10 to 10,000.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-001; C-006
- **Would settle it:** Replicate coatings to measure the noise floor, with the learning curve plotted against it.
- **Summary:** A decreasing, roughly power-law curve is shown for this dataset; the noise level is never measured.

### C-07: Fig. 4 MAE values

**Claim (verbatim).** "Mean absolute errors (MAEs) of the Forward NN, Inverse NN, and DM as functions of training dataset size." (Fig. 4c caption)

**Internal evidence.** Both y axes read "Absorptivity MAE", but the Inverse NN and DM predict parameters (normalized), as Sec. 2.4 says ("average MAE over all parameters"). The DM bar at D = 1,000 is labelled 0.18 while its height and the point in Fig. 4d are 0.13 +- 0.005.

**Literature.** None.

**Alternatives.** A typographical label error; the fit uses 0.13.

**Standard practice.** Axes should name the quantity and units (P-16).

**Strongest reading.** The plotted heights are the MAEs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Corrected axis labels and bar label.
- **Summary:** Axis says absorptivity MAE for parameter errors, and one bar label disagrees with its bar.

### C-08: framework for forecasting return

**Claim (verbatim).** "These results establish scaling laws as a quantitative framework for forecasting the return on experimental data generation" (Introduction, p. 2)

**Internal evidence.** No hold-out of the largest size tests a forecast. Fitting the first three DM points (slope about -0.23) would predict about 0.075 at D = 10,000 against 0.10 measured (calculation: local slopes of Fig. 4c values). No cost per sample is given. Measured design error (Fig. 5) is not monotonic in D.

**Literature.** Learning-curve extrapolation is an established idea, limited by error floors [C-005].

**Alternatives.** A floor from noise or unidentifiable parameters would make extrapolation optimistic.

**Standard practice.** A forecast should be validated out of range and given an uncertainty (P-4).

**Strongest reading.** The fitted curves give a rough interpolation of parameter MAE on this platform.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; Fig. 5c,e; C-005
- **Would settle it:** Fit on D up to 1,000 with repeats, then predict D = 10,000 with an interval and compare.
- **Summary:** The fits allow extrapolation of MAE, but no forecast is tested, and design performance does not follow them.

### C-09: DM errors larger than Inverse NN

**Check.** 0.38, 0.21, 0.13, 0.10 against 0.31, 0.18, 0.12, 0.08; for a stochastic sampler scored against one true recipe this is expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Summary:** DM bars are higher at every size.

## Group C summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
