# Group D: thermal and slowed-relaxation tests

### D-01: single-variable premise

**Check.** Elementary: if W and Δedge are functions of one variable and Δedge is invertible, W = g(Δedge). It constrains only one-variable descriptions; two or more independent slow variables escape it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Logically correct within its stated scope.

### D-02: heating would narrow the edge

**Claim (verbatim).** "Between 50 ps and 1 ns, the edge of a cooling sample would narrow by 1.1 to 1.3 K for each kelvin by which it moves back; the measured edge narrows by only 0.08 ± 0.17 K per kelvin" (p. 4)

**Internal evidence.** The measured slope from the end points, (0.747 − 0.685)/0.57 = 0.11 ± 0.18 K/K, agrees. The predicted 1.1–1.3 K/K is in Supplementary Figs. S12(a), S13 and is computed from a reconstructed profile Su that the main text does not show.

**Literature.** Not needed.

**Alternatives.** The end point at 50 ps is the widest of the 12 (C-01); the slope from 200 ps to 1 ns has the opposite sign.

**Standard practice.** The input profile should be shown.

**Strongest reading.** The measured width does not fall significantly.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2(c,e)
- **Would settle it:** the reconstructed Su and the heating calculation.
- **Summary:** The measured slope checks; the predicted one cannot be seen.

### D-03: heated edges compared with measured ones

**Claim (verbatim).** "Up to 200 ps the measured edges are narrower than a heated edge at the same displacement, and at 1 ns the measured edge is 0.68 K wide, against 0.46 K for heating." (p. 4)

**Internal evidence.** The prediction uses Su, not shown. **Calculation (this review):** shifting the static fit curve of Fig. 1(d), digitized from the vector figure (its derivative edge reproduces the 106.98 K static edge), and analysing Su(T) − Su(T+δT) by the paper's definitions gives Δedge = 0.15, 0.30, 0.42, 0.51, 0.61 K for δT = 0.3, 0.7, 1.2, 2, 5 K (at δT = 11 K, Δedge is 0.64–0.79 K, depending on the continuation below 102 K), with W = 0.45, 0.50, 0.59, 0.72, 1.01 K. The measured early displacement of 1.0–1.1 K is not reached for any δT tried, and at Δedge ≈ 0.5 K the heated width is ≈0.7 K, not 0.46 K. Assumptions: the fit curve stands for Su (its derivative edge here is 0.43 K, against 0.34–0.36 K for the data), and continuation below 102 K by a power law. A sharper Su could give other numbers, so this does not show the claim false.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show the profile and the predicted curves (P-13).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 1(d), Methods Eq. (4)
- **Would settle it:** Supplementary Note 10, Fig. S12(a) and the numerical Su.
- **Summary:** Not reproducible from the main-text static curve.

### D-04: uniform loss needed would be 30 %

**Check.** Rests on Supplementary Note 10, not available. In this review's reconstruction (D-03 assumptions) a 30 % uniform loss changes W by less than 0.02 K at matched δT ≥ 2 K, so the figure depends on the profile used.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary Note 10.
- **Summary:** Evidence is only in the missing supplement.

### D-05: spatial temperature distributions do not reproduce the profiles

**Check.** Methods say only that "tested depth and lateral distributions" change the width by under 0.1 K; which distributions, and the optical depths, are not in the main text. The pump spot (200 µm) is 2.5 times the probe spot (80 µm), so the fluence varies across the probe.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 10
- **Would settle it:** the tested distributions and their predicted profiles.
- **Summary:** Distributions tested are not described in the material available.

### D-06: relaxation times lengthen towards TN

**Check.** Fig. 3(d) shows τr rising from ≈0.6 ns far below TN to 3 ns at 1 K below, and τd rising from ≈8 ps to ≈180 ps; consistent with critical slowing reported for FePS3 [C-004, C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Clear trend in the plotted data.

### D-07: slowed model reproduces most of the late concentration

**Claim (verbatim).** "A slowed-recovery model built from these times (Methods) reproduces the recovery of the displacement and most of the concentration of the suppression just below TN at late delays" (p. 4)

**Internal evidence.** In Fig. 3(e) at 105.5 K the model gives about 2.2, 2.6 and 3.4 at 500, 700, 1000 ps against 2.4, 4.4 and 4.6 (± ~1): of the excess over 1 that is about 90 %, 50 % and 65 %. At early delays it gives 0.7 against 1.9. The displacement comparison is in the supplement. The delay-trace τr used (≈0.7 ns far below TN) is about half the 1.4 ns that the sweeps give for the same deep demagnetization from 200 ps; the paper does not discuss this, and the fluence of the delay traces is not stated.

**Literature.** Not needed.

**Alternatives.** Different fluence or fit window for the traces.

**Standard practice.** Kinetic inputs consistent with the data modelled (P-17).

**Strongest reading.** The model gives the late rise of the concentration, roughly half to most of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d,e); p. 3
- **Would settle it:** the trace fluence and a model run with the sweep-derived decay.
- **Summary:** Holds qualitatively; underpredicts at 700 ps and before 10 ps.

### D-08: slowed model edge narrows to a third

**Check.** Only in Supplementary Fig. S12(b); not available. The rate mismatch noted under D-07 bears on when the narrowing would occur.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 10
- **Would settle it:** Supplementary Fig. S12(b) and the model inputs.
- **Summary:** Predicted widths are not in the material supplied.

### D-09: contrary to thermal and slowed models

**Claim (verbatim).** "contrary to the predictions of the thermal and critically slowed relaxation models considered here, the edge stays broad" (Abstract)

**Internal evidence.** That the edge stays broad is shown (C-01). The predictions it is contrasted with are all in the supplement (D-02, D-03, D-08), and this review could not reproduce the thermal one from Fig. 1(d) (D-03). The paper limits the claim to the models it considered.

**Literature.** Not needed.

**Alternatives.** Additive pre-pulse component (A-05) is not among the models tested.

**Standard practice.** Show the model curves beside the data in the main results (P-13).

**Strongest reading.** The edge does not sharpen; whether the stated models require sharpening cannot be checked here, though it is qualitatively plausible.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3–4; Supplementary Figs. S12, S13 (not supplied)
- **Would settle it:** the supplement with the model profiles and their code.
- **Summary:** The model predictions are only in the missing supplement.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 6 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: none
