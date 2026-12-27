# Group B: Upper critical field and normal-state parameters

### B-01: Nearly the same extrapolated Hc2 and ξ(0)

**Claim (verbatim).** "The two films have nearly the same extrapolated resistive upper critical field but exhibit a different response." (Abstract)

**Internal evidence.** Table II: μ0H50(0) = 0.655(2) T and 0.666(5) T (linear), 0.489(4) and 0.470(4) T (WHH). Recomputed S·Tc: 0.206 × 3.189 = 0.657 T and 0.313 × 2.125 = 0.665 T. ξ(0) = (Φ0/2πSTc)^½ recomputes to 22.4 and 22.2 nm. The statistical agreement (about 2%) is much tighter than the systematic spread: S moves by up to 7% with the fit window for the 90 Å film and the 10%/90% criteria give S = 0.20–0.24 and 0.26–0.35 T/K, so S·Tc is 0.64–0.77 T and 0.55–0.74 T, overlapping. The 90 Å data span only t > 0.9, so its μ0H50(0) is an extrapolation by a factor of 10 in 1 − t; the 122 Å data reach t = 0.6. Both are labelled 'resistive' and 'extrapolated'.

**Literature.** WHH [28] (C-001, abstract: Hc2 theory extended to Pauli paramagnetism and spin-orbit scattering; the dirty-limit curve is not in the abstract, and was recomputed in Phase 7 from the ψ-function form of S2: μ0H/(S Tc) is 0.925 of the linear 1 − t value at t = 0.6, i.e. 7.5% below as stated in S3, and 0.693 at t → 0); the Pauli limit check in S3 (5.9 and 3.9 T) is a ratio of the paper's numbers (1.84 T/K × Tc).

**Alternatives.** H50 is a resistive criterion; in an inhomogeneous film it is a mixture of local Hc2 values and need not equal a thermodynamic Hc2.

**Standard practice.** Giving criterion and extrapolation dependence, as the paper does (P-11, P-24).

**Strongest reading.** At the 10–20% level set by the criterion dependence, the two films have the same S·Tc and ξ(0) ≈ 22 nm; the equality to 2% in Table II is a statistical, not a systematic, statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** S·Tc and ξ(0) recompute; "nearly the same" holds within a 10–20% criterion dependence the paper reports.

### B-02: 122 Å data follow the linear GL form to t = 0.6

**Check.** Fig. 2c (300 dpi crop): the blue points lie on the line 1 − t down to t ≈ 0.6 within the marker size (about ±0.005 in μ0H50/STc). S3: WHH is 7.5% (about 20 mT) lower at t = 0.6, and its best fit has an RMS 2.4–3.6 times larger. The figure is a data plot, with the line drawn from the fit parameters, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c and S3 agree on a linear H50(T) to t = 0.6.

### B-03: D from the slope

**Check.** D = 4kB/(πeS): 4 × 1.3806e−23/(π × 1.6022e−19 × 0.206) = 5.33e−4 m²/s = 5.33 cm²/s (paper 5.34); with S = 0.313: 3.51 cm²/s (paper 3.50). The relation is the standard dirty-limit one; the source [34] (C-012) was only reached at abstract level and does not show it, so it is checked by recomputation (unverified source). The paper states in S7 that D here is that of the bilayer taken as one layer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** D values recompute from S; relation is standard but its source was not read in full.

### B-04: Lower bound on V resistivity

**Check.** ρ = R□ d_V: 3.10 Ω × 12.2 nm = 3.78 µΩ cm and 9.98 Ω × 9.0 nm = 8.98 µΩ cm, as stated. Because 1/R□ = 1/R_V + 1/R_Pd, R_V ≥ R□, so the bound is correct. R□ depends on the geometric factor (S1): I reproduced F = 4.194 (4.196) for the infinite sheet and 2.35–2.41 (2.385) and 2.196 (2.194) with an image contact at the edge, using the spacings in S1. The two contact rows differ by 18% and 30%, which the paper takes as the systematic uncertainty. Phase 7 reproduced F from S1 (4.194 and 3.093 for an infinite sheet; 2.35–2.41 and 2.196 with the image) and the sheet current K = 0.23–0.29 A/m (mean 0.24) of S1; confidence lowered from High to Medium because the numbers 3.8 and 9.0 µΩ cm inherit the 18–30% systematic uncertainty of R□ (S1), which an expert could weigh differently.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values recompute and the bound follows from parallel conduction; R□ carries an 18–30% geometric uncertainty (S1).

### B-05: Straight vortices and 2D fluctuations

**Check.** d_V = 12.2 and 9.0 nm against ξ(0) = 22 nm (in-plane) and ξS = 14 nm; thickness smaller than ξ gives straight vortices and 2D behaviour near Tc. The normal-to-film coherence length is assumed comparable, which the paper says is expected for cubic V. A tier-1 consequence; it matters only through D-04 and E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Thickness is below ξ for both films; the isotropy of ξ is assumed, as the paper states.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C, G), B-03 (F), B-04 (D, F)
- Registry changes made in this phase: none
