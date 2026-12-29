# Group B: Readout electronics and signal processing

### B-01: Comb generation and up-conversion

**Check.** Eqs. 2-4 are correct, and Figs. 7a and 8b show signals at three radio frequencies obtained with one local oscillator.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs. III-B, III-C; paper: Fig. 7a
- **Summary:** The design is described and the three-tone data behave as expected.

### B-02: Sixteen demodulation channels

**Claim (verbatim).** "The programmable logic implements 16 parallel DDS-based demodulation channels with a boxcar integrator" (Abstract; Sec. III)

**Internal evidence.** Sec. III-B (16 generation and 16 demodulation cores), eqs. 6-7 and Fig. 5 agree, and 16 complex samples of 8 bytes give the 128-byte frame stated.

**Literature.** The 64 DSP multipliers fit the device [C-002].

**Alternatives.** None relevant to a description of the logic.

**Standard practice.** A test with 16 tones active would show the channels work together (P-14); no more than three tones are shown.

**Strongest reading.** The logic is designed with 16 channels. Their performance at full occupancy is not measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Secs. III-B, III-D; C-002
- **Summary:** Described consistently and within the DSP budget; performance with 16 tones is not shown.

### B-03: Sample interval

**Claim (verbatim).** "producing one complex sample per tone every 10 µs" (Abstract; Sec. III-D; Sec. V)

**Internal evidence.** 1250 / 125 MHz = 10 µs; Fig. 8 is plotted at this interval.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III-D; paper: Fig. 8
- **Summary:** 1250 samples at 125 MHz is 10 µs.

### B-04: Tuning resolution

**Check.** The tuning step follows from eq. 1. It is far below the measured linewidths of 100-300 kHz, so the comparison with the linewidth holds although the linewidth estimate does not (A-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III-B
- **Summary:** 125 MHz / 2^32 is 29.1 mHz.

### B-05: Image sideband suppression

**Check.** No spectrum, calibration or uncertainty is given. For comparison, [9] reports suppression below -30 dBc with a correction algorithm [C-005]; 20 dB is plausible for an uncorrected mixer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III-C
- **Would settle it:** A spectrum-analyzer trace of the up-converted comb.
- **Summary:** No spectrum or measurement is shown.

### B-06: Channel selectivity

**Claim (verbatim).** "each channel selectively extracts the amplitude and phase of its assigned tone while rejecting all others" (Sec. III-D)

**Internal evidence.** A boxcar of length M has nulls only at multiples of f_clk/M = 100 kHz. A tone offset that is not such a multiple leaks at up to 1/(π Δ T): about -38 dB at Δ = 2.7 MHz and T = 10 µs, the closest spacing used (computed here). Mixer, amplifier and resonator-to-resonator crosstalk are not addressed.

**Literature.** No outside source is needed.

**Alternatives.** Common illumination of all three pixels (Fig. 8b) cannot reveal crosstalk, since every channel is expected to respond together.

**Standard practice.** A test that moves or removes one tone and watches the others is the usual check (P-12).

**Strongest reading.** Ideal demodulation suppresses other tones strongly; the isolation achieved by the system is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-D
- **Would settle it:** Measure the response in each channel while only one resonator is modulated or one tone is changed.
- **Summary:** Rejection is strong but finite, and no crosstalk is measured.

### B-07: No missed events

**Claim (verbatim).** "well below the quasiparticle recovery time of the MKIDs, ensuring that no detector event is missed" (Sec. III-D)

**Internal evidence.** No quasiparticle lifetime is measured or quoted. The edges in Fig. 8b are complete within about 0.4 ms after notch filtering, which only bounds the response from above. Sampling faster than the decay does not by itself mean every event is seen: the per-sample phase noise is about 2° against steps of 6-8° produced by sustained light.

**Literature.** Not checked.

**Alternatives.** Events smaller than the noise would be missed at any sampling rate.

**Standard practice.** A measured decay time and an efficiency against event size would be needed.

**Strongest reading.** One sample is produced every 10 µs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III-D; paper: Fig. 8
- **Would settle it:** Measure the recovery time with short pulses and the detection efficiency against pulse energy.
- **Summary:** No recovery time is measured and no event-detection efficiency is tested.

### B-08: Gap-free acquisition

**Check.** The data rate, 128 bytes per 10 µs (12.8 MB/s), is modest, so the design is plausible; the longest record shown is 50 ms and no frame counter or continuity test is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-D
- **Would settle it:** Stream for minutes and report a frame counter with no gaps.
- **Summary:** No long record or dropped-frame count is shown.

### B-09: DSP budget

**Check.** Eqs. 6-7 need four products per channel. A separate implementation on the same board reports 60 DSP slices as 75%, that is 80 in total [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III-D; C-002
- **Summary:** 16 x 4 = 64, and the device has 80 slices.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
