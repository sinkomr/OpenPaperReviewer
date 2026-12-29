# Scrutiny, group D: Diffusion coefficients

### D-01: NaCl diffusivity

**Claim (verbatim).** "we estimate an effective diffusion coefficient for NaCl of D = 241 ± 8µm2 /s" (p. 4; Table I)

**Internal evidence.** Refitting the extracted Fig. 2a series reproduces 241 ± 8 (standard error of six values), so the arithmetic is sound. What the data fix is v_b × distance to front ≈ 590 µm²/s. D depends on the model: 241 as printed (A_λ²), 379 with the corrected salt balance at Gi = 0.63 G0 (C-04), and up to about 590 if glass fixes the gradient and A_λ → 1 (A-03).

**Literature.** See D-04.

**Alternatives.** The spread of 241–590 is the model, not noise.

**Standard practice.** Carry geometry, conductivity and temperature-profile uncertainty into D (P-3, P-4).

**Strongest reading.** An effective coefficient of order 2e-10 to 6e-10 m²/s, averaged over temperature and the matching brine concentration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods 6–7; Table I; C-002
- **Would settle it:** Measured temperature profile plus the corrected salt balance.
- **Summary:** The fit reproduces, but the conversion to D has an extra A_λ and an unverified gradient; ±8 covers only scatter between six series.

### D-02: KCl, CaCl2 and MgSO4 diffusivities

**Claim (verbatim).** "We applied the same experimental procedure and analysis to three other salts commonly found in seawater, KCl, CaCl2 ,and MgSO4 , and measured their respective diffusion coefficient" (p. 4; Table I)

**Internal evidence.** Refits of the extracted Fig. 6 points give 314, 192 and 82 µm²/s for KCl, CaCl2 and MgSO4, matching Table I. With A_λ once these become about 497, 308 and 114. Cylindrical geometry is assigned to KCl and CaCl2 and spherical to MgSO4, with no shape statistics. MgSO4 has exponent −1.43 (C-05), so its fixed-slope fit returns a number that depends on the temperature range sampled: the median v(T0−T)/(Gi A²) falls from about 100 to 50 µm²/s between 3 and 15 K. The paper notes the MgSO4 deviation but still tabulates and extrapolates the value.

**Literature.** MgSO4 and KCl data extend below the eutectics, 269.29 K and 262.41 K [C-001].

**Alternatives.** Supercooled or partly precipitated brine.

**Standard practice.** Report shapes and omit a value where the law fails (P-20).

**Strongest reading.** Effective fit constants for KCl and CaCl2; none meaningful for MgSO4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods 6–7; Fig. 6; Table I
- **Would settle it:** Shape data per salt and fits restricted to the stable liquid range.
- **Summary:** The same extra A_λ and gradient assumption apply; geometry is assigned by salt without shape data, and MgSO4 does not follow the fitted law.

### D-03: Agreement with extrapolated literature D

**Claim (verbatim).** "our estimates is compatible with extrapolation of literature data to negative temperatures" (p. 4; Table I; Methods 7.2)

**Internal evidence.** Table I: KCl 316 against 582–1043; NaCl 241 against 435–824; MgSO4 86 against 147–289. Only CaCl2 (196 against 85–298) falls inside the range. The inclusions span about 253–273 K, so no temperature in range reconciles KCl, NaCl or MgSO4, and the quoted ±8 cannot. Methods 7.2 says the values "are close to the extrapolated ones"; it names concentration dependence as neglected, which could account for part of the gap but is not estimated.

**Literature.** Refs [28], [29] were not opened; the comparison uses the paper's own table.

**Alternatives.** Concentrated brine near −10 °C does diffuse more slowly than dilute solution; the Arrhenius values are not corrected for that. The extra A_λ (C-04) accounts for a further 1.3–1.6×.

**Standard practice.** Compare at matched temperature and concentration (P-13).

**Strongest reading.** Same order of magnitude. With A_λ counted once (C-04) KCl and NaCl would sit only about 13–15% below the 253 K values, so the claim fails for the printed values rather than necessarily for the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Methods 7.2
- **Would settle it:** Literature D at the brine concentration and temperature of each bin.
- **Summary:** Table I shows KCl and NaCl 1.8–3.4 times below the extrapolations at 253–273 K, and MgSO4 1.7–3.4 times below.

### D-04: Velocimetry as a diffusivity probe

**Claim (verbatim).** "We demonstrated that the migration velocity informed directly on the diffusion coefficient." (p. 5, conclusion)

**Internal evidence.** The data give a reproducible product v_b × distance for each chloride salt. Turning it into D needs Gi, A_λ and the law itself; C-04 and A-03 show that the first two are not established, and D-03 that the only comparison disagrees.

**Literature.** Harrison's NaCl droplet, 0.3 µm/s at −5 °C in 15 °C/cm [C-004], gives v/Gi = 0.3/1.5e-3 = 200 µm²/(s·K), against 119 from this paper's NaCl fit (2.469 × 241/5). Different samples and conditions, so indicative only.

**Alternatives.** None.

**Standard practice.** Validate against a system of known D (P-11).

**Strongest reading.** Migration velocity carries information on D; the method is not yet calibrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods 6–7; Table I
- **Would settle it:** A calibration run at a condition where D is independently known, with a measured temperature profile.
- **Summary:** Velocity is proportional to D times a geometry and gradient factor, so it gives D to within a factor of about 2.5 until those are measured; no independent check agrees.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04
- Registry changes made in this phase: none
