# Phase 3: Group B, Tuning dependence and origin

### B-01: no trend with tuning

**Claim (verbatim).** "Across variations in charge occupation, confinement, source-drain bias, and charge-sensor operating conditions, neither the noise amplitude nor the spectral dependence shows a reproducible trend in electrostatic tuning" (abstract; Fig. 3)

**Internal evidence.** Occupation, dot position and bias sweeps show no clear trend (B-02, B-04, B-06). The sensor sweep does: median σµ is 4.3, 5.6 and 8.2 µeV for blockade, flank and onset, and median S1 is 0.43, 0.53 and 1.8 µeV²/Hz (vector reading of Fig. 3(n,p); see B-07). Separately, the sweeps have different levels: median S1 is 4.9 µeV²/Hz in the occupation sweep and 0.52 in the confinement sweep.

**Literature.** Not needed.

**Alternatives.** Scatter of a factor of 3 or more per point can hide moderate trends; no sensitivity limit is given. Authors could reply that the sensor sweep was not repeated, so its trend is not shown to be "reproducible"; but then its absence is not shown either.

**Standard practice.** Effect-size bounds (P-20) and repeated, interleaved sweeps (P-7).

**Strongest reading.** No trend is resolved with occupation, dot position or source-drain bias; the noise is higher at the strongest sensor operating point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(n-p); paper: Fig. 3(b-d,f-h,j-l)
- **Would settle it:** Sensor-regime sweep repeated in randomised order at fixed QD voltages, with sensor gate and sensor bias varied separately.
- **Summary:** Holds for occupation, position and bias within scatter; fails for charge-sensor regime, where σµ rises about twofold.

### B-02: carrier number

**Claim (verbatim).** "Neither S1 , γ nor σµ shows systematic evolution with carrier number" (p. 3, Fig. 3(b-d))

**Check.** Rank correlation with charge number (vector reading, n = 19) is 0.12 for S1, -0.05 for γ and 0.45 for σµ; the last is marginal and driven by scatter of factors of several. The claim holds as absence of a resolved trend, not as a bound on screening.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b-d)
- **Summary:** 19 plotted points show no monotonic trend beyond their scatter.

### B-03: trap location from absent screening

**Claim (verbatim).** "We interpret the measured absence of charge-noise screening at high occupation numbers as an indication that the charge traps are either located in direct vicinity to the QD and with a narrow TLF separation" (p. 3)

**Internal evidence.** No estimate of the expected screening effect for 4 to 15 carriers is given, so the absence cannot be compared with a prediction. The offered alternatives (very near or very far) span almost all positions.

**Literature.** Ref. [39] [C-009] reports screening in a Si charge sensor; Ref. [26] [C-010] reports a weak or small effect. The citations are apt.

**Alternatives.** Screening by gates that dominates over screening by dot carriers, or an effect smaller than the scatter.

**Standard practice.** A quantitative screening model (P-12).

**Strongest reading.** Any screening by added carriers is not resolved at this precision.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b-d); C-009; C-010
- **Would settle it:** A calculation of the expected change in S1 with occupation, compared with a bound from the data.
- **Summary:** An unresolved trend with factor-of-several scatter does not locate traps.

### B-04: dot position

**Claim (verbatim).** "no systematic trend with respect to the effective dot position is observed" (p. 3, Fig. 3(f-h))

**Check.** Rank correlations (n = 26) are 0.24, -0.07 and 0.18 for S1, γ and σµ. The conversion to position is in S4 and was not checked; the null result also holds against the raw ordering of points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f-h)
- **Summary:** No trend is visible across the plotted position range.

### B-05: repeats differ

**Claim (verbatim).** "these variations are not reproducible between repeated measurements (light vs dark blue points), indicating that they do not only arise from local differences in the material environment, but instead also from electrostatic changes that occur over time." (p. 3, Fig. 3(f))

**Check.** In Fig. 3(f) the dark points lie mostly well below the light ones (medians about 0.3 and 1.4 µeV²/Hz from marker positions and colours). A change in the environment between sweeps is the natural reading; a change in setup noise between sweeps is not excluded in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f)
- **Summary:** The two repeats differ clearly in S1, so the noise is not fixed by gate position alone.

### B-06: source-drain bias

**Claim (verbatim).** "all three quantities S1 , γ and σµ remain unchanged within the statistical uncertainty." (p. 3, Fig. 3(j-l))

**Internal evidence.** Eleven points scatter over about a factor of 15 in S1 with no clear bias dependence (rank correlation 0.49, not significant for n = 11). The bars in Fig. 3 are ranges over the flank, not uncertainties.

**Literature.** Ref. [25] [C-011] reports that noise increases very slightly when electrons are injected into excited states, a weaker effect than these data could resolve.

**Alternatives.** An effect below the scatter.

**Standard practice.** Stated uncertainties (P-3).

**Strongest reading.** No bias dependence larger than the point-to-point scatter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(j-l); C-011
- **Would settle it:** Uncertainties from repeated traces at each bias and a fitted slope with its error.
- **Summary:** No trend is resolved, but no statistical uncertainty is given to test "unchanged within" it.

### B-07: charge-sensor power

**Claim (verbatim).** "no systematic dependence of the extracted noise parameters is observed (Fig. 3(n–p)), indicating negligible sensor-induced activation of the TLF environment." (p. 4, Fig. 3(n-p))

