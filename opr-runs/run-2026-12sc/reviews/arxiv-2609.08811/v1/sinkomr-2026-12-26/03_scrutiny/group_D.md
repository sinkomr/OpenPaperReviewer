# Group D: Timing jitter and arrival time

### D-01: Jitter decreases with n

**Claim (verbatim).** "The timing jitter decreases as n increases" (Abstract)

**Internal evidence.** Fig. 6a (read ±1 ps): CFD 61, 34.5, 39.6 ps; edge ≈163, 41.0, 38.4 ps. The CFD value at n = 3 is about 5 ps above n = 2. The 3-click class is small (peak about 20 against 1200 for n = 2, Fig. 4a).

**Literature.** A decrease with n is expected from intrinsic and geometric jitter [C-006] and from higher slew rate [C-008]; Hao et al. report 78 ps at one photon and 21 ps at six in a serial device [C-010].

**Alternatives.** The 2-to-3 difference may be statistical; without uncertainties it cannot be told apart from zero. The authors could reply that the edge data do fall at each step (163, 41.0, 38.4 ps) and that Sec. IV claims only values below 41 ps for n ≥ 2. The abstract states the trend without restricting it to one mode, and the last edge step is 2.6 ps with no error bar.

**Standard practice.** P-3, P-16 not met.

**Strongest reading.** Jitter is lower for two or three clicks than for one; no monotonic trend between two and three is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-006
- **Would settle it:** Jitter with fit uncertainties and event counts per n.
- **Summary:** Both modes give lower jitter for n ≥ 2 than n = 1, but CFD jitter rises from n = 2 to n = 3 and no uncertainties are given.

### D-02: Below 41 ps for n ≥ 2

**Claim (verbatim).** "For the higher photon numbers n ≥ 2 we obtain timing jitter below 41 ps for all configurations." (Sec. III, p. 6; Abstract)

**Internal evidence.** Fig. 6a: 34.5, 39.6, 41.0, 38.4 ps (±1 ps). The edge n = 2 point sits at the limit.

**Literature.** Comparable values appear for serial devices [C-010].

**Alternatives.** System jitter is included and not separated, which only makes the detector value smaller.

**Standard practice.** P-3, P-5: no uncertainty and no system response.

**Strongest reading.** As written, for total jitter in this setup.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a
- **Summary:** All four plotted points lie at or below 41 ps within reading accuracy.

### D-03: CFD lower single-photon jitter

**Claim (verbatim).** "we find CFD yields lower jitter for single-photon events" (Abstract)

**Internal evidence.** Fig. 6a and the text give 60 against 161 ps; Fig. 3 shows the same directly.

**Literature.** CFDs reduce walk from pulse-height variation [C-007].

**Alternatives.** The CFD channel has its own amplifier, inverter and high-pass filter, so the comparison is between two channel configurations, not two discriminator principles alone; the edge level was not scanned. The cause is judged in D-04.

**Standard practice.** P-22, P-23 not met.

**Strongest reading.** As a measured result for these two channels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6a
- **Summary:** The two channels as configured give about 60 and 161 ps, a large difference visible in the raw maps.

### D-04: Edge jitter from an unoptimized threshold

**Claim (verbatim).** "Because of the working principle of the edge trigger, it allows only one threshold to be set for all photon levels. As a consequence, only an unoptimized threshold for the single-photon event can be used." (Sec. III, p. 6)

**Internal evidence.** Edge level on channel (i): 15 mV (p. 3). Single-photon amplitude after the splitter: 35 mV (p. 2; Sec. V A confirms Fig. 1 is with the splitter). 15/35 = 0.43. The paper says jitter is minimized near 50 % (p. 4). For n = 3 the same level is 15/96 = 0.16, yet n = 3 jitter is the lowest edge value. Nothing forbids setting the level for single photons; multi-click pulses also cross it.

**Literature.** Mueller et al. found their lowest low-rate jitter near 40 % of pulse height [C-007].

**Alternatives.** The 161 ps may come from amplitude spread and baseline walk (tilted 1-photon island in Fig. 3b), from the different chain, or from a level set differently than stated.

**Standard practice.** P-22, P-23 not met.

**Authors' best reply.** The level was not scanned, so it is not shown to be optimal, and the paper already says it was not specifically optimized for single photons (p. 4). That keeps the finding Minor: the measured results (D-03, D-05) stand as written and only the stated reason needs correcting. It does not rescue 'only an unoptimized threshold ... can be used', since any level below 35 mV is also crossed by 2- and 3-click pulses.

