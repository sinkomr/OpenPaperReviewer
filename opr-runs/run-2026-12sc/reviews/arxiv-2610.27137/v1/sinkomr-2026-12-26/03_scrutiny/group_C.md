# Scrutiny, group C: Noise injection and photon numbers

### C-01: Noise source linearity

**Check.** Fig. 8d shows the linear relation at the mixer output. It does not calibrate the power at the switch or the intracavity photons.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8d
- **Summary:** Fig. 8d shows band power tracking LO power from -35 to +10 dBm.

### C-02: Noise as a thermal proxy

**Check.** Yan et al. [C-007] and Wang et al. [C-002] inject engineered noise much broader than the resonator. The spectrum in Fig. 8c is peaked rather than flat, but flat on the 0.11 MHz scale. No independent photon calibration, such as the Stark shift used by Yan et al., is reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-002
- **Summary:** Broadband noise filtered by a narrow resonator is the usual way to mimic thermal photons.

### C-03: Detuning sweep shape

**Check.** Fig. 3a is roughly symmetric with a cut-off near ±50 MHz. It has no points between about -10 and +8 MHz, which the paper does not explain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The data are roughly symmetric and fall off beyond 50 MHz.

### C-04: Photon number from dephasing rate

**Claim (verbatim).** "For every measured dephasing rate, we compute the resonator photon number" (p. 4, Eq. (1))

**Internal evidence.** (κ² + χ²)/(κχ²) with 0.11 and 0.240 is 11.0. Fig. 3b places n = 1 at Tφ ≈ 11 µs, and App. E turns 1.6e-3 per µs into 1.7e-2 photons, which is 11.0 × 1.6e-3. So 0.11 and 0.240 MHz were entered as rates. Fig. 4 shows they are ordinary frequencies (linewidth and line shift on a frequency axis), so the angular rates are 2π times larger and the linear photon number 2π times smaller: 2.8e-3, not 1.7e-2, for the floor. Also, at n = 1 (true) the linear formula overstates Γφ by a factor 1.35, at 10 by 2.9 (my calculation from the full expression).

**Literature.** Wang et al. [C-002] give Γ = nκχ²/(κ² + χ²) only for n ≪ 1. Clerk and Utami [C-003] and Yan et al. [C-007] give the full expression, which grows as the square root of n at high n.

**Alternatives.** Reading κ and χ as angular rates would need a linewidth of 18 kHz, which Fig. 4 excludes.

**Standard practice.** P-14: angular rates and the full expression above n of about 0.1.

**Strongest reading.** Γφ itself is measured. Below a reported n of about 1 the true linear photon number is the reported one divided by 2π. Above that the conversion is not valid. Ratios of small photon numbers are unaffected by the 2π. Converting both datasets with angular rates and the full expression moves the average over -10 to 0 dBm from about 33 dB to about 40 dB (33 to 47 dB; my calculation from values read off Fig. 3b, assuming the static points are thermal). So the correction changes the figure set against the on/off ratio.

**Reply from the paper.** The conclusions are worded in dephasing ("more than 30 dB"), which does not use Eq. (1), and App. E only needs a noise floor. That keeps the headline; it does not rescue the photon numbers of Fig. 3, the floor or the 32 dB average.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3b; C-002; C-003; C-007
- **Would settle it:** Recompute Fig. 3 with κ = 2π × 0.11 MHz and χ = 2π × 0.240 MHz and the full thermal expression, or plot Γφ directly.
- **Summary:** The printed numbers follow only if κ and χ enter without 2π, and the linear formula is used far outside n ≪ 1.

### C-05: Highest photon number reached

**Check.** The linear formula with angular rates would give about 25, while the full thermal expression would need several hundred to give the same Γφ. Neither is checked by an independent calibration, so the number is not established. No conclusion rests on its value.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3b; C-003
- **Would settle it:** An independent photon calibration (AC Stark shift).
- **Summary:** The figure of about 200 comes from the invalid conversion; the true value is not determined.

### C-06: Linear rise in static operation

**Claim (verbatim).** "With the switch transmitting during free evolution, n̄th rises linearly with injected power, when above the detection threshold" (p. 4, Fig. 3b)

