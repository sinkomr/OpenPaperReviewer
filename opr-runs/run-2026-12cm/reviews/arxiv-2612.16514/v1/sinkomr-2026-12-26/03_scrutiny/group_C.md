# Phase 3: Group C: Synaptic plasticity and memory

### C-01: Current rises or falls under repeated pulses

**Claim (verbatim).** "the device emulates most of the important synaptic functionalities e.g. long-term potentiation and depression" (Abstract; Sec. 3.4)

**Internal evidence.** -2.5 V pulses raise |I| from 8.05 to 9.75 mA; +2.5 V pulses lower I from 12.8 to 10.6 mA. One train each; about 12 s. No conductance is read between or after the trains at a common low voltage.

**Alternatives.** Self-heating (2.5 V × 10 mA = 25 mW per pulse) and charge trapping give the same monotonic drift and decay after the train. The paper excludes neither.

**Standard practice.** P-10: read pulses at a fixed low voltage, several cycles of potentiation and depression, then retention.

**Strongest reading.** Repeated pulses produce gradual, history-dependent current changes (short-term plasticity at least).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4b, 4c
- **Would settle it:** Alternating LTP/LTD cycles read at one low voltage, with retention after the last pulse.
- **Summary:** Current rises or falls under repeated pulses, but it is read during the pulses at opposite polarities, with no retention measurement, so long-term change is not shown.

### C-02: The apparent return to the start comes from normalising each branch to its own maximum

**Claim (verbatim).** "Normalized current response showing reversible potentiation and depression behaviour." (Fig. 4d caption)

**Internal evidence.** Recomputed: 8.05/9.75 = 0.83 (start of LTP) and 10.62/12.8 = 0.83 (end of LTD). Each branch is divided by its own maximum, so both read 1.00 at the junction although the raw currents are 9.75 mA at −2.5 V and 12.8 mA at +2.5 V. Matching end points say nothing about whether depression undid potentiation.

**Alternatives.** The device could be left in any state relative to its start and the plot would look similar.

**Standard practice.** Read both at the same voltage and plot one unscaled conductance.

**Strongest reading.** Each train changes the current by about 17 to 20% of its own maximum.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4b-d
- **Would settle it:** Unnormalised conductance at a common read voltage across repeated cycles.
- **Summary:** The apparent return to the start comes from normalising each branch to its own maximum; the two branches are measured at opposite polarities.

### C-03: The trend is plotted

**Claim (verbatim).** "The PPF index decreases from about 104.3% to 102.1% as the interpulse interval increases from ∼ 30 to 800 ms" (Sec. 3.5, Fig. 5b)

**Internal evidence.** Fig. 5a (read ±0.03 mA; its Δt is not stated, the plotted gap suggests about 100 ms): the first pulse rises from 4.73 to 4.92 mA; the second is flat at 4.94. Second over first sample of pulse 1: 1.044; over the end of pulse 1: 1.004; over its mean (4.85): 1.019. The text does not define which is used; the arrow and dotted guide for I1 in Fig. 5a sit at the level of the first sample (4.73 mA), which puts the within-pulse rise inside the index. A different choice of I1 rescales all eight points together, so the trend with Δt stays while the size and the floor move. The first plotted Δt is 40 ms, not 30 ms. No repeats or error bars.

**Alternatives.** Within-pulse drift (charging or heating) that has not decayed by the second pulse.

**Standard practice.** Define I1 and I2; repeat each Δt and randomise order.

**Strongest reading.** The second pulse starts higher than the first one started, by an amount that falls with Δt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 5b
- **Would settle it:** Stated definition of I1, I2 and repeated measurements with error bars.
- **Summary:** The trend is plotted, but Fig. 5a marks I1 at the first sample, and the current rise within that pulse (about 4%) is as large as the whole 2 to 4% facilitation.

### C-04: The plotted relaxation and its time constant reproduce, with a floor near 102%

**Claim (verbatim).** "The PPF response exhibits a gradual decrease with increasing interpulse interval and follows a single exponential relaxation behaviour with a characteristic time constant of 173.34 ms" (Abstract; Sec. 3.5)

**Internal evidence.** Refit of the eight points read from Fig. 5b. y0 + A exp(−Δt/τ): y0 = 102.01 ± 0.04%, A = 2.93 ± 0.06%, τ = 174 ± 11 ms (1σ), adjusted R² = 0.997, close to the printed 0.995. A second reading of the points in Phase 7 gave y0 = 102.01, τ = 172 ± 12 ms. The value reproduces. Changing how I1 is sampled (C-03) rescales all points together and leaves τ essentially unchanged.

**Caveats.** The fitted function has a constant term that Eq. 3 lacks (C-05); no uncertainty is given, so five figures are not meaningful; one point per interval, no repeats; the floor near 102% does not relax by 800 ms. None of these changes the stated decay.

**Standard practice.** State the fitted function, give the uncertainty, repeat.

**Strongest reading.** As written: the facilitation decays with a single time constant of about 0.17 s towards a constant level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** An exponential decay towards a floor near 102% fits the eight points and reproduces τ (about 174 ± 11 ms); Eq. 3 omits the floor and no uncertainty is printed.

### C-05: Eq. 3 tends to 100% at long intervals while the data and plotted curve level near 102%

**Claim (verbatim).** "the data fitted by a single exponential relaxation function may be expressed as … PPF(%) = 100 [1 + C exp(−∆t/τ)]" (Sec. 3.5, Eq. 3)

