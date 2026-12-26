# Phase 3: Group B, Cross-section validation

### B-01: impedance error below 10%

**Check.** The heat map stays within its 0.1-10% scale and my recomputed Z0 match the plotted calculation. Evidence: Fig. 6(a,b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** The heat map stays within its 0.1-10% scale and my recomputed Z0 match the plotted calculation.

### B-02: error bound at t = 0

**Claim (verbatim).** "when the simulation matches the model assumption of t = 0 nm, the agreement between the calculated and simulated Z0,e and Z0,o significantly improves, with an absolute error of less than 0.5 Ω." (Sec. III-A, p. 8)

**Internal evidence.** Read at 600 dpi: d = 1 µm, calculation 57.15 Ω, Q2D (t = 0) 56.45 Ω, difference 0.70 ± 0.07 Ω; at d = 2 µm about 0.50 Ω. The improvement relative to t = 150 nm is clear.

**Literature.** Not needed.

**Alternatives.** Plot-reading error is about 0.07 Ω, smaller than the excess.

**Standard practice.** P-10.

**Strongest reading.** Error below 0.5 Ω for d above about 2 µm; up to 0.7 Ω at d = 1 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Would settle it:** Quote the maximum deviation from the data.
- **Summary:** At d = 1 µm Z0e differs by about 0.7 Ω.

### B-03: error bound at t = 150 nm

**Claim (verbatim).** "The calculated values show an absolute error of less than 1.5 Ω from the simulation results under the condition t = 150 nm for both Z0,e and Z0,o." (Sec. III-A, p. 8)

**Internal evidence.** d = 1 µm: calculation 57.15 Ω, Q2D (t = 150 nm) 55.45 Ω, difference 1.70 ± 0.07 Ω. Z0o stays within 0.8 Ω.

**Literature.** Not needed.

**Alternatives.** Reading error is much smaller than the excess.

**Standard practice.** P-10.

**Strongest reading.** Below 1.5 Ω for d ≥ 2 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Would settle it:** Quote the maximum deviation from the data.
- **Summary:** At d = 1 µm Z0e differs by about 1.7 Ω.

### B-04: thickness as the cause of the offset

**Check.** The t = 0 simulation removes most of the offset, which is a direct test. Evidence: Fig. 6(c) t = 0 vs t = 150 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(c)
- **Summary:** The t = 0 simulation removes most of the offset, which is a direct test.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
