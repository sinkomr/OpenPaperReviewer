# Group C

### C-01: 6 dB phase-sensitive gain

**Check.** Fig. 2c reaches 42 dB against 35.7 dB PP peak total gain; theory gives 4×G [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2c; C-006
- **Summary:** Seen in the data and expected from coherent addition.

### C-02: About 6 dB SNR enhancement over PP

**Check.** 10.5 − 4.8 = 5.7 dB at 22 dB. This is with a phase-insensitive spectrum-analyzer detector; a phase-resolved PP readout of one quadrature would differ from PS by 3 dB, not 6 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** Fig. 3a shows 5.7 dB.

### C-03: Deamplification out of phase

**Check.** Total gain falls below the TWPA gain near 88° and 266°, and T_N diverges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Fig. 2c,d show it.

### C-04: No noise added at very low gain

**Claim (verbatim).** See registry C-04.

**Internal evidence.** Setting G = 1 and ΔSNR = 1 in Eq. 12 gives T_N = 0 for any device. The zero is built into the estimator, referenced to the unpumped JPA.

**Literature.** None.

**Alternatives.** Insertion loss of the unpumped JPA is inside the reference state and cannot appear.

**Standard practice.** P-6.

**Strongest reading.** Relative to the unpumped state, little noise is added at low gain.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 12, Fig. 3b
- **Would settle it:** Compare with a through line in place of the JPA.
- **Summary:** Eq. 12 gives zero identically at G = 1 and ΔSNR = 1.

### C-05: System noise keeps lowering with gain

**Check.** Fig. 3c falls up to 22 dB, then rises slightly (ΔSNR falls from 10.5 to 10.1 dB).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c
- **Summary:** PS values rise from 94 to 105 mK above 22 dB.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
