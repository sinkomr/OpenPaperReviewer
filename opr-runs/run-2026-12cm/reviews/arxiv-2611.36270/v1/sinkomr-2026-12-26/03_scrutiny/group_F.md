# Group F: Model

### F-01: Analytic solution by linearization

**Claim (verbatim).** "it is possible to get an approximate solution analytically, by linearizing Eq (9)" (§III.F, p. 24)

**Internal evidence.** Linearizing τd/τd0 = exp(−f/f0) requires f/f0 ≪ 1, but Eq. 10 then gives f/f0 = Wi/(1+Wi), which tends to 1, and the results are used to Wi = 10⁴. Solving Eq. 9 without linearizing (with f/f0 = γ = γ̇τd, Na from Eq. 12, the paper’s σe formula, α = 0.05) gives σmax ≈ 1.61 G+ at Wi ≈ 35 and σmin ≈ 0.73 G+ at Wi ≈ 1900, against 0.67 G+ at Wi ≈ 4.8 and 0.21 G+ at Wi ≈ 250 for the linearized form. The paper says the full problem can be solved numerically but shows no such solution. A factor 3/2 is also dropped in f/f0 ≅ γ.

**Literature.** Michel et al. [C-009] is the cited transient-network precedent.

**Alternatives.** Not applicable.

**Standard practice.** Compare the approximation with the numerical solution (P-11).

**Strongest reading.** The linearized form is a qualitative interpolation that keeps non-monotonicity; the exact solution is non-monotonic too but with different numbers (α ≈ 0.3 would give σmax ≈ 0.7 G+).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 9–13
- **Would settle it:** Show the numerical solution of Eq. 9 beside Eq. 13.
- **Summary:** The approximation changes the peak stress by 2.4× and its position by 7×.

### F-02: Non-monotonic S-shaped flow curve

**Check.** Recomputed: with the σe formula the total stress is non-monotonic for α = 0.05 to 1, with both the linearized and the exact sticker law.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Non-monotonicity is robust to the approximation.

### F-03: Model curve at C = 15

**Claim (verbatim).** "We have set α = 0.05 for which the stress reaches a maximum value σ max ; 0.7G+ at γτ & d0 ; 4 ." (§III.F, p. 26, Fig. 6B)

**Internal evidence.** The sentence itself holds: with the stated formulas the maximum is 0.67 G+ at Wi ≈ 4.8. The figure offered for it does not: the curves of Figs. 6B and S6 are reproduced only if σe is evaluated at γ̇ = Wi·τd0 instead of Wi/τd0 (e.g. Wi = 10³: figure ≈0.75 G+; stated formula 0.28 G+; with γ̇ = 2400 s⁻¹ it gives 0.74). Using the stated formula, σmax stays 0.67 G+, σmin moves from 0.37 G+ at Wi 117 to 0.21 G+ at Wi 249, and the Maxwell-like end of the unstable range moves from Wi ≈ 830 (γ̇ ≈ 350 s⁻¹) to Wi ≈ 4700 (≈2000 s⁻¹), closer to the measured upturn. α = 0.05 is chosen by hand to give 0.7.

**Literature.** None needed.

**Alternatives.** Not applicable: arithmetic check.

**Standard practice.** Recompute the two figures (P-6).

**Strongest reading.** σmax ≈ 0.7 G+ for α = 0.05 holds; Fig. 6B does not plot the stated σe, so its minimum and upturn are wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 13, σe formula, Figs. 6B, S6
- **Would settle it:** Replot Figs. 6B and S6.
- **Summary:** The stated peak holds, but Figs. 6B and S6 plot the repulsive term at rates about 5.8× too high.

### F-04: Universal description

**Claim (verbatim).** "A microscopic model provides a physical interpretation of the shear-banding instability and a universal description of the flow properties in terms of the relaxation time and high frequency modulus." (Abstract)

**Internal evidence.** No model curve is overlaid on any measured flow curve. With the paper’s parameters at C = 15 the model gives ≈3 Pa at 10⁻³ s⁻¹ and ≈11 Pa at 10⁻² s⁻¹, against ≈9 and ≈26 Pa measured (Fig. 5A), and a low-rate slope near 1 for the sticker term against ≈0.5 measured. α is set by hand, σe is a three-term fit to the repulsive data that is not shown to scale with G+ or τ0, and the analytic form rests on the linearization (F-01).

**Literature.** Yao et al. [C-002] reach a similar bell-shaped overstress with an independent kinetic model.

**Alternatives.** Other bond-kinetics laws would also give a non-monotonic curve.

**Standard practice.** Model-data overlay across concentrations and temperatures (P-11).

**Strongest reading.** A minimal transient-bond model reproduces the qualitative non-monotonic mechanism; the empirical G+, τ0 collapse (Fig. 5E) is a separate result.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 5A, 6B; C-002
- **Would settle it:** Overlay the model on Fig. 5E with fixed α and state the deviation.
- **Summary:** Qualitative interpretation holds; a universal quantitative description is not shown.

### F-05: Finite lifetime allows banding

**Check.** The repulsive control of the same composition has linear profiles and a monotonic curve while the associative glass bands (Fig. 5); the model is non-monotonic for either sticker law (F-02). The claim says "can occur". A static-attraction experimental control does not exist, so the contrast with non-dynamic attraction rests on simulations (G-01).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Control and model support that transient bonds can produce banding.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
