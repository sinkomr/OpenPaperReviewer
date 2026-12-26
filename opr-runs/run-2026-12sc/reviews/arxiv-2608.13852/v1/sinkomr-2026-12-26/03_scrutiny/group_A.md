### A-01: Four chains at 1.024 GHz each

**Claim (verbatim).** "This two-octave architecture reads out four independent RF networks, each with 1.024 GHz instantaneous bandwidth" (Abstract, p.1; Sec. 6)

**Internal evidence.** Table 1, Fig. 1 and the parallel-by-four 256 MHz datapath give 1.024 GSps of complex samples per chain. Fig. 7 shows S21 over 200-1200 MHz in two chains. Table 4 shows four chains loaded.

**Literature.** The one-sample-per-clock predecessor reached 256 MHz and foresaw parallel-by-four for 1.024 GHz [C-002].

**Alternatives.** A swept narrow comb could mimic wide coverage; Fig. 1 and Sec. 3.1 describe a full-band comb, and nothing suggests otherwise.

**Standard practice.** P-6: a measured spectrum of a full-band comb would show the bandwidth directly; it is optional here. Only two of four chains had valid cryogenic transmission, which the paper states.

**Strongest reading.** Each of four chains processes a 1.024 GHz band.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 7, Table 4
- **Summary:** Architecture and Fig. 7 sweeps support the bandwidth; plotted coverage is 200-1200 MHz.

### A-02: Up to 2048 detectors per chain

**Claim (verbatim).** "each with 1.024 GHz instantaneous bandwidth and up to 2048 detectors" (Abstract, p.1; Table 1; Sec. 6)

**Internal evidence.** Sec. 3.1-3.2 give 2048 synthesis channels and a second tone per channel borrowed from an empty one. Nothing shows 2048 tones running: loopback used 1000 (Sec. 5.1), power tests at most 4 x 1024 (Table 4), and the chips have 272 and 22 resonators. At 4 x 1024 the board showed intermittent faults (Sec. 4).

**Literature.** The 2024 prototype listed 2048 channels with one tone each at 256 MHz [C-002]; it did not test doubly occupied channels.

**Alternatives.** Not applicable.

**Standard practice.** P-13: a capacity figure for a deployable system is normally shown by running it. Derivation from Table 4: each added 1024 tones costs 6-7 W, so 8192 tones would draw roughly 82 + 4 x (6 to 7) = 106-110 W if linear (speculative extrapolation), above a load that already faults.

**Strongest reading.** The build is designed for 2048 tones per chain; up to 1024 per chain have been loaded, with intermittent faults when all four chains are loaded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4, Table 4, Sec. 5.1
- **Would settle it:** Run all four chains with 2048 tones each, with a loopback spectrum and power and temperature logs.
- **Summary:** Capacity of 2048 per chain is a design figure; at most 1024 per chain was run, with faults.

### A-03: Runtime control of each tone

**Claim (verbatim).** "enables on-the-fly control of individual tone frequency, amplitude and phase" (Abstract, p.1; Sec. 6)

**Internal evidence.** Sec. 3.1 describes runtime-writable initial vector and phase increment per tone. No measurement in this paper changes any tone during operation. The receive side also depends on DDC frequencies, bin selection and a correction LUT, which Sec. 3.3 says are computed at tone-assignment time; how they follow a moving tone is not described.

**Literature.** The 2024 transmitter paper lists real-time (< 20 us) adjustment for the 256 MHz prototype, transmit path only [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-6: a step or ramp of one tone, seen at the output without disturbing the others, is the usual demonstration.

**Strongest reading.** The transmitter design holds per-tone parameters that software can write; prior work reports this for a one-sample-per-clock prototype.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1, Sec. 3.3; C-002
- **Would settle it:** Record the I/Q output while one tone is retuned in frequency, amplitude and phase with all others fixed, including the receive-side update.
- **Summary:** Runtime control is described but not demonstrated in the Gen2 system.

### A-04: About 15 Hz placement resolution

**Check.** A fixed-point property stated without the word length; 1.024 GHz / 2^26 = 15.3 Hz is consistent with a 26-bit phase step (reviewer inference). The system-level 488 Hz grid governs use.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with a fixed-point phase increment.

### A-05: Tones anywhere with uniform response

**Claim (verbatim).** "The 50 % overlap between adjacent synthesis channels is the key property that eliminates inter-channel amplitude roll-off, allowing tones to be placed anywhere in the band with uniform response." (Sec. 3.1, p.4)

**Internal evidence.** Asserted; no Gen2 passband measurement is shown.

**Literature.** The 2024 paper shows the overlapped-channel response in simulation and states that tones from adjacent channels must be at least one channel spacing apart so that none lands in the transition band [C-002].

**Alternatives.** Not applicable.

**Standard practice.** P-6: a swept single tone across several channel edges would show flatness.

**Strongest reading.** By design, a tone at any frequency can be synthesized in one of the overlapped channels without edge roll-off; a spacing condition between neighbouring channels applies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002, Sec. 4.3
- **Would settle it:** Measured output level against frequency across channel edges, including close tone pairs.
- **Summary:** Flat placement rests on earlier simulation and has a spacing condition the text omits.

### A-06: Measured SNR of at least 83.39 dB

**Claim (verbatim).** "SNR, 1 MHz offset (measured) ... ≥ 83.39 dB" (Table 2, p.5)

**Internal evidence.** Table 2 and its caption give one number for one tone in a 1024-tone comb with a -110 dBm analyzer floor at 1 kHz RBW. No spectrum, tone power or RBW for the SNR is shown.

**Literature.** The 2024 prototype reported 92.36 dB at 1 MHz offset for a single tone [C-002]; the conditions differ, and the paper says only that some entries differ.

**Alternatives.** The value may be set by the analyzer floor, as the caption says, or by comb crest-factor scaling.

**Standard practice.** P-2, P-5: show the spectrum, RBW, per-tone power and crest-factor setting.

**Strongest reading.** A lower bound may hold, but its definition and data are not given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-002
- **Would settle it:** Plot of the analyzer spectrum with tone power, RBW and floor.
- **Summary:** A measured SNR is quoted without the spectrum or settings that define it.

### A-07: Spare slots suffice for the schedule

**Check.** 864 + 98 + 1086 = 2048 and 864 + 2 x 98 = 1060, so 1086 empty channels cover 98 second tones (P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The counts in Fig. 2 are self-consistent.

### A-08: Three in a channel are collisions

**Check.** Three resonators within 500 kHz need not overlap: linewidths given or implied are about 10 to 150 kHz (see E-06). The two-tone limit is a hardware choice; the analysed schedule has no triple.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; C-001
- **Would settle it:** Frequency separations and linewidths of any three-resonator channel.
- **Summary:** Three tones per 500 kHz does not by itself mean the resonances overlap.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
