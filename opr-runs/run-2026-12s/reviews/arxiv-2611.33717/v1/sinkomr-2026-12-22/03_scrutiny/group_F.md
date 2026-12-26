# Group F

### F-01: Electrical writing after Nb

**Claim (verbatim).** "positive and negative current pulses with a duration of 2 ms switch the device reproducibly between two stable Hall-resistance states, confirming reliable all-electrical writing" (p. 15, Fig. 5b)

**Internal evidence.** Fig. 5b shows two reproducible zero-field states at R_xy ≈ ±12 mΩ, but the field loop in the inset reaches ≈ ±30 mΩ: the pulses reverse only about 40 % of the saturated signal. The text does not say this. One sweep loop is shown; pulse reproducibility is shown by the four cycles of Fig. 5e.

**Literature.** Partial switching of this material is reported, with switching ratios below 60 % [C-002].

**Alternatives.** Multidomain states may give a smaller and history-dependent stray field.

**Standard practice.** The switched fraction should be stated (P-12).

**Strongest reading.** Current pulses toggle the device between two partial magnetization states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b and inset; C-002
- **Would settle it:** Quote the switched fraction and show many pulse cycles or MOKE images.
- **Summary:** Two states are written, but each is only about 40 % of saturation.

### F-02: States retained on cooling

**Check.** Fig. 5c,e: the polarity after cooling follows the pulse sign in each of eight writes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Polarity tracks the written state after cooling.

### F-03: Proof-of-concept readout

**Check.** Fig. 5c-f: 11 mA lies between Ic+(-M) ≈ 10.8 and Ic+(+M) ≈ 12.0 mA and the outputs differ accordingly. The margin on the low side is about 0.2 mA (2 %). Writing is at 300 K, as the paper states. Earlier SOT-written superconducting-diode memory is reported [C-004] and cited.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Binary readout of current-written states is demonstrated.

### F-04: Read current below write threshold

**Check.** Read 11 mA, switching near 55 mA (Fig. 5b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Evident from Fig. 5b,d.

### F-05: On/off ratio and stability

**Claim (verbatim).** "the output resistances of the two magnetic states form two well-separated distributions, with an on/off ratio of 106 . These results confirm the stability and repeatability" (p. 17, Fig. 5f)

**Internal evidence.** Fig. 5f has eight points (four per state), at 1 or about 1.3×10⁶; a distribution is not shown. The low state is zero resistance within noise, so the ratio is set by the unstated noise floor. Read margin is about 0.2 mA while Ic differs between cycles and devices by more (Figs. 2, 5e).

**Literature.** Not needed.

**Alternatives.** An 11 mA read could switch by fluctuation near Ic+(-M) or +M; no error rate is measured.

**Standard practice.** Definition of the ratio, noise floor and many-cycle error rate would be expected (P-2, P-7).

**Strongest reading.** Over four write-read pairs the two states gave distinct outputs; the ratio is a noise-limited lower bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5c,d,f
- **Would settle it:** Switching-current histograms and a bit-error test over many cycles.
- **Summary:** Four cycles with an instrument-limited ratio do not establish distributions or reliability.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
