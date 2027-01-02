# Phase 3: Group E: Theory

### E-01: Volume-average result of the model

**Check.** Given T_ch ≈ T_ph in the puddles and κ_ph ≫ κ_ch, summing Eqs. (2) and (3) gives Eq. (8) and its average gives Eq. (9). The requirement applies inside each puddle: with volume fraction f, the local κ_ch is the average (Fig. 8a, about 0.1–0.17 W/Km) divided by f, and f is not given. As a model statement with its stated assumptions it holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows for equilibrated puddles in a much better phonon conductor; the assumption is not checked numerically against the fit.

### E-02: Analytic small-field susceptibility

**Check.** Solving the radial problem independently gives χ⊥ = b(1 + (tanh R − R)/D)², D = (R² + 2) tanh R − 2R, identical to Eq. (A13); limits 1 and R⁴/25 confirmed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (A13) was reproduced, including both limits.

### E-03: Printed radial solutions

**Claim (verbatim).** "By solving the resulting radial DGL together with the boundary condition at r̃ = 1, we obtain" (App. A, Eq. (A12))

**Internal evidence.** The regular solution is proportional to (x cosh x − sinh x)/r³ with x = r̃ Reff, that is cosh x (x − tanh x)/r³. The printed form lacks cosh x. Correct: f0 = 1 + c0 (tanh x − x) cosh x/(r̃³ cosh Reff); f1 = b c1 (x − tanh x) cosh x/(r̃³ cosh Reff). A finite-difference check at Reff = 3 gives residuals of 4 to 42 for the printed forms and about 10⁻⁶ for the corrected ones. The surface values, and so Eq. (A13), are unaffected apart from the sign of f1.

**Literature.** Not needed.

**Alternatives.** A different variable definition does not remove the r dependence of the missing factor.

**Standard practice.** Printed solutions should satisfy the printed equations (P-10).

**Strongest reading.** Eq. (A13) is right; Eq. (A12) is misprinted. Related: Eq. (4) writes ∇p for a divergence, and p has the opposite sign to the dipole density P/V of Eqs. (A8)–(A9) as defined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (A6); paper: Eq. (A12)
- **Would settle it:** Correct Eq. (A12) and check the Mathematica code against it.
- **Summary:** Eq. (A12) as printed does not solve Eq. (A6); a cosh factor is missing and f1 has the wrong sign.

### E-04: Large and small puddle limits

**Check.** Follows from Eq. (A13). The authors' curves at intermediate μB were not checked against their code, which was not obtainable (H-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The small-radius limit is confirmed analytically; the numerical curves were not rerun.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
