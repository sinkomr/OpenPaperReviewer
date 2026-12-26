# Phase 3: Group B, Bias power and heat flow

### B-01: Bias power rises when wet

**Claim (verbatim).** "The device’s bias power in transition has a measured increase of 12 fW in the film state, with an additional 4 fW gained in the bulk state." (III A, p. 3; Figs. 2, 3)

Inset values 153.6 ± 0.9, 165.6 ± 0.6, 169.8 ± 0.7 fW give steps of 12.0 and 4.2 fW. Table I P0 values (154.4, 165.1, 170.4) agree. Fig. 3 shows repeated points in each state.

**Alternatives.** A slow drift is excluded by the flat values within each state and the steps at the fills.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; Table I
- **Summary:** Repeatable steps coincide with the fills.

### B-02: Change tied to the fills

**Check.** Two dry, three film and two bulk points are flat within their errors and step only at the filling periods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Steps, not a drift.

### B-03: Parasitic power as the whole explanation

**Claim (verbatim).** "Since we have shown that the superfluid significantly hinders phonon collection, a corresponding reduction in this parasitic power is expected and may explain all of the measured change in bias power." (IV A, p. 4)

**Test with the paper's own model (derivation).** If a temperature-independent parasitic power Q adds to the dry TES, the measured bias is P = P0(1 − (T/Tc)^β) − Q = (P0 − Q)(1 − (T/Tc')^β), with Tc'^β = Tc^β (P0 − Q)/P0. The form of Eq. A1 is unchanged, so the dry fit must return a lower Tc than a wet state free of Q: Tc(dry) = Tc(wet) (P0dry/P0wet)^(1/β). With Table I and β = 5 this predicts Tc(dry) = 53.08 mK from the film fit and 52.46 mK from the bulk fit. The measured value is 53.7 ± 0.1 mK: differences of 0.62 and 1.24 mK against a statistical uncertainty of about 0.14 mK on a difference (about 4 and 9 standard errors). The ±4 mK systematic is stated to be correlated between states and does not enter the difference.

The points in Fig. 6 show the same trend: the bulk-dry gap is about 16 fW at 19 mK, a few fW near 51 mK and gone near 53 mK, where a constant parasitic term would keep it.

**Alternatives.** A parasitic power that fell steeply as the silicon warmed could evade this; the paper offers no such dependence. Appendix A itself says that a removed load should change Tc, that no trend in Tc is seen, and that it cannot decide between the two explanations.

**Strongest reading.** A reduced parasitic power may contribute part of the change.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 6; Eq. A1
- **Would settle it:** A joint fit of the three states with a common Tc and a parasitic-power term, with its goodness of fit.
- **Summary:** The unchanged fitted Tc excludes a constant parasitic power as the whole cause.

### B-04: Unchanged Tc points to conduction

**Claim (verbatim).** "No trend in fits of Tc is observed, implying that the cooling is conductive." (App. A, p. 7)

Table I gives 53.7, 53.8, 53.5 mK. By the derivation in B-03, a removed constant load would shift Tc by about 0.6-1.2 mK; a change in the thermal coupling (same Tc) scales P0 only. The data favour the latter.

**Alternatives.** A temperature-dependent parasitic term is not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Summary:** Fits favour a coupling change over a constant load.

### B-05: Size expected from conduction

**Claim (verbatim).** "However, the magnitude of increase in P0 is larger than would be expected from excess conductive cooling alone." (App. A, p. 7)

No calculation or reference value for the conductive contribution of helium to the W sensor is given, so 'larger than expected' cannot be checked. It is one side of the tension the appendix reports.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A
- **Would settle it:** An estimate of the helium Kapitza conductance of the exposed W and Al areas at 54 mK.
- **Summary:** No estimate of the expected conductive term is shown.

### B-06: Dry heater fit

**Check.** β = 5.5 ± 0.2 ± 0.3 is 1.4 combined standard errors from 5, and the curve follows the points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Within 1.4 standard errors of 5.

### B-07: Conclusion on bias power

**Claim (verbatim).** "implying that the superfluid either increases thermal conduction or removes a source of parasitic power" (V, p. 6)

The helium-correlated rise (B-01) requires extra cooling or a removed load, and the paper does not choose. The analysis in B-03 favours conduction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; Table I
- **Summary:** The disjunction follows from the measured rise.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
