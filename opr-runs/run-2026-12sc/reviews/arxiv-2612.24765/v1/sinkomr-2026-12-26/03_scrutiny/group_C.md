# Group C: Signal model and statistics

### C-01: Operators and coefficients

**Check.** The operator content and coefficients of Eq. 3 agree with the structure used for anapole and dipole scattering [C-002], [C-003]; rates built from them reproduce the quoted limits to about 13% (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the literature and with an independent recalculation.

### C-02: Isotope effect

**Check.** Recomputing the charge-coupled rate with the three isotope masses changes the coupling by 0.4-1.0% at 0.55-5 GeV/c2. The small 29Si spin contribution was not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Kinematic part confirmed by recalculation.

### C-03: dmdd cross-check

**Claim (verbatim).** "Independent cross-checks performed with the dmdd package [24] show consistent results for all operators relevant to photon-mediated interactions." (Theory section, p. 3)

**Internal evidence.** No number, figure or tolerance is given.

**Literature.** The package was not run in this review.

**Alternatives.** The rates may well agree: an independent analytic calculation here matches the limits at 1 GeV/c2 to about 13% (D-01), which supports the rates but is not the stated cross-check.

**Standard practice.** "Consistent" needs a stated level of agreement (P-17).

**Strongest reading.** The WIMpy-based rates are plausible; agreement with dmdd is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Theory section, p. 3
- **Would settle it:** A plot or table of WIMpy and dmdd rates or limits for one mass per interaction.
- **Summary:** No comparison is shown.

### C-04: Limit method

**Check.** The method is as Yellin describes it [C-007]. Eq. 4 takes the exposure before efficiency corrections, a number the paper does not print (8.2 g days from A-02); using 3.79 g days once, not twice, reproduces the limits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard method, correctly described.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
