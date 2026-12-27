# Phase 3: Group A, Sample and linear transport

### A-01: Density and mobility

**Check.** peµ = 17 mS, i.e. ρ = 59 Ω, matching Fig. 1b at B = 0 (about 60 Ω). ν = 3 and 4 minima fall at 2.12 and 1.59 T as expected for this p. No uncertainties are given (note only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; S2.B
- **Summary:** Hall and SdH densities agree and µ reproduces the zero-field resistivity.

### A-02: Mobility exponent

**Claim (verbatim).** "Second, the power-law exponent α = 1.52 in the mobility-density relation µ ∝ pα matches the feature of remote charged impurity scattering." (III A; S2.C; II B)

**Internal evidence.** The red fit in Fig. S4 runs from µ ≈ 4.55e5 at p = 1.0e11 cm^-2 to 10.05e5 at 2.25e11 (reading ±0.15e5). α = ln(10.05/4.55)/ln(2.25) = 0.98 ± 0.06. α = 1.52 would require 4.55e5 × 2.25^1.52 = 15.6e5 at the upper end, far above the plotted data.

**Literature.** Das Sarma and Hwang give a density-dependent exponent for remote impurities with a maximum near 1.7 [C-008], so α near 1 does not exclude remote impurities; it is not the value quoted.

**Alternatives.** A mixture of remote and background impurities could give α near 1; the paper does not test this.

**Standard practice.** The fit, its range and uncertainty should be shown consistently with the quoted value (P-18). (P-12, P-18)

**Strongest reading.** Mobility rises with density roughly as p^1 between 1.0e11 and 2.25e11 cm^-2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4; C-008
- **Would settle it:** The tabulated µ(p) data with the fit, and a comparison with a calculation for the actual setback.
- **Summary:** The fit drawn in Fig. S4 has an exponent near 1.0, not 1.52.

### A-03: Dingle ratio and impurity distance

**Claim (verbatim).** "First, the Dingle ratio of 48.1 indicates small-angle scattering as the dominant process." (III A; S2.D)

**Internal evidence.** τt = µm*/e = 25.5 ps and d = sqrt(τt/τq)/(2kF) = 35.2 nm recompute. τq = 0.53 ps rests on an SdH amplitude fit that is not shown (no Dingle plot, field range, background or uncertainty).

**Literature.** The inference from a large ratio to remote scattering is standard; not checked further.

**Alternatives.** Density inhomogeneity broadens SdH oscillations and lowers the fitted τq, raising the ratio; not addressed.

**Standard practice.** A Dingle plot with uncertainty (P-3). (P-3, P-7)

**Strongest reading.** If τq is right, small-angle scattering dominates momentum relaxation at 1.7 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S2.D
- **Would settle it:** The Dingle plot and fitted range.
- **Summary:** The quantum lifetime fit behind the ratio is not shown.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
