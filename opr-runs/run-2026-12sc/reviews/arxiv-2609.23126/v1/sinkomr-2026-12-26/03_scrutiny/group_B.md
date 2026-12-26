# Group B: Gain, bandwidth and pump dependence

Values "path" were read from the vector paths of Fig. 2 (81 points, 5.25–5.65 GHz; about ±0.05 dB).

### B-01: nearly 30 dB total gain

**Claim (verbatim).** "The resulting amplifier cascade achieves nearly 30 dB of total gain…" (Abstract)

**Internal evidence.** Fig. 2a, path: G^B runs from 23.0 to 30.5 dB, mean 27.5 dB; 12 of 81 points are at or above 29.5 dB. The individual gains add to the measured total to within 0.4 dB, which is a useful internal check.

**Literature.** Not needed.

**Alternatives.** A common change of the output chain between pump on and off would not produce the additivity of the two separately measured gains.

**Standard practice.** On/off gain without a through reference includes recovery of the unpumped insertion loss (P-9, P-11); this is a note for gain, and matters for noise (D-02).

**Strongest reading.** About 27.5 dB on average, peaking at 30.5 dB with several dB of ripple, over 5.25–5.65 GHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** "Nearly 30 dB" is a fair rounding of the measured gain, with the ripple noted.

### B-02: tunable bandwidth of about 1 GHz

**Claim (verbatim).** "…over a tunable bandwidth of approximately 1 GHz…" (Abstract)

**Internal evidence.** All cascade gain data (Fig. 2a) and noise data (Fig. 3) cover 5.25–5.65 GHz, 0.4 GHz. Fig. 1b shades 5–6 GHz as "Available Bandwidth": it is a passive transmission curve, about 8 dB down at both edges, not amplifier gain. No second pump or flux setting shows tuning.

**Literature.** [8] reports wide-band gain for one 1632-SNAIL device [C-001]; this does not show the cascade's band.

**Alternatives.** Gain may well extend beyond the plotted window; nothing shown says how far, especially with the filter roll-off.

**Standard practice.** Show gain over the claimed band, or the set of bands reached by tuning (P-7).

**Strongest reading.** Gain of 23–30.5 dB over 0.4 GHz at one operating point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2a, 3
- **Would settle it:** cascade gain from 5 to 6 GHz, at more than one pump setting.
- **Summary:** Only 0.4 GHz of gain is shown and no tuning.

### B-03: gain of over 30 dB

**Claim (verbatim).** "Our work demonstrates that it is possible to combine two TWPA amplifiers in series and operate them near quantum limit with a large gain of over 30 dB." (Conclusion)

**Internal evidence.** Fig. 2a, path: the maximum of G^B is 30.5 dB at one ripple crest; the mean is 27.5 dB and Fig. 2c gives 27.5 dB at 5.503 GHz. The abstract and p. 3 say "nearly 30 dB".

**Literature.** Not needed.

**Alternatives.** None that lifts the measured curve.

**Standard practice.** P-9: one value across abstract and conclusion.

**Strongest reading.** Gain exceeds 30 dB at a ripple crest (30.5 dB); the band mean is 27.5 dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. 2c, Abstract
- **Would settle it:** stating a band-averaged gain with its ripple.
- **Summary:** The band gain is about 27.5 dB; over 30 dB occurs only at a ripple crest.

### B-04: gains add to within 0.1 dB

**Claim (verbatim).** "On average, in the measured frequency range, the total observed gain overlaps with the linear combination with a precision of 0.1 dB." (p. 6)

**Internal evidence.** Path: G^C − G^B has mean 0.17 dB and maximum 0.41 dB (near 5.49 GHz), with G^C always the larger or equal to within 0.02 dB. Both curves are on the same axes, so the difference does not depend on axis calibration beyond its scale.

**Literature.** Not needed.

**Alternatives.** The figure may show a different acquisition from the one quoted; the paper names only one.

**Standard practice.** P-9.

**Strongest reading.** The gains add to within 0.2 dB on average and 0.4 dB at worst.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** the difference trace.
- **Summary:** The plotted mean difference is 0.17 dB.

### B-05: S-TWPA gain 12 ± 2 dB

**Check.** Path: Fig. 2a gives 9.4–14.3 dB, mean 11.4 dB; Fig. 3b, captioned as a zoom of those data, gives 9.1–14.0 dB, mean 11.1 dB. So the excursion below 12 dB reaches 2.6–2.9 dB and the two panels differ by about 0.3 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 3b
- **Would settle it:** stating the mean and range, and whether Fig. 3b is the same trace.
- **Summary:** The mean is about 11 dB and the excursion larger than stated.

### B-06: cause of the S-TWPA ripple

**Claim (verbatim).** "The substantial standing-wave-like variation in the S-TWPA gain is attributed to impedance mismatch due to the presence of the bandpass filter and diplexer in between the TWPA amplifiers." (p. 6–7)

**Internal evidence.** Ripple with a period near 55 MHz is visible (Fig. 2a); a round-trip path of order 2 m would give that. No measurement changes the filter or diplexer.

**Literature.** None relied on.

**Alternatives.** Mismatch at the device package, input-side components or circulators; not excluded.

**Standard practice.** Repeat without the filter (P-5).

**Strongest reading.** The ripple looks like a standing wave; where the reflections are is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. 2a
- **Would settle it:** S-TWPA gain with the interstage filter and diplexer removed.
- **Summary:** Attribution is not tested.

### B-07: L-TWPA gain 17 ± 3 dB

**Check.** Path: 11.8–19.9 dB, mean 16.4 dB; only the upper edge of the window falls below 14 dB. [8] shows gain with ripple of this order on a 1632-SNAIL device [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-001
- **Summary:** Matches the figure apart from the band edge.

### B-08: amplified noise drove the second stage into compression

**Claim (verbatim).** "such a high gain could not be used in cascade operation because the amplified broadband noise from the first stage pushed the second amplifier, L-TWPA to its compression regime." (p. 7)

**Internal evidence.** Fig. 2b: ⟨Δ_G⟩ reaches 1 dB at about −66 dBm S pump, where ⟨G^S⟩ is about 16 dB, then rises to 5.7 dB while ⟨G^S⟩ itself falls. Only the S pump power is varied, so noise level, pump leakage and the S-TWPA's own breakdown change together. The paper itself lists impedance, phase-matching and pump cross-coupling as alternatives (p. 8).

**Literature.** Estimate: ½hf over 1 GHz is −117 dBm; with 15 dB gain and the idler, about −99 dBm, before interstage loss. That is near the −100 dBm compression point of [8] [C-001], so the explanation is plausible.

**Alternatives.** Residual S pump or bias shift; not excluded.

**Standard practice.** Inject the same noise power from another source, or vary L gain (P-5).

**Strongest reading.** Noise-driven compression is a plausible cause of the departure from additivity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, p. 8; C-001
- **Would settle it:** ⟨Δ_G⟩ with the interstage filter narrowed or widened at fixed S gain.
- **Summary:** Plausible by estimate but not isolated.

### B-09: additivity against pump power

**Check.** Path: ⟨Δ_G⟩ = 0.15 dB at −70 dBm and 1.0 dB at −66 dBm, with ⟨G^S⟩ = 10.8 and 15.8 dB; within the ±0.1 dB of the axis reading this matches.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with Fig. 2b within reading uncertainty.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
