# Phase 3: Group D, Gain ripple

### D-01: Reflection series in the balanced amplifier

**Check.** Eqs. 27-34 were followed through and are correct given the same ρ and g in both arms and ideal hybrids, which are reflectionless in the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 26-34
- **Summary:** The series and its sum-port and difference-port forms follow, for equal round-trip coefficients.

### D-02: Small imbalance suppresses ripple

**Claim (verbatim).** "even small imbalances in the relative phase of the two arms, 𝛿, would result in suppression of the gain ripple" (Sec. 4.2)

**Internal evidence.** For n = 1, Eq. 33 is R₁ = cos(3δ/2)/cos(δ/2) = 2 cos δ − 1 ≈ 1 − δ². Values: δ = 5°: 0.99; 10°: 0.97; 20°: 0.88; 23°: 0.84; 35°: 0.64. Sec. 3.3 bounds δ below 35°, and Fig. 3 implies ≤23° in band. Appreciable cancellation needs δ near 60°, where R₁ = 0 and single-pass gain has fallen by cos²30° (1.2 dB).

**Alternatives.** Higher-order terms decorrelate faster but carry higher powers of ρ.

**Strongest reading.** Arm phase imbalance reduces the first ripple term slightly for small δ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 33
- **Would settle it:** Plot Eq. 33 against the measured δ and compare with the measured ripple.
- **Summary:** Suppression exists but is second order in delta: at most 16% of the first round-trip amplitude at 23 degrees.

### D-03: Observed ripple reduction

**Check.** Digitised peak-to-peak (3rd-97th percentile, 0.2 GHz bins from 2.4 to 3.0 GHz): balanced 3.4, 3.2, 4.2 dB; single devices 4.2-6.1 dB. Cabling and bias differ between the two set-ups (Sec. 3.3), so this compares set-ups, not only architecture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4
- **Summary:** Balanced ripple in 2.4-3.0 GHz is about 3-4 dB peak-to-peak against 4-6 dB for the single devices.

### D-04: Ripple reduction explained by imbalance

**Claim (verbatim).** "This explains the results of Figure 4 ... This occurs primarily in the frequency range at which the imbalance of the two TWPAs starts to increase, as shown in Figure 3." (Sec. 4.2)

**Internal evidence.** Eq. 33 gives a first round-trip factor of 0.94-0.88 for the δ of about 14-20° that Fig. 3 allows over 2.4-3.0 GHz, and 0.84 at 23°. Digitised ripple there falls from about 5.4 dB (mean of the single devices) to 3.6 dB, roughly a third. Ripple is also lower at 2.0-2.2 GHz (2.9 against 5.0-5.4 dB), where the imbalance is smallest.

**Reply from the paper.** The claim is limited to 2.4-3 GHz, so the 7.3 dB balanced ripple at 3.0-3.2 GHz lies outside it, and the stated bound of 35° would allow a factor of 0.64. Fig. 3 itself, however, implies no more than about 23° in band.

**Alternatives.** The two devices have different standing-wave ripple (Sec. 3.1), which partly averages out on recombination whatever δ is. Cables, reflections, pump and DC bias also differ from the single-device runs. None is excluded.

**Standard practice.** Compare at matched gain and wiring, or show the reflection coefficients (P-14).

**Strongest reading.** Ripple is lower in part of the band; its cause is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 33; paper: Figs. 3, 4
- **Would settle it:** Measure ripple in the balanced set-up with the two arms deliberately phase-matched and mismatched by DC trim.
- **Summary:** The predicted suppression for the delta present is too small to explain the reduction, which also appears where the imbalance is lowest.

### D-05: Imbalance trade-off

**Claim (verbatim).** "there is a possible trade-off between optimising for very high levels of idler rejection or, alternatively, leaving small imbalances and benefiting from the slightly reduced gain ripple" (Sec. 4.2; Sec. 5)

**Internal evidence.** At δ = 10° the ripple term falls 3% while leakage is tan²5° = -21 dB; at 23°, 16% for -14 dB. The paper words this as "possible" and "slightly".

**Alternatives.** Quadrature-hybrid balancing cancels reflections directly, as ref [31] discusses [C-006].

**Strongest reading.** A trade-off exists but is unfavourable for small δ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 25, 33
- **Would settle it:** Quantify ripple reduction against rejection for the measured device.
- **Summary:** The trade exists in the model, but small imbalances buy very little ripple reduction for a first-order cost in leakage power.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
