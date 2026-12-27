# Group A: inputs and apparatus

### A-01: the instrument imposes osmotic pressure

**Check.** Fig. 1A and the Methods describe a membrane coupled to a height-set reservoir; the cited instrument paper's abstract describes pressure imposed through a capillary interface [C-006]. Full text of that paper was not reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The described device imposes particle pressure; the method paper's abstract agrees.

### A-02: droplet modulus

**Check.** 2 × 0.0136 N/m / 15e-6 m = 1813 Pa. The arithmetic holds. Whether the figures use this value is a separate matter (C-01, C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 2γ/d with the stated values gives 1.8 kPa.

### A-03: polydispersity value

**Claim (verbatim).** "droplets with mean diameter d = 15 µm and SD σd = 9 µm, corresponding to a polydispersity ϵ = σd /d = 0.73" (p. 2)

**Internal evidence.** 9/15 = 0.60, not 0.73. Rounding of d and σd cannot close the gap: 9.5/14.5 = 0.66.

**Literature.** The formula's source defines polydispersity as standard deviation over mean [C-001].

**Alternatives.** 0.73 may be a different weighting of the histogram; the paper does not say so.

**Standard practice.** State the weighting and give numbers that reproduce the ratio (P-11, P-18).

**Strongest reading.** A broad distribution with σd/d of about 0.6 if the two quoted moments are right.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; C-001
- **Would settle it:** the droplet-size list, with the definition used for ϵ.
- **Summary:** The stated mean and SD give 0.60, not 0.73.

### A-04: agreement of the jamming fraction with theory

**Claim (verbatim).** "This result is further corroborated by the excellent agreement with the theoretical prediction of ϕJ = 0.634 + 0.0278 ϵ + 0.196 ϵ2 = 0.730 based on the measured droplet polydispersity" (p. 4)

**Internal evidence.** With ϵ = 0.73: 0.634 + 0.0203 + 0.1044 = 0.759. With ϵ = 0.60 (= 9/15): 0.634 + 0.0167 + 0.0706 = 0.721. Neither gives 0.730 (ϵ ≈ 0.63 would). The Methods also say the volume fraction is "calibrated from the hard-sphere jamming limit estimated from the droplet polydispersity" (p. 7), so a measured ϕ and this formula are not independent.

**Literature.** The source's formula is a parabolic fit for log-normal packings, shown over polydispersities of about 0 to 0.4 [C-001]. Both 0.60 and 0.73 lie outside that range.

**Alternatives.** A transcription error in ϵ; calibration to 0.73 taken from another estimate. Neither is stated.

**Standard practice.** An independent determination of ϕ (density, drying or imaging) against which the prediction is compared (P-16, P-18).

**Strongest reading.** The adopted ϕJ = 0.73 is of the order the formula gives for a broad distribution, between 0.72 and 0.76.

**Why Minor.** The formula is offered only as corroboration. The intercept is stated to come from yield onset (pp. 3-4, Fig. 2 caption), the fit to the Π-imposed data gives a similar ϕJ = 0.74 ± 0.01 (table, p. 17), and Eqs. 2 and 4 use ϕ only through differences from the jamming point, on one ϕ scale. Removing the corroboration leaves those conclusions standing; absolute ϕ values remain uncertain.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 2, 4, 7; C-001
- **Would settle it:** an independent measurement of ϕ for one loading.
- **Summary:** The quoted formula does not give 0.730, is extrapolated, and also calibrates ϕ.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
