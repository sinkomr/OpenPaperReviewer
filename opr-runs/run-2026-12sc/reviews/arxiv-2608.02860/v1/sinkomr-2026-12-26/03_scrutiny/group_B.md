# Group B: Architecture, firmware and IF

### B-01: 1024 tones per channel

**Check.** A design statement: a 1024-point channelizer with bin selection and 2^20 / 512 MHz = 488 Hz tone resolution (Fig. 1, §3). At most 1000 tones are measured, with mean spacing 0.47 MHz below the 0.5 MHz bin width, so bins must be reusable; Sinclair et al. 2022 describe that [C-002].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The design is described; 1000 of 1024 tones are measured.

### B-02: two-channel 2048 resonators

**Claim (verbatim).** "we have demonstrated a readout system capable of probing up to 2048 resonances per board." (§5)

**Internal evidence.** Figs. 1 and 2 show a two-channel firmware design. Every noise result uses one channel with at most 1000 tones (Figs. 7–9); no two-channel, simultaneous-streaming or crosstalk measurement is shown. The authors can answer that the abstract speaks only of a design, that §3.2 refers to the "current dual-channel firmware" and that §5 calls the channels independent. The design is indeed described; the word "demonstrated" in §5 needs data from both channels.

**Literature.** Sinclair et al. 2022 report that a four-channel 1000-tone design fits the same device [C-002], so two channels are plausible.

**Alternatives.** Running both channels together could add clock or supply spurs, channel crosstalk or UDP loss that single-channel data cannot show.

**Standard practice.** A demonstration shows both channels loaded at once, with noise and packet loss (P-8).

**Strongest reading.** The paper describes a two-channel design and measures one channel at up to 1000 tones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §4, Figs. 7–9; C-002
- **Would settle it:** Noise spectra and packet-loss rate with both channels streaming 1024 tones each.
- **Summary:** No data show two channels or 2048 tones.

### B-03: DDR4 waveform memory

**Check.** Moving the waveform to DDR4 is described by Sinclair et al. 2022 for the same device [C-002]. It is a resource statement; the two-tile operation itself is judged in B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the cited design.

### B-04: CORDIC down-conversion

**Claim (verbatim).** "Following the approach demonstrated in (Sinclair et al., 2022) … the BRAM-based LUT was replaced by two AMD CORDIC IP blocks to perform the down-conversion." (§3.2)

**Internal evidence.** Fig. 1 labels the down-converter CORDIC. No resource comparison is given.

**Literature.** The preprint of Sinclair et al. 2022 describes down-conversion as a complex multiply by a pre-calculated waveform and does not mention CORDIC [C-002]. The published version was not opened and may differ.

**Alternatives.** Not applicable.

**Standard practice.** A method taken from another work should be in that work.

**Strongest reading.** The present firmware uses CORDIC blocks; the cited preprint supports the two-stage channelization but not the CORDIC step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** A pointer to the source that describes the CORDIC implementation.
- **Summary:** The cited preprint does not mention CORDIC.

### B-05: polyphase filter bank

**Check.** A description of the firmware, consistent with Fig. 1. The next sentences repeat that the output goes to an FFT core, a wording duplication.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plain method description.

### B-06: IF up to 4 GHz

**Claim (verbatim).** "a custom intermediate frequency (IF) system to convert the RFSoC band to higher frequencies up to 4 GHz." (Abstract)

**Internal evidence.** Fig. 3 and §3.4 describe an LO that reaches 4 GHz. All IF loopback data use LO = 400 MHz; the LO used for Fig. 9 is not stated. No conversion gain, image rejection or noise at a higher LO is shown. The authors can answer that the abstract describes a design and makes no noise claim at higher LO. §5, however, says the system is "capable of converting" up to 4 GHz, and the only range stated is that of the LO source (§3.4); no band is given for the modulator, demodulator, equalizers or amplifiers of Fig. 3.

**Literature.** No source cited for this hardware.

**Alternatives.** At higher LO, synthesizer phase noise, mixer imbalance and gain slope usually worsen; nothing shows by how much.

**Standard practice.** A frequency range for an instrument is normally shown by a sweep of noise and image rejection across it (P-8).

**Strongest reading.** The IF system is designed to tune to 4 GHz and is characterized at 400 MHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3.4, §4.3
- **Would settle it:** IF loopback noise and image rejection at several LO frequencies up to 4 GHz.
- **Summary:** Performance is shown only at 400 MHz.

### B-07: homodyne cancellation

**Claim (verbatim).** "phase noise in the LO is largely canceled, significantly improving the end-to-end performance of the readout system" (§3.4)

**Internal evidence.** The LO is quoted at −85 dBc/Hz near 100 Hz and the loop floor is about −110 dBc/Hz (§4.3), so at least 25 dB does not reach the output. No measurement with separate or unshared LOs shows the improvement (P-3).

**Literature.** Cancellation of common LO phase noise in homodyne detection follows from the mixing identity; no source opened.

**Alternatives.** None needed for the cancellation itself.

**Standard practice.** A comparison with the cancellation removed would quantify the gain.

**Strongest reading.** The shared LO suppresses its own phase noise by at least 25 dB; the size of the end-to-end gain is not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3
- **Would settle it:** Loop noise with two independent synthesizers, or with a known delay line inserted.
- **Summary:** Cancellation is expected; the improvement is not measured.

### B-08: packet loss

**Check.** A measured rate stated without the duration or count behind it; nothing in the paper conflicts with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plain operational figure.

### B-09: timestamp offset

**Check.** 10 samples at 488 Hz is 20.5 ms. The method is stated; the residual after PPS alignment is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic agrees.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
