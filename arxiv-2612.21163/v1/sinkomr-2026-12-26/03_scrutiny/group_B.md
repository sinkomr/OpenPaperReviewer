# Group B: Data taking and calibration

### B-01: real-time tracking with injected noise

**Claim (verbatim).** "We track the cavity resonance in real time by injecting broadband noise during mechanical tuning-by-opening" (Abstract)

**Internal evidence.** Fig. 3a shows the cavity Lorentzian visible in a single 20-FFT spectrum; Fig. 3b shows four successive representative spectra with the peak moving by about 11 kHz per step. The fit and window re-centring rule are described.

**Literature.** No outside source needed.

**Alternatives.** None that would mimic a moving resonance of this width.

**Standard practice.** Processing is described (P-6).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows the tracked resonance.

### B-02: stepped positioning impractical

**Check.** A reported mechanical behaviour (static friction; drift up to about 100 kHz after stopping); no trace is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible reported observation.

### B-03: 23% time penalty of injected noise

**Claim (verbatim).** "with a power level set to give a signal-to-noise ratio of about 1.5, increasing the measurement time by about 23%." (p. 3)

**Internal evidence.** No derivation is given. Fig. 3 reads floor ≈ 0.0175 aW and peak ≈ 0.0265 aW, so on resonance the noise is about 1.5 times the off-resonance level. The paper's own relation df/dt ∝ Tsys^−2 (p. 1) then gives a time factor of 1.5² = 2.25 at the peak. Weighting over the whole Lorentzian, with noise 1 + 0.5 L and signal L, the integral ∫L²/(1+0.5L)² gives a factor 1.5^1.5 = 1.84. The quoted 1.23 equals √1.5.

**Literature.** The radiometer relation (fluctuation ∝ noise power/√(bandwidth × time)) is as in [C-003].

**Alternatives.** "Signal-to-noise ratio" might be defined differently, or the injected level may have been lower than in Fig. 3. The definition that matches Fig. 3 gives 80–125%.

**Standard practice.** P-14.

**Strongest reading.** The injected noise costs roughly a factor of two in time for the spectrum shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 1 scan-rate relation; C-003
- **Would settle it:** the injected noise power relative to Tsys and the calculation behind 23%.
- **Summary:** Fig. 3 noise ratio and the radiometer relation imply about 80–125%, not 23%.

### B-04: comparable to step-by-step

**Claim (verbatim).** "The resulting scan rate is nevertheless comparable to that of a step-by-step approach, which loses about 20% of the total time to cavity characterization at each step for Q ∼ 106." (p. 3)

**Internal evidence.** Rests on B-03. With a time factor of 1.8–2.25, the noise-injection method uses 45–56% of its time to offset the added noise, against about 20% quoted for characterization. The 20% figure is asserted.

**Literature.** None cited.

**Alternatives.** Stepping is reported to be mechanically impractical here (B-02), which would still favour continuous scanning.

**Standard practice.** A measured comparison, or a time budget.

**Strongest reading.** Continuous scanning is the workable option for this mechanism; equal speed is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: p. 3
- **Would settle it:** a time budget for both schemes at the same sensitivity.
- **Summary:** Comparison rests on a penalty the paper's own data do not give.

### B-05: scan rate at about 10 steps/s

**Claim (verbatim).** "by decreasing the cavity resonance frequency fc at a constant motor speed of v ∼ 10 steps/s, yielding a scan rate of 23.9 MHz day−1." (p. 2)

**Internal evidence.** 23.9 MHz/day equals 1003.8 MHz over 42 days. That needs about 370 Hz/s while acquiring (74% duty). The stated 20 Hz per step at 10 steps/s gives 200 Hz/s, or about 13 MHz per calendar day; Fig. 2's slope (15.8 MHz per revolution) with 5.8 µrad steps gives less. Fig. 4 is a "10 h long" dataset spanning 24 MHz, about 58 MHz/day.

**Literature.** None.

**Alternatives.** Friction jumps, a speed well above 10 steps/s, or rescans could reconcile the numbers; none is quantified.

**Standard practice.** P-8.

**Strongest reading.** About 1 GHz was covered in 42 days.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1 step size, p. 2 speed, Fig. 4
- **Would settle it:** the fc(t) record of the campaign.
- **Summary:** Stated speed and step size give about half the stated rate.

### B-06: amplifier gain

**Check.** A three-transmission calibration [22] is described; values are reported with a spread. No plot of GA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reported calibration with described method.

### B-07: system noise temperature

**Check.** The Fig. 3 floor, 0.0175 aW in 100 Hz, corresponds to P/(k·Δf) ≈ 13 K, consistent with (14 ± 2) K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the plotted noise floor.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
