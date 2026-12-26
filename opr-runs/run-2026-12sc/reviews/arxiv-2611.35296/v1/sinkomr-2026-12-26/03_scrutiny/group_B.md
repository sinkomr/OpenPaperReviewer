# Group B: Measurement and mapping method

### B-01: Sweep differencing

**Claim (verbatim).** "The frequency grid and per-point integration time are identical across all states, ensuring that inter-sweep differences reflect optical loading rather than instrumental drift." (Sec. 4.2, p. 8)

**Internal evidence.** Fig. 7 shows a clear shift of one resonance with one LED on. Only one baseline per cycle is described.

**Literature.** None.

**Alternatives.** Slow temperature or readout drift over a long serial sequence would also shift resonances, though it would not single out one LED.

**Standard practice.** An off-off null distribution sets the detection threshold (P-3).

**Strongest reading.** Differences are taken on the same grid, and local shifts identify strongly coupled LEDs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; paper: Fig. 7
- **Would settle it:** Repeated LEDs-off sweeps interleaved with the LED sequence, giving the off-off scatter.
- **Summary:** An identical grid removes sampling differences, not drift in time.

### B-02: Linewidth oversampling

**Check.** Fig. 7 (network 1, 632 MHz) shows several samples across a dip about 0.012 MHz wide. The frequency step is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 shows many samples across one resonance.

### B-03: LED-induced separation of overlapped resonators

**Claim (verbatim).** "Resonators that appear completely overlapped in the baseline zoff (f ) sweep, often appearing as a single or distorted dip, are identified when the corresponding LED stimulates a frequency shift." (Sec. 4.4, p. 9)

**Internal evidence.** Fig. 6 shows close pairs and Fig. 7 one isolated resonance; neither shows a blended dip being separated.

**Literature.** Stimulus-based separation is physically reasonable.

**Alternatives.** A single distorted dip may be a bifurcated or two-level-system affected resonance rather than two resonators.

**Standard practice.** Show the example and its frequency.

**Strongest reading.** An LED shifting one member of a blended pair can separate it, in principle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.4
- **Would settle it:** One baseline and two LED-on traces for an overlapped pair, and the number of such pairs.
- **Summary:** No example or count of overlapped pairs that were separated is shown.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
