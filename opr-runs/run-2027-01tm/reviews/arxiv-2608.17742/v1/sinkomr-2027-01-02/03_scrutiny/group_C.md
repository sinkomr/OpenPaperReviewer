# Phase 3: Group C, Surrogate model

### C-01: Selection by lowest error

**Claim (verbatim).** "Based on the lowest LOOCV mean absolute error, we selected an RF model[38] surrogate model for the AL loop." (Sec. II D, p. 4)

**Internal evidence.** Sec. III A reports MAE 9.92 for GPR and 10.16 for RF. The same section states that GPR's error is marginally lower and sets the GPR fit aside as collapsed (C-03), so the departure from the stated rule is disclosed.

**Literature.** Not needed.

**Alternatives.** RF may have been preferred for its non-flat prediction; that is a different criterion from the one stated.

**Standard practice.** Selection rule stated before comparison (P-10). Checklist: P-4, P-10.

**Strongest reading.** RF had the lowest error among the fits that did not collapse to a constant; only these two models' errors are reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A
- **Would settle it:** State the actual selection rule and the errors of every model tried.
- **Summary:** GPR's error was lower (9.92 against 10.16); RF leads only once the collapsed GPR fit is set aside, as Sec. III A says.

### C-02: Comparison on 17 samples

**Claim (verbatim).** "Evaluated via LOOCV on the sparse 17-iteration dataset, GPR and RF yielded seemingly comparable Mean Absolute Errors MAE ≈ 9.92 and 10.16, respectively." (Sec. III A, p. 5–6)

**Internal evidence.** Fig. 4(a) is labelled N = 21, MAE = 10.16. From the 21 values read off it, predicting each score by the mean of the other 20 gives MAE 9.92; on the first 17 alone it gives 10.03. Fig. 3(b) shows 21 points and a flat GPR line at about 64.3, the mean of the 21 (64.28).

**Literature.** Not needed.

**Alternatives.** A coincidence of 9.92 is possible, but the 10.16 label with N = 21 is explicit.

**Standard practice.** Validation set stated correctly (P-7). Checklist: P-7, P-9.

**Strongest reading.** Both errors appear to be on all 21 growths, including the four the loop proposed. Correcting the count leaves the comparison and the later conclusions as they are, since Fig. 4(a) itself states N = 21.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); paper: Fig. 3(b)
- **Would settle it:** Report both errors computed on the 17 pre-loop growths only.
- **Summary:** 10.16 is the Fig. 4(a) value for N = 21, and 9.92 is reproduced by the leave-one-out mean of all 21 scores.

### C-03: GPR error is kernel collapse

**Check.** Fig. 3(b) shows a constant mean of about 64.3 with a constant ±2σ band; the error 9.92 equals the leave-one-out mean predictor. The same fact means RF (10.16) does no better than that predictor (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b)
- **Summary:** The GPR prediction is flat at the data mean along the plotted cut, and its error equals that of the mean.

### C-04: Why GPR flattened

**Claim (verbatim).** "the continuous radial basis function kernel of the GPR smoothed over these abrupt boundaries, flattening its predictions toward the global dataset mean." (Sec. III A, p. 6)

**Internal evidence.** At a single power of 3.40 W the scores are 48.0, 66.8, 75.8 and 79.3 (flux differs). No kernel hyperparameters, noise term or input scaling are reported.

**Literature.** A benchmark across materials datasets finds GPs with anisotropic kernels comparable to RF, and both better than an isotropic GP [C-011].

**Alternatives.** (1) Score scatter larger than any trend, so maximum likelihood returns the mean; (2) length scale pinned at a bound; (3) unscaled inputs. None is excluded.

**Standard practice.** A properly specified GP baseline (P-10). Checklist: P-8, P-10.

