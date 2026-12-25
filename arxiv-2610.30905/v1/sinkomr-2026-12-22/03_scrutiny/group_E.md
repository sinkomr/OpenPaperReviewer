# Scrutiny, group E: Photon statistics

### E-01: Non-resonant g²(0)

**Check.** Fig. 4b shows strong suppression at zero delay, consistent with g²(0) near 0.08. The ±0.003 is subject to the same counting concern as E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Antibunching of this size is visible.

### E-02: CW g²(0)

**Check.** The dip reaches about 0.1 in the single lowest bin of a trace whose baseline scatters by about ±0.2, so the value is plausible but ±0.002 would need several hundred zero-delay counts (see E-05). The paper notes this value is not directly comparable with pulsed ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 4b
- **Summary:** Value plausible; quoted precision doubtful.

### E-03: Purity 94.7%

**Claim (verbatim).** "The identified charged exciton emitting at 1549.5 nm exhibits single-photon emission purity up to 94.7%, validated by a raw peak-area integration under pulsed quasi-resonant excitation." (Abstract)

**Internal evidence.** The only value given for this excitation is g²(0) = 0.059±0.002, so 1 − g²(0) = 94.1±0.2%. Fig. 4b prints 95%. 94.7% would need g²(0) = 0.053, which appears nowhere. The other two figure labels (92%, 94%) do equal 1 − g²(0). The abstract and the 95% label would both follow from g²(0) = 0.053, so the slip could be in either number; the text gives 0.059 three times (p. 3, 8, 10).

**Literature.** None needed.

**Alternatives.** A different window or a different purity definition could give 94.7%; neither is stated.

**Standard practice.** State the definition and compute it from the quoted g²(0) (P-17).

**Strongest reading.** Purity about 94% (about 93% after the residual-blinking estimate in E-06).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; p. 8; Fig. 4b
- **Would settle it:** Correct the number, or state the window and formula that give 94.7%.
- **Summary:** The paper's g²(0) gives 94.1%, not 94.7%; purity about 94% stands.

### E-04: Raw g²(0) = 0.059

**Claim (verbatim).** "A charged-exciton transition at 1549.5 nm exhibits a raw g(2)(0) of 0.059" (p. 8 and Summary)

**Internal evidence.** The ratio of the zero-delay to the +131 ns peak area estimated from the plotted histogram is about 0.06, matching the text.

**Literature.** Normalizing to delays far beyond the blinking time is the usual choice [C-003].

**Alternatives.** Laser leakage and dark counts would raise, not lower, a raw value. The normalization is treated in E-06.

**Standard practice.** Window dependence would help (P-11); optional.

**Strongest reading.** A raw ratio of about 0.06 as defined, so a predominantly single-photon source.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 8
- **Summary:** The plotted histogram gives a ratio near 0.06 as defined.

### E-05: Uncertainty ±0.002

**Claim (verbatim).** "ug2(0) =g(2)(0)(1/A0,2ns+1/A10,2ns)1/2 = 0.002" (p. 8)

**Internal evidence.** With the paper's formula, ±0.002 needs A0 ≈ 900 zero-delay counts and A10 ≈ 1.5×10⁴. The plotted histograms are quantized in equal steps, the signature of single counts; the +131 ns peak is then about 14 counts per bin. With bins of about 0.1 ns (estimated from the step width; not stated) A10 ≈ 200 and A0 ≈ 12, giving ±0.017; even with 20 ps bins the result is about ±0.008.

**Literature.** Poisson propagation is the standard the formula itself follows.

**Alternatives.** Bins near 1 ps, or a plot of a rebinned fraction of the data, would reconcile them; neither is stated.

**Standard practice.** Report A0 and A10 and the bin width (P-3, P-23).

**Strongest reading.** g²(0) ≈ 0.06 with an uncertainty probably near ±0.01.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4b
- **Would settle it:** A0, A10 in counts and the histogram bin width.
- **Summary:** Plotted counts appear far too few for ±0.002.

### E-06: Is 131 ns long enough?

**Claim (verbatim).** "The normalization performed for correlation peak at delay 𝜏 greater than 131 ns (×10 laser repetition rate) was used to ensure no influence of blinking-induced increase of adjacent peaks" (p. 8)

**Internal evidence.** In Fig. 4b the adjacent (±13 ns) peaks are about 3.5 to 5 times the +131 ns peaks. With the stated 39 ns blinking time and a single exponential, g²(τ) = 1 + a·exp(−τ/39 ns), a ratio of 4 between the 13.1 ns and 131 ns peaks gives a ≈ 5.2 and g²(131 ns) ≈ 1.18 (1.15-1.26 for ratios 3.5-5). The reference peak is then still bunched.

**Literature.** The normalization should use delays much longer than the blinking time [C-003]; 131 ns is 3.4 times it.

**Alternatives.** If the blinking is not a single exponential, or 39 ns is inaccurate, the residual changes in size.

**Standard practice.** Fit the bunching envelope or normalize at several hundred ns (P-24).

**Strongest reading.** Most of the bunching is removed. On the same assumptions g²(0) is nearer 0.070 than 0.059. The bunching also implies an emitter dark most of the time, which is not discussed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, p. 8; C-003
- **Would settle it:** Histogram normalized at delays of 0.5 µs or more, with the envelope fit.
- **Summary:** About 18% residual bunching likely remains at 131 ns.

### E-07: Best excitation scheme

**Claim (verbatim).** "Among the excitation schemes evaluated, pulsed quasiresonant excitation offers the most favorable balance between count rate and multiphoton suppression" (Summary)

**Internal evidence.** Pulsed non-resonant: 20 kHz, g² 0.081; CW: 35 kHz, 0.064; quasi-resonant: 18 kHz saturated, used at 12 kHz, 0.059. CW cannot be triggered, and its window differs, as the paper says. The two pulsed values were taken at different fractions of saturation.

**Literature.** None needed.

**Alternatives.** The lower g² may come partly from the lower power.

**Standard practice.** Compare at equal fraction of saturation (P-6).

**Strongest reading.** For pulsed operation, quasi-resonant gave the lower g²(0) and cleaner spectrum, at a lower rate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7-8
- **Would settle it:** g²(0) and rate against power for each scheme.
- **Summary:** Holds as a judgement for pulsed use; powers were not matched.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
