# Group D: phase flips, control and readout

### D-01: phase flips consistent with loss at seconds-long TX

**Claim (verbatim).** "Phase-flip rates remain consistent with intrinsic photon loss at operating points with seconds-long bit-flip times." (Abstract)

**Internal evidence.** At n̄ = 24.2 (TX = 3.55 s), TZ = 113 ± 24 ns against 123 ns from Eq. (5) and 169 ns from T1/2n̄ (T1 = 8.2 µs). At n̄ = 22.4 (TX ≈ 0.5–0.6 s), 208 ± 40 ns against 133–183 ns. No TZ is measured at longer TX, and the paper says why.

**Alternatives.** An extra cooling-induced phase-flip rate would shorten TZ; none is seen beyond the scatter.

**Standard practice.** T1 at each point (P-20).

**Strongest reading.** As written, resting chiefly on one seconds-long point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** No excess phase-flip rate at the one point beyond a second.

### D-02: linear dependence on photon number

**Claim (verbatim).** "At the same time, the phase-flip rate retains its expected linear dependence on photon number." (p.2)

**Internal evidence.** 1/TZ from Fig. 4b divided by n̄ ranges from 0.19 to 0.42 µs⁻¹. From n̄ = 7.4 to 16.3 the rate barely changes (2.65 to 3.09 µs⁻¹). A weighted fit of 1/TZ = a n̄ gives χ² = 34 for 8 degrees of freedom; adding an offset gives 18 for 7. Points were taken at different biases with T1 from 3.4 to 9.9 µs.

**Alternatives.** The departures may be T1 variation between biases.

**Strongest reading.** The rate generally rises with n̄, compatible with linearity within a factor of about 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** TZ against n̄ normalised by the T1 measured at each point.
- **Summary:** Scatter does not test linearity.

### D-03: TZ consistent with T1/2n̄ with T1 about 8 µs

**Claim (verbatim).** "the phase-flip time decreases with photon number, remaining consistent with the single-photon-loss limit [5, 36] TZ ≈ T1 /(2n̄), with T1 ≈ 8 µs" (p.5)

**Internal evidence.** At n̄ = 16.3, TZ = 324 ± 20 ns, while T1/2n̄ with 8.2 µs is 252 ns; T1 ≥ 10.6 µs would be needed, above the highest per-flux mean (9.9 µs, Table S1). At 13.5, 353 ± 38 against 304 ns. At 17.2, 140 ± 31 against 238 ns. The band uses one averaged T1 = 8.2 ± 1.6 µs. The Methods call the dashed line a lower limit on the loss-limited TZ because nth is an upper bound; with nth = 0 the limit is still only 252 ns at n̄ = 16.3, so this does not cover that point.

**Alternatives.** Per-bias T1 differences, or a fit bias in the gate-at-G protocol.

**Standard practice.** Per-point T1 (P-20); a value longer than the loss limit needs explanation (P-13).

**Strongest reading.** TZ is of order T1/2n̄, within a factor of about 1.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Table S1; Eq. (5)
- **Would settle it:** T1 listed for each Fig. 4b bias and the limit computed point by point.
- **Summary:** Agreement holds within a factor of about 1.7; some points exceed the limit.

### D-04: noise bias 3×10⁷

**Check.** 3.55/113×10⁻⁹ = 3.1×10⁷; errors give about ±22 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic agrees.

### D-05: 8 ns Z(π)

**Check.** 1/(2×62.64 MHz) = 7.98 ns and 208/8 = 26. The Rabi signal amplitude is only about 0.07 in ⟨Y⟩ with a 94 ns decay; no gate fidelity is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Numbers follow from the fitted Rabi frequency.

### D-06: Z gates without degrading bit-flip protection

**Claim (verbatim).** "We further demonstrate fast Z gates without measurable degradation of bit-flip protection" (Abstract)

**Internal evidence.** Interleaved idle and driven decays give 0.64 ± 0.03 and 0.65 ± 0.04 s (Fig. 5b). The test is at one point with TX near 0.6 s, not at the minutes-long points, and uses a continuous drive; gate error is not benchmarked.

**Alternatives.** A drive-induced rate much smaller than 1.5 s⁻¹ would be invisible here yet dominate at 450 s.

**Standard practice.** Gate benchmarking would be needed for a fidelity claim, which is not made.

**Strongest reading.** As written, at the tested point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** Shown at a 0.6 s point only.

### D-07: readout bit-flip probability below 1e-6

**Check.** Interval sweep fit gives (5.2 ± 0.3)×10⁻⁷, inflated to ±1 for excess scatter (deviance 25.5 for 5 degrees of freedom); per-interval values 3.8–6.9×10⁻⁷ all lie below 10⁻⁶. At D = 4 µs the implied TX ≈ D/2p ≈ 4 s matches Fig. 5d.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All estimates are below the bound.

### D-08: assignment infidelity

**Claim (verbatim).** "With a 4 µs pulse, we achieve an assignment infidelity of (5.1 ± 0.5) × 10−7" (p.5–6)

**Internal evidence.** Heralded consecutive readouts; 2.4 % of readouts are not used as heralds. About 2.3×10⁸×0.976×5.1×10⁻⁷ ≈ 110 errors, giving ±10 %, consistent. The value equals the flip probability, so it is essentially a flip-limited repeatability.

**Alternatives.** Errors common to herald and readout are invisible to this measure.

**Strongest reading.** A heralded repeatability error of 5×10⁻⁷, as the Methods define it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods; Fig. S6
- **Summary:** Definition is stated and the count is consistent.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
