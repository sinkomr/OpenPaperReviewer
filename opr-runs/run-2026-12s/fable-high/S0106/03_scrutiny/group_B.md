# Group B: Synthetic data and test-set performance

Passages re-read for this group: Sec. 2.2 (pp. 3–5), Sec. 3.1 (pp. 7–8), Table 1, Eqs. (1)–(2), and Figs. 4, 5 and 6 viewed as extracted images at native resolution.

### B-01: Weight-fraction labels from scale factor, cell volume and cell mass

**Check.** Eq. (2) is w_i = m_i s_i V_i M_i / Σ_j m_j s_j V_j M_j with M_i "the unit-cell mass". With the effective scale factor S_i = m_i s_i and unit-cell mass equal to Z times the formula mass, this is the standard relation W_p = S_p(ZMV)_p / Σ_i S_i(ZMV)_i, read in this run in the abstract of Hill and Howard [C-007] (P-26). The paper's own reference [16] could not be opened. The relation assumes all phases are crystalline and identified, which holds by construction for synthetic mixtures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (2); C-007
- **Summary:** Eq. (2) is the standard scale × cell mass × cell volume relation for weight fractions.

### B-02: Rwp of the mean-pattern refinements

**Claim (verbatim).** "yielding baseline fits shown in Figure 4 (Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively)" (Sec. 3.1, p. 7)

**Internal evidence.** Fig. 4 shows both fits with difference curves. The values cannot be recomputed from the figure (no intensity scale), but they are in keeping with it: the battery difference curve has large excursions at the LCO peak near 2.05° and the Cu peak near 4.64°, and the top observed point of the 2.05° peak lies above the calculated curve. The paper reports the numbers without comment.

**Literature.** The refinement guidelines read in this run [C-008] list the interpretation of R values and the background, peak-shape and structural models among the things a refinement report covers; the paper gives none of these for either fit (P-25).

**Alternatives.** Not applicable: this is a reported index.

**Standard practice.** The reported values are plain. What they imply for the use of Rietveld results as the reference is judged under F-04 and in `05_methods.md`, Topic 4: the battery window (2θ = 1.79–4.70°) holds a single reflection marker each for Al and Cu (Fig. 4), and a weighted-profile residual of 28.1% is a loose fit.

**Strongest reading.** The mean-pattern fits have the stated agreement indices.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1; Fig. 4
- **Summary:** The stated Rwp values are consistent with the residuals visible in Fig. 4; the paper gives no further detail of the refinements.

### B-03: R² and RMSE for SOFC weight fractions on the test set

**Claim (verbatim).** "The model recorded coefficients of determination … of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively." (Sec. 3.1, p. 7)

**Internal evidence.** The six numbers match the panel titles of Fig. 5. The first panel is titled "LCO", a battery phase; by the caption and the text it is LSM (P-17). Neither R² nor the "%" of the RMSE is defined; the axes are in wt.%, so the RMSE is read as wt.% (P-3).

Recomputation (P-14, P-16). If R² is the usual coefficient of determination, R² = 1 − MSE/Var(target), then Var(target) = RMSE²/(1 − R²). For a variable confined to [0, 100] the variance cannot exceed 100²/4 = 2500 wt.%² (for X in [a, b], (X − a)(b − X) ≥ 0 gives Var ≤ (b − a)²/4).

| Phase | RMSE | R² | Implied Var (wt.%²) | Implied SD (wt.%) |
|---|---|---|---|---|
| LSM | 9.9 | 0.963 | 98.0/0.037 = 2649 | 51.5 |
| YSZ | 6.2 | 0.968 | 38.4/0.032 = 1201 | 34.7 |
| NiO | 7.4 | 0.895 | 54.8/0.105 = 522 | 22.8 |

The LSM pair needs a target variance above the maximum possible; with the most favourable rounding (RMSE 9.85, R² 0.9625) it is still 2587 > 2500. The LSM values therefore cannot both be the standard quantities for the plotted data. The YSZ and NiO pairs are possible.

**Literature.** Not applicable.

**Alternatives.** R² may be a squared correlation coefficient, or the two statistics may come from different subsets; the paper does not say.

**Standard practice.** Test metrics are normally defined and shown for every output; the battery weight-fraction model has none (P-20).

**Strongest reading.** On 2,000 held-out synthetic patterns, hardware-derived features give weight fractions that follow the targets with root-mean-square errors of roughly 6–10 wt.% (a pixel-based estimate from Fig. 5 gives 8 ± 2 wt.% per panel).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; Fig. 5 panel titles
- **Would settle it:** The definitions of R² and RMSE, and the per-phase values recomputed from the released test predictions.
- **Summary:** The printed values match Fig. 5, but R² = 0.963 with RMSE = 9.9 wt.% is arithmetically impossible on a 0–100 scale; the first panel is mislabelled LCO.

### B-04: The features preserve subtle signatures despite hardware noise

