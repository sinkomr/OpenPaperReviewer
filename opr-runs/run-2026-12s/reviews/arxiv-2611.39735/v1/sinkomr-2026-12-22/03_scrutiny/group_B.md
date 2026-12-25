# Phase 3: Group B, Devices and measurement conditions

### B-01: PCE 24.3 %

**Check.** 1.200 V × 23.5 mA cm⁻² × 0.808 / 93.8 mW cm⁻² = 24.3 % (recomputed). The irradiance is 6 % below 100 mW cm⁻², the 0.06 cm² cell has one JV curve shown, and masking is not stated for this measurement; no EQE integration checks Jsc. No conclusion depends on the exact value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Experimental Section
- **Would settle it:** State masking and compare the EQE-integrated Jsc.
- **Summary:** A measured value on one small cell, without the mask and EQE checks a certified efficiency needs.

### B-02: Same steady state for the three spectra

**Check.** Methods give one open-circuit, one intensity per device; the Eq. (1) test (B-04) supports it for Figs 2 and 3. Sweep order and repeats are not given (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated, and supported by the Eq. (1) test for two devices.

### B-03: Spectra taken at the point marked on JV

**Claim (verbatim).** "The cross marks the open-circuit condition at which all spectra were measured."

**Internal evidence.** The crosses sit at Voc of JV curves taken at 93.8 and 104.3 mW cm⁻² AM1.5G (Potsdam) and about 1 sun (AMOLF). The spectra were taken under 465 nm light at 14.18, 37.83 and 37.22 mW cm⁻² (p. 23), i.e. photon fluxes equivalent to at most 5.3, 14.2 and 14.0 mA cm⁻² against Jsc of 23.5, 24.1 and 20.9. With ideality 1 to 2, Voc is then lower by about 38-76, 14-27 and 10-21 mV.

**Literature.** Standard diode relation, Voc ∝ n(kT/q) ln J.

**Alternatives.** A different intensity calibration could remove the gap only if the stated powers were wrong by the same factors.

**Standard practice.** The Voc actually held during each measurement should be reported (P-3).

**Strongest reading.** Spectra were taken at open circuit; not at the plotted point.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs 2a-4a; Experimental Section, p. 23
- **Would settle it:** Report the DC Voc during each set of spectra.
- **Summary:** Stated intensities put the operating point below the marked Voc.

### B-04: Eq. (1) holds

**Check.** In Figs 2c and 3d the reconstructed points follow the measured ones closely by eye; no residual is quoted. This also supports linearity and stationarity (P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reconstruction and measurement overlap for two devices.

### B-05: Reconstruction for the third device

**Check.** Fig. 4c: grey and black points overlap along the large arc and separate at low frequency (grey reaches W′ ≈ 4.25 against a measured 3.9-4.15). The claim states exactly this.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The text reports the mismatch that the figure shows.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
