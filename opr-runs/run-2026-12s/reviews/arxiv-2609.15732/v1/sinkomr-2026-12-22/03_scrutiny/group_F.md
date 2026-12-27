# Phase 3: Group F, Edge computing

### F-01: 16 input words distinguished

**Claim (verbatim).** "the measured current responses (Fig. 5a) distinguish all 16 possible 4-bit input combinations, with each condition repeated on twenty randomly selected devices to confirm reproducibility." (p. 17, Fig. 5a)

**Internal evidence.** The text defines the output as the final current (p. 17). In Fig. 5a that current is low for every word ending in 0 and high for every word ending in 1, e.g. [0000], [0010], [0100], [1000] all end near 60-90 uA. The 16 words are told apart only by the whole four-read history, which restates the input sequence. Differences among high levels do not separate eight words.

**Literature.** A binary non-volatile cell overwritten by each full write or erase pulse keeps only the last operation.

**Alternatives.** Readout of the input being applied, not of accumulated state.

**Standard practice.** Show 16 distinct final levels (P-10).

**Strongest reading.** On 20 devices the reads after each pulse, taken together, identify each of the 16 words (Fig. 5a). The final current, which p. 17 defines as the output, identifies only the last bit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; paper: p. 17
- **Would settle it:** Sixteen separable final-state distributions.
- **Summary:** The read sequence identifies all 16 words; the final current, defined as the output, depends only on the last bit.

### F-02: Write and erase polarity

**Claim (verbatim).** "a write pulse of -3 V for 1 ms to define the “1” state and an erase pulse of +3 V for 1 ms to define the “0” state." (p. 17; Fig. 5 caption)

**Internal evidence.** Figs. 2a, h: SET (to high current) is positive (+1.4 V mean; +2.7 V pulses), RESET negative. Fig. 5 uses -3 V for the high-current "1". The read voltage is also 1 V in the caption and 0.7 V in the text.

**Literature.** None.

**Alternatives.** A labelling or wiring swap, or a different device polarity.

**Standard practice.** One stated polarity convention (P-6).

**Strongest reading.** Opposite-polarity pulses toggle two states.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Fig. 2h; paper: p. 17
- **Would settle it:** The pulse waveform with current traces.
- **Summary:** Here a negative pulse gives the high current, opposite to the SET polarity of Figs. 2a and 2h; a sign convention needs correcting.

### F-03: Latency and energy

**Claim (verbatim).** "The latency of write/erase is ~ 6 µs, and the power consumption for write and read is ~ 18 nJ and ~ 12.6 nJ, respectively." (p. 17)

**Internal evidence.** Read: 0.7 V x 55 to 290 uA x 1 ms = 39 to 203 nJ (up to about 290 nJ at the caption's 1 V), above 12.6 nJ. Write: 3 V x at least 2e-4 A x 1 ms = 600 nJ or more, against 18 nJ; 3 V x 4e-4 A x 6 us = 7 nJ. So the quoted values probably refer to the shorter pulses of Supplementary Fig. 20 (p. 17), not to Fig. 5. The values are energies, called power.

**Literature.** None.

**Alternatives.** A separate measurement with shorter pulses (Supplementary Fig. 20, unseen).

**Standard practice.** Energy from measured V(t)I(t) with the pulse stated.

**Strongest reading.** Unknown until the protocol is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 17; paper: Fig. 5a
- **Would settle it:** Waveforms and integration window for Supplementary Fig. 20.
- **Summary:** The evidence is in Supplementary Fig. 20; for the 1 ms pulses of Fig. 5 the energies would be far higher.

### F-04: Digit visualization

**Claim (verbatim).** "This direct mapping facilitates reliable visualization of digit patterns, highlighting the feasibility of in situ image demonstration using intrinsic device physics64." (p. 18, Fig. 5b)

**Internal evidence.** Fig. 5b shows currents after chosen words arranged so that high and low cells draw 2, 0, 2, 6. It shows writing and reading, not recognition or computation. Whether the rows come from the same physical cells at once is not stated.

**Literature.** Multilevel bitmap storage in crossbars was demonstrated in 2012 [C-007].

**Alternatives.** Any two-state memory gives the same picture.

**Standard practice.** An array write and read-back with errors.

**Strongest reading.** Measured currents can be arranged to display digit patterns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Pattern written into the physical array and read back.
- **Summary:** The digits are binary patterns chosen through the inputs and replotted from currents.

### F-05: Computation in the device

**Claim (verbatim).** "This process effectively demonstrates the localized in-memory computing, where the programmed conductance states are directly mapped into measurable current levels without any external computing modules or algorithmic processing." (p. 17)

**Internal evidence.** Each pulse overwrites the state; the output equals the last input. External instruments sequence the pulses and reads.

**Literature.** None.

**Alternatives.** Plain memory writes.

**Standard practice.** An operation whose output is a nontrivial function of the inputs.

**Strongest reading.** Pulse-controlled two-state write and read.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** F-01
- **Basis:** paper: Fig. 5a
- **Would settle it:** A demonstrated function, such as a multiply-accumulate with error.
- **Summary:** No computation beyond storing the most recent bit is shown.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
