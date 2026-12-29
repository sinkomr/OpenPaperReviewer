# Group A

### A-01: Apolar harmonics

**Check.** Differentiating Eq. 3 returns Eq. 2. exp[-(v/2ωτd) sin 2ωt] has harmonics of 2ω only, leading amplitude v/(2ωτd) for large ωτd. Above threshold (v > 1) the linearisation diverges, which the paper states (P-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eqs. 1-3 at large frequency.

### A-02: Coefficient in Eq. 5

**Check.** Projecting K∂²θ/∂z² + PE = γ1 ∂θ/∂t with θ = A cos(πz/d) onto cos(πz/d): the integral of cos is 2d/π and of cos² is d/2, so γ1 dA/dt = -(π²K/d²)A + (4/π)PE, i.e. τd dA/dt = -A + (4/π)(τd/γ1)PE. The paper has π/2 (1.571 against 1.273, 23% high). Eq. 6 follows correctly from Eq. 5 and inherits the factor. No conclusion uses the absolute value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 4-6
- **Would settle it:** Correct the prefactor in Eqs. 5-7.
- **Summary:** The single-mode projection gives 4/π, not π/2.

### A-03: Properties of the polar solution

**Check.** Eq. 6 solves τd dA/dt + A = B sin ωt: amplitude B/√(1+ω²τd²), lag arctan(ωτd). The statement is about A, not the optical signal (see D-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 6 has these properties for the director amplitude.

### A-04: u0 ≃ 1e5 v

**Check.** u0/v = P/(Δε ε0 E0). With P = 0.06 C/m²: 6.8e2 for Δε = 10, E0 = 1 V/µm; 68 for Δε = 100, E0 = 1 V/µm; 6.8e4 for Δε = 10, E0 = 1e4 V/m. So u0 ≫ v holds, but "1e5" needs values that are not given (P-8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 7 and text, p. 4
- **Would settle it:** State Δε, E0 and K used.
- **Summary:** The ratio depends on unstated Δε and E0.

### A-05: Field below which polar torque dominates

**Check.** P/(Δε ε0) = 0.06/(1000 × 8.85e-12) = 6.8e6 V/m = 6.8 V/µm, consistent with "10 V/µm" as an order of magnitude. The measured DIO polarisation in [28] is 0.035-0.045 C/m² [C-005], giving 4-5 V/µm; drives here are at most 3 Vrms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude recomputes (about 7 V/µm).

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
