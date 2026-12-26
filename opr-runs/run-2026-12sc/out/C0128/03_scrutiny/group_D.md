# Group D: Electron temperature and heat balance

### D-01: Linewidth is a thermometer under bias

**Claim (verbatim).** "The linewidth therefore provides an on-chip thermometer under bias" (Abstract)

**Internal evidence.** Fig. 4b: T_el = T_bath above about 0.4-0.5 K at one gate setting. Below that there is no independent reading; the 110 mK quantum-dot value is not stated to be under the same bias. Uncertainties on T_el are about +/-30 to 60%.

**Literature.** Primary noise thermometry uses self-checking laws; ref. 38 (shot-noise thermometry) was not opened.

**Alternatives.** Instrumental floor mimics a saturating T_el.

**Standard practice.** P-22, P-24, P-26.

**Strongest reading.** Width tracks temperature above about 0.5 K at V_tg,sh = 3 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; p. 9
- **Would settle it:** Compare with an independent electron thermometer at base temperature with the source biased.
- **Summary:** Validated against bath temperature only where heating is negligible; not under conditions where bias heating matters.

### D-02: Tel follows Tbath when warm

**Check.** From 0.4 to 1.8 K the points lie on the dashed line to within a few percent. R_d^2/R used for the conversion (about 0.97 Ohm) is not quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Points lie on T_el = T_bath.

### D-03: Saturation from Joule heating

**Claim (verbatim).** "At the lowest temperatures, however, Tel saturates above Tbath, reflecting Joule heating by the bias current 24 that persists even at the lowest accessible bath temperatures." (p. 7)

**Internal evidence.** Saturation 0.31 K; heat-balance curve near 0.17 K at the same resistance.

**Literature.** Electron overheating in Au films is established [C-001, C-005].

**Alternatives.** 8 MHz RBW floor, bias noise, external radiation. No bias-power dependence at fixed R is shown.

**Standard practice.** P-9.

**Strongest reading.** An apparent T_el saturates near 0.3 K; some Joule heating is expected (about 0.17 K by the estimate in D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 3d
- **Would settle it:** T_el against bias power at fixed R (different Josephson frequencies).
- **Summary:** Saturation is observed; heating is plausible but not separated from instrumental width, and the model gives about half the value.

### D-04: Saturation value matches Fig. 3

**Claim (verbatim).** "The saturation value is consistent with the Tel extracted from the gate-dependent measurements in Fig. 3." (p. 7)

**Internal evidence.** Same nominal setting (R near 1 Ohm): 0.31 K (4b), 0.25-0.29 K (3b), 0.20-0.23 K (3d).

**Literature.** -

**Alternatives.** -

**Standard practice.** P-3.

**Strongest reading.** Consistent within the quoted spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, 3d, 4b
- **Would settle it:** State the three values and explain the difference.
- **Summary:** Agrees only within wide error bars: 0.31, 0.25-0.29 and 0.20-0.23 K.

### D-05: Heating captured by minimal model

**Claim (verbatim).** "with the resistance-dependent heating captured by a minimal heat-balance model based on Wiedemann–Franz diffusion and electron–phonon coupling." (Abstract; p. 6; Conclusions)

**Internal evidence.** Curve 0.17 to 0.14 K from 1 to 3 Ohm; data 0.23 to 0.14 K with error bars that would also allow a constant. Data lie above the curve at low R, and Figs. 3b and 4b (0.25-0.31 K) lie further above. If x at R = 3 Ohm is 4.6 rather than 11.4 (C-03), T_el there is about 72 MHz/(40.6 x 4.6) = 0.39 K (0.33 K with the down-conversion factor) and T_el would rise with R.

**Literature.** Karvonen et al. find P = Sigma V (T_e^6 - T_p^6), Sigma = 7.5e10 W K^-6 m^-3, for a 40 nm Au wire [C-001]. With V = 860 um^2 x 70 nm and P = V_JJ^2/R at 10.3 uV, this gives 0.17 K at 1 Ohm and 0.14 K at 3 Ohm, the plotted curve.

**Alternatives.** T_el(R) produced by errors in R_d or by RBW broadening.

**Standard practice.** P-18, P-28.

**Strongest reading.** An electron-phonon estimate gives 0.14-0.17 K, the order of the extracted values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 2d, 4b; C-001
- **Would settle it:** Resolve C-03, then show the model inputs and residuals with uncertainties of the mean.
- **Summary:** The model has the right order of magnitude; the data cannot test its shape and their resistance dependence rests on the unreproduced Fig. 3c abscissa.

### D-06: Disordered-limit prediction, no free parameters

**Claim (verbatim).** "Here the base electron temperature at the bath, Tel = 110 mK, is determined independently by quantum-dot thermometry (See Supplementary Information Fig. S3), providing a calibration point for the model without additional free parameters." (p. 6)

**Internal evidence.** No Sigma, volume or diffusion conductance is stated.

**Literature.** My estimate with Karvonen constants reproduces the curve [C-001]; Sigma depends on film disorder, though T varies only as Sigma^(-1/6).

**Alternatives.** -

**Standard practice.** P-28.

**Strongest reading.** -

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Would settle it:** SI Fig. S3 and a list of model parameters.
- **Summary:** Thermometry data and model parameters are not available.

### D-07: Phonons at bath temperature

**Check.** Karvonen et al. report T_e^6 >> T_p^6 for heated Au films on oxidized Si [C-001], so neglecting T_p changes T_e little. The same paper found the phonons of its Joule-heated film above the bath temperature, so the support is for T_e being insensitive to T_p, not for T_p = T_bath itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Electron temperature is insensitive to the phonon temperature when T_e^6 >> T_p^6.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
