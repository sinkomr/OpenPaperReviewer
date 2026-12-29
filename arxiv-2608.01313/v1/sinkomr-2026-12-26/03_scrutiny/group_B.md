# Phase 3: Group B, Adiabatic drive

### B-01: Zero crossing before first node

**Check.** In Fig. 2c,d the dark zeroth-step region ends entirely on one side of zero bias near 0 dBm, so one edge has crossed zero before closure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** The zeroth-step edge passes through zero bias before the step closes.

### B-02: Adiabatic enhancement

**Claim (verbatim).** "the absolute value of 𝜂 increases monotonically with 𝑃, approaching unity at high power." (Sec. 2.2, p. 7; Fig. 2e)

**Internal evidence.** Fig. 2e rises from about 20 % to a largest plotted 85 % (Phi+) and 77 % (Phi-). The last few points scatter by about 10 points, which does not change the trend. SQUID-2 (Fig. S7e) rises to about 85 % and 50 %.

**Literature.** The quasistatic result follows from the current-biased RSJ model [C-002].

**Alternatives.** Heating would suppress both branches and cannot by itself drive one edge through zero.

**Standard practice.** No uncertainties are given (P-2); the trend is far larger than the scatter.

**Strongest reading.** As claimed: monotonic growth toward unity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e; paper: Fig. S7e; C-002
- **Summary:** Monotonic rise to about 85 % and 77 %, with scatter of order 10 points at the top, as the quasistatic picture requires.

### B-03: Quasistatic fit

**Check.** With eta(0) = 0.15 and alpha = 0.93 the expression gives 18 % at -15 dBm, 22 % at -9 dBm and 100 % near -0.8 dBm, which matches the plotted curve. At -15 to -11 dBm the data (20-22 %) lie slightly above it (see B-04). Alpha has no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Summary:** The two-parameter curve follows the data; it sits a few points low at the lowest powers.

### B-04: Low fitted eta(0) attributed to heating

**Claim (verbatim).** "This discrepancy could be attributed to an elevated electron temperature during the microwave measurements [23, 37]." (Sec. 2.2, p. 8)

**Internal evidence.** The fitted eta(0) are -16 % and 15 %, compared with 'approximately 18 %' before irradiation (Fig. 1f peaks read about 20-21 %). But the measured points in Fig. 2e at -15 to -11 dBm are +20 to +22 % and -20 to -22 % (reading uncertainty about 2 points), equal to the dc values. The fitted curve itself lies below these points. At -15 dBm the model factor 1/(1 - 0.93 x 10^(-15/20)) = 1.20, so eta(0) is an extrapolation of the fit and not a measured quantity.

**Literature.** Nothing in the cited works can change what Fig. 2e plots.

**Alternatives.** The fit form (ac current proportional to 10^(P/20), with one alpha for both flux points) and a least-squares weighting dominated by the steep high-power points account for a low eta(0).

**Standard practice.** A fitted intercept is compared with data only after checking the data at that end of the range (P-6).

**Strongest reading.** The fit returns a smaller intercept than the dc value; the data show no reduction of eta under weak irradiation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e, points at -15 to -11 dBm; paper: Fig. 1f
- **Would settle it:** Fit residuals, or eta at the lowest powers listed next to the dc value at the same flux and cooldown.
- **Summary:** The lowest-power microwave data read 20-22 %, not below the dc value; only the extrapolated fit parameter is low.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
