# Group B: Device and cooldown measurements

### B-01: In situ realignment

**Check.** Fig. 4 shows power recovered by realignment at base and during cooling (for example from ≈0.41 to ≈0.80 of the initial value between 4.6 and 5.4 h), while the passive run loses all signal (P-5).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Active and passive cooldowns differ exactly as claimed.

### B-02: Vibrations have no effect

**Claim (verbatim).** "vibrations originating from the pulse tube or the gas handling system of the cryostat did not have any significant effect on the U-bench performance" (Sec. III, p.3)

**Internal evidence.** No data. Fig. 4 is sampled at 10 s and further averaged, so it cannot show fluctuations at pulse-tube frequencies (order 1 Hz, recalled, not checked) (P-8).

**Literature.** No source cited.

**Alternatives.** Vibration could modulate the coupling fast and be averaged out by the power meter.

**Standard practice.** A power time series with the pulse tube on and off, or a noise spectrum.

**Strongest reading.** Vibrations did not prevent alignment as judged by an averaged power reading.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, Fig. 4 caption
- **Would settle it:** Record the photodiode at ≥1 kHz with the pulse tube on and off.
- **Summary:** No measurement of fluctuation is shown.

### B-03: Cause of pump-down loss

**Claim (verbatim).** "We attribute this to the change of the refractive index of the medium, which alters the focal point of the lens and transmission window of the filter." (Sec. IV, p.3)

**Internal evidence.** No data for the decay. Estimate (calculation): removing air changes the index by ≈2.7×10⁻⁴. For an f = 8 mm glass lens (n≈1.5) the focal length changes by about f·Δn·n/(n−1) ≈ 6 µm; with a fiber-mode Rayleigh range π(3.1 µm)²/1.064 µm = 28 µm the coupling loss 1 − 1/(1+(6/57)²) is about 1 % per end. A filter shift of up to λΔn ≈ 0.3 nm, on a passband < 2 nm wide centred 1 nm from the laser, could matter much more.

**Literature.** No source cited.

**Alternatives.** Deformation of the cryostat plates under atmospheric load, or piezo stage or temperature drift during pumping; neither is excluded.

**Standard practice.** Record transmission against pressure and retune one element at a time (P-6).

**Strongest reading.** Pressure-dependent loss occurred and was recoverable by realignment; the filter edge is a plausible cause, the lens focus much less so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** Transmission against pressure, then a filter-angle scan alone.
- **Summary:** The focal-shift part is too small by estimate; other causes are untested.

### B-04: Passive cooldown

**Check.** Fig. 4 dots reach zero at about 0.65 h; on the temperature trace that is about 230 K, assuming the passive run cooled like the plotted one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** The passive trace reaches the floor near the stated temperature.

### B-05: Stability below 80 K

**Claim (verbatim).** "The transmitted power stabilized considerably below 80 K due to decreasing coefficient of thermal expansion and refrigeration power towards lower temperatures." (Sec. III, p.3)

**Internal evidence.** Fig. 4: between 10 h and 13 h, at about 55 to 42 K, the relative power falls from ≈0.75 to ≈0.48 (±0.02), a 36 % loss, before a further realignment. Between 5.4 h and 10 h it is nearly steady (P-4). The stable stretch after the last realignment lasts under 1 h.

**Literature.** No source cited.

**Alternatives.** The late fall may follow the small temperature steps near 11–12 h visible in the trace.

**Standard practice.** Long-duration stability at base temperature matters for rare-event runs lasting days.

**Strongest reading.** Drift was slow between about 75 and 55 K; a large further drift occurred below 55 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** A day-scale record at base temperature without realignment.
- **Summary:** Fig. 4 shows a 36 % loss between 55 and 42 K.

### B-06: Room-temperature losses

**Check.** The values are stated for repeated alignments and 1.55 dB = 70 %, 2.6 dB = 55 % recompute. Including coupler losses makes them upper limits on bench loss. No uncertainty or count of alignments is given (P-9, P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Summary:** Stated values are self-consistent and conservatively described.

### B-07: 38 % at 40 K

**Claim (verbatim).** "First results show that our U-bench filter reaches a transmission coefficient of 38% (4.2 dB loss) at 40 K temperature." (Abstract)

**Internal evidence.** Fig. 4 shows only power relative to the initial value; it ends at ≈0.75. The absolute 38 % rests on the text and caption. 0.38/0.75 = 0.51 implies an initial transmission of 51 % for that run, outside the stated 55–70 % (and 0.75 × 0.55–0.70 = 41–53 %). 4.2 dB = 38 % is correct. No uncertainty, reference plane or calibration is given, and one cooldown is shown (P-2, P-9, P-10).

**Literature.** No outside source bears on this measurement.

**Alternatives.** Different meters (PM16 monitor, PM20 for losses), a different reference for that run, fiber or feedthrough loss inside the cryostat, or source power drift could account for the mismatch; the paper does not say which.

**Standard practice.** Insertion loss warm and cold against one stated reference, with uncertainty (P-11).

**Strongest reading.** In one cooldown the transmission at 40 K was recovered to about three quarters of that run's warm value; 38 % is the stated absolute figure, not traceable to the figure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract, Fig. 4 and caption, Sec. IV
- **Would settle it:** Publish the raw PM20 readings (input and output, warm and cold) for the Fig. 4 run and repeat cooldowns, with uncertainty.
- **Summary:** The absolute value cannot be reconciled with the figure and the stated warm range, and has no uncertainty.

### B-08: 75 % of room-temperature maximum

**Claim (verbatim).** "around 4.2 dB loss (T = 38%) was measured at base temperature, that is approximately 75% of the maximum transmission observed at room temperature." (Sec. IV, p.3)

**Internal evidence.** 0.38/0.70 = 54 % and 0.38/0.55 = 69 %. Neither is 75 %. The 75 % matches the end of the Fig. 4 trace relative to that run's initial value, not the room-temperature maximum (P-2).

**Literature.** No source involved.

**Alternatives.** The sentence may mean 'of the initial value of this run' (then the initial value would be 51 %, below the stated range).

**Standard practice.** Numbers that can be recomputed should agree (P-3).

**Strongest reading.** The Fig. 4 run ended near 75 % of its own initial reading.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV p.3, Fig. 4 caption
- **Would settle it:** State the initial absolute transmission of the plotted run.
- **Summary:** 38 % is 54 % of the stated 70 % maximum, not 75 %.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07
- Registry changes made in this phase: none
