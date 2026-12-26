# Phase 3: Group B, Cyclic detection

### B-01: cyclic efficiency 0.727

**Claim (verbatim).** "By performing a linear fit to the data in the range n̄ ≤ 0.2, we extract a cyclic single-shot detection efficiency of ηcyc = 0.727." (Sec. II B, p. 4; Fig. 2b)

**Internal evidence.** Reading the inset: p_a rises from about 0.022 to 0.18 at n̄ = 0.22, slope about 0.72. No uncertainty is given.

**Literature.** Cyclic transmon detectors report 0.43 including a duty cycle of 0.84 [C-003] and 0.8 in a later device [C-007].

**Alternatives.** A linear fit to coherent-pulse data is biased low: p_a = p_dark + 1 − exp(−ηn̄), so the slope near n̄ = 0.1 is η exp(−0.1η). With η = 0.79 this is 0.73 (calculation). This would make 0.73 a conservative value and would explain Fig. 2e; the paper does not say which estimator Fig. 2e uses.

**Standard practice.** Uncertainty on slope and on photon-number calibration (P-11).

**Strongest reading.** The slope of p_a against n̄ over 0 to 0.2 is 0.73.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** The inset fit gives this slope; other panels give 0.70 to 0.82, treated in B-06.

### B-02: cyclic dark count 1.38 kHz

**Check.** 0.025/18 µs = 1.39 kHz (calculation). With a 50 µs pump the population reaches 1 − exp(−50/18) = 94% of steady state, so the rate would be 1.48 kHz; this changes nothing. Readout error 0.005 is included in p_a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Sec. II B
- **Summary:** 0.025/18 µs = 1.39 kHz; steady-state correction is about 6%.

### B-03: 80% of dark counts are thermal photons

**Claim (verbatim).** "These could arise from random thermal excitation of |a⟩ or readoutinduced transitions, implying that approximately 80% of the dark counts originate from thermal photons captured from waveguide S." (Sec. II B, p. 4)

**Internal evidence.** App. C's 0.005 is measured without the pump. The remaining 0.020 is pump-on excess.

**Literature.** The dark-count budget of a related detector separates qubit, pump-heating and input-photon terms, measuring the pump term with a detuned pump [C-003].

**Alternatives.** Pump-induced excitation or heating (which the introduction names as a risk), off-resonant multiphoton transitions. None is excluded.

**Standard practice.** Detuned-pump control (P-12).

**Strongest reading.** About 80% of p_a at zero flux is excess that appears with the pump on.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II B, App. C; C-003
- **Would settle it:** p_a with the pump on but detuned from |s⟩↔|2−⟩, and dark rate against injected thermal occupation.
- **Summary:** Subtracting the pump-off readout error does not exclude pump-induced excitation.

### B-04: waveguide temperature 33 mK

**Claim (verbatim).** "The corresponding effective temperature of waveguide S is 33 mK, as determined from the equation [28]" (Sec. II B, p. 4; Eq. (1))

**Internal evidence.** n = 4Γ/(κD η). With Γ = 1.38 kHz, κD = 2π×5.37 MHz, η = 0.727: n = 2.25×10⁻⁴, T = 33.0 mK. With 80% of Γ: n = 1.80×10⁻⁴, T = 32.2 mK (calculation). The value also assumes B-03.

**Literature.** Eq. (1) matches the relation in Ref. [28] [C-003].

**Strongest reading.** The dark counts bound the input-line temperature at about 33 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); C-003
- **Would settle it:** State which dark rate enters Eq. (1).
- **Summary:** 33 mK follows from all the dark counts, not the 80% attributed to photons.

### B-05: model efficiency approaches unity

**Claim (verbatim).** "For longer pulses, the theoretical model (Appendix E) predicts that the efficiency asymptotically approaches unity." (Sec. II B, p. 4)

**Internal evidence.** Eq. (9) at wφ = 0: 64×7.26×1.32×2.17² / [(2×7.26×1.32 + 8×2.17²)²] = 0.894 (calculation). The theory curve in Fig. 2e ends near 0.88. Unity needs Ω_p = √(ΓsΓ2−)/2 = 1.55 MHz, not the 2.17 MHz used.

**Strongest reading.** The model saturates near 0.89 at the pump strength used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (9), Table I, Fig. 2e
- **Would settle it:** Correct the sentence or state the parameters for which the limit is 1.
- **Summary:** Eq. (9) with Table I gives 0.894, as does the plotted curve.

### B-06: T1 explains theory-data gap

**Claim (verbatim).** "However, the model does not account for the finite relaxation time of the anti-symmetric mode, which explains the discrepancy between theory and experiment at longer pulse durations." (Sec. II B, p. 4; Fig. 2e)

**Internal evidence.** For a 2 µs pulse ending at the readout, decay over about 1 µs costs 1 − exp(−1/18) = 5%: 0.88×0.95 = 0.83, matching the data (calculation). At 150 to 300 ns the data exceed the theory curve by roughly 0.06 to 0.10. App. E contains no pulsed model. The same panel reads about 0.79 at 500 ns and Fig. 2f 0.82 at zero delay, against 0.727 (Fig. 2b) and a 0.70 peak (Fig. 7).

**Alternatives.** A different efficiency estimator in Fig. 2e and 2f (see B-01).

**Strongest reading.** T1 decay accounts for the gap at the longest pulses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, App. E
- **Would settle it:** Give the pulsed-model equations and the estimator used for Fig. 2e, and overlay the model with T1.
- **Summary:** T1 explains the long-pulse gap, but the larger short-pulse gap is not discussed and the pulsed model is not given.

### B-07: 500 ns optimal trade-off

**Claim (verbatim).** "For our detection bandwidth, the optimal tradeoff occurs at tph ≈ 500 ns." (Sec. II B, p. 4)

**Internal evidence.** Data are flat within scatter from about 300 to 2000 ns; T1 loss at 2 µs is only about 5%.

**Strongest reading.** 500 ns is on the plateau of the efficiency curve.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Define the figure of merit (for example efficiency per dark count per window) and plot it.
- **Summary:** Fig. 2e is flat above about 300 ns and no quantity being traded is defined.

### B-08: efficiency decays at 1/T1

**Check.** The fit follows the data; τ = 18.3 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Fitted τ = 18.3 µs agrees with T1 = 18 µs.

### B-09: cyclic bandwidth 5.37 MHz

**Check.** Measured with 500 ns pulses and no readout tone during capture. Eq. (8) at wφ = 0 gives a 4.6 MHz FWHM (calculation), consistent once the pulse spectrum is included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** Lorentzian fit to the cyclic response follows the data.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
