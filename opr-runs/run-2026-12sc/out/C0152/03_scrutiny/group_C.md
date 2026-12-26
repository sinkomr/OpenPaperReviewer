# Phase 3: Group C: Specific heat and coupling

### C-01: specific-heat coefficients

**Check.** The fit matches Fig. 5a above Tc. An entropy-balance estimate from Fig. 5b (∫Cel/γT dT from 0 to 7.6 K ≈ 7.8 K against 7.6 K) is consistent within reading error, supporting γn. β2 is consistent with zero. The fit window is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Coefficients are consistent with the plot and entropy balance.

### C-02: isotropic s-wave gap

**Claim (verbatim).** "with a large isotropic s-wave superconducting gap." (Abstract; p.9-10; Fig. 5b)

**Internal evidence.** Cel/γT (Fig. 5b) is followed from about 2 K to the peak by a single-gap curve with Δ/kBTc = 2.01. The model curve drops at 6.8 ± 0.1 K, not at the quoted Tc = 7.7 K, and the data complete their transition only at about 7.6 K; the Tc used in the fit is not stated. Δ(T) as typeset is garbled.

**Literature.** [49] not opened.

**Alternatives.** A two-gap state (the paper's DFT calls the alloy multiband) or modest anisotropy; neither is fitted. Data stop near t ≈ 0.28, above the range that best separates gap structures.

**Standard practice.** Compare models with residuals; give Tc of the fit (P-5, P-8).

**Strongest reading.** A fully gapped state with strong-coupling Δ/kBTc ≈ 2 is consistent with the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** Specific heat below 1 K or penetration depth, with single- and two-gap fits and a stated Tc.
- **Summary:** Consistent with s-wave; isotropy is not tested and the fit's Tc does not match the quoted one.

### C-03: λ = 1.07

**Claim (verbatim).** "Specific-heat analysis indicates a strong electron-phonon coupling (λ = 1.07)" (Abstract; Eqs 16-18)

**Internal evidence.** Arithmetic reproduces: Eq. 16 with ωln = 115 K gives 1.975, and Eq. 18 with μ* = 0.13 gives λ = 1.07. But ωln is inferred from the same jump through an approximate strong-coupling formula, with Tc = 7.7 K (resistive). The usual McMillan route with the measured ΘD = 249 K, Tc = (ΘD/1.45) exp[−1.04(1+λ)/(λ − μ*(1+0.62λ))], gives λ ≈ 0.80 (my calculation). μ* = 0.10–0.15 moves the paper's value from 0.98 to 1.14. Table II's ±0.03 has no stated basis.

**Literature.** The McMillan form with ΘD/1.45 is as written in an opened preprint cited by the paper [C-006]; the Allen–Dynes form is the paper's Eq. 18.

**Alternatives.** Intermediate coupling, λ ≈ 0.8.

**Standard practice.** Cross-check ωln with the computed phonon spectrum, which the paper has but does not use (P-14).

**Strongest reading.** The large jump and Δ/kBTc indicate coupling beyond weak BCS; λ lies roughly between 0.8 and 1.1.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.8 ΘD; Eqs 16-18; C-006
- **Would settle it:** ωln from a computed α²F(ω), or tunnelling.
- **Summary:** λ depends on the route; the single value 1.07 is not established.

### C-04: D(EF)

**Check.** 3γ/(π²kB²) = 4.2264/2.357 = 1.79 states/eV per formula unit (one atom). This is the mass-enhanced value; the paper does not compare it with its DFT DOS.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
