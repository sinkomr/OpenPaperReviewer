# Phase 3: Group D, De-excitation fits and densities

### D-01: One-parameter fit

**Claim (verbatim).** "This one-parameter fit reproduces the measured flux dependence of ∆Γ↓ , including the comparable heights of the two peaks at the IFQ and the HFQ" (Sec. IV C, p. 7)

**Internal evidence.** Reproduced: x_qp = 3.5×10⁻⁶ from a weighted fit to the digitised points (paper 3.6×10⁻⁶). The curve gives 24.2 ms⁻¹ at 0 flux against a data median of 17.7, and 20.5 against 19.3 at half flux, so model peak ratio 0.85 against measured 1.1. Between 0.2 and 0.35 Φ0 the data lie about 2 ms⁻¹ above the curve. Reduced χ² is 4.7, taking the plotted bars as one standard deviation.

**Literature.** Not a literature question.

**Alternatives.** See E-01 for a model that fits more closely.

**Standard practice.** No residuals or goodness of fit (P-2). (P-7, P-10)

**Strongest reading.** With one free parameter the model gives two peaks of similar size and the right overall level, to within about 35 percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Would settle it:** Residuals and a goodness-of-fit figure for this and the alternative models.
- **Summary:** Qualitative shape and two peaks, but the IFQ peak is overshot by about 35 percent.

### D-02: Density agrees with transmon

**Check.** Refit gives 3.5×10⁻⁶; an approximate transmon calculation gives 2.8×10⁻⁶ (paper 3.0). The transmon value shares the same δΔ and Tqp.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both values reproduce (3.5 and 2.8×10⁻⁶).

### D-03: Mechanism of equal peaks

**Check.** Recomputed: at half flux δΔ = 1.72 GHz lowers the array term about sevenfold. 1.2 GHz against δΔ − hf01 = 1.44 GHz satisfies the condition only marginally. Whether the data require this mechanism is judged in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within the model with the measured gap difference this is what produces the suppression.

### D-04: Density ratio

**Claim (verbatim).** "The resulting value xarray /xsmall = 1.2 indicates that there is no appreciable imbalance between the QP densities in the two circuit elements." (Sec. IV C, p. 7)

**Internal evidence.** Reproduced exactly (1.20) at δΔ = 1.72 and Tqp = 1.2 GHz. Refits of the digitised data give: Tqp 0.9, 1.0, 1.4, 1.5 GHz → ratio 2.2, 1.7, 0.94, 0.85; δΔ 1.5, 1.6, 1.8, 1.9 GHz → 1.7, 1.4, 1.1, 1.0; δΔ = 0 → 0.16. No uncertainty or plot of the two-parameter fit is given.

**Literature.** Not a literature question.

**Alternatives.** Unequal densities with a smaller or no gap difference fit ΔΓ↓ as well or better; only the independent evidence on δΔ and Tqp disfavours them.

**Standard practice.** A ratio used in the abstract needs an uncertainty and a sensitivity table. (P-2, P-7, P-14)

**Strongest reading.** If δΔ is near 1.7-1.9 GHz and Tqp near 1.0-1.5 GHz, the injected densities agree to within a factor of about two.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV C; App. H, Table III
- **Would settle it:** The ratio with an uncertainty propagated from Tqp, δΔ and the fit, or an independent measurement that fixes δΔ and Tqp more tightly.
- **Summary:** The value reproduces but depends strongly on inputs that carry no uncertainty.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04
- Registry changes made in this phase: none
