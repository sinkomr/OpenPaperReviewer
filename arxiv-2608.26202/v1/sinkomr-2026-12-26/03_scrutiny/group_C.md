# Scrutiny, group C: Measurement and analysis

### C-01: α from a sigmoid fit

**Claim (verbatim).** "For each flavor, α was extracted from fitting a sigmoid to the R(T ) transition." (Sec. 3)

**Internal evidence.** No R(T) data, fit or residual appears. For a logistic R = R_n/(1+exp(-(T-T_c)/w)), α = (T/w)(1-f) with f = R/R_n, so α at f = 0.1, 0.5, 0.9 is 0.9, 0.5, 0.1 times T_c/w: a ninefold range. If α is taken at midpoint with T_c ≈ 0.51 K, α = 541 means w = 0.47 mK and a 10-90% width of 4.4w = 2.1 mK; α = 26.4 means w = 9.7 mK and width 42 mK (this review's calculation). α12/α13 sit far from the rest; Fig. 10 has an α10 value near zero and α8 and α11 values above 1100 that are not discussed.

**Literature.** Irwin & Hilton [13] not opened [C-006].

**Alternatives.** A two-step transition fitted by one sigmoid, thermometer lag, or a residual resistance would distort α.

**Standard practice.** R(T) curves with fits, stated evaluation point and current (P-11, P-12).

**Strongest reading.** Medians from one fitting procedure can rank flavors, if the procedure fits all of them equally well.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3; Fig. 10
- **Would settle it:** Publish representative R(T) curves with fits per flavor, the value of R/R_n used, the current, and the exclusion rule.
- **Summary:** The evaluation point, fit form, curves and exclusion rules are not given, so the α values cannot be checked.

### C-02: Sweep directions agree within 17%

**Claim (verbatim).** "The two temperature sweep directions agree to within 17%." (Sec. 3)

**Internal evidence.** Table 1 and Fig. 10 are down-sweep only. It is not said whether 17% refers to α, to T_c, per detector or per median.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Show both sweeps (P-6).

**Strongest reading.** The authors report some quantity agrees to 17%.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3
- **Would settle it:** Table of up-sweep and down-sweep medians.
- **Summary:** Only down-sweep results are given, and the compared quantity is not named.

### C-03: Cause of the sweep difference

**Claim (verbatim).** "The larger discrepancy is understood and exists because at the start of the sweep, the detectors are in different states." (Sec. 3)

**Internal evidence.** Explanation only. "Larger" has no antecedent.

**Literature.** None cited.

**Alternatives.** Thermal lag between thermometer and wafer at finite sweep rate; self-heating by the bias; trapped flux.

**Standard practice.** Repeat at several sweep rates and bias currents (P-5).

**Strongest reading.** Up and down sweeps differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3
- **Would settle it:** Sweeps at two or more rates and bias levels.
- **Summary:** No test is shown that separates initial-state effects from thermometer lag or self-heating.

### C-04: T_c band

**Claim (verbatim).** "Tc was measured across all flavors and ranged 504–515 mK. The narrow band indicates that the softening mechanisms did not vary the bulk transition temperature significantly." (Sec. 4)

**Internal evidence.** No per-flavor T_c or uncertainty. The spread is 11 mK (2%), while midpoint widths implied by the quoted α are about 2 to 40 mK (C-01).

**Literature.** None.

**Alternatives.** Offsets between wafers or sweeps could add to or hide shifts.

**Standard practice.** Per-flavor T_c with uncertainty (P-2).

**Strongest reading.** All flavors have T_c within 504-515 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** Table of T_c per flavor and wafer with uncertainty.
- **Summary:** The range is stated without per-flavor values or uncertainty; an 11 mK spread is not small beside transition widths of a few mK.

### C-05: T_c and R_n were characterized

**Claim (verbatim).** "Through isolation and analysis of each architecture, we were able to characterize their α value, as well as other properties such as critical temperature (Tc ), and normal resistance (Rn Ti)." (Sec. 2)

**Internal evidence.** No R_n in any table, figure or sentence.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** R_n matters for bias and readout when geometry changes (P-1).

**Strongest reading.** α and a T_c range are reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2; Sec. 4
- **Would settle it:** Add R_n per flavor.
- **Summary:** α and a T_c range are reported; no R_n value appears anywhere.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
