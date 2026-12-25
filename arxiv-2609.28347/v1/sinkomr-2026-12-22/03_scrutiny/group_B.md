# Group B: Model and inputs

### B-01: Temperature choice

**Check.** 250 K is below T_C ≈ 300 K and Fig. 4a shows Ms ≈ 340-365 kA/m at 250 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** M(H) shows ferromagnetic order.

### B-02: Resonance formula

**Check.** Eq. (2) is the Smit-Beljers form. A numerical evaluation by this review of the stated free energy and parameters (0.15 along e.a., 0.21 along c, 0.62 along h.a.) reproduces the plotted curves of Fig. 2a, b to within about 1 GHz, and Fig. 2c once a 4° angle offset is applied to it; the Fig. 3 lines are matched to within about 0.6 GHz away from H∥c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (2), Figs. 2-3
- **Summary:** Independent evaluation reproduces the model curves.

### B-03: Demagnetizing factors

**Claim (verbatim).** "Njj with j = x, y, z are determined by approximating the sample as an ellipsoid and calculating the demagnetization factors" (p. 2)

**Internal evidence.** Only the resulting numbers are given: 0.15, 0.21, 0.62 (sum 0.98, not 1). p. 4 quotes a shape field of (0.206 ± 0.012) T without saying what the uncertainty covers, and the acknowledgements mention crystal shape measurements, but no dimensions are reported. Which of 0.15 and 0.21 belongs to c is not stated consistently: the text puts Ku along x (Nxx = 0.15), whereas 0.206 T and the plotted curves require 0.15 along e.a.

**Literature.** Ellipsoid and prism factors have standard expressions [C-006] [C-007].

**Standard practice.** P-16 and P-4 are only partly met. This matters because Ku2 is obtained as a remainder after the shape term.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 4, acknowledgements
- **Would settle it:** Crystal dimensions, photograph and mounting, with the factor calculation.
- **Summary:** Dimensions are not given, so the factors cannot be checked.

### B-04: Linewidth fit formula

**Claim (verbatim).** "Fig. 1 shows the linewidth ∆f as function of f (blue circles) and a fit" (SI, Eq. (4))

**Internal evidence.** Eq. (4) as printed contains (Nzz − Nyy), which with the stated values corresponds to an effective field difference of 0.95 T. The principal-axis expression for H∥e.a. gives 0.59 T (0.57 T with the other assignment of 0.15 and 0.21, see B-03); the demagnetization term should enter with the opposite sign. This review fitted the 40 points taken from SI Fig. 1: with 0.59 T, α = 0.113 ± 0.002 and the line runs 2.50-4.11 GHz, matching the plotted line (about 2.50-4.13); with 0.95 T, α = 0.106 and the line runs 2.61-4.04 GHz. The fit therefore appears to use the correct expression and the printed equation to be in error. The bracket also mixes J/m³ and A/m as written, and the text mentions an offset df that is absent from the equation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Eq. (4), SI Fig. 1
- **Would settle it:** Print the fitted expression with units and linewidth definition.
- **Summary:** The plotted fit matches a corrected formula, not Eq. (4) as printed.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
