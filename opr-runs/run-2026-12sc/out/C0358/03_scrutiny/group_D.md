### D-01: Flat floor at -92 dBc

**Claim (verbatim).** "Both Gen1 and Gen2 exhibit a single carrier peak at 0 Hz with a flat noise floor at −92 dBc across the full ±244.140625 Hz output band without visible spurious peaks." (Sec. 5.1, p.10; Fig. 5)

**Internal evidence.** Fig. 5 shows carriers at 0 Hz and similar noise for both generations. -92 dB is the upper envelope; the bulk lies near -100 dB, with a rise near the carrier. The frequency bin width is not given, so the level cannot be converted to a density.

**Literature.** None needed.

**Alternatives.** Aliases landing at 0 Hz would be hidden under the carrier (D-02).

**Standard practice.** P-2: quote a density in dBc/Hz.

**Strongest reading.** No resolved spur appears away from the carrier in the channel shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Spectrum in dBc/Hz for many channels.
- **Summary:** The quoted level is a resolution-dependent envelope from one channel.

### D-02: Clean spectrum confirms all aliases on nulls

**Claim (verbatim).** "The absence of aliases confirms that pertone 488.28125 Hz grid alignment places all inter-bin aliases in the averaging nulls." (Fig. 5 caption, p.10)

**Internal evidence.** Every tone was snapped to the 488.28125 Hz grid, so every alias lands either on a null or exactly at 0 Hz under the carrier. The test cannot show the latter. Derivation for this comb (1000 tones, 510 kHz spacing): offsets repeat every 50 tones (25.5 MHz = 51 bins), so each tone with non-zero offset has 19 equal-offset partners; summing |d/(p+d)|^2 gives a median of -42 dB and a maximum of about -35 dB relative to the carrier, all at 0 Hz.

**Literature.** None needed.

**Alternatives.** The clean sidebands are equally expected if aliases sit at 0 Hz.

**Standard practice.** P-12: switch partner tones off and on, or modulate one, and watch the carrier.

**Strongest reading.** No alias appears at non-zero output frequencies.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 5.1, Eqs. 1-2, Fig. 5 caption
- **Would settle it:** Change the amplitude of one tone 51 bins away and measure the DC change in its partner.
- **Summary:** This comb puts many aliases exactly under the carrier, where the test is blind.

### D-03: Gen1 and Gen2 traces indistinguishable

**Claim (verbatim).** "The Gen1 and Gen2 traces overlap and are essentially indistinguishable across the full 0.1–244 Hz range in both the unfiltered and filtered cases." (Sec. 5.1, p.10; Fig. 6)

**Internal evidence.** Unfiltered traces agree at low offsets. In the PCA-filtered pair, the Gen2 trace lies visibly above Gen1 from about 2 Hz to the 244 Hz band edge; the lower envelopes of the two colours in Fig. 6 are about 1.5 to 2.5 dB apart (+-1 dB). Below 1 Hz they agree.

**Literature.** None needed.

**Alternatives.** A mean FFT scalloping penalty of 1.1 dB (B-05) would produce an offset of this order (hypothesis; depends on noise entering before the FFT). PCA residual differences or a different ADC channel could too.

**Standard practice.** P-2, P-5: give the median white-noise level for each trace with its spread.

**The paper's reply.** The abstract and Sec. 6 claim only comparable noise (D-04). Sec. 3.3 goes further, "no aliases or elevated noise floor" against Gen1, and that statement has to be weakened.

**Strongest reading.** The two generations agree within a few dB, and closely below 1 Hz.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Would settle it:** Tabulated median white-noise levels of both filtered traces, per channel.
- **Summary:** The filtered Gen2 trace sits above Gen1 by roughly 1.5-2.5 dB above 2 Hz.

### D-04: Comparable loopback noise

**Claim (verbatim).** "Loopback measurements demonstrate comparable noise performance between the first-generation (Gen1) baseline and Gen2" (Abstract, p.1; Sec. 6)

**Internal evidence.** Figs. 5 and 6 show noise within a few dB for an identical 1000-tone comb over about 510 MHz. Above 512 MHz bandwidth no comparison is possible. A 1.5-2.5 dB difference in the filtered traces is noted under D-03.

**Literature.** Gen1 loopback noise is reported in [C-003].

**Alternatives.** Comparable could hide a penalty of order 1 dB, which the figures show.

**Standard practice.** P-6.

**Strongest reading.** Noise is comparable, at the few-dB level, over Gen1 bandwidth.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Summary:** Within a few dB over the common 510 MHz.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
