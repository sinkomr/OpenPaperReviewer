# Phase 3: Group E, Cycling delay, amplitude and edge time

### E-01: Endurance depends on conditions

**Claim (verbatim).** "the extracted endurance depends strongly on the cycling conditions, readout scheme, and pulse parameters." (Abstract, p.1)

**Internal evidence.** Half-window cycle counts from the plot coordinates: readout (Fig. 5) 2x10^2 against 1-3x10^8; delay (Fig. 8) 7x10^4 against 2x10^8; amplitude (Fig. 9) 3x10^3 against 3x10^4. Single runs, but the effects are far larger than plausible read noise.

**Literature.** Refs. [18] and [20] (abstracts) report sensitivity to measurement conditions.

**Standard practice.** Replicates are not shown (A-04); the size of the effects makes this secondary for a qualitative statement.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5, 8, 9
- **Summary:** Several figures show order-of-magnitude changes with readout, delay and amplitude.

### E-02: Four orders in delay, four in endurance

**Claim (verbatim).** "reducing the cycling inter-pulse delay by four orders of magnitude increases the apparent endurance by approximately four orders of magnitude" (Abstract, p.1; Fig. 8)

**Internal evidence.** By the paper's 50 % definition: tD 10 ms, 7x10^4 cycles; 1 us, 2x10^8 cycles, a ratio near 3x10^3 (10^3.5). The 1 ms run ends at 9x10^5 with the window at 50 %. All three runs are on one TW device, to as many as 10^9 cycles each, with order not stated. The initial LVT of the 10 ms run is about 0.2 V above that of the 1 us run.

