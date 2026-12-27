# Group B: Sensitivity and detection

### B-01: 18.1 meV switching-energy scale

**Claim (verbatim).** "At 110 mK, calibrated pulse measurements yield a characteristic switching-energy scale of 18.1 meV (2.90 zJ)" (Abstract; p. 7; conclusion)

**Internal evidence.** Fig. 2(c),(d) show sharp, well-sampled switching curves. 18.1 meV = 2.90×10⁻²¹ J is converted correctly. The value is the 50% point of absorbed energy, not a minimum detectable or incident energy, and no uncertainty is given. The figure gives 17.4 meV at the stated bias (B-02).

**Literature.** Govenius et al. report 1.1 zJ for their threshold detector [C-009], under different pulse conditions.

**Alternatives.** A scale error from attenuation or absorption would shift the number without changing any curve shape.

**Standard practice.** P-2, P-3, P-19: an energy figure for a detector needs its calibration uncertainty and dark-count window.

**Strongest reading.** The device switches with 50% probability for roughly 17–18 meV of estimated absorbed energy at a dark-count probability of about 4%.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c),(d), p. 7
- **Would settle it:** The uncertainty of Ep from line attenuation, absorption and SI S1, and the value at the stated bias.
- **Summary:** A median-switching absorbed energy near 17–18 meV is shown; the absolute value carries no uncertainty and its calibration is in unsupplied material.

### B-02: Value at Ib = 2.67 µA

**Claim (verbatim).** "We define the Ethres as Emid at Ib = 2.67 µA, the largest measured Ib for which Pdark remains below 5 %, yielding Ethres = 18.1 meV." (p. 7)

**Internal evidence.** Measured from the 350 dpi panel (±0.1 meV): 2.65 µA 18.9, 2.66 µA 18.14, 2.67 µA 17.38 meV. Pdark is about 0.04 at 2.67 and 0.07 at 2.68 µA, so 2.67 µA is indeed the largest bias under 5%.

**Literature.** Not applicable.

**Alternatives.** The plotted points could be offset by one bias step from the values used in the text, or the text value could come from a different run; the paper does not say.

**Standard practice.** P-11: text and figure should agree.

**Strongest reading.** Ethres under the stated criterion is about 17.4 meV as plotted, 4% below the quoted value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), p. 7
- **Would settle it:** The tabulated Emid(Ib), stating which bias defines the threshold.
- **Summary:** Fig. 2(d) gives 17.4 meV at 2.67 µA; 18.1 meV is the point at 2.66 µA.

### B-03: Sensitivity and dark-count trade-off

**Claim (verbatim).** "As Ib approaches Ic0~3.10 μA, Emid decreases, while the baseline of η increases due to an elevated dark-count probability (Pdark)." (p. 7)

**Internal evidence.** Emid falls and Pdark rises with Ib, as claimed. The Fig. 1(c) inset shows a switching current near 2.7 µA at low temperature, and Pdark ≈ 1 at 2.75 µA.

**Literature.** Not applicable.

**Alternatives.** 3.10 µA may be a fluctuation-free critical current from a fit; the paper does not say.

**Standard practice.** P-11.

**Strongest reading.** Raising Ib lowers Emid and raises dark counts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), Fig. 2(d)
- **Would settle it:** A statement of how Ic0 = 3.10 µA was obtained.
- **Summary:** The trade-off is shown; the quoted Ic0 of about 3.10 µA appears in no figure, where dark counts reach 1 at 2.75 µA.

### B-04: Efficiency curves and statistics

**Check.** At η = 0.5 and N = 10⁴ the 95% half-width is 1.96×0.005 = 0.0098. The fits follow the points; the CDF's functional form is not named.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Summary:** 10,000 trials give a binomial 95% interval of about ±1%, smaller than the symbols.

### B-05: Model reproduces measured Emid

**Claim (verbatim).** "Using these values, the model quantitatively reproduces the measured Emid (solid line in Fig. 2(d); see SI Fig. S4 for simulation details)." (p. 8)

**Internal evidence.** Read from Fig. 2(d) (±0.3 meV), simulated vs measured: 35.5 vs 26.8 meV at 2.55 µA, 29.8 vs 22.8 at 2.60, 21.3 vs 17.4 at 2.67 (33%, 31% and 23% above); they meet only near 2.73–2.75 µA. The simulated line is far outside the shaded band below about 2.70 µA. The band is ±0.5σ of the switching curve, not a measurement error. Fig. 3(c)'s simulation, stated to use α = 8.9, gives about 22.6 meV at 2.60 µA and 2 ns, so Fig. 2(d) uses a larger α, consistent with p. 7, which points to the two-pulse value (12.4).

**Literature.** Not applicable.

**Alternatives.** Uncertainties in α (±1.8 statistical), in Ic(T) or in the switching model could absorb part of the gap; none is propagated onto the line.

**Standard practice.** P-11: a quantitative-agreement statement needs a residual and an uncertainty.

**Strongest reading.** The model reproduces the trend and the order of magnitude, and agrees at the highest biases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(d), p. 8
- **Would settle it:** The simulation re-run with stated α and Σ, with its uncertainty band, against Fig. 2(d).
- **Summary:** The simulated line exceeds the measured Emid by up to about 33% and has a slope about 1.6 times larger.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
