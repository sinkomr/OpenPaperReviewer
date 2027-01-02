# Phase 3: Group E

### E-01: Immediate amplitude response

**Check.** Fig. 4a: the I(t) envelope steps from about ±20 mV to ±30 mV and back within about one IF period (~0.1 µs).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The step is visible at both edges.

### E-02: 2.2 MHz frequency shift

**Claim (verbatim).** "…modified from 7.2516 GHz to 7.2538 GHz, with a frequency difference of 2.2 MHz." (Sec. V)

**Internal evidence.** Peak spacing in Fig. 4b is about 0.150 µs and in 4c about 0.114 µs, so 6.7 and 8.8 MHz, a shift of 2.1-2.2 MHz. Fig. 4d gives 2.17 MHz, far larger than the roughly 0.3-0.5 MHz FFT resolution of microsecond sections.

**Literature.** [14], Fig. 1g, shows the mode frequency moving with pump power [C-001].

**Alternatives.** Slow heating cannot switch and recover within microseconds; a change of LO is excluded by a single record.

**Standard practice.** One modulation cycle shown (P-7).

**Strongest reading.** The frequency moves by about 2.2 MHz between the two pump levels.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-001
- **Summary:** Zoomed traces and FFT agree.

### E-03: Highly robust, repeatable, fast

**Claim (verbatim).** "…highly robust, with repeatable frequency before and after pump power modulation, and with fast response time." (Sec. V)

**Internal evidence.** Before and after FFT peaks coincide, from one pulse. No frequency-versus-time trace is given, so the frequency response time is not measured.

**Literature.** Not applicable.

**Alternatives.** None needed for the single cycle.

**Standard practice.** Repeated cycles and a short-time frequency or phase analysis (P-7).

**Strongest reading.** The frequency returns after one modulation cycle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Extract instantaneous frequency from I and Q over many pulses.
- **Summary:** One cycle; response time of frequency not quantified.

### E-04: Negligible onset time

**Claim (verbatim).** "…can be quickly modulated, with negligible onset time." (Sec. VI)

**Internal evidence.** The amplitude step is fast (E-01). For frequency, only FFTs of whole sections and zooms starting 1.2 µs after the step are analysed.

**Literature.** Not applicable.

**Alternatives.** A settling time of a few hundred ns in frequency would be hidden.

**Standard practice.** Demodulated phase against time across the edges (P-4).

**Strongest reading.** Amplitude follows within about 0.1 µs; the frequency change is complete within the 3 µs segment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a-d
- **Would settle it:** Plot the unwrapped phase slope across t = 0 and 3 µs.
- **Summary:** Frequency onset time is not measured.

### E-05: Earlier work on pump-power tuning

**Check.** [14] Fig. 1g (preprint) shows the peak moving with Ppump over about 6 dB [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited work shows it.

### E-06: Why modulation is faster than start-up

**Check.** Once oscillating, the mode does not have to grow from the noise floor; this is ordinary oscillator behaviour and matches Figs. 3 and 4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Summary:** Consistent with both records.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
