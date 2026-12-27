# Group D: Tuning the loss and the corner-contrast metric

### D-01: Corner/noncorner ratios 2.677 and 7.671

**Check.** The two ratios (all noncorner nodes in the denominator) and the companion ratios 1.452 and 3.870 (lossless noncorner nodes only) are printed and attributed to SM S5. Readings from the 400-dpi maps agree with them. Fig. 4(d): corners ≈ 55, 45, 42, 33 Ω (mean 44 ± 6), other lossless nodes ≈ 8–25 Ω, so 44/3.87 ≈ 11 Ω is the implied mean, as seen. Fig. 4(c): corners ≈ 7–8.5 Ω (mean 7.8 ± 1), implied lossless mean 7.8/1.452 = 5.4 Ω, as seen. Calculation: 7.671/3.870 = 1.98 and 2.677/1.452 = 1.84; with 64 of 124 noncorner nodes grounded at |Zi| ≤ R (a tiny value), removing them from the denominator should raise the mean by about 1/(1 − 64/124) = 2.07 at most, so both factors are what the grounded nodes alone would produce. The "all noncorner" ratio is thus inflated by about 1.8–2 times by construction; the paper gives both versions and says which is which. No uncertainty or repeat is given for any ratio, and the raw data (Code Ocean) could not be opened here (P-3, P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratios agree with readings from the maps; the all-noncorner version is inflated about 1.8–2 times by grounded nodes, which the paper also reports separately.

### D-02: Enhanced corner contrast at stronger loss

**Claim (verbatim).** "Comparing two finite-loss configurations, we observe enhanced corner contrast at stronger patterned loss within the same predicted phase." (Abstract)

**Internal evidence.** Fig. 4(c), (d) and the ratios in D-01: corner/lossless-noncorner 3.87 at R = 6.61 mΩ (γ̄ ≈ 2.3×10³) against 1.45 at R = 100 mΩ (γ̄ ≈ 1.5×10²), a factor 2.67 (all-noncorner version 2.87). Absolute corner |Z| rises from ≈ 7.8 to ≈ 44 Ω, a factor ≈ 5.6 ± 1.5, for a 15-fold change in R. In Fig. 4(c) several interior nodes (≈ 9–10 Ω) are as large as the corners, so that map is only on average corner-enhanced, which the paper says ("substantial noncorner responses limit the contrast in (c)").

Calculation (my idealised model, η = 10⁻³, ωc): corner/lossless-noncorner = 4.4 at γ̄ = 152 and 750 at γ̄ = 2343, so the model predicts the same direction and a much larger factor; the corner |Z| scales as 1/R (355 Ω against 23 Ω) and the measured factor 5.6 is nearer to the model with η ≈ 0.1–0.3 (corner |Z| ratios of 5.3 at η = 0.1 and 2.8 at η = 0.3 between the two settings, from the sweep; low confidence).

**Literature.** The qualitative direction is expected from the theory in the paper itself (induced damping ∝ λ²/γ̄).

**Alternatives.** (1) Different boards or different resistor soldering for (c) and (d): the paper does not say whether one board with swapped resistors was used (Q on p. 3–4). (2) Frequency selection: maps are at ωc, where the measured resonance is shifted (the spectra in Fig. 4(c) peak at ω/ωc ≈ 0.85), so the ratio depends on each configuration's detuning. (3) Resistor tolerance: calculation in C-01 shows the loss ratio stays above 9.

**Standard practice.** An uncertainty on the ratio (repeat measurements or a second board), and more than two loss values to show a trend. Neither is given (P-20, P-21), but the paper claims no more than a comparison of two configurations and does not extend it to a trend, apart from the sentence "Along the present tuning path, stronger loss improves corner visibility" (p. 6).

**Strongest reading.** In this board, at ω = ωc, the corner contrast with respect to lossless noncorner nodes was about 2.7 times larger at R = 6.61 mΩ than at R = 100 mΩ. It is a two-point comparison without uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), (d); p. 5–6
- **Summary:** Corner contrast about 2.7 times larger at the stronger-loss setting; two points, one measurement each, no uncertainty.

### D-03: Damping proportional to λ²/γ̄ and consistency with Eq. (3)

**Claim (verbatim).** "The contrast difference between Figs. 4(c) and (d) is consistent with Eq. (3), although the measurements do not isolate a unique cause. In the strong-loss limit, eliminating the resistively grounded sublattices yields induced damping proportional to λ²/γ̄ in the retained subspace" (p. 6)

**Internal evidence.** Calculation (my reconstruction, k = 0): the retained eigenvalues have Im ε = −λ²/γ̄ to the precision of the diagonalisation: −0.0427 at γ̄ = 2343 against 100/2343 = 0.0427; −0.67 at γ̄ = 150 against 0.667. Eq. (3) is an identity (impedance is a sum over modes of weight over eigenvalue), so any contrast difference is "consistent" with it; the sentence is correctly hedged ("do not isolate a unique cause", "a qualitative explanation, not a quantitative fit", p. 6).

**Literature.** The modal-weight formula is attributed to Schomerus [C-009]; opened in Phase 7: the response is written through the biorthogonal spectral decomposition of the Green's function (mechanical system), which supports the form of Eq. (3).

**Alternatives.** Residual losses and noncorner modes, as the paper says.

**Standard practice.** A quantitative fit would be needed to claim the mechanism; the paper does not.

**Strongest reading.** The strong-loss scaling of the damping is correct as stated, and the paper's mechanism remains a qualitative suggestion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** The λ²/γ̄ damping is reproduced numerically; the sentence is hedged as a qualitative explanation.

### D-04: Corner-response threshold metric and Fig. 1(b) diamonds

**Claim (verbatim).** "Corner enhancement is quantified by the ratio of the mean impedance magnitude at the four corner nodes to the mean over all noncorner nodes, including edge nodes. The simulated corner-response threshold in Fig. 1(b) uses a ratio of at least 1.1 at ω = ωc" (p. 5)

**Internal evidence.** SM S5 (details) was not supplied. Diamonds read from Fig. 1(b) (300-dpi crop, ± 5 %): 4.1 (λ = 4), 7.2 (5), 9.7 (6), 17.5 (8), 31 (10).

Calculation (my idealised 4×4 model, η = 10⁻³, ωc, γ̄ step 0.5): with the metric as printed (all noncorner nodes) the ratio exceeds 1.1 already at γ̄ = 0.5 for every λ (2.2 at γ̄ = 19.8, λ = 10), because 64 of the 124 noncorner nodes are grounded and read near zero; with lossless noncorner nodes only (the version used on p. 6) the first γ̄ with ratio ≥ 1.1 is 4.0, 9.0, 16.5, 25.5 for λ = 4, 6, 8, 10. The diamonds follow the second set within 2–25 %. Under my reconstruction the printed definition cannot give the plotted threshold; the lossless-only one nearly does. The SM may define it otherwise. This rests on my own model and a plot reading.

**Standard practice.** A criterion defined identically in text, figure and SM (P-28).

**Strongest reading.** The threshold is a simulated visibility criterion, not an invariant; its definition cannot be confirmed without the SM.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. 1(b)
- **Would settle it:** SM S5, or a statement of which noncorner nodes enter the 1.1 criterion's denominator.
- **Summary:** The metric as printed would pass 1.1 at any loss in my model; the diamonds match the lossless-only version; SM S5 was not available.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
