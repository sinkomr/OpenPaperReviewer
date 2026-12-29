# Phase 3: Group C, Temperature sweeps and frequency shifts

### C-01: AlN temperature fits

**Check.** The curves follow the data apart from a few low-temperature points. Suppl. Fig. 9b,d shows β1 and D scattered over orders of magnitude with large errors, so these two carry no physical information; agreement of curve and data as claimed holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c
- **Summary:** Fits follow the data; several of the six parameters are poorly constrained.

### C-02: Aluminium Tc

**Check.** In Suppl. Fig. 9f the TE011 values are 1.25-1.5 K, while TM010 values are mostly 1.4-1.6 K, with 2.0 K at -140 dBm and 1.9 K at -50 dBm. How 1.3(2) K combines both is not stated. The wall loss enters near the top of the range only, so Tc is weakly constrained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. 9f
- **Would settle it:** State the weighting used, or fix Tc to the measured value of the cavity alloy.
- **Summary:** TE011 fits give about 1.3 K; TM010 fits give mostly 1.45-2.0 K.

### C-03: Cross-check of fits

**Check.** QTLS,0: 3.4(1)/3.59(4), 7.4(2)/7.2(6), 8.0(3)/8.52(9), 3.9(2)/3.64(3) (e5); Qother likewise agrees. Differences are up to 7 % for QTLS,0 and 9 % for Qother (AlN TM010, 1.18(7) against 1.08(4)e5), about two combined errors at most; β2 is shared between the fits, so they are not fully independent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 8-9, Tables 1, 2
- **Summary:** QTLS,0 and Qother from the two sweep types agree within about 10 %.

### C-04: High-power QTLS,0

**Claim (verbatim).** "At higher power (above -60 dBm), the zero-temperature TLS quality factor component estimation from the fit also increases" (Results, p. 8)

**Internal evidence.** Suppl. Fig. 9a: AlN TE011 stays near 8e5 up to -60 dBm, its last point, with no rise; AlN TM010 rises to 1e6 at -50 dBm; LiNbO3 reaches about 5e6 (TM010) and 7e6 (TE011), and LiNbO3 TE011 begins to rise near -90 dBm.

**Strongest reading.** Fitted QTLS,0 departs from its low-power value at high power in some modes. It is a sign that Eq. (6) fails there, as the paper says.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Suppl. Fig. 9a
- **Would settle it:** A table of the fitted values behind Suppl. Fig. 9a.
- **Summary:** The text says up to 1e6 in both AlN cases and again 1e6 for LiNbO3; the supplementary plot shows otherwise.

### C-05: No quasiparticles in Nb

**Check.** At 1.5 K, T/Tc is about 0.16 and Fig. 3b,d show no decrease of Q0 at high temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b,d
- **Summary:** Niobium (Tc 9.2 K) has negligible thermal quasiparticles below 1.5 K, and no downturn is seen.

### C-06: QTLS,0 constancy

**Claim (verbatim).** "the TLS quality factor at base temperature QTLS,0 (a) is constant for power magnitudes smaller than -60 dBm for all resonances under study." (Suppl. Fig. 9 caption, p. 29)

**Internal evidence.** In Suppl. Fig. 9a the LiNbO3 TE011 points are about 4e5 from -110 to -95 dBm, 6e5 at -85, 1.7e6 at -75, 5e6 at -70 and 7e6 at -65 dBm. Many AlN TE011 error bars span more than a decade.

LiNbO3 TM010, with small errors, also rises from about 8e5 at -80 dBm to 1.7e6 at -60 dBm.

**Strongest reading.** Constant at low power, but not up to -60 dBm in both LiNbO3 modes. Low-power values, which the paper uses, are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Suppl. Fig. 9a
- **Would settle it:** Refit with Pc constrained by the power sweep.
- **Summary:** In that panel both LiNbO3 modes rise below -60 dBm, TE011 from about 4e5 to 7e6.

### C-07: Log term and temperature

**Check.** Fig. 3b keeps the -40 dBm curve near 1.29e5 to 1.5 K, above the low-power curves. Fig. 3a has no curve above about -50 dBm, the fitted onset, and its curves converge above 400 mK where wall loss dominates, so AlN shows nothing either way.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** AlN TM010 temperature sweeps at -45 and -40 dBm.
- **Summary:** The high-power excess persists with temperature for LiNbO3; AlN temperature data stop at the onset power.

### C-08: AlN frequency shift

**Claim (verbatim).** "provides further evidence of the TLS nature of the dielectric losses in the material in the case of the AlN sample resonances." (Suppl. Note 4, p. 27)

**Internal evidence.** Note 4 states the fit underestimates the base-temperature QTLS,0 by an order of magnitude. In Suppl. Fig. 10a the data lie well below the fit between 200 and 350 mK and the last points above it.

**Alternatives.** A temperature-dependent permittivity or piezo/pyroelectric response of the crystal would also shift the frequency; not considered.

**Strongest reading.** A low-temperature shift of the sign TLS predict, not a quantitative confirmation (P-15).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Note 4, Suppl. Fig. 10
- **Would settle it:** A joint fit of loss and frequency shift with one TLS strength.
- **Summary:** The shape is qualitatively TLS-like, but the fitted TLS strength is ten times that from loss and TM010 data deviate from the curve.

### C-09: LiNbO3 frequency shift

**Claim (verbatim).** "The frequency shift of each resonant mode as a function of temperature is also analyzed for both materials to corroborate the TLS behavior" (Results, p. 9)

**Internal evidence.** Suppl. Note 4: LiNbO3 TM010 fits over the whole range only with QTLS,0 near 1e3, about 800 times stronger TLS than the loss gives; TE011 rises monotonically, 'incompatible with the regression model'. The main text does not say so.

**Alternatives.** Another temperature-dependent mechanism in LiNbO3 (ferroelectric, pyroelectric, impurity spins [C-011]) is indicated and not identified; this also bears on E-02.

**Strongest reading.** The analysis was done; it corroborates nothing for LiNbO3. TLS behaviour still rests on the loss data (B-02).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Suppl. Note 4, Suppl. Fig. 11
- **Would settle it:** State in the main text that the LiNbO3 shift is unexplained, and identify it.
- **Summary:** For LiNbO3 the supplement reports that the data are incompatible with the TLS model.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
