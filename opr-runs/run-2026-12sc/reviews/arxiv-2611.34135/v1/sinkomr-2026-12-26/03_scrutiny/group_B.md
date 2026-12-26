# Phase 3: Group B: Characterization, power and latency

### B-01: rejection with delay

**Check.** Released scan: 80.8 kcps at 0 ps, 31.1 kcps at 1100 ps, 0.3 kcps at 1600 ps [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; C-001
- **Summary:** The released scan shows the monotonic fall with two steps and a plateau.

### B-02: peak structure preserved

**Claim (verbatim).** "it can be seen that the structure and distance of the individual photon-number peaks is well preserved by the selection circuit" (Sec. II, Fig. 3c)

**Internal evidence.** From the released data [C-001]: peak separation 1ph to 2ph is about 510 to 520 ps in both traces. Full width at half maximum: single photon 170 ps (circuit) and 150 ps (TDC); two photons 220 ps and 138 ps. The minimum between the two- and three-photon peaks, relative to the smaller peak, is 0.74 (circuit, with the plot script smoothing) against 0.38 (TDC). The text itself states a slight degradation between two and three photons.

**Literature.** None needed.

**Alternatives.** Broadening from the Savitzky-Golay smoothing (100 ps window in the plot script) is not the cause: a 3-point average gives a similar two-photon width (230 ps) and a ratio of 0.66.

**Standard practice.** P-8: no confusion probabilities are given.

**Strongest reading.** The peak positions are preserved and one photon is separated from two or more; two and three are much less separated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Would settle it:** Fitted peak widths and confusion probabilities for circuit and reference, taken with an independent front end.
- **Summary:** Peak spacing is preserved; peak widths for two and three photons are clearly broadened.

### B-03: one and two separated

**Check.** Released data: minimum between the one- and two-photon peaks is 1.2 % of the two-photon peak [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Summary:** The minimum between the peaks is about 1 % of the peak height.

### B-04: NAND gray zone

**Claim (verbatim).** "This is likely caused by the gray zone of the NAND gate." (Sec. II)

**Internal evidence.** No measurement isolates the gate. The TDC comparison trace is also taken after the circuit front end (see D-01), so the added width arises somewhere in the gating path.

**Alternatives.** Laser-clock or delay-generator jitter, clock-edge slew and trigger noise would broaden the scan in the same way. The clock jitter enters the scan but not the single-event timing of the TDC trace.

**Standard practice.** A stage-by-stage jitter budget.

**Strongest reading.** The gating path adds timing spread; its source is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Would settle it:** Measure jitter at the trigger output and after the NAND gate for the same events.
- **Summary:** The cause is offered as likely and no measurement separates it from other jitter sources.

### B-05: in-cryostat delay tuning

**Check.** Fig. 5 scans the trigger feedback voltage and resolves photon-number steps; [32] tunes delay by supply voltage [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows a delay scan driven by a supply voltage.

### B-06: same derivative shape

**Claim (verbatim).** "The derivative of the count rate exhibits the same shape as when using the external delay generator." (Appendix A)

**Internal evidence.** Fig. 3c shows three resolved groups; Fig. 5b shows four labelled peaks and a much deeper minimum between peaks two and three (about 0.33 of the smaller peak, read ± 0.05). The count rates differ (up to 270 kcps against 81 kcps).

**Alternatives.** The differences can be due to a higher mean photon number alone.

**Standard practice.** A like-for-like comparison.

**Strongest reading.** Supply-voltage tuning also produces resolved photon-number steps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 5b
- **Would settle it:** Both tuning methods measured at the same illumination and plotted on a common delay axis.
- **Summary:** Both show photon-number peaks, but Fig. 5b has four peaks and different relative depths, under different illumination.

### B-07: power budget

**Claim (verbatim).** "This yields a total power dissipation of 12.8 mW, with 3.1 mW for the amplifier, 4.8 mW for the trigger and logic circuits and 4.9 mW for the signal transmission outside the cryostat." (Sec. II)

**Internal evidence.** From Table I, U·I in mW: amplifier 1.250×0 + 0.580×5 = 2.90; SNSPD bias 4.000×0.042 = 0.17; trigger lines 0.065×0.014 + 2.500×0.162 + 1.400×0.411 + 1.400×0.391 = 1.53; CMOS 3.300×3 = 9.90; laser clock (2 V)²/50 Ω×0.01 = 0.80. Sum 15.3 mW; minus the 2.5 mW of appendix D = 12.8 mW, so the total is reproduced. The amplifier (with bias) is 3.1 mW. The remaining 9.7 mW is split 4.8 + 4.9, which Table I cannot reproduce: it has no separate line for output transmission. The 2.5 mW of appendix D is the part that "partially" dissipates outside the cryostat, so it need not equal the 4.9 mW. The CMOS current 3 ± 1 mA alone gives ± 3.3 mW.

**Alternatives.** 4.9 mW may be the in-cryostat cost of driving the output, distinct from the 2.5 mW dissipated outside; the paper does not say how it was obtained.

**Standard practice.** P-2: an uncertainty on the total.

**Strongest reading.** Total in-cryostat power near 13 mW (± about 4 mW) with 3.1 mW for the amplifier; the split of the rest is not derivable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D, Table I
- **Would settle it:** A line-by-line budget showing how 4.8 and 4.9 mW follow from Table I and appendix D.
- **Summary:** The 12.8 mW total and amplifier share are reproduced; the 4.8 + 4.9 mW split cannot be derived from the appendix.

### B-08: within cooling power

**Check.** 15.3 mW supplied against 200 mW available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** Even the full supplied power, about 15 mW, is far below 200 mW.

### B-09: latency value

**Claim (verbatim).** "We measure a latency of (13.9 ± 0.3) ns" (Sec. II; Abstract)

**Internal evidence.** Released script and traces [C-001]: output edge 167.6 ns, photodiode reference 117.2 − 0.3 ns, coax 32/2 ns, fibre (59.62 − 17.94)/2 = 20.84 ns, giving 167.6 − 116.9 − 16.0 − 20.84 = 13.86 ns. Independent reading of 88 pulses: 50 % crossing 167.58 ns (spread 0.06 ns), coax 15.98 ns, latency 13.84 ns. A 10 % or 90 % threshold on the output edge gives 13.6 or 15.0 ns. Neither paper nor script derives ± 0.3 ns. Note (abstract): the value holds for the single-photon output at the set clock delay.

**Alternatives.** A wrong calibration plane would shift the value by the delay of the omitted cable; the three-step calibration is described and reproducible.

**Standard practice.** P-12: state the threshold and the uncertainty components.

**Strongest reading.** The claim as written, with the 50 % threshold convention.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-001
- **Summary:** 13.84 ns is reproduced from the released traces; the origin of ± 0.3 ns is not given.

### B-10: latency comparison

**Check.** [28] (preprint) gives a total electronic delay of 23 ± 3 ns, of which 20 ± 2 ns is trigger and logic without cabling; the present value includes the path from detector to circuit, so the comparison does not favour the present work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The cited preprint reports 20 ± 2 ns for trigger and logic (23 ± 3 ns in total), so 13.9 ns is at least comparable.

### B-11: rate-dependent timing shift

**Claim (verbatim).** "the timing of the SNSPD pulses can shift up to hundreds of picoseconds with increased detection rate." (Sec. III)

**Internal evidence.** No figure or table gives the clock delay per power. The released analysis applies 0 to 16 ps corrections to the two signal-arm detectors [C-001], which are different detectors.

**Literature.** [33] reports a DC-offset shift from AC coupling at high count rates [C-009].

**Alternatives.** Threshold drift or bias changes could also shift timing.

**Standard practice.** Report the delay settings.

**Strongest reading.** AC coupling can shift timing with rate; the size here is not documented.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-009
- **Would settle it:** Delay-scan curves at each pump power, or the clock delay used for each.
- **Summary:** No data for the heralding detector is shown for a shift of this size; the cited work reports the mechanism, not this magnitude.

### B-12: enables feedforward

**Check.** The output is a digital pulse produced in the cryostat; latency is measured (B-09). No modulator or switch is driven.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, III
- **Summary:** A real-time digital herald with about 14 ns latency is what feedforward needs; no feedforward operation is performed here.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-09
- Registry changes made in this phase: none
