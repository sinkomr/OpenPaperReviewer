# Scrutiny, group E: Geometry and temperature (supplement)

### E-01: Threshold scales with length

**Claim (verbatim).** "the voltage required to cross the gap scales with device length" (SM §3, p.5; Fig. S3)

**Internal evidence.** Thresholds at V_TG = 1 V are about 0.18 V (80 µm) and 0.09 V (37.5 µm): ratio 2.0 against a length ratio of 2.1. The 148 µm device of Fig. 4a has about 4.5 mV. Two lengths cannot distinguish proportionality from another law with an offset.

**Literature.** A threshold proportional to linear array size is a known property of disordered Coulomb-blockade arrays [C-005].

**Alternatives.** That same scaling follows from charging of disordered islands, without any hybridization gap.

**Standard practice.** Three or more lengths on one film (P-3).

**Strongest reading.** On one film, the threshold roughly doubles when length doubles.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3a-b; Fig. 4a, 4b
- **Would settle it:** A length series of at least three or four Hall bars on one film.
- **Summary:** Consistent for two devices of one film; other devices do not follow a length law.

### E-02: Temperature dependence independent of geometry

**Claim (verbatim).** "the temperature dependence of the gap is independent of geometry" (SM §3, p.5; Fig. S4b)

**Internal evidence.** Agreement within scatter up to about 2 K; above 3 K one device sits near 0.15-0.19 and the other falls to 0.02. Two devices.

**Literature.** None needed.

**Alternatives.** A different criterion for V_gap on smoother I-V curves could make the tails differ.

**Standard practice.** Define V_gap and its uncertainty (P-6).

**Strongest reading.** The two devices share the temperature dependence below about 2 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4b
- **Would settle it:** Stated threshold criterion, error bars and more devices.
- **Summary:** The two normalized curves agree to about 2 K and separate above 3 K.

### E-03: Field gradient and closing temperature are both proportional to the gap

**Claim (verbatim).** "comparing the threshold voltage gradient (electric field) to the temperature at which the insulating regime vanishes, since both quantities are proportional to the gap size" (SM §3, p.6; Fig. S4c)

**Internal evidence.** Read from Fig. S4c: (0.076 K, 0.025 mV/µm), (0.20, 0.066), (0.32, 0.43), (0.9, 2.5), (0.9, 2.2). Log-log slope between the end points is log(100)/log(11.8) = 1.9. Proportionality of both to one gap would require a slope of 1. Reading error of about 15 % per point changes the slope by about ±0.1.

**Literature.** The relation between activation scales and band gap in disordered insulators is not a proportionality in general [C-004].

**Alternatives.** Both quantities could depend on gap and disorder together. The authors could reply that the proportionality holds only at fixed disorder, which SM §3 says varies between films. That reply gives up the stated premise for the cross-film plot: §VII itself says the impurity density, not the hybridization gap, sets the measurable gap. Dropping the point below 100 mK does not restore proportionality (slope about 2.4 from the other points' end values).

**Standard practice.** Fit the relation and test the assumed exponent (P-14).

**Strongest reading.** The two quantities rise together across five devices from four films.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c
- **Would settle it:** Independent measurement of the gap and the impurity density per film.
- **Summary:** In the plotted data the field changes by about 100 while the temperature changes by about 12, so the two are not proportional.

### E-04: Common mechanism from cross-film scaling

**Claim (verbatim).** "This general trend shows that a similar mechanism underlies the insulating behavior in different films. We attribute this to a reproducible hybridization gap in ultrathin BST" (SM §3, p.6)

**Internal evidence.** A gap that is reproducible would not make the threshold field vary by about 100 between films grown with the same recipe. The BST_035 point sits at T_gap90% ≈ 0.076 K, although §III gives 100 mK as the lowest temperature and the quantity is defined relative to the 100 mK value. How it was obtained is not said. Two of five points are from one film.

**Literature.** In disorder-controlled insulators the activation scales depend strongly on disorder [C-004], and the threshold of a disordered array depends on charging energy and size [C-005]. That a film-to-film change in disorder would move threshold and temperature together is the reviewer's inference; neither source reports such a correlation.

**Alternatives.** A single disorder or charging energy that varies from film to film gives the same correlation.

**Standard practice.** A discriminating test needs a prediction that differs between mechanisms (P-4).

**Strongest reading.** Across films, devices with larger threshold fields also keep the threshold to higher temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4c; §III
- **Would settle it:** Explain the sub-100 mK point; relate each film’s scales to measured thickness, coverage and disorder.
- **Summary:** A correlation spanning two decades shows a common trend, not a reproducible gap or its origin; one plotted temperature lies below the stated measurement range.

### E-05: Gap cannot be read from bias voltage

**Check.** A threshold that changes with device length cannot equal a material gap divided by e; the limitation is correctly stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3, S4b; C-005
- **Summary:** The length dependence shows the threshold is not an energy gap.

### E-06: Measured gap smaller or larger than expected

**Claim (verbatim).** "the gap size is much smaller than the theoretically predicted gap, which can be attributed to the presence of charge puddles [35], however, for other samples the measured gap is much larger than expected" (§VII, p.6)

**Internal evidence.** No table of "measured gaps" exists. The comparison contradicts E-05 and §VI.

**Literature.** Puddle-dominated activation smaller than the gap is described in [35] [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Compare like quantities (P-6).

**Strongest reading.** Threshold voltages differ widely between devices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §VI, §VII, SM §3
- **Would settle it:** Extracted energies with uncertainties per device.
- **Summary:** No gap energy is extracted for any device, and the paper says the threshold voltage is not one.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