**Claim (verbatim).** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor." (Sec. 3.1, p. 7)

**Internal evidence.** Fig. 5 shows that heads fitted to hardware features recover three weight fractions with errors of 6–10 wt.% (B-03). That is evidence that the features carry composition information. It is not evidence of how much was lost to hardware noise, because no result from noiseless or exactly computed features is given for comparison (P-6, P-23).

**Literature.** A benchmark study read in this run [C-009] found that classical models generally matched or beat quantum classifiers on small tasks, which is why a classical reference is the expected control (P-22).

**Alternatives.** (1) The task is low-dimensional. A three-phase mixture with nearly fixed peak positions is, to first order, a linear combination of three reference patterns; almost any 18 independent projections of the 64 bins would let an MLP recover three fractions. Nothing in the paper excludes this. (2) Errors of 6–10 wt.% are not "subtle" discrimination; trace phases (the U(0, 0.02) coefficients of Sec. 2.2) lie inside the scatter at the origin of each panel.

**Standard practice.** The same heads trained on (a) exactly simulated features and (b) a classical 18-dimensional reduction such as principal components would bracket the result.

**Strongest reading.** Features measured on the processor retain enough information for a classical network to estimate the weight fractions of a three-phase synthetic mixture to within about 6–10 wt.%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Sec. 3.1
- **Would settle it:** Test metrics for the same heads on exactly computed features and on 18 principal components of the 64 bins.
- **Summary:** Fig. 5 shows the features carry composition information to 6–10 wt.%; "subtle" and "despite" noise are untested without a noiseless or classical reference.

### B-05: Uniform R² = 0.943 and RMSE = 0.1% for all four scale factors

**Claim (verbatim).** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%." (Sec. 3.1, p. 7)

**Internal evidence.** All four panel titles of Fig. 6 print "R2=0.943, RMSE=0.1%", and the caption calls them "phase-wise" values. The panels do not show the same quality of fit (P-17, P-21). Cu is a narrow band along the diagonal. Graphite is a broad cloud, with predictions near 0.01 for targets up to about 0.6. Al shows the same floor and a row of predictions at about 0.82. Four data sets this different cannot share one R² to three digits.

The RMSE is also inconsistent with the plots (P-14, P-16). Axes run from 0 to 1. A pixel-based estimate from the extracted image gives root-mean-square residuals of about 0.10 (LCO), 0.20 (graphite) and 0.15 (Al), each ±30%, with Cu visibly smallest at about 0.05; the same procedure on Fig. 5 came within 25% of the printed values. Read as 0.1% of the plotted range (0.001), the stated RMSE is 50 to 200 times too small. And R² = 0.943 with RMSE = 0.001 would imply a target standard deviation of 0.001/√0.057 = 0.004, whereas the targets span 0 to 1.

**Literature.** Not applicable.

**Alternatives.** The printed pair may be one statistic pooled over all phases, or in other units, copied to every panel. Either way it is not what the text and caption say it is.

**Standard practice.** Per-output metrics on the test set, with units.

**Strongest reading.** On the synthetic test set the Cu and LCO scale factors are predicted with moderate scatter and the graphite and Al scale factors poorly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, the four panels against their identical titles; Sec. 3.1
- **Would settle it:** R² and RMSE recomputed per phase from the released test predictions, with units.
- **Summary:** Fig. 6 shows four visibly different scatters under identical titles; residuals of 0.05–0.2 on a 0–1 scale cannot give RMSE = 0.1% or one shared R².

### B-06: "Exceptional linear fidelity" of scale-factor predictions

**Claim (verbatim).** "Scale factor predictions, which rely on concatenating the global pattern maximum with the extracted quantum feature set, similarly maintained exceptional linear fidelity across the synthetic lithium-ion battery validation set (Figure 6)." (Sec. 3.1, p. 7)

**Internal evidence.** Fig. 6 shows a clear linear relation for Cu and a reasonable one for LCO. For graphite and Al the relation is loose, with a floor of near-zero predictions for non-zero targets and, for Al, a plateau near 0.82 (B-05).

**Literature.** Not applicable.

**Alternatives.** Because each pattern is normalised to unit length before encoding (Eq. 4), the circuit features carry no absolute intensity; that enters only through the single classical input, the pattern maximum. The maximum is set by whichever phase has the strongest peak, which would explain good results for the dominant scatterers and poor ones for the others. The paper offers no test of this (P-8).

**Standard practice.** As for B-05.

**Strongest reading.** The predictions are linear in the targets for Cu and LCO; for graphite and Al they are not close to linear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Per-phase metrics, and the same heads given the pattern maximum alone.
- **Summary:** Fig. 6 shows a tight linear relation for Cu and LCO only; graphite and Al scatter widely with a floor and a plateau.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (F-04); B-03, B-04 (F-02, F-06); B-05 (E-07)
- Registry changes made in this phase: none
