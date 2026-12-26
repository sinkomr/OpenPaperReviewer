# Group C: Measured response and restarts

### C-01: Response vs model

**Claim (verbatim).** "The measured channel response follows the coefficient-table model within 0.15 dB down to −28 dB" (Abstract; Sec. 7.3; Fig. 6)

**Internal evidence.** Quoted flank values differ from the model by at most 0.13 dB; I recompute the model at 0.95/1.00/1.05/1.10 MHz as -1.91/-6.02/-14.11/-28.37 dB. Two channels, one level (-10 dBm), one session (P-6); responses are normalised per channel, so this is a shape test.

**Literature.** Not needed.

**Alternatives.** The opposite-sign flank residuals fit a ~225 Hz frequency offset between analyser and board, as stated.

**Standard practice.** Response sweep with a reference chain; adequate for a shape claim.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; paper: Sec. 7.3
- **Summary:** Listed values and Fig. 6 agree with an independently rebuilt model.

### C-02: Full gain in overlap

**Claim (verbatim).** "with both overlapping channels at full gain across their common band" (Abstract; Sec. 7.3; Fig. 6b)

**Internal evidence.** Fig. 6b shows both channels flat across 1193.15-1193.85 MHz. 'Full gain' is relative to each channel's own centre; absolute gains of the two chains differ by the 4.5 dB of the phase shifter. The property follows from the prototype width and does not test the frame alternation (A-08).

**Literature.** Oversampling by two for this purpose is established [C-003].

**Alternatives.** None plausible.

**Standard practice.** Met for one channel pair.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Summary:** Both channels sit within ~0.02 dB of their centre values over the shaded band.

### C-03: Restart repeatability

**Check.** 42.811 to 42.827 deg gives 0.016 deg. Restarts were about 15 s apart with no reload or power cycle; what the test says about the control rules is judged in A-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numbers are stated with their range; scope is restart without bitstream reload.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
