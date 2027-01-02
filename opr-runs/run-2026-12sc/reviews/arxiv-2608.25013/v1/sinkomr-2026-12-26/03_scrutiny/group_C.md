# Phase 3: Group C, Settling time

### C-01: Representative settling transient

**Claim (verbatim).** "Raw traces of a representative channel of mux21 readout sampled at 50 MHz (gray) and the median across all traces (red)." (Fig. 1, p. 3)

**Internal evidence.** Title t_sett = 0.8 +0.07/−0.04 µs. At 0.80 µs the median trace is about −50 ADU against a late level of about −10 ADU, roughly 4 % (±2 %) of the 1090 ADU transient depth.

**Literature.** None cited.

**Alternatives.** The channel may be an unusually fast one.

**Standard practice.** The tolerance that defines 'settled' is normally given (P-8).

**Strongest reading.** The trace shows the shape of one channel's transient; it is not typical in settling time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1, Fig. 2
- **Would settle it:** The settling criterion, and a channel near the median of Fig. 2.
- **Summary:** The trace settles at 0.8 µs, well below the chip medians of 0.98–1.10 µs, and the settling criterion is not stated.

### C-02: 10 % shorter settling

**Claim (verbatim).** "We find a 10% reduction in median settling times for mux21 cryogenic chips compared to current systems." (Sec. 2.1, p. 4; Sec. 3)

**Internal evidence.** Medians read from Fig. 2: current 1.19 µs; chips 1.06, 1.06, 0.98, 1.08, 0.98, 1.095, 1.10 µs. Median of chip medians 1.06 gives 10.9 %; their mean 1.05 gives 11.7 %; the pooled value implied by Sec. 2.2 (1.24 − 0.2 = 1.04 µs) gives 12.6 %. Per chip 7.6–17.6 %. Sampling uncertainty, assuming about 20 independent current components with σ ≈ 0.11 µs: about ±3 percentage points (1σ).

**Literature.** BICEP Array uses the BICEP3 multiplexing system [C-008], which fixes what 'current' most likely is.

**Alternatives.** A looser or different settling threshold, different wiring or bias could shift one system against the other; the paper says both are comparisons through the legacy electronics but does not give settings for the current data.

**Standard practice.** The tolerance, hardware and unit counts would be stated (P-7, P-8).

**Strongest reading.** Median settling time of the mux21 chips is about 10 % or somewhat more below that of one current-system data set.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 4 caption
- **Summary:** Every chip median lies below the current-system median, by 8–18 %; the criterion and the comparison hardware are not described.

### C-03: Faster SQUIDs, more bandwidth

**Claim (verbatim).** "demonstrating the increase in bandwidth through faster SQUID designs" (Sec. 3, p. 6)

**Internal evidence.** Only settling times. No frequency response. Sec. 2 says the comparison is made through the legacy MCE electronics, and Sec. 2.1 that mux21 used single-ended SSAs; the chips, SSA, wiring and settings behind the current data are not described, so chip design is not shown to be the only difference.

**Literature.** Doriese et al. [C-002]: bandwidth depends on the loop inductance, SQUID dynamic resistance and the downstream chain, not the SQUID design alone.

**Alternatives.** Differences in SQ1 bias or dynamic resistance, wiring inductance, SSA, or settling threshold.

**Standard practice.** Bandwidth is normally measured directly (P-11).

**Strongest reading.** The mux21 setup settles about 10 % faster, consistent with a faster cryogenic multiplexer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Sec. 2.1
- **Would settle it:** Open-loop frequency response (f3dB) of mux21 and current multiplexer chips on the same SSA, wiring and electronics, at matched settling tolerance.
- **Summary:** Shorter settling is shown; bandwidth is not measured and the SQUID design is not isolated as the cause.

### C-04: Expected further gain

**Claim (verbatim).** "This is expected to improve when implementing the upgraded warm TDM electronics and faster, fully differential SSAs." (Sec. 2.1, p. 4)

**Internal evidence.** None.

**Literature.** None cited.

**Alternatives.** If the limit is in the cryogenic loop (B-06), new warm electronics would change little.

**Standard practice.** A forecast would come with a model.

**Strongest reading.** Improvement is plausible for a higher-bandwidth chain; it depends on which SSA is chosen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Sec. 2.3
- **Would settle it:** A circuit model giving expected t_sett for each SSA option with the new electronics.
- **Summary:** No estimate is given, and one of the two differential SSAs is described as having lower bandwidth.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
