# Group A: Design, prototype and implementation

### A-01: Split-path architecture

**Claim (verbatim).** "A split-path architecture computes the two overlap states in parallel filter branches at 256 MHz and reorders them frame by frame, under three control rules; it keeps only the transform stage at 512 MHz" (Abstract; Sec. 4)

**Internal evidence.** Figs. 3 and 4 and Sec. 4 describe the two branches, the ping-pong memories and the two-bit clock crossing; Table 1 reports all constraints met with 1024 DSP slices in four filter banks (16 lanes x 16 taps x 4).

**Literature.** Frame-level handling of the M/2 shift is a standard way to realise a 2/1 bank; the earlier MKID banks read here use two FIR+FFT paths [C-003] [C-004] or time multiplexing [C-002].

**Alternatives.** Not an interpretive claim.

**Standard practice.** Source code is not public (P-1), so the description is the only check. Hardware verification of the state alternation is judged in A-08.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Secs. 4.1-4.3; paper: Table 1
- **Summary:** The design is described in detail and a complete bitstream meets timing.

### A-02: 16 taps at an 8-tap rate

**Claim (verbatim).** "affords a prototype of 16 taps per polyphase path (65 536 coefficients) at the multiplication rate of a published 8-tap bank" (Abstract; Sec. 4.1; Table 3; Sec. 9)

**Internal evidence.** 32 x 256 MHz x 16 = 1.311e11 and 16 x 512 MHz x 8 x 2 = 1.311e11 products/s: both recompute, so the claim is exact per channelizer. The equality exists because this input is real (2.048 GHz of band) and the published bank's is complex (4.096 GHz). The paper says so where it makes the comparison (Sec. 4.1) and in Table 3 (rows Input and Real products per second, "per channelizer"), gives the DSP cost (Sec. 5) and states that the compact design wins on resources for sparse arrays (Sec. 8). The abstract and Sec. 9 do not repeat the difference.

**Literature.** The abstract of Smith et al. reports the whole 4 GHz channelizer at 9% of the DSP48s [C-001] (about 385 of 4272). This work's filter banks alone use 512 (12%) per channelizer for half the band, before the FFT: about 2.6 times the DSP slices per GHz (250 against 96), a figure that compares filters only with a whole channelizer and rests on a rounded percentage.

**Alternatives.** Not an interpretive claim.

**Standard practice.** A resource comparison is best made at equal bandwidth (P-4). Per GHz processed the rate is 6.4e10 against 3.2e10 products/s, twice as much, as doubling the taps should cost.

**Strongest reading.** The claim as written: an equality of arithmetic rate, not of rate per unit bandwidth.

**Note.** Adding "for a real input of half the bandwidth" to the abstract and Sec. 9 would prevent the reading that the longer filter is free.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; paper: Table 3; paper: Sec. 8; C-001
- **Summary:** The product rates are equal; the body states that this input is real and half as wide, so per unit bandwidth the cost doubles.

### A-03: Flat region

**Check.** A Blackman-windowed sinc with K = 16, M = 4096, cut-off 1 MHz crosses -0.1 dB at 0.8765 MHz (recomputed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed from the stated prototype.

### A-04: Depth comparison

**Check.** Recomputed transition widths 0.280 / 0.561 MHz, response at 1.25 MHz -75.3 (16 taps) / -39.4 dB (8 taps). The 36 dB advantage is specific to that offset; beyond 1.34 MHz the integer 16-tap table peaks at -82 dB and the 8-tap Blackman at -72 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.280 and 0.561 MHz; -75.3 and -39.4 dB.

### A-05: Integer table

**Check.** Rebuilding the table (peak 32 767, truncated to zero; its largest path sum is 42 221 as stated) gives 0.25 dB maximum deviation and a largest stopband value beyond 1.34 MHz of -81.8 dB, which rounds to the quoted -82 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.25 dB; stopband peak -81.8 dB, -82 after rounding.

### A-06: Full-scale headroom

**Check.** With the rebuilt table the largest single-tone path gain over all frequency offsets is 32 767, so 2^11 x 32 767 / 2^10 = 65 534 counts. The sum-of-moduli bound (84 442) is not reachable by one tone; multi-tone crests are a different case that the sentence does not cover.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed over all tone offsets: 65 534.

### A-07: Timing closure

**Check.** Table 1 percentages recompute; 512 MHz set-up slack is exactly 0.000 ns, so timing is met with no margin.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Post-implementation figures are given; percentages recompute.

### A-08: Control rules

**Claim (verbatim).** "Three control rules (joint update of the state, selective reset on stop, and alignment of a periodic pulse with the frame boundary) make the design correct and restartable" (Sec. 9)

**Internal evidence.** Sec. 4.4: each microsecond one frame completes and "the next pulse returns the write pointer to the frame boundary before the second pair is complete". Sec. 4.3: pulse_in returns "the write pointer and the two state bits to a known phase". Together every exported frame has the same LOWER/UPPER assignment, so board captures contain one overlap state only. The integrated system never delivers the other (Sec. 4.4), so no board result depends on it. The alternation rests on RTL simulation: the reordering modules and the complete design were simulated (Sec. 6.4), and Sec. 7.1 gives the integrated-design result first without and then with the board's trigger, with the next channel at the coefficient-table value. The 100-tone sweep reports amplitudes, which would not show a whole frame taken with the wrong rotation (that changes only the sign of odd channels).

**Literature.** No outside source bears on this.

**Alternatives.** The 20 restarts on the board (0.07%, 0.016 deg) were made with the pulse running, which re-establishes the state every microsecond; they test the system as operated and do not isolate rule 2.

**Standard practice.** Register-transfer-level simulation of the implemented sources is ordinary evidence for deterministic logic. A board capture of both states would add to it (P-10).

**Strongest reading.** The claim as written, for the integrated system: board operation with the pulse, and simulation for the alternation.

**Note.** No board capture contains the second state, and no simulation or measurement of stop and restart without the periodic pulse is reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.3; paper: Sec. 4.4; paper: Sec. 6.4; paper: Sec. 7.1; paper: Sec. 7.2
- **Summary:** Holds for the system as operated; the second overlap state is never exported and rests on RTL simulation.

## Group A summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
