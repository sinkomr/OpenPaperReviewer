# Phase 3: Group G, Implications

### G-01: Feasibility of skewness estimation on measured spectra

**Check.** Follows from the paired results of D-01 and D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** follows from D-01 and D-02

### G-02: Route to efficient verification of ABC regions

**Claim (verbatim).** "This approach offers a potential route to more efficient verification of ABC-stacked regions during graphene device fabrication." (Abstract)

**Internal evidence.** T_acq counts integration only (Eq. 4); readout and stage time are not given, so the saving in mapping time is at most 10× and unquantified. No ABA/ABC decision is scored anywhere. On the displayed stack a map set everywhere to the reference mean has MAE 0.0079 at all pixels, against 0.0085 (C1) and 0.0076 (C3) at R≈10, so closeness to repeatability (E-03) does not show that a converted region would be found. Stack-flake slopes near 0.6 (Fig. 4d) and the near-uniform displayed stack leave open whether a converted region would be seen.

**Literature.** Stacking conversion during fabrication is documented [C-004, C-006].

**Alternatives.** A longer acquisition on a coarser grid, or spatial averaging, may give similar decisions.

**Standard practice.** Classification error on samples that contain known ABA and ABC regions, plus wall-clock mapping time (P-15, P-9).

**Strongest reading.** A promising way to shorten integration when mapping this skewness statistic, shown most clearly on bare flakes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 4, Fig. 4
- **Would settle it:** Sensitivity and specificity for ABC pixels on encapsulated stacks containing both stackings, with total map times.
- **Summary:** per-point integration is shorter; reliability of ABC verification is untested

## Group G summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