**Strongest reading.** This GPR fit returned a constant.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-011
- **Would settle it:** Fit a GP with anisotropic Matérn kernel and noise term, report fitted hyperparameters, and test on repeat growths.
- **Summary:** Noise or a degenerate fit explains a flat GP as well as sharp boundaries do.

### C-05: RF maps the landscape

**Claim (verbatim).** "the RF ensemble accurately mapped the underlying thermodynamic topology [blue line in Fig. 3(b)]." (Sec. III A, p. 6)

**Internal evidence.** From Fig. 4(a): MAE 10.19 (paper 10.16) against 9.92 for the leave-one-out mean; coefficient of determination −0.16; correlation 0.12. Paired bootstrap of the MAE difference: +0.3, 95% interval −2.1 to +2.9. A curve through training data in Fig. 3(b) is not a test of accuracy.

**Literature.** Cross-validation errors at small n carry wide uncertainty [C-012].

**Alternatives.** The step near 3.3 W in Fig. 3(b) can arise from a few low scores at 3.2–3.3 W fitted by trees, which always produce steps.

**Standard practice.** Baseline and uncertainty (P-4, P-9). Checklist: P-4, P-9.

**Strongest reading.** RF produces a non-flat fit; no out-of-sample skill is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Show LOOCV and forward errors below a mean predictor, with intervals, on more growths.
- **Summary:** Cross-validated RF predictions are no better than the mean of the other samples.

### C-06: Parity plot clustering

**Claim (verbatim).** "The data tightly clusters along the ideal 1:1 diagonal, with a global MAE of 10.16 on a 100-point scale." (Sec. III D, p. 6)

**Internal evidence.** Read from Fig. 4(a): r = 0.12; several points miss by 15–21, and only 10 of the 21 lie within the ±10 band. Scores span only 41–85 (standard deviation 11.8), so an MAE of 10 on "a 100-point scale" is the size of the spread.

**Literature.** Not needed.

**Alternatives.** None: the values are in the figure.

**Standard practice.** Baseline comparison (P-4). Checklist: P-2, P-4.

**Strongest reading.** The MAE is 10.16; the points do not cluster tightly on the diagonal.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Report R² and rank correlation with the parity plot.
- **Summary:** The correlation between predicted and actual scores is about 0.1.

### C-07: Regimes distinguishable

**Claim (verbatim).** "This precision is sufficient to reliably distinguish between optimal, moderate, and parasitic growth regimes under extreme data scarcity." (Sec. III D, p. 6)

**Internal evidence.** In Fig. 4(a) the best sample (84.8) is predicted 63.5, while samples scoring 52.6 and 47.9 are predicted 68–69: the ranking is inverted. Regime boundaries are never defined.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Classification test (P-4). Checklist: P-4.

**Strongest reading.** No reliable separation is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05, C-06
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** Define the three regimes by score and show a cross-validated confusion table.
- **Summary:** The best sample is predicted near 64 and a sample scoring 53 near 68.

### C-08: RF plus EI framework

**Claim (verbatim).** "we combine a random forest surrogate model capable of capturing highly non-linear phase transitions and thermodynamics constraints of the growth process with an expected improvement function to predict optimum growth parameters." (Abstract)

**Internal evidence.** The methods describe an unconstrained RF with EI; no thermodynamic constraint appears anywhere. No phase is identified on either side of the step in Fig. 3(b). The model shows no out-of-sample skill (C-05).

**Literature.** RF surrogates with EI-type acquisition are already benchmarked for materials optimisation [C-011].

**Alternatives.** Tree models give step-like curves on any noisy data.

**Standard practice.** Baseline (P-4). Checklist: P-4, P-6.

**Strongest reading.** An RF surrogate with an EI acquisition function was used to propose growths.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Sec. II D; paper: Fig. 4(a); C-011
- **Would settle it:** Demonstrate the capability on data with a known transition, and describe the constraint or drop the word.
- **Summary:** RF with EI was used; no phase transition is identified and no thermodynamic constraint is described.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
