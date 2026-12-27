# Group D: enhancement factor

### D-01: Additional enhancement from the SH cavity

**Claim (verbatim).** "Analysis reveals an additional enhancement from the resonant second-harmonic cavity" (Abstract; p. 5)

**Internal evidence.** No measurement isolates the SH cavity. The inference is that the measured 21 exceeds the pump-only model value 12.2. But 21 is not the quantity 12.2 describes (D-02). Eq. (1) gives G relative to one pass with no resonance, 1/(1−ρp)⁴ for the pump. A comparison of resonance with Δp = 8 meV (about half the 17 meV mode spacing, near anti-resonance) is instead ((1+ρp)/(1−ρp))⁴ = 56 for the pump cavity alone, with ρp = 0.465. The paper's measured T̄p (Fig. 1d, squared) falls about 170-fold or more at 8 meV, so 56 is not an overestimate. The measured 21 is below both and gives no evidence of any extra factor.

**Literature.** Eq. (1) is attributed to Berger [C-006], which was not opened; the argument uses the equation as printed.

**Alternatives.** The measured contrast can be produced, or exceeded, by the pump resonance alone. Angular integration could lower it, but Δp = +8 meV puts the cavity above the laser, where its upward dispersion brings no angle into resonance. Fig. 1d used a 0.4 NA lens, the SHG measurement 0.55.

**Standard practice.** A measurement that changes ESH at fixed pump resonance, or a fit separating the two (P-11, P-23). Fig. 1e shows the two tune at different rates, so such a test is available.

**Strongest reading.** The model predicts that a constructively phased SH cavity could raise G by up to about 2; the data do not show whether it does.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5, Eq. (1), Fig. 1d; C-006 not relied on
- **Would settle it:** SHG intensity against ESH detuning at fixed Δp = 0.
- **Summary:** The SH contribution is inferred by comparing a detuning contrast with a model of enhancement over a single pass; these are different quantities.

### D-02: Enhancement factor 21 ± 2

**Claim (verbatim).** "giving an overall SHG enhancement factor of 21 ± 2 inside the microcavity." (Abstract; pp. 1, 4–5; conclusion)

**Internal evidence.** p. 4 says absolute enhancement is hard to determine and gives G "inside the microcavity", but the conclusion (p. 5) calls 21 an increase in SHG efficiency, although p. 5 also says total intensity is lower than from a bare crystal. Method 1 divides intensity at Δp = 0 by that at Δp = 8 meV; Fig. 3c spans only ±5 meV, so the off-resonance data are not shown. Method 2 divides I8S/I5S at its cavity maximum by the bare value: 40/1.9 = 21. Both are contrasts between two pump detunings of one device. Neither has a cavity-free reference for absolute intensity. For a pump cavity with F = 4, method 1 should give about 56, and the measured T̄p² of Fig. 1d more. Method 2 compares states 2.5 meV apart, a different function of the pump lineshape that depends strongly on which lineshape is used (D-03), so the agreement is not an independent check that either measures G.

**Literature.** No outside source bears on it.

**Alternatives.** A sample-dependent I8S/I5S ratio [C-001]; a small denominator far from resonance.

**Standard practice.** Matched cavity-free reference, list of states used, raw off-resonance data (P-6, P-20). The ±2 is a standard error over states and omits these.

**Strongest reading.** Tuning the pump cavity changes SHG intensity by an order of magnitude or more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4–5, Fig. 3c
- **Would settle it:** Absolute SHG from the device and from the same crystal thickness without mirrors, at matched intracavity input.
- **Summary:** 21 ± 2 is a pump-detuning contrast, not a demonstrated enhancement over a cavity-free reference.

### D-03: I8S/I5S maximum of 40

**Claim (verbatim).** "In the microcavity I8S /I5S is strongly dependent on cavity detuning with a maximal value of I8S /I5S = 40 ± 3, while in the bare crystal I8S /I5S = 1.9 ± 0.1" (p. 5)

