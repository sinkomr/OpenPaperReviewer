# Group E: Context and significance

### E-01: meV sensitivity with nanosecond recovery, at the forefront

**Claim (verbatim).** "combining meV-scale sensitivity with nanosecond-scale recovery, which places our device at the forefront of state-of-the-art calorimetric detectors" (Conclusions, p. 14; title)

**Internal evidence.** The junction is hysteretic and stays resistive until the bias is reset (p. 5). Fig. 4(e) states tmeas = 130 µs and Fig. 1(e) shows millisecond cycles. 19.5 ns describes heat relaxation when no switch occurs; full recovery takes several τ.

**Literature.** Govenius et al.: 1.1 zJ [C-009]; Gunyhó et al.: below 0.95 zJ FWHM resolution with 1 µs pulses [C-010]; Kokkoniemi et al. estimate yJ-scale resolution from noise measurements [C-011].

**Alternatives.** Not applicable.

**Standard practice.** P-10: a forefront statement needs like-for-like figures.

**Strongest reading.** meV-scale switching with thermal relaxation of about 20 ns.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(e), Fig. 4(b),(e); C-009; C-010
- **Would settle it:** Measured dead time after a switching event, and a table comparing energy, dead time and dark-count rate on equal definitions.
- **Summary:** Sub-threshold thermal recovery of tens of ns is shown; detector reset after a count is not, and lower thresholds than 2.9 zJ exist in slower schemes.

### E-02: GJJ single-photon calorimetry only at 1550 nm so far

**Check.** [18] and [19] report near-infrared single-photon detection [C-012] [C-013]; the 1550 nm wavelength was seen in their preprints. 'Only' was not tested by a systematic search.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-012; C-013
- **Summary:** Both cited demonstrations use near-infrared light; no exhaustive search was made.

### E-03: Broadband, compact architecture

**Claim (verbatim).** "graphene Josephson junctions provide a compact microwave calorimeter architecture that combines broadband microwave absorption, superconducting threshold readout, and nanosecond thermal recovery." (p. 15)

**Internal evidence.** 0.9/7.64 = 12%.

**Literature.** Not applicable.

**Alternatives.** Other resonator designs could widen it.

**Standard practice.** P-9.

**Strongest reading.** A compact resonant microwave calorimeter with about 0.9 GHz bandwidth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Call it resonant with 12% fractional bandwidth.
- **Summary:** The measured band is about 0.9 GHz at 7.64 GHz, a resonant and moderately broad absorber, not broadband in general.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
