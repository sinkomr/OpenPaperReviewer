# Phase 3: Group C, Optical response and incident power

### C-01: Optical response agrees with single pixel

**Check.** Fig. 3 shows the J23 curve on the df/f medians and within the violins of dx/dP over its range (about 1e-13 to 2e-12 W). J23 itself was not opened [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The J23 curve lies on the df/f medians and inside the dx/dP spread.

### C-02: Tracking reduces spread

**Claim (verbatim).** "Here we also demonstrate that when the individual resonators are well tracked across the loading regime the measurement spread is significantly reduced." (Sec. IV A, p. 4)

**Internal evidence.** Fig. 3 shows one set of distributions; there is nothing to compare the spread with.

**Literature.** An earlier TIM analysis showed improved recovery with better calibration [C-005]; it is another dataset.

**Alternatives.** The spread may be set by detector-to-detector differences rather than tracking.

**Standard practice.** Show before and after (P-3, P-4).

**Strongest reading.** The spread in df/f and dx/dP for this analysis is moderate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** The same distributions with and without the tracking step.
- **Summary:** No untracked or poorly tracked data are shown for comparison.

### C-03: Two-parameter responsivity model

**Check.** The R0, P0 model of Eqs. 4 and 7, the form used in [C-001], passes through the distributions in Fig. 3 over more than two decades of power. No residuals or parameter spreads are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The median-parameter curve passes through all ten distributions.

### C-04: Blackbody temperature range

**Claim (verbatim).** "The blackbody reaches a minimum temperature of TBB ≈ 3.5 K and was increased by 0.5 K steps up to 7.5 K." (Sec. IV A, p. 4)

**Internal evidence.** 3.5 to 7.5 K in 0.5 K steps is nine temperatures. Figs. 3 and 5 have ten loadings and Fig. 5's axis runs 3.65, 4.00, ..., 8.00 K. The lowest tabulated power, 6.44e-15 W, is near what a two-polarization blackbody gives at 3.65 K (6.0e-15 W) and not at 3.5 K (3.9e-15 W), assuming 0.78 transmission over 0.70-1.07 THz.

**Literature.** Not applicable.

**Alternatives.** Rounded or remeasured thermometer values.

**Standard practice.** Temperatures and powers should be tabulated (P-6, P-8).

**Strongest reading.** Ten loadings from about 3.65 to 8 K were probably used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** A table of thermometer temperature against computed power.
- **Summary:** Fig. 5 shows ten loadings up to 8.00 K, lowest 3.65 K; the text gives nine up to 7.5 K.

### C-05: Incident power calculation

**Claim (verbatim).** "Nm describes the total number of modes." (Sec. IV A, Eq. 3, p. 4)

**Internal evidence.** NEP_inc and the efficiency both scale with this power, and N_m is never stated. My integral with N_m = 2 and 0.78 transmission over 0.70-1.07 THz reproduces the plotted powers from 4 to 8 K to within about 7%, so two polarizations of one spatial mode were probably assumed. A 254 um circular guide cuts on TE11 at 692 GHz and TM01 at 903 GHz; about 16% of the modelled in-band power at 5.5 K (25% at 8 K) lies above 904 GHz, where Eq. 3 with a single spatial mode may not hold. Eq. 3 also lacks its left-hand side.

**Literature.** The absorber is designed for both polarizations [C-006].

**Alternatives.** Extra modes coupling through the horn would raise the true power and lower the inferred efficiency.

**Standard practice.** State N_m, the integration limits, blackbody thermometry and an uncertainty on P (P-8).

**Strongest reading.** P_inc is a model value for an assumed mode count, plausibly two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; paper: Fig. 1; C-006
- **Would settle it:** State N_m and limits; simulate horn coupling above 903 GHz.
- **Summary:** The formula is standard, but the mode number is not given and the test passband lets more than the fundamental waveguide mode through.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
