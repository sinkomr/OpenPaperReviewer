# Group A: Device and pulse shape

### A-01: Amplitude linear in n

**Check.** Fig. 7a values differ in equal steps (113, 112 mV), with a small offset. The series-wire design predicts this [C-011].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Summary:** Fig. 7a gives 128, 241, 353 mV; successive steps of 113 and 112 mV agree.

### A-02: Rise time independent of n

**Claim (verbatim).** "Both rise and fall times stay nearly constant with a mean of 658 ps and 14.3 ns, respectively." (Sec. V A, p. 7; Fig. 7b,c)

**Internal evidence.** Fig. 7b gives 684, 638, 653 ps with overlapping bars. Fig. 7c gives 14.1, 13.5, 15.4 ns; their mean is 14.33 ns, as quoted. The definitions differ: Sec. III says rise is 1/e to 90 %, Sec. V A says 90 % to 1/e for both.

**Literature.** No outside source needed.

**Alternatives.** Undershoot or amplifier nonlinearity could change the apparent fall time with amplitude; not tested.

**Standard practice.** P-3: scatter given, no uncertainty on the mean.

**Strongest reading.** Rise time is constant within scatter; fall times lie between 13.5 and 15.4 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Quote fall time per n with its uncertainty.
- **Summary:** Rise times agree within their scatter; fall times spread 1.9 ns (13.5 to 15.4 ns), about 13 % of the mean.

### A-03: Fall time constant within uncertainty

**Claim (verbatim).** "They confirm the linear increase of the pulse amplitude with n, while the time constants remain constant across n within measurement uncertainty" (Sec. IV, p. 6)

**Internal evidence.** Fig. 7c (p. 8), read at 400 dpi: 14.1 ± 0.4, 13.5 ± 0.3, 15.4 ± 0.3 ns. The gap between n = 2 and n = 3 is 1.9 ns, about six times either bar. The bars are standard deviations over 1500 events (p. 7), so the means are known far better still.

**Literature.** No outside source needed.

**Alternatives.** A linear readout of identically shaped pulses would give equal fall times; a difference points to pulse-shape change with amplitude.

**Standard practice.** P-12, P-14 fail for this sentence. The dual-trigger separation is shown empirically and does not need strict constancy.

**Strongest reading.** The fall times are of similar size for all n but are not equal within the stated scatter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c
- **Would settle it:** Explain or remove the n = 3 offset (baseline, amplifier linearity).
- **Summary:** Fig. 7c: n = 2 at 13.5 ± 0.3 ns and n = 3 at 15.4 ± 0.3 ns do not overlap.

### A-04: Decay set by total inductance

**Claim (verbatim).** "These time constants are independent of the number of pixels clicking, as the decay constant of the SND is defined by the total inductance of the device" (Sec. III, p. 2)

**Internal evidence.** Fig. 7c shows a 13 % spread.

**Literature.** [11] was read only as an abstract, which describes the series architecture but not the decay constant [C-011].

**Alternatives.** A decay constant of exactly N Lk/RL assumes ideal shunts and a linear, DC-coupled readout; the chain here has a bias tee and amplifiers (undershoot, Fig. 1).

**Standard practice.** P-14.

**Strongest reading.** To first order the decay is similar for all n.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c; C-011
- **Would settle it:** Circuit simulation of the fall time for 1, 2 and 3 fired pixels.
- **Summary:** The data show only approximate independence, and the circuit argument was not checked in the cited full text.

### A-05: Undershoot and recovery

**Claim (verbatim).** "We find that the amplifier causes an undershoot that scales with the maximum voltage transient amplitude. After approximately 140 ns, the signal returns to its baseline." (Sec. III, p. 2; Fig. 1)

**Internal evidence.** Fig. 1 minima ≈ −10, −18, −27 mV against peaks 35, 66, 96 mV: ratios 0.29, 0.27, 0.28. At the right edge (≈140 ns) the n = 3 trace reads ≈ −6 ± 2 mV.

**Literature.** None needed.

**Alternatives.** Attribution of the undershoot to the amplifier rather than the bias tee or splitter is not tested.

**Standard practice.** P-14.

**Strongest reading.** The undershoot scales with amplitude and has mostly, not fully, decayed by 140 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** A trace extending past 200 ns.
- **Summary:** The undershoot does scale with amplitude; at 140 ns the traces are still a few millivolts below zero.

### A-06: PNR not compromised at 8 MHz

**Check.** Figs. 3 and 4 were recorded at 8 MHz and show three separated Δt groups. No lower-rate comparison is shown, so the statement is about adequacy, not about zero degradation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** All data were taken at 8 MHz and the click classes remain well separated.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
