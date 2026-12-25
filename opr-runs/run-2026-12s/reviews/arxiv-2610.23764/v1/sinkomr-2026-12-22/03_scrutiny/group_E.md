# Group E: damping and mixing conductance

### E-01: Gilbert damping values

**Claim (verbatim).** "The fitted values of α are found to be 6.21 x 10-3, 6.59 x 10-3, 6.58 x 10-3 for Py/Pt reference, 30, and 40 nm Fe2O3 films, respectively." (p. 8)

**Internal evidence.** No linewidth-versus-frequency data, fit, ΔH0, temperature or uncertainty is shown, and the 100 nm value is absent. The values are asserted only.

**Literature.** Eq. 3 is the standard relation.

**Alternatives.** Two-magnon scattering or inhomogeneity would affect a fit whose data are not visible.

**Standard practice.** Show ΔH(f) with uncertainties (P-8).

**Strongest reading.** Values near 6–7e-3 are plausible for permalloy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Eq. 3
- **Would settle it:** ΔH(f) plots and fit uncertainties for all four stacks.
- **Summary:** Values are given with no data or error bars, and later claims rest on their differences.

### E-02: Damping enhancement from the spacer

**Claim (verbatim).** "The enhancement in damping relative to the Py/Pt reference is indicative of spin pumping that allows transfer of spin angular momentum from Py to Fe2O3 layer." (p. 8)

**Internal evidence.** The reference is Py/Pt, which already pumps spin into Pt. The increase with a spacer is 0.37–0.38e-3, about 6%, without uncertainty.

**Literature.** [34] isolates the pumping contribution by comparing with a Py layer lacking a spin sink [C-005].

**Alternatives.** Different Py growth surface, roughness, interfacial oxidation of Py on the oxide, or two-magnon scattering could raise damping. Putting an insulator between Py and a Pt sink would ordinarily be expected to lower the pumping into Pt, so an increase calls for explanation.

**Standard practice.** A bare Py or Py/non-sink reference (P-10).

**Strongest reading.** The reported α is slightly higher with the spacer than for Py/Pt.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; C-005
- **Would settle it:** Damping of Py grown directly on sapphire and on the oxide without Pt.
- **Summary:** The chosen reference cannot show pumping into the oxide.

### E-03: Effective spin mixing conductance

**Claim (verbatim).** "we obtain geff↑↓ ~ 6.15 x 1018 and 5.98 x 1018 m-2 for 30 and 40 nm α-Fe2O3 layers, respectively." (p. 8, Eq. 4)

**Internal evidence.** Calculation: 4π Ms tPy/(g μB) × Δα with Ms = 7.96e5 A/m, t = 3e-8 m reproduces 6.15 and 5.98e18 m^-2 with g = 2.0; with the fitted g = 2.03 they are 6.06 and 5.9e18.

**Literature.** The formula of [34] takes the damping difference against a layer without the sink [C-005].

**Alternatives.** The difference from Py/Pt measures whatever differs between two stacks that both contain Pt, not the conductance of the Py/oxide interface.

**Standard practice.** Correct reference and propagated uncertainty (P-8, P-10).

**Strongest reading.** The arithmetic is right; the numbers are not a spin mixing conductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Eq. 4; C-005
- **Would settle it:** Recompute against a sink-free Py reference with uncertainties.
- **Summary:** Eq. 4 applied with a reference that already has a Pt sink.

### E-04: Reduced transfer with thickness

**Claim (verbatim).** "The reduction in geff↑↓ with increasing α-Fe2O3 thickness is consistent with reduced spin-current transfer through the spacer." (p. 8)

**Internal evidence.** The two values differ by 3%, from α values that differ by 0.01e-3 (6.59 and 6.58), with no uncertainties. No 100 nm value is given.

**Literature.** No outside source needed.

**Alternatives.** Fit noise alone would give differences of this size; a typical linewidth fit is not that precise (judgement).

**Standard practice.** P-8.

**Strongest reading.** No thickness dependence of the damping is resolved. The sentence is worded as consistency only and neither the abstract nor the p. 8 summary uses it, so removing it leaves those conclusions standing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-03
- **Basis:** paper: p. 8
- **Would settle it:** Damping with uncertainties for 30, 40 and 100 nm.
- **Summary:** A 3% difference without error bars is not a trend.

### E-05: Definition of γ

**Claim (verbatim).** "where γ = gμB/h." (p. 5, Eq. 1)

**Internal evidence.** With γ = gμB/h, Eq. 1 as written gives fr = (γ/2π) ..., smaller than the data by 2π. With g = 2.03, gμB/h = 28.4 GHz/T; at 151 mT and Meff = 1.02 T, 28.4 × sqrt(0.151 × 1.171) = 11.9 GHz, matching the 12 GHz point. So γ/2π = gμB/h, that is γ = gμB/ħ.

**Literature.** Standard Kittel relation.

**Alternatives.** None.

**Standard practice.** Correct the definition.

**Strongest reading.** The fit itself used the right constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 2b
- **Would settle it:** Write γ = gμB/ħ.
- **Summary:** The stated γ is off by 2π.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
