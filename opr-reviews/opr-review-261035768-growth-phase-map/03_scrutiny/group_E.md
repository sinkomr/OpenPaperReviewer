# Group E: Temperature dependence and selection energy

Passages re-read: III.E (pp. 11–12), Fig. 8, II.A (temperature measurement), IV.B (pp. 14–15).

### E-01: ΔE = 1.07 ± 0.16 eV (headline)

**Claim (verbatim).** "The apparent β(001)/α(110) selection energy of 1.07 ± 0.16 eV" (Abstract; III.E: "These two points give an apparent selection energy ΔE = 1.07 ± 0.16 eV")

**Internal evidence.** Recomputed from the quoted inputs: Δln = 0.66 − (−2.63) = 3.29, Δ(1/k_BT) = 15.01 − 11.93 = 3.086 eV⁻¹, giving ΔE = 1.066 eV. Propagating ±0.35 on each point gives ±0.49/3.086 = ±0.16 eV. Both match. The quoted ln values also reproduce the quoted β weights (e^0.66/(1 + e^0.66) = 0.66; e^−2.63/(1 + e^−2.63) = 0.067), so the text is internally consistent. The inputs, however, conflict with the paper's plotted coefficients (D-06). Fig. 4(b,c) read with the stated definitions gives ln ≈ 1.3 at 500 °C and ≈ 0.36 at 700 °C, which would give ΔE ≈ 0.3 eV. The fit has two points and no degrees of freedom. The single-phase "bounds" at 300 and 900 °C come from a detection-limit substitution and only check the sign (E-02). The ±0.16 eV covers only the assigned ±25% coefficient scatter, which C-02 finds understated. It omits any substrate-temperature error: the thermocouple reads the heater, not the sapphire surface (A-07), and an offset that grows with temperature changes the slope directly. For example, film temperatures 5% below the heater readings would scale ΔE by about 0.95. Larger, non-proportional offsets change it more.

**Literature.** The value is compared with 1.10 eV for oxygen diffusion [C-001] in G-05.

**Alternatives.** (i) The 700 °C input may be wrong (D-06). (ii) A temperature-dependent mosaic spread of β(001) relative to α(110) changes the pole-density ratio without changing volume fractions (II.B.2 says this; no rocking curves). (iii) Any thermally activated process, such as adatom diffusion, grain-boundary migration or the β→α transformation during growth, would give an apparent energy of order 1 eV. Two points cannot distinguish them.

**Standard practice.** An Arrhenius energy normally rests on several temperatures within the mixed regime, a calibrated sample temperature, and replicate films (P-21, P-33, P-15).

**Strongest reading.** At the highest dose the β texture weight falls with temperature between 500 and 700 °C. That trend is a separate claim (D-05, D-06), not a narrower form of this one. The paper's own plotted coefficients give an apparent energy anywhere from about 0.3 to 1.07 eV, so the value, which is the content of this headline, does not stand. Severity is therefore Critical. It was revised from Major in Phase 7; see 07_verification.md.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-06, C-02
- **Basis:** paper: III.E p. 11; Fig. 8; Fig. 4(b,c) top bars; II.A p. 5 (thermocouple on heater)
- **Would settle it:** films at three or more further temperatures between 450 and 800 °C at ratio 19, with a calibrated substrate-surface temperature and tabulated coefficients

### E-02: Single-phase bounds consistent with the fit

**Check.** The predicted 6.24 ± 1.13 (300 °C) and −4.79 ± 0.63 (900 °C) lie beyond the measured bounds ≥ 4.44 and ≤ −4.43, so the bounds are consistent with the fit. Recomputed: 0.66 + 1.07 × (20.25 − 15.01) = 6.27 and −2.63 − 1.07 × (11.93 − 9.89) = −4.81, which agree. The bounds are set by assigning the weakest detected area (1.2) to the absent component, so they test only that the sign and rough magnitude of the trend are compatible. The paper describes them that way.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: Trace-dose α(111)/α(110) ratio ≈ 130–200, |ΔE| ≲ 0.1 eV over 300–700 °C

**Claim (verbatim).** "Pα111/Pα110 remains approximately 130–200 (ln ratio ≈ 5), corresponding to |ΔE| ≲ 0.1 eV and as such no activation energy is determined." (III.E, p. 11)

**Internal evidence.** The values are not plotted. From Fig. 4 with the stated definitions, the ratio at 500 and 700 °C is ≈ 149/2 ≈ 75, which is half of the quoted range (see D-03 for the factor of 2). At 300 °C it is ≈ 86/5 ≈ 17 (D-02). With the quoted range, Δln ≤ 0.43 over Δ(1/k_BT) = 8.33 eV⁻¹ gives |ΔE| ≲ 0.05 eV ± 0.06 eV, consistent with "≲ 0.1 eV". With the Fig. 4 values, the 300 °C ratio is lower by a factor of about 4 than at 500–700 °C. The ratio would then not be temperature-independent across 300–700 °C.

**Literature.** Not needed.

**Alternatives.** The same mosaic and detection-threshold caveats as E-01.

**Standard practice.** P-3.

**Strongest reading.** Between 500 and 700 °C the trace-dose α(111)/α(110) ratio is large and nearly constant. Whether this extends to 300 °C depends on which of the paper's conflicting values for that film is correct.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a–c) fifth bars; III.E p. 11
- **Would settle it:** tabulated Pα111 and Pα110 for the four trace-dose films

### E-04: Trace dose raises Pα111/Pα110 by ~10²–10⁴

**Check.** The no-added-O₂ films have Pα110 ≈ 75 (Fig. 4) and α(222) either absent or C ≲ 1 (Fig. 5(b)), so their Pα111/Pα110 is ≲ 0.013. The trace-dose ratios are ≳ 17–150 at 300–700 °C and ≈ 0.9–1.9 at 900 °C. The increase is therefore of order 10³–10⁴ at 300–700 °C and of order 10² at 900 °C, matching the quoted orders of magnitude. The exact factors cannot be recomputed without the weak-peak areas, but the claim is stated as "approximately" and as lower bounds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (G-05, G-08), E-03 (G-04, G-09)
- Registry changes made in this phase: none
