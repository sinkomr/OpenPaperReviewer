# Group D: Analytical beam model

### D-01: Beam formulas

**Check.** Re-derived by compatibility and Castigliano: M_C = FL(2L+H)/(4L+H), R = 3FL^2/(H(4L+H)); the bending and shear terms agree with Eqs. (22)-(25) and (33). Axial deformation is neglected, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp.21-22
- **Summary:** Re-derivation gives bending compliance L^3(H+L)/(3B(H+4L)) for the L frame and L^3/(12B)+L/S for the guided beam.

### D-02: Theory follows experiment

**Claim (verbatim).** "The theoretical modulus follows the experimental growth-dependent trend and slightly underpredicts the measured values at all time points, with deviations of approximately 2.4–8.1%." (p.7)

**Internal evidence.** Calculation. Eq. (13): E_eff = v_t E_t + v_f E_f(t). Eqs. (11)-(12), (25), (33), (34): k is proportional to E_eff when geometry and phase fractions are fixed, as p.21 says they were (G in proportion to E). Then E_th(t2)/E_th(t1) is at most E_f(t2)/E_f(t1). Day 30/20: theory 0.801/0.717 = 1.117; E_f 0.585/0.546 = 1.071. The theory is also not linear in E_f: successive slopes are 0.29, 0.17, 1.23, 2.15. Further, reaching 1.169 overall with E_f ratio 1.263 requires v_t E_t/v_f = 0.26 MPa, which for a TPU modulus of 10 MPa or more means a TPU volume fraction of about 3 % or less in a TPU-walled member. The values of E_t, v_t, H, L, I and the shear area are not given.

**Literature.** None needed.

**Alternatives.** Parameters changed between days, contrary to p.21; or G rose faster than E, not described (the bound holds for G proportional to E or constant).

**Standard practice.** Parameters must be listed to reproduce a prediction (P-2).

**Strongest reading.** The beam formulas are correct; the plotted predictions do not follow from the stated inputs, and they match moduli that are themselves in doubt (B-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.7; paper: p.20; paper: Fig. 3k-o; paper: Supplementary Note 1
- **Would settle it:** The code or spreadsheet with every parameter used for each day.
- **Summary:** With only E_f updated in a linear rule of mixtures, predicted ratios cannot exceed E_f ratios; theory rises 11.7 % from Day 20 to 30 while E_f rises 7.1 %.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
