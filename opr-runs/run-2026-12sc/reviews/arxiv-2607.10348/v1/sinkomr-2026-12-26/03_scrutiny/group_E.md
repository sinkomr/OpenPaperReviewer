# Group E: model analysis

### E-01: one component describes xF

**Claim (verbatim).** "For the xF = 0.11 sample, the data are well described by a single component with Hc2,1 = 60 T, R1 = 19.0, and ω = 1.0." (p. 3)

**Internal evidence.** The curve in Fig. 3(c) stays within about 0.02 µs⁻¹ of the points. No parameter uncertainties or goodness of fit are given (P-3).

**Literature.** Hc2 = 60 T is taken from samples with Tc of 25–28 K [C-004]; this sample has Tc = 18.5 K. The paper's Ref. 11 gives Bc2(0) ≈ 43 T for an SC1 sample with Tc = 20.4 K [C-002]. The model [C-010] could not be read, so the curve was not reproduced.

**Alternatives.** A monotonic σsc(H) is also given by two-gap or field-dependent penetration-depth forms without a Zeeman term.

**Standard practice.** Justify fixed parameters and vary them (P-10).

**Strongest reading.** The model curve can follow the xF data with these settings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3(c); C-002; C-004
- **Would settle it:** Refit with Hc2 for a Tc = 18.5 K sample, with uncertainties.
- **Summary:** The curve follows the points, but R1 rests on an Hc2 taken from higher-Tc material.

### E-02: Hc2 fixed to experimental values

**Claim (verbatim).** "the upper critical field scales were not treated as free parameters but were fixed to representative experimental values, namely Hc2 = 60 T for LaFeAsO0.89F0.11 [39, 40] and Hc2 = 75 T for LaFeAsO0.75H0.25 [11]." (p. 3)

**Internal evidence.** Two sentences later the xH fit uses a second field, Hc2,2 = 8 T, for which no experimental source or derivation is given.

**Literature.** Ref. 11 (Kawachi et al.) measured only x = 0.12 and x = 0.32. Its value near 75–77 T is for x = 0.32 with Tc = 29.4 K [C-002]; the sample here is x = 0.25 with Tc = 23.7 K. The F value is for samples of higher Tc [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State that a neighbouring composition was used and test the sensitivity (P-10).

**Strongest reading.** The two named fields, 60 and 75 T, were fixed to values "representative" of measurements on neighbouring samples. The third field used, 8 T, has no stated experimental source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** none
- **Basis:** C-002; paper: p. 3 (Hc2,2 = 8 T)
- **Would settle it:** Hc2 measured on the two samples used, and a stated origin for 8 T.
- **Summary:** Holds for 60 and 75 T as borrowed representative values; the third field used, 8 T, has no experimental source.

### E-03: a single component fails for xH

**Claim (verbatim).** "the failure of a single-component description for the xH = 0.25 sample clearly shows that its field distribution cannot be understood as a simple extension of the more conventional SC1 behavior." (p. 3)

**Internal evidence.** No single-component fit of the xH data is shown or quantified. The two-component fit uses at least four parameters (amplitude, ω, R1, R2), five if Hc2,2 was fitted, on seven points. That the xH data differ from xF is shown directly by C-04 and C-05, without the model.

**Literature.** The single-component form is in Ref. 16, not opened [C-010].

**Alternatives.** A single component with another Hc2 or R may or may not reproduce a 3 T maximum; the paper does not say.

**Standard practice.** Show the best single-component fit with residuals and errors (P-10).

**Strongest reading.** A two-component sum can follow the data; the two samples differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 3, Fig. 3(d)
- **Would settle it:** The best single-component fit and its χ², with Hc2 fixed as stated and also free.
- **Summary:** The failure is asserted; no single-component fit is presented.

### E-04: larger R shows a stronger Zeeman contribution

**Claim (verbatim).** "The substantially larger fitted R values obtained for the xH = 0.25 sample further indicate that the anomalous field evolution in SC2 is associated with a much stronger Zeeman contribution to the mixed-state field distribution." (pp. 3–4)

**Internal evidence.** In Fig. 3(d) the Hc2 = 75 T component (R1 = 220) has no maximum: it dips near 1.5 T and then rises to 9 T. The whole 3 T peak comes from the component with Hc2,2 = 8 T (R2 = 120), a scale about nine times below the stated Hc2 with no stated meaning. That component reaches zero at 8 T and is drawn positive again between 8 and 9 T, above its own critical field, where a superconducting contribution should vanish; the total curve there includes it. R values carry no uncertainties.

**Literature.** Ref. 16 was not read [C-010]; the paper itself says the model is formally justified only for T > 0.56 Tc and near Tc, while the fit is at about 0.17 Tc.

**Alternatives.** The free field scale and two R values may be absorbing whatever produces the peak, Zeeman or not.

**Standard practice.** Physical parameters, their uncertainties, correlations and sensitivity to fixed values (P-3, P-10).

**Strongest reading.** Within a phenomenological form, reproducing the xH shape needs settings unlike those for xF.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02, E-03
- **Basis:** paper: Fig. 3(d), p. 3
- **Would settle it:** A fit with one physical Hc2 and a model valid at 4 K that reproduces the peak, with R uncertainties.
- **Summary:** The peak comes from a component with an unexplained 8 T scale, so the fitted R values do not measure Zeeman strength.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-04
- Registry changes made in this phase: none
