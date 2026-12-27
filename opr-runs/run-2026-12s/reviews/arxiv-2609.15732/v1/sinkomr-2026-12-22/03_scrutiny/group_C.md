# Phase 3: Group C, Array statistics, reliability and benchmarks

### C-01: 97% yield

**Claim (verbatim).** "The array delivers stable bipolar switching with a 97% device yield" (Abstract; p. 8)

**Internal evidence.** A device passes if ON/OFF > 1 at 0.7 V (p. 8; caption words it as DR < 1 failing). Any difference in the right direction passes. Reading Fig. 2e, f bar by bar, 10 of 100 ratios are below 2 and four below 1 (one, 0.95, marginal). One array, one run.

**Literature.** A larger passive-array study counts failures at DR < 3 [C-001].

**Alternatives.** Read noise or cycle drift can give a ratio just above 1 without usable memory.

**Standard practice.** A yield threshold tied to a required read margin (P-7).

**Strongest reading.** About 97 of 100 crosspoints show some ON/OFF contrast in the right direction; about 90 show a factor of 2 or more (bar reading, a few devices uncertain).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8; paper: Figs. 2e, 2f
- **Would settle it:** Yield as a function of the ON/OFF threshold from the raw data.
- **Summary:** 97% holds only for the criterion ON/OFF above 1; about 90 of 100 devices reach a ratio of 2.

### C-02: Low variability

**Claim (verbatim).** "with low cycle-to-cycle and device-to-device variability." (Abstract)

**Internal evidence.** CV of V_SET is 33.8% and of V_RESET 18% (p. 8). Read at 0.7 V, I_ON spans about 4e-6 to 2e-4 A and I_OFF about 4e-7 to 1e-4 A (bar reading). The C2C figures quoted are minima. "Low" has no stated threshold.

**Literature.** A passive array reports V_SET 1.36 +/- 0.40 V and V_RESET -2.09 +/- 0.27 V [C-001], a CV of about 29% and 13%.

**Alternatives.** Pooling cycles and devices; geometry or film non-uniformity.

**Standard practice.** Median and spread of C2C over devices, not the minimum (P-7).

**Strongest reading.** V_RESET varies by 18%; switching voltages are comparable to other passive arrays; currents and ON/OFF ratio vary widely.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: Figs. 2e, 2f; paper: p. 8
- **Would settle it:** C2C and D2D distributions of V and I for every device.
- **Summary:** RESET voltage spread is moderate; SET voltage CV is 34% and currents span over a decade.

### C-03: Minimum C2C variability

**Claim (verbatim).** "The minimum C2C variabilities of VSET and VRESET is 13.12% and 6.21%, respectively" (p. 8)

**Internal evidence.** No per-device cycle distributions appear.

**Literature.** None.

**Alternatives.** Selection of the best of 100.

**Standard practice.** Report the median.

**Strongest reading.** At least one device reportedly has these values.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Per-device CV distribution.
- **Summary:** Per-device data are not shown; a minimum is the best device, not typical.

### C-04: Normal distributions

**Claim (verbatim).** "all datasets are well described by a normal distribution, indicating good statistical consistency." (p. 8, Fig. 2d)

**Internal evidence.** Fig. 2d: the V_SET bars have a main peak near 1.1 V and excess counts from 1.6 to 2.6 V; the drawn Gaussian misses that tail and peaks near 1.1 V while the label gives mu = 1.442 V.

**Literature.** None.

**Alternatives.** Two device or cycle populations.

**Standard practice.** Goodness-of-fit test or cumulative probability plot (P-4).

**Strongest reading.** V_RESET is roughly bell-shaped with a tail; V_SET is skewed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Probability plots of the raw values.
- **Summary:** The SET histogram has a second shoulder and its curve peaks near 1.1 V, not the stated 1.44 V.

### C-05: Mean switching voltages

**Check.** Matches the Fig. 2d labels; CVs 0.338 and 0.181 recompute.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** Text and figure agree; values are mean and standard deviation.

### C-06: Mean currents and DR

**Claim (verbatim).** "The average values for ION, IOFF and DR are 8.40 × 10-5 A, 2.49 × 10-5 A and 4.56, respectively." (p. 8)

**Internal evidence.** Bar reading gives mean I_ON 8.3e-5 A and I_OFF 2.6e-5 A. Ratio of means is 3.2, mean of per-bar ratios 8.6, median 3.5.

**Literature.** None.

**Alternatives.** DR averaged over 400 curves or with exclusions.

**Standard practice.** State the population and estimator.

