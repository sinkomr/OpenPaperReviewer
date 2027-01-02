# Group B: device and linear spectrum

### B-01: multimode structure

**Check.** Fig. 1(c) shows three tunable modes measured over 0.04–0.46 Φ0; the idler modes 2 and 3 appear only as model points in Fig. 1(d), but gain with a sum-frequency pump implies that some lower-frequency partner exists.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Modes 6–8 are measured; lower modes are model values.

### B-02: fitted circuit parameters

**Claim (verbatim).** See registry (p. 2).

**Internal evidence.** The curves of Fig. 1(c) follow the data closely by eye. No residuals, uncertainties or parameter correlations are given; capacitances are fixed from HFSS. L_geo and L_J0 enter as L_geo + L_J0/c2, so they separate only through the flux dependence of c2, and are likely correlated. The text says modes 6–8 were fitted; the caption of Fig. 1(d) calls the squares, which include mode 5, anchors "used in the fit".

**Literature.** The unit-cell form follows [C-005].

**Alternatives.** Other (L_geo, L_J0, C) combinations could fit equally well; nothing in the paper excludes it.

**Standard practice.** Fit uncertainties and residuals (P-2); device parameters checked against junction resistance or geometry.

**Strongest reading.** The model with these values reproduces the three measured mode trajectories.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1(c,d)
- **Would settle it:** residuals and a parameter covariance, and which modes entered the fit.
- **Summary:** Values fit the modes but carry no uncertainties or uniqueness test.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
