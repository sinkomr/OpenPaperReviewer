# Group E

### E-01: TWPA needed for the low system noise

**Claim (verbatim).** See registry E-01.

**Internal evidence.** Without the TWPA, 10 K / G_JPA is about 63 mK at 22 dB and about 13 mK at 29 dB (Friis, same referencing).

**Literature.** None.

**Alternatives.** Higher JPA gain could also suppress the HEMT noise, if saturation allows; ΔSNR falls above 22 dB.

**Standard practice.** P-6, P-13.

**Strongest reading.** At the gain used, the TWPA lowers the chain contribution from tens of mK to about 5 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 11, Fig. 3a
- **Would settle it:** Measure PS noise with the TWPA off.
- **Summary:** True at the 22 dB operating gain; no run without the TWPA is shown.

### E-02: Nearly noiseless operation

**Claim (verbatim).** See registry E-02.

**Internal evidence.** Added noise 17 mK (0.06 quanta), matching the 16 mK Eq. 10 gives for γ/κ = 0.22.

**Literature.** Below the 0.14 of [C-005], same units.

**Alternatives.** With a ±1 dB scale error it ranges from about 0 to about 0.14 quanta.

**Standard practice.** P-4.

**Strongest reading.** A low-noise phase-sensitive amplifier for one quadrature, still below the PP minimum of added noise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Eq. 10; C-005
- **Summary:** Added noise about 0.06 quanta nominally, well under the PP minimum of 0.5.

### E-03: Direct probing without noise subtraction

**Claim (verbatim).** See registry E-03.

**Internal evidence.** p. 4 states that only one quadrature benefits, but the abstract and conclusion do not. No quantum device or signal state other than a coherent tone is measured. The amplified quadrature still carries vacuum plus about 0.06 quanta; the other quadrature is lost; a JPA gain band of about 1 MHz applies.

**Literature.** Ref. 29 cited for tomography was not opened.

**Alternatives.** Noise deconvolution is still needed for state reconstruction.

**Standard practice.** P-13.

**Strongest reading.** The cascade gives low-noise single-quadrature readout of a phase-known signal at ω_p/2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, pp. 4, 8-9
- **Would settle it:** Demonstrate a measurement of a known non-trivial state without subtraction.
- **Summary:** Only one quadrature at ω_p/2 with known phase; vacuum noise remains; no device was probed.

### E-04: Yurke value

**Check.** 0.28 K / (h × 19.4 GHz / k = 0.93 K) = 0.30 [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** Abstract gives 0.28 K, about 0.30 quanta.

### E-05: Zhong value

**Check.** No 0.12 appears in the published text; the amplified-quadrature added noise is 0.14 ± 0.01 [C-005].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Say where 0.12 comes from or use 0.14.
- **Summary:** The published paper gives 0.14 ± 0.01, not 0.12.

### E-06: Parker value

**Claim (verbatim).** See registry E-06.

**Internal evidence.** Stated without derivation.

**Literature.** Preprint: fitted 0.31(5) at infinite gain against 0.25, with chain noise n_sys/G separated; the measured 0.32(3) at 35 dB (0.07 above) still contains n_sys/G ≈ 0.03, so the paper's wording fits that point only with coarse rounding [C-003].

**Alternatives.** The published version may differ; it was not opened.

**Standard practice.** P-22.

**Strongest reading.** Parker reports noise close to the single-quadrature limit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Check the published version of Ref. 8.
- **Summary:** The preprint gives about 0.06-0.07 above the limit; its fitted 0.06 excludes chain noise.

### E-07: 5.4-6.1 GHz tunability

**Check.** All figures are near 6.045 GHz.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2-3
- **Would settle it:** Show gain and noise against flux bias.
- **Summary:** No flux-tuning or noise data away from 6.045 GHz.

### E-08: TWPA near-quantum-limited

**Check.** 700/144 = 4.9 (about 3.5 using the Fig. 2a-based 500 mK); system noise 900 mK against 288 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 9
- **Summary:** Its 700 mK added noise is about five times the 144 mK minimum.

### E-09: JPA essential for going below SQL

**Check.** TWPA alone about 0.9 K; PP cascade 351 mK; only PS goes below.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** TWPA alone and the PP cascade are above 288 mK.

### E-10: Squeezed input allows sub-limit measurement

**Check.** Ref. 13 reports direct vacuum squeezing with a JPA [C-007]; the cited refs 2, 23, 30 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** Established; squeezing with JPAs is reported in an opened source.

### E-11: Benefit to communication protocols

**Check.** A protocol-level key-rate or error estimate would make it testable.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion
- **Would settle it:** A quantitative estimate for one protocol.
- **Summary:** An outlook without a test; too vague to check.

### E-12: Short TWPA sections can do degenerate 3WM

**Check.** Ref. 35 is unavailable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Ref. 35
- **Would settle it:** Release Ref. 35.
- **Summary:** The only support is a manuscript listed as to be submitted.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
