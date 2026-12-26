# Scrutiny, group C: Voltage-controlled oscillation

### C-01: Tuneable pulse rate

**Check.** Fig. 3a shows a pulse rate that rises with heater current over tens of MHz for many bias currents. The control variable plotted is heater current (a current-controlled rate unless the heater impedance is given). The tunable rate is established; its periodicity is judged in C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The counted rate tunes with heater current.

### C-02: Stable voltage-controlled oscillations

**Claim (verbatim).** "The interaction between Joule heated switching dynamics and the shunt resistor gives rise to stable, voltage-controlled oscillations." (Abstract; conclusion)

**Internal evidence.** The measured data are count rates (Fig. 3a). No measured time trace or spectrum of a free-running pulse train is shown, and no jitter or linewidth (P-17). Periodicity appears only in simulation (Fig. 2c). Measured rates rise gradually from near zero (already several MHz at 8 µA heater current on the 33 µA curve), where the theoretical map switches on abruptly. The 33 µA curve has outlying points near 13.2-13.6 µA.

**Literature.** Shunted nanowires do sustain relaxation oscillations, shown with voltage traces and FFTs [C-001].

**Alternatives.** Thermally activated, irregular switching below the self-oscillation threshold also gives a heater-dependent count rate. Nothing measured separates the two, especially in the low-rate tail. No unshunted or changed-shunt control isolates the shunt's role (P-6).

**Standard practice.** Time traces or power spectra across the tuning range, and frequency stability over time.

**Strongest reading.** The shunted device emits pulses at a heater-tunable mean rate, plausibly by relaxation oscillation. Stability and periodicity are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Fig. 2c; C-001
- **Would settle it:** Measured time traces or RF spectra, with linewidth, across the tuning range.
- **Summary:** Only a mean count rate is measured; periodicity and stability are not shown.

### C-03: VCO gain 19.93 MHz/µA

**Claim (verbatim).** "tuneable voltage controlled oscillatory (VCO) regimes with gain (K) of 19.93 MHz/μA" (Abstract; p. 5)

**Internal evidence.** The fit is in supplementary section 5, not available. Digitizing Fig. 3a gives local slopes reaching roughly 15-21 MHz/µA, so the order of magnitude agrees. The bias current, fit range and uncertainty of 19.93 are not stated (P-3); four figures imply a precision that cannot be checked.

**Literature.** Not applicable.

**Alternatives.** The "optimum" picked from many curves and windows depends on the window chosen (P-16).

**Standard practice.** State curve, range, fit and uncertainty.

**Strongest reading.** Slopes of order 15-20 MHz/µA exist in the plotted data; the quoted value cannot be verified.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 5
- **Would settle it:** Supplementary section 5 or the count-rate data.
- **Summary:** Fit is in an unavailable supplement; plot confirms only the order of magnitude.

### C-04: INL of 0.45 %

**Claim (verbatim).** "with integral non-linearity (INL) of 0.45%" (Abstract; p. 5)

**Internal evidence.** Only the number is given. The range over which non-linearity was integrated is not stated; a narrow enough window of any smooth curve has small INL. The plot's markers are too large to test 0.45 % (my digitization resolves a few per cent).

**Literature.** Not applicable.

**Alternatives.** Window selection after seeing the data (P-16).

**Standard practice.** INL is quoted with its input range and full-scale output.

**Strongest reading.** Fig. 3a has visibly near-linear stretches; the value cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The fit range, residuals and data from supplementary section 5.
- **Summary:** Range and fit are in an unavailable supplement.

### C-05: Highest measured rate

**Check.** Fig. 3a reaches ≈68 MHz on the 33 µA curve, agreeing with the stated value within reading. 'Stable' refers to the smooth run of points, not to measured frequency stability (see C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted maximum.

### C-06: Qualitative model agreement

**Check.** Both maps show onset moving to lower heater current as bias rises. They differ in detail: the model switches on at ≈11 µA at 33 µA bias where the data already show several MHz at 8 µA, and the model saturates where data rise gradually. The claim is only qualitative and a fitted boundary conductance is declared, so it holds as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shared trend; large quantitative differences, only qualitative agreement claimed.

### C-07: 0.52 GHz projection

**Check.** The calculation and parameters are only in the unavailable code. Rates near 1 GHz have been seen in another shunted nanowire [C-001], so the value is not implausible.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The code and parameter set.
- **Summary:** Model inputs not available.

### C-08: Recovery-limited rate

**Check.** Established: a relaxation period is the sum of the current diversion and recovery times [C-001]. The cited perspective [33] could be read only as an abstract, which mentions short dead times [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard relaxation-oscillator physics.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