**Internal evidence.** Read from the vector graphics (29 points): σµ spans 3.7 to 4.9 µeV in sensor blockade (9 points, below about 0.003 fW) and 6.3 to 11.3 µeV at sensor onset (10 points, about 10 to 200 fW), with flank values between (median 5.6). Median S1 is 0.43, 0.53 and 1.8 µeV²/Hz. Rank correlation with PCS is 0.87 for σµ and 0.72 for S1. γ shows no trend. The rise is visible by eye in Fig. 3(p).

**Literature.** Not needed.

**Alternatives.** The dependence need not be caused by dissipated power: the onset regime uses a sensor-gate voltage near 8 V instead of 12 V, which could retune the environment, a conducting sensor couples its own noise, and drift during the sweep would mimic the trend. Each is a dependence on sensor operating conditions, which the claim denies.

**Standard practice.** Randomised order and separate variation of VSG and sensor bias (P-7, P-8).

**Strongest reading.** Sensor operation changes the noise by up to about a factor of 2 in σµ (about 4 in median S1), within the spread of the full data set; γ is unaffected. The cause is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(n); paper: Fig. 3(p)
- **Would settle it:** Repeat the sensor sweep in random order, varying sensor bias at fixed VSG.
- **Summary:** The plotted σµ rises with sensor power and its blockade and onset values do not overlap.

### B-08: traps outside the graphene

**Claim (verbatim).** "this finding might suggest that the charge traps are not located primarily in the BLG layer itself" (p. 4)

**Internal evidence.** The premise is absence of enhancement with bias and sensor power. B-07 finds enhancement with sensor regime. No estimate shows how much energy reaches traps in any layer.

**Literature.** None offered.

**Alternatives.** Weak trap-phonon coupling in any layer, or traps far from where power is dissipated.

**Standard practice.** A heating estimate (P-12).

**Strongest reading.** Bias up to 1 meV produces no resolved change.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3(n-p)
- **Would settle it:** An estimate of the local phonon and electron temperature at trap sites, or layer-resolved device variations.
- **Summary:** Its premise of no enhancement fails for the sensor, and no energy-flow estimate is given.

### B-09: temperature

**Claim (verbatim).** "we do not find a significant rise in charge noise amplitude, frequency exponent or integrated charge noise between an electron temperature of 20 mK and 265 mK (see Sec. S5)." (p. 5)

**Internal evidence.** The text calls the trend not fully conclusive. No data appear in the main text.

**Literature.** Ref. [25] [C-011] reports an almost linear rise. Ref. [20] [C-012] finds an approximately linear rise only on average, with strong dot-to-dot deviations, so a weak trend in one device would not be anomalous; either way the data are needed.

**Alternatives.** Electron temperature not reaching lattice or trap temperature; too little range or precision.

**Standard practice.** Data with uncertainties (P-3).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5
- **Would settle it:** The S5 data with uncertainties and a linear-in-T fit.
- **Summary:** The data are only in the unavailable supplement.

### B-10: stochastic and decoupled

**Claim (verbatim).** "Together, these observations suggest that low-frequency charge noise in BLG quantum dots is governed by stochastic fluctuations of the local environment, largely decoupled from the electrostatic and current operating conditions" (p. 5)

**Internal evidence.** The scatter and non-repeatability (B-05) support stochastic variation. The sensor dependence (B-07) limits "decoupled". The paper hedges with "suggest" and "largely".

**Literature.** Not needed.

**Alternatives.** Setup noise varying in time would also look stochastic.

**Standard practice.** Floor control (P-23).

**Strongest reading.** Variation between nominally similar settings exceeds any resolved dependence on occupation, position or bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Time series of S1 at one fixed setting compared with the variation across settings.
- **Summary:** Large uncontrolled scatter is shown; decoupling from sensor conditions is not.

### B-11: intrinsic noise

**Claim (verbatim).** "indicating that we extracted the intrinsic semiconductor noise." (abstract)

**Internal evidence.** Page 3 says differences between platforms might be masked by a common source such as amorphous oxide layers or metal-gate interfaces, both present here (two Au gate layers and ALD Al2O3). That is inconsistent with reading the result as intrinsic to the semiconductor or, as p. 7 puts it, to BLG-hBN heterostructures. No PSD at blockade or peak top is shown to exclude setup noise; Fig. 1(c) shows traces only.

**Literature.** Not needed.

**Alternatives.** "Intrinsic" may mean only not an artefact of technique or environment (p. 5), which the resonator supports; the abstract says "semiconductor". Gate-dielectric traps (not excluded), gate-line voltage noise (not discussed), current-amplifier noise (no control shown; the resonator measurement on another device argues against it dominating at order of magnitude).

**Standard practice.** Floor control and a dielectric or gate-stack variation (P-8, P-23).

**Strongest reading.** The measured level is a property of these devices that is not strongly set by occupation, dot position or bias, and is seen at similar order with two readout methods.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: abstract, pp. 3, 7; paper: Fig. 3(n-p)
- **Would settle it:** Devices differing only in gate dielectric, and PSDs at peak top and blockade.
- **Summary:** Weak tuning dependence does not place the source in the semiconductor, and the paper itself allows oxide or metal gates.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
