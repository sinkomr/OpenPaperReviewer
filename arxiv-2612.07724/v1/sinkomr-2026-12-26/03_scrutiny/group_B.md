# Phase 3: Group B, Measurements

### B-01: Density measured against ramp speed

**Claim (verbatim).** "We perform linear ramps on the coupling strength across the critical point with different speeds and measure the resulting domain wall density." (Abstract; Fig. 4(a))

**Check.** Fig. 4(a) shows 21 ramp times from 0.11 to 97 ms, each averaged over about 100 realizations.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** The measurement is shown across three decades of ramp time.

### B-02: Magnetization profile from imaging

**Claim (verbatim).** "by further integrating it in the other transverse direction, we obtain the 1D magnetization profile Z(x)" (p.3; Figs 2, 3)

**Check.** Domain patterns are plainly resolved (Fig. 2). But Z is defined as (n↑−n↓)/n, so |Z| ≤ 1 and Z_rms ≤ 1. The plotted experimental Z(x) reaches about +1.3 and −1.35 (Fig. 2b,c) and experimental Z_rms reaches 1.16, staying at 1.04–1.13 after the slow ramp (Fig. 3b). The excess of up to about 0.35 is far above reading error and implies an error in the scale or normalization of the experimental Z, for which no calibration is given. Signs and positions of domains, hence wall counting with a relative threshold, need not change; Z amplitudes and the comparison with simulated Z_rms do. [P-3, P-7]

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2 definition of Z; Figs 2, 3(b)
- **Would settle it:** State the PCI-to-Z calibration and normalization and replot Z.
- **Summary:** Domain profiles are obtained, but the Z scale exceeds its physical bound and is uncalibrated in the text.

### B-03: Steady pattern at 10 ms

**Claim (verbatim).** "a waiting time tw = 10 ms from the end of each ramp, to keep atom losses negligible while ensuring that the system has reached a steady magnetization pattern" (p.3)

**Check.** No n_d versus waiting time is shown. In Fig. 3(a) the experimental fast-ramp Z_rms still rises from about 0.37 near 3 ms to about 0.45–0.5 near 10 ms, so the pattern is not shown to be steady where the plateau of Fig. 4 is measured. Slow-ramp data (Fig. 3b) do look steady. The fitted exponent concerns slow ramps and is less exposed. Sabbatini et al. report domain numbers still decreasing at the end of their integration for τq < 1.5 ms [C-001]. [P-12]

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), p.3; C-001
- **Would settle it:** Plot n_d against tw for one fast and one slow ramp.
- **Summary:** Steadiness is plausible for slow ramps, not shown for fast ones.

### B-04: Threshold rejects noise

**Claim (verbatim).** "To distinguish DW signals from imaging noise and small-amplitude magnetization fluctuations, we only count peaks whose amplitude exceeds a given threshold." (p.3)

**Check.** Neither the threshold value, how it was chosen, nor any test of it is given. In the fast regime the experimental profile has many fluctuations of amplitude about 0.5 (Fig. 2a), so the count there can depend on the threshold and on the 1 µm resolution. [P-5]

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 2(a)
- **Would settle it:** n_d(τq) for several thresholds, plus the count on noise-only images.
- **Summary:** The threshold is asserted to separate walls from noise without value or test.

### B-05: Slower ramps give larger domains

**Claim (verbatim).** "slower ramps lead to larger spin domains" (p.3; Fig. 2)

**Check.** Figs 2 and 4(a) agree: n_d falls from about 0.13 to 0.0095 µm⁻¹ between the fastest and slowest ramps.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs 2, 4(a)
- **Summary:** Domain size clearly grows with ramp time.

### B-06: Fluctuations grow after the critical point

**Check.** In Fig. 3(a,b) Z_rms stays near 0.1–0.15 before tc and rises after it. Fig. 3 shows two ramp times only, so 'all cases' rests on those.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Shown for the two ramps plotted.

### B-07: Saturation times of fluctuations

**Claim (verbatim).** "In the fast case, it saturates long after the end of the ramp, whereas in the slow case, it saturates during the ramp." (p.3; Fig. 3)

**Check.** Slow case: Z_rms is near its final value by about 5–7 ms, within a ramp ending at +8 ms. Fast case: the ramp ends at 0.25 ms and Z_rms keeps growing for milliseconds, but the experimental curve is still rising at 10 ms (about 0.45–0.5), so saturation there is not established. The simulated fast curve does level off.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a-d)
- **Would settle it:** Longer hold times for the fast ramp.
- **Summary:** Delayed growth is shown; experimental saturation in the fast case is not.

### B-08: Role of the instability mode

**Claim (verbatim).** "k∗ plays a dominant role for fast ramps, where the system experiences an almost instantaneous quench to Ω = 0, but its role is negligible for slow ramps." (p.3; Fig. 3)

**Check.** Slow ramp: the k* contribution is about 0.07 of a Z_rms near 1.1, negligible. Fast ramp (vector marker positions, Fig. 3a): it is about 0.2–0.25 of a Z_rms of 0.4–0.45; if the contributions add in quadrature that is roughly a quarter to a half of the variance, and about 40 % in the simulation (0.37 of 0.6). 'Dominant' holds as the largest single feature only if the rest is broad; the integration window is not defined. [P-5]

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** The power spectrum with the integration window marked and its share of the variance.
- **Summary:** Negligible for slow ramps; for fast ramps a large but not shown to be dominant share.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
