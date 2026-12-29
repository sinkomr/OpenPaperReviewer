# Phase 3: Group B, Room-temperature measurements

### B-01: Frequency range of the sweep

**Check.** The Fig. 3d frequency scale spans about 4.1 to 5.3 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** The Fig. 3d frequency scale spans about 4.1 to 5.3 GHz.

### B-02: External coupling rates

**Claim (verbatim).** "We measure coupling rates of γc/(2π) = 39.0 ± 13.9 for LNOS EMCs and γc/(2π) = 96.3 ± 30.5 for LiSa EMCs, with maximum measured values of γc,max/(2π) = 72.6 kHz and γc,max/(2π) = 198 kHz" (Sec. IV)

**Internal evidence.** Colour maps in Fig. 3d,e agree with the ranges. The number of devices and fit errors are not given; the means lack the unit kHz. From the Fig. 3b dip (−0.075 dB) and Qi ≈ 400, γc/2π ≈ 50 kHz, which agrees.

**Literature.** No literature needed.

**Alternatives.** Sec. V reports γc of 117 and 509 kHz on cooling, against 54 and 119 kHz at room temperature, and attributes it to an uncalibrated environment. If so, the absolute room-temperature values carry that uncertainty.

**Standard practice.** P-5, P-19: calibration and device count missing.

**Strongest reading.** Relative values within one setup, with LiSa above LNOS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; paper: Sec. V
- **Would settle it:** A calibrated reflection measurement, or a known reference load on the same probes.
- **Summary:** Valid as fit values in one setup; absolute values carry the unexplained factor of 2 to 4 seen between setups, and N is not given.

### B-03: Measurement confirms simulated coupling

**Claim (verbatim).** "These results confirm the strong coupling we simulate in sec. II for LNOS devices" (Sec. IV)

**Internal evidence.** Simulation is an upper value; the measured mean is 0.6 of it.

**Literature.** None.

**Alternatives.** Calibration uncertainty (B-02) is as large as the difference.

**Standard practice.** P-5.

**Strongest reading.** Same order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Sec. IV
- **Would settle it:** Calibrated γc for the simulated geometry.
- **Summary:** Measured mean 39 kHz and maximum 73 kHz against a simulated 'up to 67 kHz' agree in order of magnitude only, with uncalibrated values.

### B-04: Room-temperature Q means

**Check.** The maps show the stated range and the means agree within their spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e
- **Summary:** The maps show the stated range and the means agree within their spread.

### B-05: Highest room-temperature Q

**Claim (verbatim).** "the highest internal quality factors we observe at room temperature are of Qi = 810 (Qi = 690) for LNOS (LiSa) EMCs" (Sec. IV; App. G; VII)

**Internal evidence.** Fig. 3d,e colour scales end near 540. App. H says the 690 device lies outside the plotted sweep. The values may come from devices not plotted.

**Literature.** None.

**Alternatives.** A poorly constrained fit on an undercoupled resonance could give a high outlier; no spectrum or error bar is shown.

**Standard practice.** P-21.

**Strongest reading.** Typical room-temperature Qi of 200 to 500 is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d,e; paper: App. H
- **Would settle it:** The spectrum and fit of the two devices.
- **Summary:** No figure or table holds the 810 or 690 device; the Fig. 3 colour scales end near 540.

### B-06: Radiation loss negligible at room temperature

**Check.** The rise of Q to about 1e4 on cooling shows radiation Q is well above 400 for the cooled devices; the pointer to the Fig. 3b inset is wrong (it is Fig. 3d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; paper: Fig. 4d,e
- **Summary:** The rise of Q to about 1e4 on cooling shows radiation Q is well above 400 for the cooled devices; the pointer to the Fig. 3b inset is wrong (it is Fig. 3d).

### B-07: Room-temperature loss matches expectation

**Claim (verbatim).** "we expect room-temperature quality factors of Qi = 400 − 800, although the precise value depends on device design and fabrication details (App. G) [28, 29]. The measured loss rates therefore agree well with expected material loss" (Sec. IV)

**Internal evidence.** App. G recomputed: 0.15/300 + 0.85/1500 gives Q = 938. It then quotes 300 to 400 for comparable devices and 200 to 500 measured.

**Literature.** [21] (C-004) gives room-temperature Q of a few hundred; [29] was opened as a preprint but the quoted 950 was not located (C-008).

**Alternatives.** Electrode roughness or anchor damage could also give a few hundred.

**Standard practice.** P-4: assumed loss values carry no uncertainty.

**Strongest reading.** Measured values are of the order expected for Al on LN.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. G
- **Would settle it:** A participation estimate with sourced material Q at 5 GHz and its uncertainty.
- **Summary:** Benchmarks in the paper range from 300 to 940, so agreement is only to a factor of about two.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
