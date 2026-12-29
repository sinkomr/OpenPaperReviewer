# Group E: data and analysis

### E-01: scan rate

**Check.** 25 Dec 2025 to 8 Apr 2026 is 104 days; 133 MHz / 104 d = 1.28 MHz/d. 6,650 steps × 780 s = 60 days of integration, a live fraction of 58%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the stated dates and band.

### E-02: signal efficiency

**Claim (verbatim).** "yielding a Monte Carlo validated signal efficiency with a band average of ⟨η⟩ = 76.04%." (p. 4)

**Internal evidence.** No simulation result, filter window length or uncertainty is given.

**Literature.** The cited pipeline papers [20, 36] describe similar processing; they cannot give this data set's value.

**Alternatives.** Not applicable.

**Standard practice.** SG window and injected-signal results (P-9, P-10).

**Strongest reading.** An efficiency of the usual size was applied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** SG window and the Monte Carlo recovery distribution.
- **Summary:** Neither the validation nor the filter window is shown.

### E-03: masked regions

**Check.** Narrow gaps appear in Fig. 4c. The criterion for calling a region spurious is not stated (P-15); this is taken up in the methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Masking is stated and visible; its criterion is not given.

### E-04: grand spectrum is N(0,1)

**Check.** Fig. 4b follows the Gaussian over about four decades; the high tail holds the flagged candidates. No fitted mean or width is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Histogram and Gaussian agree by eye; no fit parameters.

### E-05: all candidates were fluctuations

**Claim (verbatim).** "all were resolved as statistical fluctuations, leaving no persistent axion signature." (p. 4)

**Internal evidence.** 21 clusters were rescanned for 50–100 min; Fig. 4a shows one near 3.746 GHz at about 5σ. No rescan spectra, values or pass criterion are given.

**Literature.** Rescanning is the standard step.

**Alternatives.** An intermittent interference line would also vanish on rescan.

**Standard practice.** Rescan result per candidate and the threshold used (P-7, P-15).

**Strongest reading.** The authors report that none persisted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 4a
- **Would settle it:** A table of the 21 candidates with initial and rescan significance.
- **Summary:** No rescan data or criterion are shown.

### E-06: 3.1% systematic uncertainty

**Claim (verbatim).** "Combining these independent sources yields a conservative total systematic uncertainty of 3.1% on gaγγ." (p. 4)

**Internal evidence.** √(2.2² + 0.5² + 5.4² + 2.0²) = 6.18; half of that is 3.09%, as expected if the listed terms are fractional errors on noise or signal power and g scales as their square root. That step is not stated. The listed terms omit the magnetic field integral and the coupling β.

**Literature.** An earlier haloscope of this programme quotes 6% on its noise temperature alone [C-004], against 2.2% here for the Y-factor term.

**Alternatives.** Not applicable.

**Standard practice.** Full budget (P-4, P-19).

**Strongest reading.** The four listed terms give 3.1% on g.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-004
- **Would settle it:** A complete budget including noise-temperature accuracy, field and coupling.
- **Summary:** Arithmetic reproduces; "conservative" is not shown.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