**Internal evidence.** Least-squares fit of Eq. 3 itself to the points read from Fig. 5b gives C = 0.042, τ = 844 ± 130 ms, adjusted R² = 0.89, far from the printed 173 ms and 0.995. The plotted curve is therefore not Eq. 3.

**Strongest reading.** The curve drawn is an exponential plus a constant near 102%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3; Fig. 5b
- **Would settle it:** Print the function actually fitted.
- **Summary:** Eq. 3 tends to 100% at long intervals while the data and plotted curve level near 102%.

### C-06: No measurement identifies V5+ traps

**Claim (verbatim).** "therefore, producing a clear singly-exponential decay in conductance. Further, the role of V5+ as physical electron traps is also corroborated by the trap-controlled SCLC mechanism." (Sec. 3.5)

**Internal evidence.** The account adds surface V2O5 segregation, polaron paths and barrier lowering, none measured. PPF data with eight points and a floor cannot establish one emission rate.

**Alternatives.** Thermal relaxation, interface states at Ag or Si, or ion motion give similar decays.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.5
- **Would settle it:** Temperature dependence of τ (activation energy) and a film with varied V5+ content.
- **Summary:** No measurement identifies V5+ traps, their location or a single trap level; the SCLC reading does not identify the trapping species.

### C-07: One trace per N

**Claim (verbatim).** "The systematic increase in residual current with increasing pulse number indicates that repeated electrical stimulation produces a progressively more persistent modification of the device state." (Sec. 3.6, Fig. 6b)

**Internal evidence.** Residuals at 30 s read 39.6, 41.8 and 45.2 µA. At about 5 s the N = 25 trace (about 45.5 µA) lies above N = 75 (about 44 µA), and steps of 1 to 4 µA occur at irregular times. No current before training is given. The DC low-voltage current in Figs. 3a-b, extrapolated to 0.1 V, is about 40 µA, the same size.

**Alternatives.** Run-to-run baseline offsets or drift of one device between experiments.

**Standard practice.** P-3: baseline before each train, randomised order of N, repeats.

**Strongest reading.** Three records end at three different current levels, ordered with N.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 3a-b
- **Would settle it:** Repeated, randomised N with baseline subtraction and several devices.
- **Summary:** One trace per N, no pre-training baseline, unordered early values and abrupt µA steps as large as the differences between traces.

### C-08: The Fig. 6d trace coincides

**Claim (verbatim).** "the applied stimulation was withdrawn and the device current gradually decreases with time demonstrating the forgetting behaviour and is shown in Fig. 6(d)" (Sec. 3.6, Fig. 6d)

**Internal evidence.** Not marked headline: the conclusion-level statement is the learn-forget-relearn sequence, judged in C-09. Both traces were digitised from the embedded page image and compared over 6.5 to 24 s: with a 4.48 s shift, correlation 0.997, rms difference 0.048 µA (less than the scatter on a flat stretch, about 0.07 µA), and high-pass filtered correlation 0.66 against at most 0.42 at other shifts. A separate digitisation in Phase 7 gave shift 4.49 s, correlation 0.997 and rms difference 0.043 µA; the N = 75 and N = 125 traces do not match Fig. 6d at any shift from 2 to 8 s (rms above 2 µA). Steps near 6 and 14 s and the small features coincide (figures/fig6b_6d_overlay.png). Fig. 6b is described as a separate experiment comparing N = 25, 75, 125 pulses of 300 ms; 6d as the decay after the 4.2 s learning stage. The text and captions do not say the data are shared. This review says nothing about how this came about.

**Alternatives.** 6c-d could be the N = 25 experiment itself; but 25 pulses of 300 ms need at least 7.5 s, longer than the 4.2 s of Fig. 6c, and the paper does not say so.

**Standard practice.** Consistency card, item 4.

**Strongest reading.** One current decay record at about 40 µA exists; which experiment it belongs to is unclear.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 6b, 6d
- **Would settle it:** The raw time-stamped files for Figs. 6b-g.
- **Summary:** The Fig. 6d trace coincides, step for step and noise for noise, with the N = 25 trace of Fig. 6b shifted by 4.48 s, so it is not shown to be the decay after the Fig. 6c stimulation.

### C-09: Later trains reach 13.23 mA sooner

**Claim (verbatim).** "The progressive reduction in the time required to recover the same current level (4.2 s, 1.83 s and 1 s) highlights the influence of previous electrical stimulation on subsequent learning processes." (Sec. 3.6, Figs. 6c, 6e, 6g)

**Internal evidence.** The three runs begin at 12.80 to 12.86 mA and end at about 13.25, 13.36 and 13.43 mA; the threshold-crossing time is very sensitive to a 1% drift on a flat curve. In Fig. 6e the dotted line marks about 2.1 s against the printed 1.83 s, and in Fig. 6c about 4.4 s against 4.2 s. Pulse voltage, widths and rest durations for these stages are not stated.

**Alternatives.** Slow monotonic drift or heating of the device under successive trains would shorten the threshold time without any memory of the forgotten state.

**Standard practice.** A control with an equally long rest on a fresh or reset device, and repeats.

**Strongest reading.** Successive trains on one device give slightly higher currents, so a fixed level is reached sooner.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 6c-g
- **Would settle it:** Repeated sequences with a no-prior-training control and stated protocol.
- **Summary:** Later trains reach 13.23 mA sooner, but the effect is a ~0.1 mA upward drift in one sequence, all start near 12.8 mA, and one forgetting stage duplicates another panel.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
