# Group C: edge width

### C-01: broader at every positive delay, no narrowing

**Claim (verbatim).** "At every positive delay the edge is broader than in the negative-delay scan, and it shows no systematic narrowing over the measured delays." (p. 3)

**Internal evidence.** Digitized Fig. 2(e): all 12 central values exceed 0.34 K. Several individual excesses are only about 1σ (2 ps: 0.46 ± 0.12; 5 ps: 0.52 ± 0.14). A weighted fit of W against log10 τ gives a slope of +0.03 ± 0.02 K per decade: no narrowing.

**Literature.** Not needed.

**Alternatives.** Analysis artefact from the difference-signal composition: see A-05, F-01. It would not change what the measured W does.

**Standard practice.** Smoothing parameters are not stated (P-2); erf fits are said to agree (Supplementary Table S1, not available).

**Strongest reading.** As written, for the measured edge of δθ.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e)
- **Summary:** Digitized widths bear it out; the collective excess is significant.

### C-02: mean width 0.59 ± 0.02 K

**Claim (verbatim).** "Its mean over all positive delays is 0.59 ± 0.02 K, against the negative-delay reference of 0.34 ± 0.04 K" (p. 3)

**Internal evidence.** Weighting the digitized Fig. 2(e) values by their plotted standard deviations gives 0.591 ± 0.023 K (χ² = 11 for 11 degrees of freedom); the unweighted mean is 0.577 ± 0.024 K. The difference from 0.34 ± 0.04 K is 0.25 ± 0.046 K (5σ).

**Literature.** Not needed.

**Alternatives.** None for the arithmetic.

**Standard practice.** Weighting not stated.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(e)
- **Summary:** Reproduced from the plotted values.

### C-03: uncertainties on single-delay widths

**Claim (verbatim).** "50 ps, 0.75 ± 0.02 K 1 ns, 0.68 ± 0.02 K" (Fig. 2(b) legend)

**Internal evidence.** In Fig. 2(e) the error bars on the same two points are ±0.071 and ±0.072 K (digitized from the vector paths, ±0.001 K), 3.5 times the legend values. Caption and Methods say error bars and uncertainties are one standard deviation. Fig. 4(a) likewise gives ±0.03 and ±0.02 K for 1 ps and 100 ps, where Fig. 2(e) plots ±0.086 and ±0.064 K, and Fig. 4(b) plots the larger values. The mean in C-02 and the slope 0.08 ± 0.17 K/K in D-02 are consistent with the larger values.

**Literature.** Not needed.

**Alternatives.** The legend values may be erf-fit errors (Supplementary Table S1, not available); the paper does not say so.

**Standard practice.** One stated uncertainty per value (P-4, P-8).

**Strongest reading.** The central values are right; the quoted uncertainties are not the ones plotted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(e) and Fig. 4(b) error bars; Methods p. 9
- **Would settle it:** Supplementary Table S1 and a statement of which estimate each number is.
- **Summary:** Quoted ±0.02 K conflicts with the plotted ±0.07 K.

### C-04: edges at 50 ps and 1 ns about twice as broad

**Check.** 0.75/0.34 = 2.2 and 0.68/0.34 = 2.0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ratios agree.

### C-05: broadening increases with excitation

**Claim (verbatim).** "with an overall increase in broadening for stronger excitation." (Abstract)

**Internal evidence.** At 300 ps, W = 0.40, 0.57, 0.50, 0.62 K for 8.4 to 17.8 µJ/cm² (Fig. 3(c)). Every excited value exceeds the unexcited 0.34 K. Among excited states the trend is one non-monotonic series of four points. The plotted bars (≈0.01–0.02 K) are far smaller than the step down from 0.57 to 0.50 K (about 3σ), and than the delay-series bars (0.05–0.16 K), so the reproducibility of W is not established.

**Literature.** Not needed.

**The paper's answer.** It says "overall" and notes the trend is not monotonic (p. 5). That does not address reproducibility: without the lowest-fluence point the three widths show no clear trend.

**Alternatives.** Sweep-to-sweep drift in temperature or signal; the growing transient amplitude relative to the fixed pre-pulse component (A-05).

**Standard practice.** Replicate series and more fluences (P-6, P-7).

**Strongest reading.** Excited states are broader than the pre-pulse state; the width tends to rise between the lowest and highest fluence at 300 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** repeated fluence series with errors from independent sweeps.
- **Summary:** One non-monotonic four-point series; the trend is weak.

### C-06: same displacement, different width

**Claim (verbatim).** "Both routes reach nearly the same displacement, 0.67 K at 700 ps after 11.3 µJ cm−2 and 0.66 K at 300 ps after 8.4 µJ cm−2 , but not the same width, 0.59 ± 0.03 and 0.40 ± 0.03 K" (pp. 4–5)

**Internal evidence.** The difference is 0.19 K. With the quoted ±0.03 K it is 4.5σ; Fig. 2(e) plots ±0.052 K for the 700 ps point, giving about 3.2σ, and the series-to-series reproducibility is unknown (C-05). The narrow value is the single lowest-fluence point; the other fluence-series widths (0.50–0.62 K) match the delay series.

**Literature.** Not needed.

**The paper's answer.** The quoted errors give 4.5σ and the error-function fits differ visibly (Fig. 3(a)). But the other quoted single-state errors are about 3.5 times smaller than the plotted ones (C-03); with the 0.07 K typical of the delay series for the 8.4 µJ point the difference is about 2σ.

**Alternatives.** Different acquisition runs; different relative size of the pre-pulse component at different fluence (A-05).

**Standard practice.** More than one matched pair, or repeats (P-6).

**Strongest reading.** One matched pair differs in width at about 3σ on plotted errors.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e), Fig. 3(a,c)
- **Would settle it:** repeated matched pairs, taken in one run, with the −2 ps profile subtracted.
- **Summary:** A single pair, with error bars inconsistent between figures.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
