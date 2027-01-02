# Group D: Device loss and receiver calibration

### D-01: Thicker dielectric lowers loss

**Claim (verbatim).** "This dilutes the electric field strength in the dielectric and lowers the unit-length loss by more than a factor of three." (Sec. VI E, p. 11)

**Internal evidence.** Fig. 8c (3 K) gives a slope near 0.34 dB/GHz with deviations up to about 1 dB from the line; 1.1/0.3 = 3.7. For a parallel-plate capacitor the dielectric participation, and so the linear loss, does not fall with thickness in first order, so field dilution alone does not obviously give a factor above three.

**Literature.** The 1.1 dB/GHz figure is attributed to [37], where loss is shown at 140 mK [C-005].

**Alternatives.** Different deposition or material quality; different measurement temperature (3 K vs 140 mK).

**Standard practice.** P-8: one device of each kind.

**Strongest reading.** The new devices have substantially lower measured loss.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8c
- **Would settle it:** Measure loss tangent or test structures for both thicknesses at operating temperature and power.
- **Summary:** The lower loss is measured (about 0.34 dB/GHz); thickness as its cause is not shown.

### D-02: Receiver efficiency calibration

**Claim (verbatim).** "located at the squeezer’s output reference plane in a separate cooldown to exactly obtain the measurement efficiency at the squeezer output reference plane." (Sec. VI E, p. 11)

**Internal evidence.** N_sys = 20.8 ± 0.6 quanta at 6.4 GHz is a fit uncertainty. η_cal = -1.3 dB has no uncertainty, the squeezer is absent in the calibration cooldown, and Fig. S.1b shows N_tot varying by tens of percent across and near the band while one mean (20.4) is quoted. The amplified levels of Fig. 8f are far above what this efficiency and the measured gain allow (see E-02).

**Literature.** [47] uses the same kind of source and quotes an uncertainty budget [C-006].

**Alternatives.** Gain or noise of the HEMT chain changing between cooldowns or with pump.

**Standard practice.** P-3.

**Strongest reading.** The added noise is of order 20 quanta with a statistical error of a few percent at one frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. A; Fig. 8f; Eq. 22
- **Would settle it:** An uncertainty budget including η_cal and cooldown-to-cooldown changes, and a check against the amplified quadrature.
- **Summary:** A reasonable noise-source calibration, but not exact: no systematic budget and tension with Fig. 8f.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