**Internal evidence.** No spectrum with this ratio is shown: peak heights give about 8 in Fig. 2a and below 2 in Fig. 3a,b. The fitted curves of Fig. 3c (read from the vector graphics), shifted by the 2.5 meV line separation, give about 9 with the cavity on 8S, at most about 15 up to 1.5 meV above it, and about 22–27 only where the 5S fit is below 1% of its peak. The pump lineshape does not settle it: the T̄p² drawn in Fig. 2a (width 2.1 meV) would allow a ratio far above 40, that shaded in Fig. 3 (2.8 meV) only about 13.

**Literature.** None.

**Alternatives.** A raw-data ratio with a very small, noisy 5S area; fit tails that are not Lorentzian.

**Standard practice.** Show the spectrum and the ratio against detuning (P-7, P-20). A maximum of a ratio is an extreme-value statistic.

**Strongest reading.** I8S/I5S changes strongly with detuning.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3a–c
- **Would settle it:** Plot I8S/I5S against Δp with the underlying areas.
- **Summary:** The value is not shown; the fitted detuning curves give about 15 or less near resonance and at most about 27.

### D-04: 5S and 8S separated by more than a linewidth

**Claim (verbatim).** "the 8S and 5S are both clearly resolved and separated by more than one cavity linewidth." (p. 5)

**Internal evidence.** 5S and 8S are 2.5 meV apart (Fig. 2a). The k = 0 linewidth in 2Ep equals this (2160 meV/870 = 2.5 meV), and the effective linewidth, mode spacing/F = 17/4.0 or the T̄p of Fig. 1d, is about 4 meV. The T̄p² drawn in Fig. 2a, which is what filters the SHG, is only about 2.1 meV wide; that in Fig. 3 is about 2.8 meV.

**Literature.** Not needed.

**Alternatives.** The linewidth definition decides the answer, and none is stated.

**Standard practice.** State the linewidth used (P-15).

**Strongest reading.** The states are separated by more than the width of the squared pump response of Fig. 2a, but not by more than the cavity transmission linewidth.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (Fp = 4.0), Figs. 1d, 2a
- **Would settle it:** State the linewidth meant.
- **Summary:** True only for the squared pump lineshape of Fig. 2a; the 2.5 meV separation does not exceed the cavity transmission linewidth (2.5–4 meV).

### D-05: Theoretical values from Eq. (1)

**Check.** Recomputed: F = 4.0 gives ρp = 0.465 and 12.2; F = 1.6 gives ρSH = 0.176, G = 25.6 (cos Θ = 1) and 11.6 (cos Θ = −1) (P-15). The formula itself was not checked against Ref. [32] [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces from the stated finesses.

### D-06: Phase condition partially satisfied

**Claim (verbatim).** "the measured value of 21 ± 2 is in reasonable agreement with the constructive interference value implying the phase condition has been at least partially satisfied." (p. 5)

**Internal evidence.** The comparison uses D-02, which is a different quantity from G in Eq. (1). Even taken as G, 21 ± 2 against 18.6 (no interference term) is about 1σ.

**Literature.** None.

**Alternatives.** Any Θ, given the SH finesse uncertainty and state-to-state SH detuning.

**Standard practice.** A direct measurement sensitive to Θ (P-23).

**Strongest reading.** The phase is undetermined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: p. 5
- **Would settle it:** SH-detuning dependence compared with Eq. (1).
- **Summary:** The agreement compares unlike quantities and does not constrain the phase.

### D-07: η measured against predicted

**Check.** T_SH T_p² G = 0.015 × 0.022² × 26 = 1.9×10⁻⁴; measured 6×10⁻⁴ is within the stated order-of-magnitude sample variation, which Rogers et al. show [C-001]. The bare-crystal thickness and normalisation are not given, so this is a weak test, as the wording allows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agreement within an order of magnitude as stated; a weak test.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
