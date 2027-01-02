# Scrutiny, group B: Thermoelectric measurement method

### B-01: Linear gradient means no leak

**Claim (verbatim).** "The linear relation between ∇𝑇𝑇 and 𝑃𝑃H,AC indicates negligible heat leakage in the measurement setup." (Methods, p.15; Supp. Fig. S3c)

**Internal evidence.** Fig. S3c is linear from 0 to about 1550 uW.

**Literature.** None needed.

**Alternatives.** A parallel heat leak whose conductance does not depend on the small temperature rise also gives a gradient linear in power. Linearity tests the linear-response regime, not the size of the leak.

**Standard practice.** A leak is bounded by comparing the gradient with that expected from the substrate conductance, or from the leak path (P-2). The gradient is measured directly by thermometers, so the Nernst values do not depend on this claim.

**Strongest reading.** The gradient is proportional to heater power over the range used.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. S3c
- **Would settle it:** A computed or measured leak conductance.
- **Summary:** Linearity does not bound a linear leak.

### B-02: Heater power formula

**Claim (verbatim).** "generating a heating power 𝑃𝑃H = 0.5𝐼𝐼0 2 𝑅𝑅h + 0.5𝐼𝐼0 2 𝑅𝑅h sin(2𝜔𝜔𝑡𝑡) according to the Joule’s law." (Methods, p.14)

**Internal evidence.** (I0 sin wt)^2 R = 0.5 I0^2 R (1 - cos 2wt), not 1 + sin 2wt. The stated pi/2 phase delay (p.15) is consistent with the correct form.

**Literature.** None needed.

**Alternatives.** A phase convention with a shifted time origin would have to shift the current too, which is written as I0 sin(wt).

**Standard practice.** Not applicable.

**Strongest reading.** The heating has a DC part and a part at 2w of equal amplitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Methods, p.14
- **Would settle it:** Correct the expression.
- **Summary:** The trigonometric identity gives -cos, not +sin.

### B-03: Collapse not a sensitivity limit

**Claim (verbatim).** "These control experiments show that the Nernst collapse is robust against the measurement protocol and is not caused by insufficient voltage sensitivity." (p.4; Supp. Fig. S3e,g)

**Internal evidence.** Fig. S3e: at 20 K the 500 uW points scatter by about +/-40 nV/K about zero; the 1500 uW trace is flat within about 10 nV/K. It is drawn as a smooth line with little point-to-point noise, although tripling the gradient should reduce scatter only about threefold; whether it was smoothed or averaged is not said. The DC run (Fig. S3g) is zero at 10 and 20 K and 35 nV/K at 30 K.

**Literature.** None needed.

**Alternatives.** Signal below the floor at both powers: not excluded, and not claimed otherwise.

**Standard practice.** A noise floor with its averaging and a fitted slope with uncertainty (P-3). No uncertainty is given for the 10 nV/K threshold.

**Strongest reading.** At 20 K in sample AM any Nernst signal is below roughly 10 nV/K at 9 T, at two gradients; a second device measured by DC agrees at 10-20 K. This is an upper bound, not a zero, and was tested at one AC temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S3e, S3g
- **Would settle it:** Fitted N/B slopes with confidence intervals at several temperatures, with the processing stated.
- **Summary:** Upper bound shown at one temperature; floor not characterized.

### B-04: DC reproduces AC

**Check.** A second, larger device measured by DC has N near zero at 10 and 20 K with R_sheet finite (Fig. S3g). One device and no error bars, but the statement is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. S3g
- **Summary:** A second method and device agree.

### B-05: Nine samples in Fig. S2c

**Claim (verbatim).** "Nine distinct samples (shown in Supplementary Fig. S2c) were fabricated and measured to construct the Nernst phase diagram presented in the Fig. 3b." (Methods, p.15)

**Internal evidence.** Fig. S2c shows pristine, SC, s1-s8, AM and INS: eleven nanopatterned curves and one pristine, so at least nine samples are shown, but which nine built Fig. 3b is not said. Fig. S2g lists further samples s9-s14 (s9 twice) that are not in S2c. Fig. 3a shows six R_N values.

**Literature.** None needed.

**Alternatives.** Nine may count a subset used for Fig. 3b; the paper does not say which.

**Standard practice.** One sample list with each sample identified (P-8).

**Strongest reading.** Nine of the samples in Fig. S2c may have been used; the material does not identify them.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Supp. Fig. S2c, S2g; Fig. 3a
- **Would settle it:** A sample table: name, R_N, which figures use it.
- **Summary:** The nine samples are not identified among the eleven patterned curves.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