**Strongest reading.** The edge channel has larger single-photon jitter; its cause is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III pp. 2, 3, 4
- **Would settle it:** Edge-trigger jitter against threshold, on the same analogue chain as the CFD.
- **Summary:** The 15 mV level is 43 % of the 35 mV single-photon pulse, near the 50 % the paper calls optimal.

### D-05: CFD mean arrival nearly constant

**Claim (verbatim).** "In contrast to that, CFD mode eliminates this effect almost completely, and the mean tver stays nearly constant and varies by less than 110 ps." (Sec. III, p. 6; Fig. 6b)

**Internal evidence.** Read values: CFD 0, 0.04, 0.11 ns; edge 0, 0.37, 0.44 ns (±0.01). Fig. 3 island positions agree.

**Literature.** Consistent with time walk of a fixed threshold [C-007].

**Alternatives.** None that changes the measured values.

**Standard practice.** P-3: no uncertainty; 'less than 110 ps' is at the plotted value.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 6b
- **Summary:** Fig. 6b gives a CFD spread of 0.11 ns against 0.44 ns for the edge trigger.

### D-06: CFD removes threshold and amplitude effects

**Claim (verbatim).** "The main advantage of timestamps acquired in CFD mode is that they are determined by the vertex of the pulse, which eliminates the threshold dependence and compensates for pulse amplitude variations." (Sec. IV, p. 6)

**Internal evidence.** Fig. 6b residual 0.11 ns.

**Literature.** Mueller et al. note CFDs do not correct pulse-shape changes beyond vertical scaling [C-007].

**Alternatives.** A discriminator level still selects events.

**Standard practice.** P-22.

**Strongest reading.** CFD reduces, not eliminates, amplitude walk here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b; C-007
- **Would settle it:** CFD jitter and delay against discriminator and zero-cross settings.
- **Summary:** CFD reduces the amplitude dependence; no threshold was scanned and a 0.11 ns shift remains.

### D-07: Time walk from undershoot

**Claim (verbatim).** "Additionally, a time-walk contribution of the timing jitter arises from variations in the pulse amplitude due to the amplifier’s undershoot behavior." (Sec. III, p. 4)

**Internal evidence.** Fig. 1 shows the undershoot. At μ = 0.15 only 1 − e^-0.15 = 14 % of pulses follow a click one period earlier, so its effect on a FWHM needs measuring.

**Literature.** The effect is known and measurable [C-007].

**Alternatives.** Electronic noise and amplitude spread also give walk.

**Standard practice.** P-24 not met.

**Strongest reading.** A contribution is expected; its size is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1
- **Would settle it:** Sort events by time since the previous click, or repeat at a lower rate.
- **Summary:** The mechanism is plausible but its contribution was not measured; no other repetition rate or previous-pulse sorting is shown.

### D-08: Causes of the broad single-photon peak

**Claim (verbatim).** "In particular, a variation of the shunt resistors of each branch can lead to a slight variation in the output voltage transient and influence the pulse height." (Sec. III, p. 3)

**Internal evidence.** No pixel-resolved data. Fig. 3a also shows a faint second ridge near t_ver ≈ 1.8 ns that is not discussed.

**Literature.** Position dependence in series devices has been used in other work cited by the paper.

**Alternatives.** Laser or modulator afterpulses and electrical reflections could make delayed ridges.

**Standard practice.** P-7.

**Strongest reading.** These are candidate causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Pixel-selective illumination.
- **Summary:** Pixel mismatch, position delay and taper absorption are offered without any test.

### D-09: CFD preferred for quantum applications

**Claim (verbatim).** "Comparing these two trigger mechanisms, we consider the CFD mode to be advantageous for quantum applications." (Sec. III, p. 4)

**Internal evidence.** Figs. 3 and 6.

**Literature.** [C-007] shows fixed-threshold walk can also be corrected in software.

**Alternatives.** An optimized edge level or software walk correction from Δt could close the gap.

**Standard practice.** P-23.

**Strongest reading.** CFD gave better timing than the tested edge setting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 6
- **Would settle it:** Both modes optimized on one chain, at several rates.
- **Summary:** Supported for this setup at 8 MHz; the edge alternative was run at a single level on a different chain.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