**Strongest reading.** Mean currents are as quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 2f
- **Would settle it:** The DR values and averaging rule.
- **Summary:** Currents agree with the bars; the mean ratio 4.56 is not reproduced from them.

### C-07: Endurance beyond 1e5 cycles

**Claim (verbatim).** "endurance beyond 105 cycles" (Abstract; p. 9, Fig. 2h)

**Internal evidence.** Fig. 2h: one representative device, about 30 plotted cycles up to 1e5, R_OFF/R_ON from about 1.35 to 1.9, both states drifting after 1e3 cycles. Page 9 describes "blind" pulsing.

**Literature.** Endurance plots with few points from one device cannot show that the device switches every cycle; one point per cycle on several devices is recommended [C-004].

**Alternatives.** Cycles between reads may not switch.

**Standard practice.** Per-cycle verification on several devices (P-8).

**Strongest reading.** One device still shows two resistance states, ratio at least 1.35, at sampled points up to 1e5 applied pulses.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h; C-004
- **Would settle it:** Every-cycle R_ON and R_OFF for several devices.
- **Summary:** One device to 1e5 pulses, about 30 cycles plotted, ON/OFF 1.4 to 2; not beyond 1e5, not array-wide.

### C-08: Retention above 1e5 s

**Claim (verbatim).** "data retention exceeding 105 s" (Abstract; p. 9, Fig. 2i)

**Internal evidence.** Fig. 2i shows one device to about 1e5 s: I_ON flat, I_OFF drifting from about 8.3e-5 to 6.2e-5 A, which widens the window. Fifty devices are cited in the supplement.

**Literature.** Another passive array reports 1e5 s on a selected device [C-001].

**Alternatives.** A selected best device.

**Standard practice.** Retention over several devices and, for claims about years, elevated temperature.

**Strongest reading.** One device retains both states for about 1e5 s at room temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; paper: p. 9
- **Would settle it:** The 50-device retention traces.
- **Summary:** One device holds two states to about 1e5 s; array-wide retention is in unavailable supplementary figures.

### C-09: Endurance and retention averages

**Check.** I_ON about 2.5e-4 A and late-time I_OFF about 6.2e-5 to 7e-5 A match; the uncertainty type is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i
- **Summary:** Consistent with the plotted traces.

### C-10: 150 consecutive sweeps

**Claim (verbatim).** "maintaining functionality beyond 150 consecutive sweeps (Supplementary Fig. 15)." (p. 9)

**Internal evidence.** Supplementary only.

**Literature.** None.

**Alternatives.** Not assessable.

**Standard practice.** Show the curves.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Supplementary Fig. 15.
- **Summary:** Evidence not supplied.

### C-11: Beats the literature

**Claim (verbatim).** "The device also demonstrated stable performance with a retention time of 105 s at room temperature, which suppresses the values in the literature by one order of magnitude." (p. 12)

**Internal evidence.** The same paragraph says the endurance "significantly outperforms other reported NVM devices and crossbar array architectures"; p. 9 says "exceeding or matching".

**Literature.** Ref. 35 reports 1e5 cycles and retention above 1e5 s [C-001]; ref. 37 reports millions of cycles [C-002]; a TaOx device above 1e12 cycles has been reported [C-003].

**Alternatives.** Comparison restricted to selected papers and measurement lengths.

**Standard practice.** Compare like metrics, naming measurement durations as limits of the test, not of the device.

**Strongest reading.** Retention and endurance test lengths are comparable to some reported passive arrays.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-003; C-002
- **Would settle it:** A corrected comparison table with test durations and sources.
- **Summary:** Cited work reports equal retention and endurance, and millions of cycles; "surpasses" is not true.

### C-12: Superior on all metrics

**Claim (verbatim).** "Our device performance is either better or comparable with other architectures, exhibiting a balanced and superior profile across all metrics." (p. 12, Fig. 3f)

**Internal evidence.** Fig. 3e, f give no table of values or which paper each trace is. In Fig. 3e the hBN endurance point lies far below 1e4.

**Literature.** The cited hBN work reports millions of programming cycles on CMOS test vehicles [C-002], although possibly on different devices from the array.

**Alternatives.** Test length plotted as capability; architectures differ in scale.

**Standard practice.** A table with value, device, sample size and test protocol per source.

**Strongest reading.** On the plotted axes the device reaches the plotted maxima.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 3f; C-002
- **Would settle it:** The numbers and sources behind each trace.
- **Summary:** Radar values are untabulated and at least the hBN endurance conflicts with its source.

## Group C summary

- Verdicts: 2 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
