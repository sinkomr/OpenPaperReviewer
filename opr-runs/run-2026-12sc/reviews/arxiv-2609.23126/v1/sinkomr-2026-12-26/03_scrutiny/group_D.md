# Group D: Noise

Path values from Fig. 3 (about ±0.005 K). T_Q = hf/2k_B ≈ 0.131 K at 5.45 GHz.

### D-01: L-TWPA chain noise about 1 K

**Check.** Path: T^L_Sys is 0.81–3.8 K, mean 1.49 K; G^L spans 11.8–19.9 dB rather than ±2 dB. The value 1 K is reached only near 5.47 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 3a
- **Would settle it:** quoting the band mean and range.
- **Summary:** The band mean is 1.5 K.

### D-02: calibration plane at the S-TWPA input

**Claim (verbatim).** "…ensuring that the calibration reference plane coincides as closely as possible with the input of the S-TWPA." (p. 6)

**Internal evidence.** Fig. 1a: the switch selects either the S-TWPA output or the calibration load, joined by a matched cable. The load therefore stands in for the S-TWPA and everything before it. The plane matches the S-TWPA input only if the unpumped S-TWPA with its package is lossless. No insertion loss is given and Eq. 2 has no term for it.

With transmission η < 1 of the unpumped device and on/off gain G: SNR_off ∝ η/(T_L + T_Q) and SNR_on ∝ 1/(T_Q + T_a + T_L/(ηG)), so ΔSNR = (T_L+T_Q)/(η(T_Q+T_a) + T_L/G) and T_Q + T_a = [(T_L+T_Q)/ΔSNR − T_L/G]/η. Eq. 2 is the case η = 1. The input-referred total is the paper's value divided by η.

**Literature.** [36] uses a separate through path for loss-calibrated TWPA gain and finds 4.5 dB unpumped loss at 8 GHz in its device [C-005]. [32] gives the correction for loss before an amplifier [C-006]. [8] reports about 0.6 dB for a 1632-SNAIL device at 4.8 GHz [C-001], so the 736 device's own dielectric loss is probably below that; package and connectors add to it.

**Alternatives.** A correction applied but not stated.

**Standard practice.** Measure unpumped insertion loss against a through line on the same switch (P-11, P-13).

**Strongest reading.** Noise is referred to the S-TWPA input up to its unpumped insertion loss, so the quoted values are lower limits.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, p. 6, Eq. 2; C-001; C-005; C-006
- **Would settle it:** S21 of the unpumped S-TWPA path against a through line at base temperature.
- **Summary:** The unpumped device loss is outside the calibration and not corrected.

### D-03: S-TWPA added noise from Eq. 2

**Claim (verbatim).** "Using these two quantities, the added noise of S-TWPA TSAdd is calculated from Eq. 2, the result of which is shown in the top part of Fig. 3 c)…" (p. 9)

**Internal evidence.** Recomputed from the plotted T^L_Sys, G^S and ΔSNR^S with Eq. 2: the result agrees with Fig. 3c to 0.005–0.021 K (the plot is lower), so the arithmetic essentially reproduces. T^S_Add is 0.166–0.251 K, mean 0.207 K, or 1.25–1.9 T_Q. The dashed bands (about ±0.024 K) are not defined. Eq. 2 is algebraically correct for a lossless unpumped device with a cold idler.

**Literature.** [43] uses T_sys(1/ΔSNR − 1/G) for a JPA with a switch and states the path mismatch as an uncertainty [C-004]; the T_Q term here is an addition that follows from referring vacuum separately.

**Alternatives.** Loss correction (D-02) raises the value: η = −0.5, −1, −2, −3 dB gives about 0.25, 0.30, 0.41, 0.54 K for the band mean.

**Standard practice.** Loss correction and an uncertainty budget (P-2, P-11).

**Strongest reading.** At least about 0.2 K added noise referred to the calibration plane.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Eq. 2, Fig. 3; C-001; C-004
- **Would settle it:** the unpumped loss and a combined uncertainty.
- **Summary:** Arithmetic reproduces; the value is a lower limit.

### D-04: added noise close to the quantum limit

**Claim (verbatim).** "…while maintaining added noise close to the quantum limit." (Abstract)

**Internal evidence.** Fig. 3c: cascade T^B_Sys is 0.353–0.600 K, mean 0.443 K, that is 1.3–2.2 ħω/k_B; minus the input vacuum the added noise is about 0.31 K, 2.4 times ½ħω/k_B. The plotted T^B_Sys also lies 0.01–0.08 K below (T^L_Sys + T_Q)/ΔSNR^S computed from the paper's own inputs (mean 0.025 K), and no equation for it is given. Loss (D-02) raises both.

**Literature.** [8] reports 350 mK for a single 1632-SNAIL TWPA around 5 GHz [C-001], but its Eq. 11 subtracts the following chain's noise (at about 13 dB mean gain), so it cannot be ranked against this cascade's total.

**Alternatives.** Uncorrected loss makes the true value higher, not lower.

**Standard practice.** Loss-corrected noise with uncertainty (P-2, P-11).

**Strongest reading.** System noise of roughly 1.5–2 quanta (lower limit) over 0.4 GHz: a few times the quantum limit on the added noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 1a
- **Would settle it:** the loss-corrected cascade noise with its uncertainty.
- **Summary:** Noise is within a factor of a few of the limit, and the numbers are lower limits.

### D-05: added noise about ½ħω

**Claim (verbatim).** "This high gain is achieved while maintaining an added noise temperature of ∼ ½ℏω…" (p. 3)

**Internal evidence.** ½ħω/k_B ≈ 0.13 K. Fig. 3c gives 0.21 K mean for the first stage alone (1.6 times) and a cascade system noise of 0.44 K, so about 0.31 K added (2.4 times). The closest point of the first stage is 1.25 times.

**Literature.** ½ħω is the minimum for a phase-preserving amplifier, as the paper states on p. 10.

**Alternatives.** The narrow dip of Fig. 2d (0.30 K, 0.17 K added) is under a compressing tone and is not reproducible (C-06).

**Standard practice.** Quote the measured number with uncertainty (P-8).

**Strongest reading.** Added noise of the cascade is about ħω/k_B or somewhat more.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c, p. 10
- **Would settle it:** no new data needed; quote the Fig. 3c values.
- **Summary:** The paper's own noise data are 1.6 to 2.4 times the stated value.

### D-06: L-TWPA contribution of 115 mK

**Check.** T^L_Sys/G^S from Fig. 3 has mean 117 mK (58–306 mK across the band), matching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the plotted inputs.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05
- Registry changes made in this phase: D-03 marked not headline
