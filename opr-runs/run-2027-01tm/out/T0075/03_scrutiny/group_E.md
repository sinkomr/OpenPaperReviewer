# Phase 3: Group E, Active-learning performance

### E-01: Error halved

**Claim (verbatim).** "Within only four active learning iterations, the absolute predictive error is halved to ≈ 10%." (Abstract)

**Internal evidence.** Fig. 4(a) residuals (predicted minus actual): Run 18 69.0−47.9 = 21.1; Run 19 62.5−75.7 = −13.2; Run 20 59.7−73.4 = −13.7; Run 21 72.5−62.5 = 10.0. Fig. 4(b) reads 21.2, 13.3, 13.9, 10.1. The two sets agree to within the reading of the markers, so each point is one sample's error, not a mean; Fig. 4(a) residuals come from models trained on the other 20 growths, including later ones (for Run 21 this is the same as using only earlier growths). Sec. III D calls the quantity the "absolute prediction error" tracked over the iterations, and does not say how it was computed for Runs 18–20. Even if each was a forward prediction, the four errors are for four different samples, so a fall from 21 to 10 does not measure a change in the model. The "≈ 10%" is about 10 score points on a 0–100 scale. The whole-set MAE is 10.16, and the first 17 growths have a mean residual size of about 9.1 in the same plot.

**Literature.** Not needed.

**Alternatives.** Chance differences in how hard the four samples are to predict.

**Standard practice.** Learning curve on held-out data (P-12). Checklist: P-4, P-9, P-12.

**Strongest reading.** The errors on the four loop samples are about 21, 13, 14 and 10 score points, the last half the first.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); paper: Fig. 4(b)
- **Would settle it:** Refit after each of Runs 17–20 using only earlier data and report the error on a fixed held-out set.
- **Summary:** Fig. 4(b) shows one error per sample, matching the Fig. 4(a) residuals of Runs 18–21, not a fall in model error.

### E-02: Run 18 spike as exploration

**Claim (verbatim).** "this reflects the Expected Improvement (EI) acquisition function correctly managing the exploration-exploitation tradeoff. The algorithm deliberately probed a high-uncertainty region of the thermodynamic phase space to map uncharted growth boundaries." (Sec. III D, p. 7)

**Internal evidence.** Run 18's score (47.9) appears in Fig. 3(b) at 3.40 W, the power with the most points. Its flux is not identified, so an unexplored flux cannot be excluded.

**Literature.** Not needed.

**Alternatives.** Ordinary growth-to-growth scatter.

**Standard practice.** Pre-registered prediction for each proposal (P-12). Checklist: P-12.

**Strongest reading.** Run 18 was poorly predicted in hindsight.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 3(b); paper: Fig. 4(a)
- **Would settle it:** Report EI, predicted mean and spread at the Run 18 proposal before it was grown.
- **Summary:** The error is a retrospective residual, and Run 18 sits at a frequently sampled power.

### E-03: Proof against local optima

**Claim (verbatim).** "This rapid error reduction—halved within only four iterations—proves that the RF surrogate model successfully prevents premature convergence to local optima" (Sec. III D, p. 7)

**Internal evidence.** Fig. 4(b) is four single-sample errors (E-01), which cannot show whether a search converged early. Best score of Runs 18–21 is 75.7 against 84.8 before.

**Literature.** Benchmarks of optimisation use best-found value against random selection [C-011].

**Alternatives.** Four points falling by chance.

**Standard practice.** Optimisation trace with baseline (P-12). Checklist: P-12.

**Strongest reading.** Nothing about local optima is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Fig. 4(a); paper: Fig. 4(b)
- **Would settle it:** Compare best score against iteration with random and human choice over repeated campaigns.
- **Summary:** Four single-sample errors cannot test for premature convergence, and no loop run beat the earlier best.

### E-04: Window bounded by sharp transitions

**Claim (verbatim).** "our active learning loop rapidly navigates a complex optimization landscape to identify an optimum growth window bounded by sharp transitions." (Abstract)

**Internal evidence.** The best film (84.8) is historical. The window comes from an EI map (D-01) of a model without skill (C-05). No diffraction shows a phase change across any boundary. On the high-power side the measured films from 4.10 to 5.41 W mostly score 65–75 (two, at 4.10 and 4.93 W, score about 53), and below the window films at 3.15 and 3.33 W score about 68: Fig. 3(b) shows scatter, not a measured sharp edge.

**Literature.** Not needed.

**Alternatives.** Step-like tree output on noisy data.

**Standard practice.** Measured boundary (P-12). Checklist: P-4, P-8, P-12.

**Strongest reading.** A region near 3.4–3.5 W was sampled densely and contains the highest and some low scores.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-05, D-01
- **Basis:** paper: Fig. 3(b); paper: Fig. 3(c); paper: Fig. 4(a)
- **Would settle it:** Replicated growths across the proposed boundaries with phase identification.
- **Summary:** No loop growth improved on the best earlier film, and the boundaries are model steps without phase identification.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
