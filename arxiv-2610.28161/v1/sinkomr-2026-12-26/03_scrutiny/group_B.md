# Group B: Pulse-shape model

### B-01: Three-body thermal network

**Check.** Eqs. 4.1–4.2 conserve energy: the source terms sum to ΔE(1−S) and ΔE·S. The fits (Table 2) effectively set the absorber–bath and carrier–bath conductances to zero, which is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A consistent linear three-node extension of the two-node model.

### B-02: Analytical solution

**Check.** Re-derived, and evaluated numerically from Table 4: peak A/B = 82.95, 3.18, 1.78 against 83.7, 2.97, 1.7 quoted, and Efit = 12.95, 1992, 275 mV against 12.9, 2100, 240 mV (differences consistent with rounded inputs). Eq. 4.10 omits "t" in the exponents of the last matrix, a typo.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The solution is correct and, with Table 4, reproduces Fig. 5.

### B-03: Reduction to the original model

**Claim (verbatim).** "The system reduces to the two component original model [...] if the absorber, thus also its couplings, and 𝑃ℓ , are removed" (Sec. 4, p.7)

**Internal evidence.** Removing the absorber and Pℓ does give the two-node equations. The next sentence says the limit is obtained by Pℓ = 0, η = 1, τa → ∞ (checkpoint 4 repeats it). Those only switch off the absorber source; G_ac stays in Eq. 4.1, so the absorber node still loads the carrier.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** A limit check should name G_ac → 0 as well (P-11).

**Strongest reading.** The original model is recovered when, in addition, G_ac = 0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4.1, p.7–8
- **Would settle it:** Add G_ac → 0 to the stated limit.
- **Summary:** The stated limit η = 1, τa → ∞, Pℓ = 0 does not remove the absorber coupling.

### B-04: Appendix A solution of the original model

**Check.** For arbitrary parameters, Eqs. A.8–A.10 equal an independent eigen-solution of A.1 to machine precision. The source paper [18] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A.8–A.10 agree numerically with a direct solution of A.1.

### B-05: Model explains the extra thermal component

**Claim (verbatim).** "The solution in Eq. (4.13) contains additional thermal components which play the role of the empirical second thermal component which was introduced in [16], hence it can explain the first observation" (Sec. 4.1, p.9)

**Internal evidence.** Eq. 4.13 has two thermal exponentials, so it can host an extra component. No fit to the 60 keV average pulse of [16], no residuals and no comparison with the two- or three-exponential forms is shown.

**Literature.** [16] found for that pulse a non-thermal lifetime of 3.12 ms and thermal times 10.5 and 75 ms (three-component fit, 328 ms window) [C-001]. From Table 4 the NaIce2 model has thermal-network times 0.62, 3.5 and 14.8 ms and τn′ = 2960 ms: no 75 ms time and a non-thermal lifetime about 950 times longer. The data sets differ (one event here, an average there).

**Alternatives.** Any third coupled body (glue or oil heat capacity) or two-component scintillation emission also yields an extra exponential.

**Standard practice.** Refit the same average pulse and compare residuals (P-15).

**Strongest reading.** A three-node network is able to produce an additional thermal exponential. That it is the one seen in [16] is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 4.13, Tables 3–4; C-001
- **Would settle it:** Fit of Eq. 4.11 to the average pulse of [16], with residuals and the resulting time constants beside those of [16].
- **Summary:** The model has a second thermal pole, but is never fitted to the pulse that showed the deviation.

### B-06: Second component without light absorption

**Check.** The three eigenvalues come from the conductances and capacities only, so Part B keeps both thermal exponentials when A_i = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The eigenvalues do not depend on Pℓ.

### B-07: Light-dominated limit of the light yield

**Check.** LY = κE_ℓc/(E_p+E_ℓc) → κ when E_ℓc ≫ E_p. Whether that regime holds is judged in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct given E_ℓc ≫ E_p and E_ℓb = κE_ℓc.

### B-08: Light can dominate at small S

**Check.** Pℓ/P0 = ξSτn′/[εη(1−S)τℓ] follows from Eq. 4.20. The NaIce6 fit is an example: S = 0.023 and peak A/B ≈ 3.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peak height depends on how fast the energy arrives, as stated.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05, B-06, B-07
- Registry changes made in this phase: none
