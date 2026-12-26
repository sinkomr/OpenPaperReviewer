# Group B: Josephson origin of the zero-bias peak

### B-01: A zero-bias enhancement is observed

**Check.** Visible in the inset of Fig. 1c (up to ≈ 38 nS, growing with 1/R_J) and in the O-site spectra of Fig. 3a.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 3a
- **Summary:** The peak is plainly visible and grows with junction conductance.

### B-02: Approximately quadratic in junction conductance

**Claim (verbatim).** "whose approximately quadratic dependence on junction conductance" (abstract; Fig. 1d)

**Internal evidence.** Digitizing 15 points of Fig. 1d gives a power-law exponent of 1.79 ± 0.04 in 1/R_J. A line through the origin in 1/R_J² (slope ≈ 1.56 nS/µS²) leaves a systematic residual: points between 1.7 and 9 µS² lie about 8-28 % high, points above 14 µS² slightly low. Adding a linear term, g0 = 1.25/R² + 1.29/R (nS, µS), removes most of it. "Approximately quadratic" describes this. The y axis reads "g0 (µS)" but the values are nS (compare the inset of Fig. 1c): a labelling error. Only one position is shown.

**Literature.** g0 ∝ I_c² ∝ G_N² is the expected phase-diffusive scaling [C-001].

**Alternatives.** A linear quasiparticle or sub-gap leakage term would lower the apparent exponent, as seen; it is not subtracted or discussed. Two-electron (Andreev-type) processes also scale roughly as transparency squared, so the exponent alone does not identify Josephson tunneling.

**Standard practice.** A background-inclusive fit and a second position (P-5, P-11) would be normal; neither changes the claim.

**Strongest reading.** g0 rises close to quadratically, with a smaller linear component.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-001
- **Summary:** Exponent about 1.8; "approximately quadratic" holds, with an unreported linear part.

### B-03: Consistent with phase-diffusive Josephson tunneling

**Claim (verbatim).** "is consistent with phase-diffusive Josephson tunneling." (abstract)

**Internal evidence.** Peak at zero bias, near-G² scaling, U-shaped SIS background. Order of magnitude: k_B T = 8.617e-5 eV/K × 1.6 K = 138 µeV. E_J = ħI_c/2e = 2.05 µeV per nA of I_c. Assuming, generously, I_c R_J ≲ 1 mV (below the Pb gap), at R_J = 0.2 MΩ I_c ≲ 5 nA and E_J ≲ 10 µeV, far below k_B T. The regime is as stated.

**Literature.** Phase-diffusive behaviour in STM junctions with this scaling is established [C-001], and is reported for Pb-type tips on cuprates [C-007].

**Alternatives.** Andreev processes: see B-02. A normal-state zero-bias anomaly would not need a superconducting tip; no normal-tip or above-T_c control is shown (P-3). The wording "consistent with" claims no exclusion.

**Standard practice.** Fits of I(V) to the Ivanchenko-Zil'berman form would strengthen it (optional).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c,d; C-001
- **Summary:** Energy scales and scaling fit the phase-diffusive regime.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
