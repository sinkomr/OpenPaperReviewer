# Scrutiny, group B: Pulsed switching and amplification

### B-01: Heater pulse produces an output pulse

**Check.** Fig. 2b shows one heater pulse (≈3.2 µA) followed by one output pulse (peak ≈24.5 µA). Thermal switching by a heater is the established hTron mechanism [C-002, C-003]. The output starts ≈72 ns after the heater edge, after the heater pulse has ended; cable delays are not given, so timing cannot be interpreted (P-20), but the response itself is clear.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Output pulse follows the heater pulse, consistent with established hTron switching.

### B-02: Two pulses for a long input

**Check.** Fig. 2b right shows two output pulses about 72 ns apart for a ≈97 ns heater pulse; the two traces differ in noise, so they are separate events (P-14). The second starts after the heater pulse ends, which implies a delay in the chain that the paper does not report (P-20). The observation as worded holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two output pulses are plainly visible for the long input.

### B-03: Reflections explained by cable delay

**Claim (verbatim).** "The temporal spacing of these features is consistent with the propagation delay between the nanowire and the shunt resistor" (p. 4; Fig. 2b)

**Internal evidence.** The bumps recur roughly every 13 ns (read from Fig. 2b). No cable length, velocity or delay is stated, so the comparison cannot be checked.

**Literature.** Not applicable.

**Alternatives.** Reflections from the amplifier input, the scope or other mismatches would give similar structure.

**Standard practice.** State the line length and delay, or change the length and watch the spacing move (P-20).

**Strongest reading.** The features are probably circuit reflections (they repeat identically in all three pulses); their assignment to the nanowire-shunt path is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2b
- **Would settle it:** The cable length or delay, or a repeat with a different length.
- **Summary:** No delay or length is given to compare with the spacing.

### B-04: Bias stability

**Check.** A routine operating observation, reported without a record. Nothing shown conflicts with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Routine operating statement; no trace shown.

### B-05: Current gain of 18.4×

**Claim (verbatim).** "We experimentally demonstrate current gain up to 18.4×" (Abstract; p. 4)

**Internal evidence.** The number appears in the abstract and once in the text, which sends the reader to supplementary section 2. That section was not available. The traces shown give ≈25 µA of output for ≈3.2 µA of heater current, a ratio of about 8 (P-12). "Current gain" is not defined (peak output over heater amplitude, or otherwise), and neither heater-current determination nor uncertainty is given (P-3).

**Literature.** Nanocryotron gain is established in kind [C-002]; no source can confirm this value.

**Alternatives.** The ratio depends on the output bias (set by the user) and on the smallest heater pulse that still switches; reflections could also raise a peak.

**Standard practice.** Show the trace, define gain, give the heater current at threshold.

**Strongest reading.** The displayed data show a pulsed current ratio near 8. A larger value in the supplement cannot be judged.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: abstract; p. 4; Fig. 2b
- **Would settle it:** The supplementary trace with the definition of gain and the heater-current calibration.
- **Summary:** The evidence is only in an unavailable supplement; shown traces give about 8×.

### B-06: Usable for pulsed amplification

**Claim (verbatim).** "The architecture in this work can be harnessed for amplification" (Abstract)

**Internal evidence.** Fig. 2b shows an output current several times the input (≈25 µA against ≈3.2 µA), then read through a 58 dB amplifier.

**Literature.** Current gain from hTron switching is expected [C-002].

**Alternatives.** Feedthrough of the heater pulse is excluded by shape and delay.

**Standard practice.** An input-output transfer curve, noise and bandwidth would characterize an amplifier (P-10); they are absent. This is threshold (pulse) amplification: output amplitude is set by the bias, not proportional to input. A note, not a reason to lower the verdict.

**Strongest reading.** The device amplifies in the pulsed, threshold sense.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Shown pulses give current gain above one, in a threshold sense.

### B-07: Single-photon detection

**Check.** The evidence is only in supplementary material that was not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Supplementary section 3.
- **Summary:** Supplement not available.

### B-08: Simulated two-event response

**Check.** Fig. 2c middle shows two simulated switching events for the 20 ns pulse; it is a statement about the simulation, at biases (50 µA) above those measured in Fig. 3. Parameters and code are only in the unavailable supplement (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The plotted simulation shows what is stated.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
