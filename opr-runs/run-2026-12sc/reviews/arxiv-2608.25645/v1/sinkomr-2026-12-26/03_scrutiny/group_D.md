# Group D

### D-01: PP system noise 351 mK

**Claim (verbatim).** See registry D-01.

**Internal evidence.** Figs. 2b and 3c show 0.35 K. 288 mK + 63 mK (γ/κ = 0.22 loss term) = 351 mK, plus a few mK chain.

**Literature.** Limit of one quantum total for PP [C-001, C-002].

**Alternatives.** A scale error of ±1 dB would move the value between about 280 and 440 mK; the lower end is at the limit.

**Standard practice.** P-3, P-4.

**Strongest reading.** Near-quantum-limited PP operation at about 0.35 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3c; C-001
- **Summary:** Consistent with the SQL plus loss noise; error bar understates calibration (B-02).

### D-02: PP added noise 200 mK

**Check.** 200 − 144 = 56 mK. (1/4 + 0.11) × 576 mK = 207 mK. The excess over the limit is not resolved from zero given ±54 mK and the calibration scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 6, Fig. 3b
- **Summary:** Matches Eq. 6 with the measured loss (207 mK); 56 mK excess is about one error bar.

### D-03: PS added noise 17 mK

**Claim (verbatim).** See registry D-03.

**Internal evidence.** Fig. 3b shows 0.01-0.04 K. 94 = 72 + 17 + 5 mK, with 72 mK the single-quadrature vacuum of p. 4. Eq. 10 with γ/κ = 0.22 predicts 0.055 quanta = 16 mK, so data and loss model agree.

**Literature.** Ref. 28, referred to the quadrature gain in the same way, reports 0.14 quanta added [C-005]; 17 mK is 0.06.

**Alternatives.** A ±1 dB scale error moves the value from about 0 to about 40 mK; the quoted ±12 mK does not include it (B-02).

**Standard practice.** P-3, P-19.

**Strongest reading.** As stated, for the amplified quadrature referred to coherent-tone gain.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 10-11, Fig. 3b, p. 8; C-005
- **Summary:** Agrees with the loss model (16 mK); single-quadrature quantity, with calibration uncertainty larger than quoted.

### D-04: PS system noise 94 mK

**Claim (verbatim).** See registry D-04.

**Internal evidence.** Fig. 3c shows 0.094 K at 22 dB. The amplifier-off system noise (about 1.05 K) divided by the SNR improvement of Fig. 3a (10.5 dB, 11.2) gives 94 mK, so the value needs no choice of quantum term. It lies below the 144 mK of Eq. 11 because only one quadrature is measured, whose vacuum is 72 mK (p. 4; line in Fig. 3c).

**Literature.** The single-quadrature convention is that of refs 8 and 28 [C-003, C-005] and ref. 27 [C-006].

**Alternatives.** Calibration scale (±1 dB: 74-118 mK). The pre-JPA noise is given inconsistently (B-10).

**Standard practice.** P-11, P-19.

**Strongest reading.** For a tone at ω_p/2 with optimum phase, noise per unit tone gain is 94 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 8, Figs. 3a, 3c; C-003; C-005
- **Summary:** Follows from the measured SNR improvement, under the single-quadrature convention of p. 4 and the literature.

### D-05: Below the 288 mK SQL

**Claim (verbatim).** See registry D-05.

**Internal evidence.** 94 mK is a factor 3.1 below 288 mK; Fig. 3c.

**Literature.** SQL for PP from [C-001, C-002].

**Alternatives.** A calibration error of about 4.9 dB would be needed.

**Standard practice.** P-11.

**Strongest reading.** As stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3c; C-001
- **Summary:** Below the phase-preserving SQL by a factor of about three.

### D-06: 0.71 versus 0.06 photons

**Claim (verbatim).** See registry D-06.

**Internal evidence.** 200 mK / 290 mK (ħω at 6.045 GHz) = 0.69 quanta (text says 0.71, within the ±54 mK); 17/288 = 0.059. Both are output noise divided by coherent-tone gain, minus the source vacuum of the measured quadratures: both quadratures in PP, one in PS.

**Literature.** Zhong: 0.14 in the same single-quadrature units [C-005].

**Alternatives.** A broadband noise-gain referencing would change both numbers, not only the PS one.

**Standard practice.** P-22.

**Strongest reading.** As stated: PS adds about ten times less than PP.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 6, 10, p. 8; C-005
- **Summary:** Both values refer noise to coherent-tone gain; arithmetic agrees within the errors.

### D-07: About 5 mK from later chain

**Check.** About 0.9 K / 160 (22 dB) = 6 mK; 0.75 K / 160 = 5 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 11, p. 8
- **Summary:** Friis arithmetic agrees.

## Group D summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-04
- Registry changes made in this phase: none