**Internal evidence.** Read from Fig. 3b, the converted static values rise from 0.06 at -35 dBm to 145 at 0 dBm, a log-log slope of about 0.9, with a step where the method changes from echo to Ramsey (5.5 at -17 dBm, 9.5 at -16 dBm) and a plateau to -13 dBm. So Γφ is roughly proportional to power up to 13 per µs.

**Literature.** For thermal photons the dephasing rate turns over to a square-root dependence once n is of order one [C-003], [C-007]. A linear Γφ to these rates is therefore not what the stated model predicts.

**Alternatives.** The high-power rates may be misfitted (delays of at least 10 µs against decay times below 0.1 µs), or another mechanism, such as direct qubit excitation or heating, may add to them; nothing in the paper separates these.

**Standard practice.** P-15: the injected noise should be shown to behave as thermal noise over the range used.

**Reply from the paper.** The suppression in the abstract and conclusion is stated in dephasing, above 30 dB, and equal rates in Fig. 3b are reached at static powers of -31 dBm and below, where the conversion is near linear. Those conclusions do not rest on the high-power static points; the 32 dB average does, and that is rated under D-03.

**Strongest reading.** The measured dephasing rate grows roughly in proportion to injected power. The photon number is shown to do so only in the low-power region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003; C-007
- **Would settle it:** Raw decay traces at the highest powers, readout-free checks of qubit population during injection, and a comparison of Γφ with the full thermal expression.
- **Summary:** Γφ rises roughly linearly, but that is not a linear rise of photon number, and thermal noise should not give it at high power.

### C-07: Echo and Ramsey equivalent

**Claim (verbatim).** "We verify that doing so does not meaningfully change the measured decoherence rates by performing both experiments at relatively low injected noise photon levels" (App. E, p. 9)

**Internal evidence.** Fig. 9 read values (Ramsey/echo, µs): -16 dBm 1.5/2.2, -12 dBm 1.0/1.5, -9 dBm 0.57/0.98, -5 dBm 0.19/0.37. Echo is longer in most pairs. Fig. 3b also uses echo points (circles) where Tφ is well below 10 µs, although the text says Ramsey replaces echo there.

**Literature.** None needed.

**Alternatives.** A real echo effect or short-time fit error could cause the offset.

**Standard practice.** P-7: a factor of 1.5 to 2 is about 2 to 3 dB.

**Strongest reading.** The two methods agree to within a factor of about two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9; Fig. 3b
- **Would settle it:** Ramsey and echo over the whole static range with traces shown.
- **Summary:** The two differ by up to about a factor of two in Fig. 9.

### C-08: Minimum resolvable dephasing rate

**Check.** 32/138² = 1.68e-3 per µs. It uses only the T1 spread; the T2E spread gives a similar size, so the order of magnitude holds. The unit should be read as a rate per µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. E
- **Summary:** 32/138² per µs recomputes to 1.7e-3.

### C-09: Photon and temperature floor

**Check.** n = 11.0 µs × Γφ/(2π) = 2.8e-3. The corresponding temperature at 7.17 GHz is 58 mK instead of 84 mK. The error makes the floor look worse than it is, so no null result is endangered.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E; C-002
- **Would settle it:** Recompute with angular rates.
- **Summary:** With angular rates the floor is 2.8e-3 photons (about 58 mK), not 1.7e-2 (84 mK).

### C-10: Leak-through onset

**Claim (verbatim).** "n̄th remains below the detection floor until Pd ≈ −10dBm, at which point photons leaking through the switch become detectable." (p. 4, Fig. 3b)

**Internal evidence.** Read pulsed values from -10 to -5 dBm: 0.014, 0.026, 0.017, 0.018, 0.039, 0.017, against a floor of 0.017 and with large error bars. From -4 dBm upward they lie above it.

**Literature.** None needed.

**Alternatives.** Noise scatter explains the two higher points.

**Standard practice.** P-13: a threshold should be set where points exceed the floor by their errors.

**Strongest reading.** Leakage is consistently detected from about -4 dBm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** More averaging between -10 and -4 dBm.
- **Summary:** Points from -10 to -5 dBm scatter about the floor; consistent detection starts near -4 dBm.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-10
- Registry changes made in this phase: none
