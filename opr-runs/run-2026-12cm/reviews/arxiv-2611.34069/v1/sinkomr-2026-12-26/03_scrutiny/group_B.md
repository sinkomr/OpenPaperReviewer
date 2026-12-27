# Group B: Bridge and uncertainty budget

### B-01: reversal ratio error 4.9 ± 1.1 ppb

**Claim (verbatim).** "The reversal ratio error of the bridge was 4.9 ± 1.1 ppb in a 1 kΩ : 1 kΩ comparison at 3 mA (Figure 2d), confirming the ppb-level performance required here." (p. 2)

**Internal evidence.** Fig. 2d: 35 points from about -8 to +18 ppb that drift smoothly over many repetitions. The quoted ±1.1 matches a scatter of about 6.5 ppb divided by √35, which assumes independent points; they are visibly correlated, so ±1.1 is too small. The test is at 1:1 and 3 mA; the measurement is at about 12.9:1 and 10 µA.

**Literature.** The companion guide warns that DCC readings are often autocorrelated and the standard deviation of the mean then misstates Type A uncertainty [C-002].

**Strongest reading.** At 1:1 the bridge's reversal ratio error is at the level of about 10 ppb or below. This does not test the working ratio; the CCC comparison (B-02) is what would.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-002
- **Would settle it:** Allan deviation of this series and the same test at 12.9:1.
- **Summary:** order of magnitude shown at 1:1; uncertainty ignores visible autocorrelation and the working ratio is not tested

### B-02: traceability of standard resistor and bridge

**Claim (verbatim).** "The 1000 Ω standard resistor, with a relative uncertainty better than 1 × 10−8, was traceable … The DCC bridge was calibrated against the NIM cryogenic current comparator (CCC) … its ratio uncertainty was better than 2 × 10−8" (p. 2-3)

**Internal evidence.** No certificate, calibration date, correction or calibration data. The Fig. 2c panel shows resistance = ratio × 1000 Ω exactly, and also "Rs 999.431 Ω", "Rx 12899.2 Ω" and "Is 0.115 mA" where 10 µA × 12.906 gives 0.129 mA. These fields may be settings and not measurements, but they are unexplained, and whether the standard's calibrated value (not its nominal one) enters RH is not said.

**Standard practice.** Value, drift and temperature of the standard and the date of the bridge calibration (P-3).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2-3, Fig. 2c
- **Would settle it:** the calibration records and the RS value used.
- **Summary:** plausible institute calibration, not documented; displayed panel fields are unexplained

### B-03: combined standard uncertainty 3.4×10^-8

**Claim (verbatim).** "These contributions, together with the measurement repeatability of 2.3 × 10−8 at 50 K (N = 50) and the residual leakage and thermal effects of 1 × 10−8, gave a combined standard uncertainty (k = 1) of about 3.4 × 10−8" (p. 3)

**Internal evidence.** Arithmetic agrees: √(1² + 2² + 2.3² + 1²)×10^-8 = 3.36×10^-8. The inputs are weaker. (i) "Repeatability 2.3×10^-8" equals the "standard deviation 0.02315 ppm" on the Fig. 2c panel, which reports 66 readings, not 50. The panel's maximum and minimum (12906.4082157 and 12906.4001987 Ω) span 621 ppb. For 66 values with standard deviation s the range cannot exceed s·√(2·65) = 11.4 s = 264 ppb for s = 23 ppb. So 23 ppb is not the standard deviation of the readings spanned by that maximum and minimum; it may be a standard deviation of the mean, or the fields may refer to different sets. (ii) No dissipation term, although Rxx ≈ 100 mΩ is quoted (A-02). (iii) The leakage term is not derived (A-05). (iv) No contact-pair, cooldown or field-reversal component.

**Literature.** DCC autocorrelation and the Rxx correction are standard items [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-2, P-11, P-15.

**Strongest reading.** The listed terms combine to 34 ppb; it is a lower limit on the uncertainty of RH − RK/2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 2c; C-002
- **Would settle it:** the raw reading series with its Allan deviation, and measured Rxx, s and leakage resistance.
- **Summary:** sum is right, but the Type A term is ambiguous and dissipation is missing

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
