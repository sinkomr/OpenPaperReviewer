# Group B

### B-01: dot works after processing

**Check.** Fig. 1e,f show diamond features with a gate period of roughly 70-80 mV, consistent with Fig. 6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Diamonds are visible in both dc and lock-in maps.

### B-02: electron temperature and lever arm

**Check.** Recomputed: C_G/C_Sigma = 2.3/25.7 = 8.9 %; e^2/C_Sigma = 6.2 meV; e/C_G = 70 mV, matching the 73 mV peak spacing read from Fig. 6b within C_G's uncertainty. At V_SD = 0.5 mV the bias window adds about 1 % to the thermal width (rms widths in quadrature: pi kT/sqrt3 = 0.97 meV at 6.2 K, 0.5/sqrt12 = 0.14 meV), so P-12 is met; lifetime broadening is not discussed. The 20 % error on T is the lever-arm error. Both values hold for the gate range of Fig. 6 only (see C-03, D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values are self-consistent and carry uncertainties.

### B-03: dc-slope sensitivity

**Claim (verbatim).** "we find δV = 4.5 × 10−6 V Hz and" (p. 3)

**Internal evidence.** The value is noise density at 1.25 kHz divided by the dc slope. Neither the noise value nor the slope is printed. The paper then says the response at 1.25 kHz is about 6.7 times smaller (30/4.5) and attributes this to an RC low-pass. If so, the dc slope is not the gain at the frequency where the noise was measured. The figure is right as an achieved sensitivity only at frequencies well below the roll-off, using the noise there, which is not reported.

**Literature.** Ref. 22 (C-001) defines sensitivity from a signal and noise measured in the same configuration (sideband method).

**Alternatives.** If the noise at 1.25 kHz comes from the dot (charge noise, shot noise) it is filtered like the signal, and dividing by the unfiltered gain understates the noise-equivalent voltage. If it is added after the filter (amplifier), 30 uV/rtHz is the real figure at 1.25 kHz. In neither case is 4.5 uV/rtHz shown to be achieved at 1.25 kHz. Below the roll-off, 1/f noise is normally larger.

**Standard practice.** P-13: signal and noise at the same frequency and in the same configuration. No uncertainty (P-2). Noise recorded at 1.5 T (p. 8).

**Authors' reply from the paper.** p. 3 calls the figure a "dc-slope-derived limit", reports the measured 30 µV/√Hz beside it and names the likely cause of the difference; App. III repeats this. Neither the Abstract nor the Conclusions quote either number. The caveat is therefore stated by the paper, and no conclusion rests on 4.5 µV/√Hz.

**Strongest reading.** A projection of what the dot could give if the output roll-off were removed and the noise stayed at its 1.25 kHz value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 and App. III; C-001
- **Would settle it:** A noise spectrum and lock-in gain against frequency in one configuration.
- **Summary:** Gain and noise are not taken under matching conditions.

### B-04: lock-in sensitivity

**Check.** Recomputed: 30e-6 V/rtHz x 2.3 aF / e = 4.3e-4 e/rtHz, consistent. Gain and noise are both at 1.25 kHz. No uncertainty; on the charge figure C_G alone gives about 9 % (the voltage figure, noise divided by gain, does not depend on C_G). Noise was taken at 1.5 T with laser and actuator off; the field during imaging is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Internally consistent measured figure for the stated conditions.

### B-05: RC roll-off as cause

**Check.** A single-pole filter giving 1/6.7 at 1.25 kHz has a corner near 1.25 kHz/sqrt(6.7^2-1) = 190 Hz; with 1.5 MOhm that needs C = 0.56 nF, plausible for cryostat wiring. The paper says "likely". No frequency sweep is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A hedged explanation with a plausible magnitude.

## Group B summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
