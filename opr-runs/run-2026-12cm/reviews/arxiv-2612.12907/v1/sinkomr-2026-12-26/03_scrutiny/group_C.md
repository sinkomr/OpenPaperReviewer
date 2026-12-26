# Group C

### C-01: backing stays elastic

**Claim (verbatim).** "the backing is thin enough to allow for significant bending in the debonding region without reaching its elastic limit 11." (§2.3)

**Internal evidence.** Calculation from the paper's own numbers: surface strain in a bent sheet is h_b/(2R_c). With h_b = 127 µm and R_c from Fig. 17c: 0.86 % at 7.4 mm, 1.6 % at 4 mm, 2.2 % at 2.84 mm. With E_b = 72 GPa, staying elastic needs a yield stress of 0.62, 1.1 and 1.6 GPa. Recalled, not verified: the strongest aluminium alloys yield near 0.5–0.7 GPa and foil alloys much lower. R_c is a single-circle average, so the peak strain is higher.

**Literature.** Ref. 11 not obtained. Elastic–plastic peel analysis with subtraction of bending dissipation is established [C-002].

**Alternatives.** If the foil were elastic, it would need an extraordinary yield strength; no alloy or temper is given.

**Standard practice.** Peel-arm plasticity is normally checked (P-11). Calculation (estimate): elastic–plastic bending once costs about σ_Y h_b²/(4R) per unit area: at R = 3 mm, 134, 202 and 403 J/m² for σ_Y = 100, 150, 300 MPa; straightening into the vertical arm can add up to about as much again.

**Strongest reading.** The foil did not break and bends smoothly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2.3, Fig. 17c; C-002
- **Would settle it:** Tensile or bend–release test of the foil; inspect a peeled strip for residual curvature.
- **Summary:** Bending strains of 0.9–2.2 % are beyond the elastic range of aluminium.

### C-02: EFM predicts peel energy above 2000 J/m²

**Claim (verbatim).** "the Equivalent Fibril Model provides a very good estimation of the measured peeling energy in the strong adherence regime Γ > 2000 J/m2" (§5)

**Internal evidence.** Fig. 15 as plotted agrees within about 10 % for its 6 points above 2000 J/m². The stated inputs do not give those Γ_EFM values. Calculation: Eq. 7, a0∫σdε, on the Fig. 8 curves with ε_f from Fig. 17a and rate V ε_f/l_s. Taking only measured curves at a lower rate than required and stopping at their last point (a lower bound, no extrapolation): 3160 J/m² for the 5 mm/s points against plotted 1980–2350; 2480–2740 for 1 mm/s against 1320–1680; 470 against 300 at 0.05 mm/s. The bound exceeds the plotted value in 11 of 12 matched points (table in 05_methods.md). Required rates of 7–14 s⁻¹ and strains up to 7.2 also exceed the data (maximum 1.4 s⁻¹; 5.29 at that rate; Fig. 5 reaches about 0.8 s⁻¹), so the high-adherence points need an extrapolation that is not described. No adhesion-series points (including 3900–5000 J/m²) appear.

**Literature.** Ref. 9 finds the same form of model needs a fitted prefactor of five for thin tapes [C-001].

**Alternatives.** Possible explanations: a different ε_f, different stress data, or an unstated factor. None is given. Backing dissipation (C-01) is also inside the measured Γ.

**Standard practice.** Model inputs, extrapolation and any factor must be stated (P-2, P-12, P-13).

**Strongest reading.** Without a fitted factor, the model integral on the paper's curves is of the same order as the measured Γ (bound 1.1–1.5 times Γ at 2160–2810 J/m²) and rises with it. "Very good" agreement is contradicted by the recomputation; that narrower, order-of-magnitude statement stands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Eqs. 6–7, Figs. 8, 15, 17a,b; C-001
- **Would settle it:** Release the σ(ε) curves, ε_f, l_s and integration used for each Fig. 15 point.
- **Summary:** Accurate agreement in Fig. 15 cannot be reproduced; only order-of-magnitude agreement is shown.

### C-03: EFM underestimates at weak adherence

**Check.** Fig. 15 shows Γ above Γ_EFM up to about 1900 J/m². By the recomputation in C-02 the model is below the data only up to roughly 1100–1400 J/m² (ratio of bound to measured 0.52–0.59 at 905–1033 J/m²), and above it from about 1600 J/m².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 8, 15, 17
- **Would settle it:** As C-02.
- **Summary:** Underestimation is reproduced only at about 900–1100 J/m².

### C-04: scatter in Γ is real variation

**Check.** Within one velocity, for example 5 mm/s, ε_f is 6.3–6.6 over Γ 2160–2440 J/m² with error bars near ±0.65, so ε_f cannot resolve those differences. The correlation is driven by the spread across velocities. Both quantities come from the same specimens; no replicate analysis is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 17a
- **Would settle it:** Repeats at fixed velocity with independent uncertainties on Γ and ε_f.
- **Summary:** The correlation across velocities says nothing about the source of scatter at one velocity.

### C-05: rate dependence of Γ exceeds that of stress

**Check.** n = 0.23 (Fig. 11) and stress exponent 0.15 (Fig. 5) support a larger exponent for Γ, and ε_f rises with rate. The paper infers β = n − γ = 0.11 and notes that n = β + γ is "not strictly satisfied" when the measured 0.15 is used: 0.15 + γ (0.12–0.15) = 0.27–0.30 against 0.23. No uncertainties are given, and backing plasticity (C-01) also enters n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 9, §5
- **Would settle it:** Fitted exponents with uncertainties.
- **Summary:** Direction holds; the exponents do not add up, as the paper partly notes, and have no uncertainties.

### C-06: stable beyond the observed velocities

**Check.** An extrapolation of fitted trends outside 0.05–10 mm/s; a transition in ε_f or interfacial failure cannot be excluded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §5
- **Would settle it:** Peel tests at higher velocity.
- **Summary:** No data beyond the range.

### C-07: thin tapes needed a prefactor of five

**Check.** Ref. 9, read as arXiv:1807.11312: data and prediction agree "if the value of the peel prediction is multiplied by a dimensionless prefactor k = 5" [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited source reports this.

### C-08: no prefactor mismatch for foam tapes

**Claim (verbatim).** "for foam tapes there is no such mismatch in the large adherence energy regime." (§5)

**Internal evidence.** Rests on Fig. 15. By C-02 the lower bound on the area under the paper's curves is 1.1–1.5 times the measured Γ at 2160–2810 J/m² and 0.95 times at 3312, so the implied factor Γ/integral is at most about 0.7–0.9 (1.05 at 3312), before subtracting backing work.

**Literature.** Ref. 9 [C-001] for the thin-tape factor.

**Alternatives.** **Defence.** Fig. 15 agrees without a factor, and no factor near five is possible on these curves; that narrower statement is kept. A factor below one could reflect extrapolation error, inhomogeneous strain or an ε_f that overstates the average stretch.

**Standard practice.** A validation without free factor needs reproducible inputs (P-13).

**Strongest reading.** There is no underprediction by a factor near five; whether the factor is one is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 8, 15, 17a; C-001
- **Would settle it:** As C-02.
- **Summary:** No five-fold underprediction is seen, but the near-exact match is not reproducible.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