**Literature.** Ref. [20] reports the opposite delay dependence at other voltages (paper's own account; C-005 abstract does not give it).

**Alternatives.** Residual trapped charge or damage from the earlier runs on the same device; device-specific behaviour.

**Standard practice.** Fresh devices per delay, replicated (P-7, P-12).

**Strongest reading.** On one TW device under bipolar read, endurance rose by three to four orders as tD fell from 10 ms to 1 us.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a
- **Would settle it:** The sweep on fresh devices, several per delay, with stated order.
- **Summary:** One device cycled under three delays gives about 3.5 orders; run order and prior damage are not stated.

### E-03: Linear in readout number

**Claim (verbatim).** "Further evidence of the artificially extended endurance is provided by the LVT evolution in Figure 8a." (Sec. 2.3, p.13, Fig. 8a)

**Internal evidence.** The upper axis 'Readings' is linear along the logarithmic cycle axis, about 9 readings per decade. LVT linear in readings is therefore identically LVT linear in log(cycles).

**Alternatives.** Ordinary trapping or trap generation commonly grows roughly logarithmically with stress; this gives the same plot with every pulse fully effective.

**Standard practice.** Vary the number of readouts per decade: the proposed mechanism predicts the drift follows readout count, a trapping law predicts it follows cycle count.

**Strongest reading.** LVT rises about linearly in log(cycles) for tD 1 us. That does not separate the two explanations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** Two runs to the same cycle count with readout counts differing by tenfold.
- **Summary:** Readout number is proportional to log(cycles), so the trend is just the usual log-time drift.

### E-04: Origin of the apparent improvement

**Claim (verbatim).** "In our measurement, the apparent artificial improvement in endurance originates from accumulated trapped charge, which cannot fully detrap when tD is too short." (Sec. 2.3, p.13)

**Internal evidence.** The evidence is the delay dependence itself and slower SS degradation at 1 us. No unipolar-read run, switched charge or detrapping time is shown for these 4.5/-4.8 V, 50 ns conditions.

**Literature.** Ref. [18] (C-001) supports delay-dependent loss of switching. Ref. [21] (C-009) was not opened beyond its record.

**Alternatives.** Short tD may genuinely reduce damage per pulse (less charge injected or less time for trap generation), giving a real longer endurance.

**Standard practice.** Apply the paper's own diagnostic (BW-UR) here, and probe switching (P-14).

**Strongest reading.** Longer delay gives earlier closure; partial switching at short delay is a candidate cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-001
- **Would settle it:** BW-UR at tD 1 us on these devices, plus switched charge per pulse against cycle number.
- **Summary:** A reasonable hypothesis with prior support, not tested on these devices.

### E-05: Accelerate or extend

**Claim (verbatim).** "non-optimized conditions can either accelerate apparent memory-window closure or artificially extend the extracted endurance." (Abstract, p.1)

**Internal evidence.** Shorter and longer endurance than a comparison condition are both shown (Figs. 5, 8, 9). No condition is validated as optimized (C-04), so 'accelerate' and 'artificially extend' have no measured reference.

**Literature.** Ref. [18] (C-001) supports artificial restoration of the window by slow readout.

**Alternatives.** Longer endurance could be a real reduction of damage.

**Standard practice.** An independent criterion for 'optimized', such as full switched charge at every pulse.

**Strongest reading.** Readout and pulse conditions can shift extracted endurance in either direction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 8, 9, S3
- **Would settle it:** Switched-charge monitoring that identifies effective cycles.
- **Summary:** Conditions clearly shorten or lengthen endurance; which value is the artifact is not independently established.

### E-06: Amplitude matters

**Claim (verbatim).** "the cycling-pulse amplitude likewise exerts a strong influence." (Abstract, p.1; Fig. 9)

**Internal evidence.** Fig. 9a: half-window at about 3x10^3 cycles for VN -3.5 V and 3x10^4 for -4 V, with different convergence patterns. One device each.

**Standard practice.** Replicates would fix the factor; the difference in behaviour is clear.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a
- **Summary:** A 0.5 V change in erase amplitude changes the half-window point about tenfold.

### E-07: Low amplitude extends endurance

**Claim (verbatim).** "insufficient cycling pulse amplitude similarly suppresses full polarization switching,[36] reducing per-cycle FeFET fatigue and artificially extending apparent endurance." (Sec. 2.3, p.15, Fig. 9)

**Internal evidence.** The next sentence introduces Fig. 9 as evaluating this effect. There, at the same VP and both with bipolar read, VN -3.5 V reaches half window at 3x10^3 cycles and -4 V at 3x10^4: the weaker pulse shortens endurance. The -3.5 V window also closes fully earlier (near 10^6) than the -4 V one (near 5x10^6). Fig. 5 (-3.5 V, bipolar read) does last to about 1-3x10^8, on a smaller device with stated tD 1 us, but has no higher-amplitude comparison and differs from Fig. 9 by four to five orders, unexplained.

**Alternatives.** Fig. 9's tD is not stated; a long tD there could remove the extension. The paper does not say.

**Standard practice.** An amplitude sweep at fixed stated tD and device size, under both read schemes.

**Strongest reading.** Low amplitude changes how the window closes; an extension of endurance by low amplitude is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a
- **Would settle it:** VN sweep at fixed tD on one device size, and why Figs. 5 and 9 differ.
- **Summary:** In Fig. 9, cited for this, the lower amplitude gives about tenfold shorter endurance.

### E-08: Closure pattern at -3.5 V

**Claim (verbatim).** "For VN=-3.5 V, the MW closes within ~104 cycles via symmetric HVT and LVT convergence, accompanied by negligible SS degradation" (Sec. 2.3, p.15, Fig. 9a,d,e)

**Internal evidence.** At 10^4 cycles the window is about 0.3 V of an initial 1.0 V; the branches meet near 10^6. Up to 10^4 HVT falls about 0.55 V and LVT rises about 0.2 V. SS change is indeed not evident in Fig. 9d,e.

**Strongest reading.** By the 50 % criterion the endurance is below 10^4, mostly through HVT fall, with little SS change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9a
- **Would settle it:** A reworded sentence.
- **Summary:** Half window is lost by 10^4, but full closure is near 10^6 and the convergence is not symmetric.

### E-09: Fast edges last longer

**Check.** Plot coordinates give half-window at about 2x10^8 (50 ns) and 2x10^6 (500 ns) on one TW device. LVT is nearly the same in both; the difference is in HVT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5a
- **Summary:** Half window at about 2x10^8 against 2x10^6 cycles.

### E-10: Why slower edges switch better

**Claim (verbatim).** "the longer 500 ns pulses provide a longer high-field interval, allowing more effective charge detrapping and polarization reversal during cycling, such that a larger fraction of the cycling pulses remains effective." (Sec. S6, p.31)

**Internal evidence.** The 500 ns trace of Fig. S5a equals the bipolar-read trace of Fig. S3a (71 points within 0.008 V). Fig. S3 pairs it with a unipolar read under 'identical cycling conditions' that reaches half window near 6x10^2 cycles, which the paper reads as abrupt loss of switching. In Fig. S5a LVT hardly differs between 50 and 500 ns; the shorter 500 ns endurance comes from HVT falling, the signature the paper elsewhere assigns to incomplete switching.

**Defence.** The explanation is confined to Sec. S6. The main text (end of Sec. 2.3, p.16) uses that section only as "A further example of the importance of cycling pulse timing and voltage", which the measured difference (E-09) supports without the mechanism. No conclusion rests on 500 ns switching better.

**Alternatives.** 500 ns may switch better than 50 ns yet still poorly; or 50 ns may simply cause less damage. No switching measurement separates these.

**Standard practice.** BW-UR at 50 ns for comparison, or switched charge (P-14).

**Strongest reading.** The two edge times give different HVT behaviour and endurance; more complete switching at 500 ns is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S3a, S5a
- **Would settle it:** BW-UR at both edge times with switched-charge measurement.
- **Summary:** The same 500 ns data appear in Fig. S3, where unipolar read at those conditions closes by about 10^3 cycles.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
