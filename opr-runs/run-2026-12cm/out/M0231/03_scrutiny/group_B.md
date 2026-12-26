# Group B: History dependence and memory experiments

### B-01: Paired-pulse ratio depends on delay and length

**Check.** Fig. 2C shows the ratio crossing 1, from about 1.09 (short pulses, 1 µs delay) to 0.94 (long pulses), tending to 1 near 10⁴ µs delay. The steps near 50 µs delay in the shortest-pulse curves are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** Fig. 2C shows ratios from about 0.94 to 1.09 varying with both parameters.

### B-02: Direction of the delay dependence in Fig. 2B

**Claim (verbatim).** "The response varies with the delay, lying above the reference at short delays and falling below it at long delays." (Fig. 2 caption, p. 7)

**Internal evidence.** In Fig. 2B the colour bar is labelled "Pulse delay (µs)". The highest curve (peak about 1.09) is yellow, 10⁴ µs; the lowest is purple, about 1 µs. So the response is higher at long delays. Fig. 2C, for long pulses, also rises with delay towards 1.

**Literature.** None needed.

**Alternatives.** The colour bar could be mislabelled or inverted; either the caption or the panel is wrong. The pulse length used for panel B is not stated.

**Standard practice.** P-5.

**Strongest reading.** Fig. 2B shows that the second-pulse transient depends on delay.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B colour bar; Fig. 2C
- **Would settle it:** Correct the caption or the colour bar and state the pulse length of panel B.
- **Summary:** The colour bar of Fig. 2B shows the opposite order.

### B-03: Cause of the facilitation-depression crossover

**Claim (verbatim).** "the crossover reflects the competition between the fast, carrier-mediated processes that raise the PL and the slower trap- and ion-mediated processes that suppress it" (§2.2, p. 6)

**Internal evidence.** The crossover is in Fig. 2C. Nothing identifies carrier, trap or ion contributions: no temperature, intensity or spectral dependence.

**Literature.** Perovskite PL history effects from long-lived trapped charge are established [C-006]; that does not assign the signs here.

**Alternatives.** Heating of the LED or film, and the instrument term of Fig. S5, also give delay-dependent ratios; the latter is far smaller than the effect.

**Standard practice.** P-6.

**Strongest reading.** The sign of the response depends on competing processes with different time dependence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2
- **Would settle it:** Intensity and temperature dependence of the crossover delay.
- **Summary:** No measurement separates the named processes.

### B-04: Transient memory of 3.5 bits from 10 Hz to 1 MHz

**Claim (verbatim).** "The system offers 3.5 bits of transient memory from 10 Hz to 1 MHz" (Abstract; §2.2, Fig. 2F)

**Internal evidence.** Fig. 2F gives memory depth at 11 bit rates: about 3.4 (10⁶ bit/s) to 4.75 (10⁵ bit/s), reading ±0.03. So "about 3.5 bits or more" holds; the 1 MHz point is 3.42. The metric is Σk max(0, 2·acck − 1) from 5-fold 3-NN. With words of at most 5 bits it is capped at 5, so the upper points are near the cap. The main text says depth "remains consistent"; it varies by 1.3 bits, with dips at ~3×10³ and 10⁶ bit/s. Fig. 2G clusters are well separated up to 3-4 bits.

**Literature.** Five-bit pulse-sequence discrimination by perovskite PL has been reported at a 1.5 µs sequence length [C-007].

**Alternatives.** Instrument history (LED, amplifier) could carry some bits. The mirror control of Fig. S5 was not run on this task; its ~0.7% term is smaller than the ~9% spread of read transients in Fig. 2E, so it is unlikely to explain the first bits, but it is not excluded for the deepest ones.

**Standard practice.** One film, one run per rate, no uncertainty (P-2, P-3). A mirror run of the same protocol would be the natural control; here it is a recommended addition.

**Strongest reading.** At least about 3.4 bits of recent binary history can be decoded from the read transient at each tested rate, on the film measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; §4.4
- **Summary:** All 11 bit rates give about 3.4 to 4.75 bits.

### B-05: Separable state space

**Check.** Fig. 2G shows fully distinct clusters for 1-3 bits and mostly distinct ones for 4-5 bits at 100 kbit/s. The claim is about two chosen features and holds for short words; some 5-bit neighbours nearly touch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2G
- **Summary:** Short sequences form distinct clusters; 5-bit clusters crowd.

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
