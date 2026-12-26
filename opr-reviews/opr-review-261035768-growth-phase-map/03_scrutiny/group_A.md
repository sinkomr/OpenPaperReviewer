# Group A: Growth and oxygen dosing

Passages re-read: II.A (pp. 4–5), Table I, IV.A (p. 13, pre-deposition exposure), Fig. 2.

### A-01: Thickness and deposition rate

**Check.** Rate 1.49 nm/s × 67 s = 99.8 nm, consistent with "approximately 100 nm". The rate comes from separate lift-off calibration specimens; thickness was not measured on the 24 films, and whether the rate holds at the highest O₂ dose (where target oxidation can lower the sputter yield) is not shown (P-28). This affects A-04 only at the highest dose. The claim as written is a routine calibration statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: O₂ partial pressures set and monitored by RGA

**Claim (verbatim).** "Five intentional O₂ partial pressures (2.5 × 10⁻⁹, … and 2.23 × 10⁻⁴ Torr) were established using a UHV-compatible variable leak valve … monitored using an Extorr 100 residual gas analyzer (RGA) before Ar admission." (II.A, p. 5)

**Internal evidence.** No RGA spectra, calibration of the RGA for O₂, or gauge cross-check are shown. The paper itself states an RGA operating limit of 1 × 10⁻⁴ Torr (for Ar), yet the highest dose, 2.23 × 10⁻⁴ Torr, is above it and is quoted to three significant figures; the gauge used for that value is not named. The pressures are read before Ar admission, so the O₂ partial pressure during sputtering (with Ta gettering on the chamber walls and plasma-induced desorption) is not measured.

**Literature.** Not applicable.

**Alternatives.** The O₂ partial pressure at the growth front during deposition may differ from the pre-Ar reading in either direction (gettering lowers it; desorption from heated parts raises it). Nothing in the paper measures it.

**Standard practice.** Report the gauge and its calibration for each value and, where possible, the partial pressure during deposition (P-38, P-39). Needed for the numerical flux ratios, not for the qualitative ordering of the six conditions.

**Strongest reading.** Six distinct, monotonically ordered O₂ leak settings were used, with pre-Ar partial pressures as listed for the five lowest; the 2.23 × 10⁻⁴ Torr value was measured by an unstated means.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II.A p. 5 (RGA limit stated as 1 × 10⁻⁴ Torr; highest dose 2.23 × 10⁻⁴ Torr)
- **Would settle it:** the gauge and calibration used for each O₂ value, and an O₂ reading taken during sputtering

### A-03: Ar supply adds no measurable contamination

**Claim (verbatim).** "To assess contaminants introduced by the Ar supply, Ar was admitted gradually to 1 × 10⁻⁵ Torr … No measurable increase in the O₂ (m/z = 32) or H₂O (m/z = 18) signals was observed during this check." (II.A, p. 5)

**Internal evidence.** The check was made at 1 × 10⁻⁵ Torr Ar, 3200 times below the 3.2 × 10⁻² Torr working pressure. Recomputed: an O₂ or H₂O impurity fraction of 1 ppm in the Ar would add 3.2 × 10⁻¹¹ Torr at the check pressure (below or near the 5.5 × 10⁻¹¹ Torr baseline, so plausibly unmeasurable) but 3.2 × 10⁻⁸ Torr at working pressure; 0.1 ppm would add 3.2 × 10⁻⁹ Torr, comparable to the 2.5 × 10⁻⁹ Torr trace dose on which the headline rests. The check therefore cannot exclude an Ar-borne oxygen supply of the size of the trace dose. No spectra or detection limit are given.

**Literature.** Not needed.

**Alternatives.** Ar purity, purifier use or gas-line outgassing could supply oxygen-bearing species during every deposition, including the "no added O₂" condition.

**Standard practice.** An impurity check at or scaled to working pressure, with the detection limit (P-40). The observation as stated (no change at 1 × 10⁻⁵ Torr) is credible; the inference it is used for is not established.

**Strongest reading.** At 1 × 10⁻⁵ Torr the Ar did not raise the O₂/H₂O signals above the RGA detection limit; this bounds the Ar impurity contribution at working pressure only weakly.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: II.A p. 5 (check pressure 1 × 10⁻⁵ Torr vs working 3.2 × 10⁻² Torr)
- **Would settle it:** the RGA detection limit at m/z 32 and 18 scaled to working pressure, or the Ar purity specification and purifier

### A-04: Flux ratios (Table I)

**Check.** Recomputed with ΦO₂ = 3.58 × 10²⁰ P and ΦTa = 8.27 × 10¹⁵ cm⁻² s⁻¹: 4.8 × 10⁻⁶, 2.2 × 10⁻⁴, 3.5 × 10⁻³, 0.019, 0.087, 19.3. All agree with Table I. ΦTa (5.54 × 10²² cm⁻³ × 1.49 × 10⁻⁷ cm s⁻¹ = 8.26 × 10¹⁵) and the 3.58 × 10²⁰ prefactor for O₂ at 300 K also agree. The ratios inherit the pressure caveats of A-02 and the rate caveat of A-01; the arithmetic itself is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: The no-added-O₂ ratio is an upper bound

**Claim (verbatim).** "the leftmost column, no added O₂, is an upper bound set by the base pressure" (Fig. 6 caption)

**Internal evidence.** The 5.5 × 10⁻¹¹ Torr value is a pre-Ar RGA reading. During deposition the heater at up to 900 °C, the plasma and the Ar supply (A-03) can raise the oxygen-bearing partial pressure; Ta gettering can lower it. Neither direction is measured, so the reading is an estimate, not a bound, for the oxygen supply during growth. The paper's own definition (incident O₂ flux at the measured O₂ pressure) makes it a bound only on that reading.

**Literature.** Not needed.

**Alternatives.** H₂O, CO and other oxygen-bearing species are not included in the ratio (the paper says H₂O was not isolated, IV.D).

**Standard practice.** P-38: pressure during the measurement, not only base pressure.

**Strongest reading.** The no-added-O₂ condition had the lowest O₂ supply of the series, with a pre-Ar O₂ reading corresponding to 4.8 × 10⁻⁶ O per Ta.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-03
- **Basis:** paper: II.A p. 5; Fig. 6 caption; IV.D p. 16
- **Would settle it:** RGA spectra of O₂, H₂O and CO with Ar flowing and the plasma and heater on

### A-06: Only temperature and oxygen varied

**Check.** Power, Ar pressure and time were held constant by design. At 2.23 × 10⁻⁴ Torr O₂ (0.7% of the Ar pressure) target oxidation could change the deposition rate and the energetic species (O⁻ ions) reaching the film; the paper does not report the discharge voltage or rate at that dose. The statement about the controlled settings is correct as written; the caveat bears on B-07 and A-01.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: Substrate temperature from heater thermocouple

**Check.** The thermocouple is "in direct contact with the heater", not with the substrate. Sapphire is transparent and contacted by the stage; the film-surface temperature can sit below the heater reading by an amount that grows with temperature, and no offset or pyrometer check is given (P-21, P-27). The statement describes what was done and is correct as a description; the uncalibrated offset is carried into E-01 (an offset that grows with temperature changes the Arrhenius slope).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-08: Films remain crystalline Ta at the highest dose

**Check.** Fig. 2 shows only Ta (α and β) and sapphire reflections at every temperature for the 2.23 × 10⁻⁴ Torr films; no crystalline Ta₂O₅ reflections are visible. Amorphous oxide or interstitial oxygen would not show, but the claim is about the films being crystalline Ta rather than oxide films, which the scans support.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-07
- Registry changes made in this phase: none
