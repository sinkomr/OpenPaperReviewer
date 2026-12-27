# Group A: Sample, field and calibration

### A-01: disk dimensions and prior characterisation

**Claim (verbatim).** Registry A-01 (p. 2).

**Internal evidence.** Table I gives 84 µm and 4.75 µm. Both refs 24 and 32 point to the same 2002 paper, whose abstract gives thickness 4.75 µm and radius 80 µm [C-003].

**Literature.** C-003 (abstract only) supports the thickness and the two detection methods, not the radius of 84 µm.

**Alternatives.** A different disk from the same batch, a later re-measurement, or a typo in either paper. Nothing in the paper says which.

**Standard practice.** Sample identity is stated once, with no own size measurement beyond the Fig. 1d image (P-7).

**Strongest reading.** A 4.75 µm YIG disk of radius near 80-84 µm was used. A 5% radius difference changes the computed mode spacings by a few per cent and no conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 2; C-003
- **Would settle it:** A statement of whether this is the disk of ref. 24 and how R was measured.
- **Summary:** The cited characterisation paper's abstract gives radius 80 µm, not 84 µm.

### A-02: field aligned within 0.1°

**Claim (verbatim).** Registry A-02 (p. 4).

**Internal evidence.** The Kittel ridge in Fig. 2c is straight down to about 0.169 T. No fit, residual or tilt model is given that turns this into a 0.1° bound (P-2). A small tilt δ rotates M by roughly δ·H0/(H0 − N·Ms) near saturation; at Hi ≈ 10 mT and δ = 0.1° this is about 0.03 rad and changes the frequency by only a few MHz (order of magnitude), at or below what the grayscale map can show.

**Literature.** None cited.

**Alternatives.** A tilt of several tenths of a degree would also look linear at this resolution.

**Standard practice.** Fit the angle dependence or show residuals.

**Strongest reading.** The field is well aligned; the number is not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, p. 4
- **Would settle it:** Kittel-frequency residuals against a Stoner-Wohlfarth tilt model.
- **Summary:** No analysis converts the linearity of Fig. 2c into the 0.1° bound.

### A-03: h1 calibration from bistability onset

**Claim (verbatim).** Registry A-03 (p. 3).

**Internal evidence.** With β = ½ωM(γµ0h1)²/η³, η/2π = 2 MHz and βc = 8/(3√3) = 1.54, h1 = 2.47 µT; the value 2.4 µT is reproduced. Only three powers are shown (−7, −3, +15 dBm), so the onset is located no better than the spacing between them; no uncertainty is given (P-2). The formula uses the bare Kerr coefficient ωM/2, while p. 3 uses ωM{θ}²/2 with {θ} = 0.723 θ0; including that factor would raise h1 by 1/0.723 ≈ 1.4. The +15 dBm fit (β = 8.7, η* = 9.2 MHz) would imply h1 ≈ 58 µT against 19 µT scaled from the calibration; the paper states these fit parameters are free and not computed from h1.

**Literature.** Foldover onset is a standard construction; the paper cites refs 12 and 29 for foldover (not opened; nothing here rests on them).

**Alternatives.** Onset between −7 and +15 dBm other than −3 dBm cannot be excluded from the data shown.

**Standard practice.** A finer power series with up and down sweeps around onset (P-10).

**Strongest reading.** h1 is of order 2-4 µT at −3 dBm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 2-3, Fig. 1e
- **Would settle it:** Up/down sweeps in 1 dB steps and an independent h1 measurement (NV Rabi frequency at the FMR frequency).
- **Summary:** Right order of magnitude, but from three powers, without uncertainty or mode-profile factor.

### A-04: stated bias field

**Claim (verbatim).** Registry A-04 (p. 2, Fig. 1e: µ0H0 = 0.185 T).

**Internal evidence.** Fig. 1e puts the Kittel frequency at 0.857 ± 0.002 GHz at 0.185 T. Fig. 2c, at the same field, shows the Kittel ridge near 0.818 GHz (reading ±0.01 GHz): a 39 MHz (1.4 mT) difference, about 19 linewidths. Across the paper f_K − γH0 is −4.45 GHz (Fig. 1e, 0.185 T), −4.50 (Fig. 2c, 0.200 T), −4.55 (Fig. 3c predicted dot, 0.216 T) and −4.68 (Fig. 2b, 0.280 T). For a saturated, normally magnetized disk at fixed geometry this should be constant to about 10 MHz (the review's WKB calculation: −4.577 to −4.588 GHz over 0.185-0.280 T). The Fig. 1f OFF line at 2.502 GHz implies a field at the NV of (2.502 + 2.87)/28.02 = 0.1917 T; minus the disk's static field at z = 2t (about 4.7 mT) this gives H0 ≈ 0.187 T, assuming the NV axis is along the field and D = 2.87 GHz.

**Literature.** None needed.

**Alternatives.** Nominal magnet-position fields with per-run errors of a few mT; a different magnet alignment between runs; a figure label error. The paper does not say how µ0H0 is obtained (P-3).

**Standard practice.** Measure H0 in situ (the NV can do this) and quote it with uncertainty.

**Strongest reading.** The fields are nominal values good to a few mT; the label 0.185 T is not consistent with Fig. 2c.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1e, 1f, 2b, 2c, 3c
- **Would settle it:** The field calibration for each run and the in-situ NV field readings.
- **Summary:** The paper's figures give Kittel frequencies that are mutually inconsistent at the stated fields by up to 8 mT.

### A-05: pure rigid ESR shift

**Check.** Fig. 1f shows ON and OFF dips of equal depth and width, displaced; the open circles of Fig. 1e from ESR fits follow the phase trace. Shown for the Kittel mode at one field and position.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 1e and 1f show the rigid shift.

## Group A summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
