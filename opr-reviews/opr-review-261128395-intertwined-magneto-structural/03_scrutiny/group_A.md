# Group A: Samples and measurement basis

### A-01: Flux-grown crystals; powder from the same batch

**Check.** A statement of procedure; the recipe follows [9] and the powder is said to come from "the same sample batch used for the RXD and XPCS measurements" (Sec. II). No composition, oxygen-content or magnetization characterisation of the measured crystal is given (P-24), and the number of crystals is not stated (P-29); these bear on later claims, not on this procedural statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Room-temperature I41/acd

**Check.** Fig. 1(f) shows a full-pattern Rietveld fit with small, featureless residuals at 300 K, and the lattice parameters (SM Table I: a = 5.495 Å, c = 25.807 Å) agree with the single-crystal neutron values of [18] (a = 5.484 Å, c = 25.83 Å at 4 K) [C-008]. Phase identity is established. The high GOF (~62–66) and a negative Sr Uiso at 15 K in SM Table I matter for the oxygen-position claims in Group C, not for the space-group assignment.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Stationarity of the XPCS measurements

**Claim (verbatim).** "The time averaging improves the statistical quality of the incoherent background and is justified because the sample remains at equilibrium, such that the overall scattering intensity remains stationary throughout the measurement." (SM Sec. I)

**Internal evidence.** The only support is the 1 h equilibration before each 30 min series (Sec. II). No intensity-versus-time trace, two-time correlation map, or repeat series is shown. SM Fig. 9 gives indirect evidence against simple stationarity of the normalization: the long-time baselines g2(∞) are 1.085 (200 K) and 1.073 (210 K) but 1.004 (215 K) and 1.002 (220 K), and g2(1) − 1 changes from 0.094 to 0.0065 between 200 and 215 K. A baseline far above 1 is what intensity drift, non-uniform pixel weighting in an ROI-averaged normalization, or a static speckle fraction would produce; the paper does not say which.

**Literature.** The method paper the authors cite for magnetic XPCS [48] measured a lattice Bragg speckle as a control against drift [C-003]. Two-time correlation analysis is the usual stationarity test (P-32; benchmark C-012, not opened).

**Alternatives.** Sample or beam drift; slow temperature drift; X-ray-induced dynamics at resonance [C-010]; changes in illuminated volume. Nothing in the paper excludes them.

**Standard practice.** P-30, P-32, P-33: stationarity and dose tests are needed, not optional, when the conclusions are relaxation shapes and times comparable to the acquisition time.

**Strongest reading.** The sample was held at each temperature for 1 h before data collection; stationarity during the 30 min series is assumed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM Sec. I, SM Fig. 9; Sec. II; C-003
- **Would settle it:** two-time correlation maps and integrated-intensity time traces for each XPCS series, with a lattice-peak or attenuated-beam control.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (D-02, D-06, D-08–D-12)
- Registry changes made in this phase: none
