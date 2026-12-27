# Group B: Temperature-dependent susceptibility and Curie-Weiss analysis

### B-01: No long-range order or spin freezing down to 1.8 K

**Check.** Fig. 2(a,b): χ(T) at 1 kOe rises monotonically on cooling to 1.8 K, with no peak, and ZFC and FC overlap, so no ordering or freezing is seen at T ≥ 1.8 K in that field. The measurement field (1 kOe = 0.1 T) gives a Zeeman energy μB H/kB = 0.67 K/T × 0.1 T = 0.067 K per μB, i.e. ≈ 0.7 K for a 10 μB moment, which is comparable to the dipolar scale (≈ 0.4 K, B-04) and could mask a weak low-field transition, and the lowest temperature is 1.8 K, so absence of ordering below this is not tested; the paper's wording ("down to 1.8 K", "up to 2 K") respects that limit. Neutron and heat-capacity evidence for no order to 75 mK exists for the Tb analogue only (C-002). The conclusion's wording "confirm no discernible bifurcation" also stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No peak or ZFC/FC split at 1 kOe down to 1.8 K, as stated; no claim is made below that.

### B-02: θ_CW = 18 K (Dy) and 20 K (Ho)

**Check.** Fig. 2 insets show straight χ^-1(T) lines over 190-300 K and the stated fit window; the fit values are given without uncertainty and with a single fit window. For rare-earth ions at 190-300 K, thermally populated CEF levels shift the intercept, so θ_CW from this window reflects CEF and exchange together; the Er analogue paper fits two windows (100-300 K and 10-30 K) and finds different θ and μ_eff, attributing the change to thermal population of CEF levels (C-001: "is believed to be caused by thermal population of CEF levels"). The positive sign (ferromagnetic-like) is stated but not discussed. The values as numbers stand as fit results; their use is judged in B-04. Confidence in the numbers is limited by the absence of uncertainty, fit-window dependence and sample-mass details.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 insets, Sec. III.B (p. 4); C-001
- **Would settle it:** fits over several windows with uncertainties, plus a low-T window, as done for the Er analogue.
- **Summary:** The fit values are shown but have no uncertainty and one window.

### B-03: μ_eff "close to the theoretical free-ion values"

**Check.** Recomputed free-ion values: Dy3+ (J = 15/2, g_J = 4/3): g_J √(J(J+1)) = 1.3333 × √63.75 = 1.3333 × 7.984 = 10.65 μB. Ho3+ (J = 8, g_J = 5/4): 1.25 × √72 = 1.25 × 8.485 = 10.61 μB. Observed 9.31 and 9.30 μB: ratios 9.31/10.65 = 0.874 and 9.30/10.61 = 0.877, i.e. 12.6% and 12.3% below, in C: 9.31²/8 = 10.83 vs 14.18 emu K/mol (a 24% difference in C). For comparison, the Er analogue's 100-300 K fit gave 9.02 μB against 9.58 μB for free Er3+ (6% lower), described by its authors as good agreement (C-001). The near-equality of the two values (9.31 and 9.30) is expected, since the free-ion values differ by only 0.4%. Possible contributors to a 12% deficit: CEF effects in the 190-300 K window, sample mass or molar mass, and a ≤ 3% RE2O3 impurity (A-04), none of which the paper discusses. "Close to" overstates a 12% deficit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B (p. 4); recomputation above; C-001
- **Would settle it:** the same fit over a window where CEF effects are quantified, with mass and molar-mass stated.
- **Summary:** μ_eff is about 12% below the free-ion values, which "close" understates.

### B-04: θ_CW and absence of order "suggest significant magnetic frustration"

**Internal evidence.** The frustration argument rests on (i) θ_CW = +18, +20 K and (ii) no ordering above 1.8 K. The usual frustration index f = |θ_CW|/T_N is not computed. With no T_N, the data give only f ≳ 18/1.8 = 10 (Dy) and 20/1.8 = 11 (Ho) if the sign of θ and its physical origin were exchange. They are not: (a) θ_CW is taken from 190-300 K, where CEF depopulation contributes (B-02); (b) it is positive, which is a net ferromagnetic-like sign and not the usual antiferromagnetic frustration signature; (c) high-temperature θ_CW has no definite relation to the exchange between the ground-state doublets. The "large frustration index" of [13] is for the Tb compound at different temperatures. The paper offers no measurement of exchange anisotropy or of the competing couplings that the title invokes.

**Literature.** Refs. [13], [15] show that the family can host frustrated or competing physics. [13]: Tb compound, no LRO down to 75 mK, no magnetic Bragg or diffuse scattering and f ≳ 95 (C-002, arXiv full text). [15]: Er compound, two-sublattice exchange with mixed ferro/antiferro tendencies in neutron-derived CEF and exchange analysis at ≈ 100 mK (C-001). Neither applies to Dy or Ho without measurement.

**Alternatives.** Single-ion CEF effects on θ_CW; simple absence of ordering above the lowest T because exchange and dipolar scales are below 1.8 K (dipolar energy between 10 μB moments at 5.4 Å is ≈ 0.4 K by (μ0/4π)μ²/r³ = 10^-7 × (9.27×10^-23)²/(5.445×10^-10)³ J ≈ 5×10^-24 J ≈ 0.4 K).

**Strongest reading.** Structure suggests a triangular geometry; no ordering is seen above 1.8 K; a frustration index could be at most bounded from below by about 10, and the sign and origin of θ_CW is unestablished.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B (p. 4), Fig. 2 insets; C-001; C-002
- **Would settle it:** low-T heat capacity and magnetization below 1.8 K (T_N or its absence) and a low-T Curie-Weiss analysis, as done in [15] and [13].
- **Summary:** θ_CW from 190-300 K, positive in sign, does not show frustration; no index is computed.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
