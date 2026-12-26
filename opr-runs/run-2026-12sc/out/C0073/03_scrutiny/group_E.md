# Phase 3: Group E, Noise

### E-01: SNR improvement follows gain

**Check.** Read points (gain, ΔSNR) are (2.0,1.2), (3.2,2.7), (3.8,3.4), (5.0,4.7), (7.7,7.4), (17.0,16.4) dB; no points lie between 8 and 17 dB. The definition follows Khalifa and Salfi (C-006).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 4b; C-006
- **Summary:** The six points sit on or just below the line.

### E-02: NKIPA output noise below system noise

**Claim (verbatim).** "while the noise at the NKIPA input, including quantum fluctuations and any noise added by the NKIPA, remains well below the measured system noise at all gains reached here." (Sec. III C, p. 6)

**Internal evidence.** Undoing the 17 dB shift, the pump-off floor is about -108.5 dBm against about -108 dBm with pumps on (±1 dB). A rise of 0.6 dB means the added output noise is about 0.15 of the system noise, so referred to the input it is about 0.15/50 of it.

**Literature.** Not needed.

**Alternatives.** Gain compression by noise would not change this conclusion.

**Standard practice.** This bounds noise relative to an uncalibrated system noise, not in quanta (P-10), and the paper says so.

**Strongest reading.** The claim as written; it gives no figure in quanta.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The floor rises only about 0.5 dB at 17 dB gain.

### E-03: Unused port adds noise

**Check.** Eq. (B32) follows from Eqs. (B25)-(B31) and contains the second-port terms named.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (B32)
- **Summary:** Follows from the input-output relation, rederived here.

### E-04: Single-sided coupling remedy

**Check.** A one-port (reflection) geometry removes the second port by construction; other loss noise remains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III C
- **Summary:** A one-port resonator has no second feedline port.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
