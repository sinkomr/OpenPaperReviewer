# 03 Scrutiny, group E: Wafer-level estimation at 2 K

### E-01: Linear approximation errors under back bias

**Check.** Fig. 8e at 4 V 1545 against Hall 2390: |diff|/mean = 43 %. The convention is not stated (relative to Hall it is 35 %). Estimates at 2 K are set against Hall at 4 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values reproduce as symmetric percent differences.

### E-02: Y-function unsuitable under back bias

**Check.** Median mu_0 about 1190, 1210, 1030 at VB = 1, 2, 4 V against Hall about 1400 at 2 V and 2400 at 4 V. mu_0 and mu_max are different quantities, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 8d shows it.

### E-03: Temperature extrapolation is closest

**Claim (verbatim).** "The best agreement with the Hall Effect data at 4 K, comes instead from performing an extrapolation of the carrier density evolution with temperature to 2 K, for each back gate value, from the variable-temperature C-V data collected on the MOSFETs" (Sec. V-1, p. 7, Fig. 8c, f)

**Internal evidence.** Stated differences: 2.3, 2.9, 11.8 % against 2.7, 14.5, 42.7 % for the linear method. At 0 V the two are indistinguishable (Hall spread is several percent). No Hall data at 1 or 3 V. No functional form, temperature range, validation point or uncertainty of the N_inv extrapolation is given, so it cannot be repeated. Curves are also offset in N_inv by about 5e11 cm-2 (p. 7).

**Alternatives.** Agreement at three biases could come from choices in an undisclosed procedure.

**Standard practice.** Define the procedure and test it by leaving out the lowest measured temperature (P-1).

**Strongest reading.** For VB = 2 and 4 V an estimate using extrapolated C-V data comes much closer to Hall peak mobility than the linear or Y-function estimates.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; Sec. V-1
- **Would settle it:** Publish the extrapolation and predict the measured 20 K C-V from data above 20 K.
- **Summary:** Clearly better at 2 and 4 V, no better at 0 V, and the extrapolation is not described.

### E-04: Close estimate of wafer-level mobility

**Claim (verbatim).** "can also be extended to provide a close estimation of cryogenic 300 mm wafer-level carrier mobility vs. inversion carrier density as a function of back-gate bias." (Abstract, p. 1)

**Internal evidence.** Fig. 8c vs 8a: peak agreement as in E-03; curve shape differs at low N and the peaks are offset by about 0.5e12 cm-2 (p. 7). No independent wafer-level truth exists: the reference is a few Hall dies at 4 K.

**Alternatives.** Same as E-03.

**Standard practice.** Same as E-03.

**Strongest reading.** An estimate of wafer-level peak mobility within about 3 % at 0 and 2 V and 12 % at 4 V relative to Hall dies, with a density offset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8c, 8f
- **Would settle it:** Validate on a second wafer or process split where the answer is not already known.
- **Summary:** Peak values are close at 0 and 2 V; the curves are shifted in density and 12 percent low at 4 V.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
