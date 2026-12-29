# Phase 3: Group D, Phase-sensitive amplification

### D-01: Phase-sensitive amplification observed

**Claim (verbatim).** "In the degenerate configuration, we additionally observe phase-sensitive amplification and deamplification arising from coherent interference between the signal and idler fields." (Abstract; Sec. III B; Fig. 3b)

**Internal evidence.** Fig. 3b shows alternation with mean spacing (122.9-0.9)/6 = 20.3 s, matching 1/(2 x 25 mHz) = 20 s. Recomputing Eqs. (B33)-(B34) with κc/2π = 65.0, κ/2π = 66.7, Δc/2π = 23 MHz and 17-18 dB gain gives |gi/gs| about 1.05-1.07, maxima 6.2-6.3 dB and minima -23 to -26 dB relative to the phase-insensitive gain, close to what is plotted.

**Literature.** The same method and interpretation appear in Xu et al. [C-005].

**Alternatives.** A beat between the probe and a fixed leakage tone at Ω0 would have period 1/δf = 40 s, not 20 s, so it cannot produce the main modulation; it may perturb it (D-05). No pump-off or idler-only trace is shown.

**Standard practice.** Sweeping the probe or pump phase, and showing the idler, would be the usual further tests (P-5).

**Strongest reading.** The claim as written: phase-dependent gain consistent in size and period with signal-idler interference. The detailed shape is judged in D-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Eq. (D3); C-005
- **Summary:** Gain swings from about +6.5 dB to between -9 and -19.5 dB (one sample -25 dB) about the phase-insensitive value, with period near 1/(2δf).

### D-02: Ideal interference law describes the trace

**Claim (verbatim).** "Because the local phase velocity, dΦ/dt = 2πδf + ˙δΦ(t), drifts slowly, the gain extrema are unevenly spaced and their apparent widths vary, while the phase-sensitive gain relation itself is unchanged." (App. D, p. 13; Sec. III B; Fig. 3b)

**Internal evidence.** In Fig. 3b the circles lie above the curve on both flanks of nearly every dip. Read at 300 dpi (±0.3 s, ±0.5 dB): near 38.3 s data about -1 dB, curve about -10 dB; near 23 s data about +3 dB, curve about -2 dB; near 100 s data about +5 dB, curve about +2 dB. Time below 0 dB per dip is about 2.7-4 s in the data against about 5.5-7.4 s on the curve. A cos² law with maxima at 6.5 dB spends 31% of each period below 0 dB (6.4 s of 20 s). A slowly varying δΦ(t) stretches both alike and cannot halve the fraction; slow Gmax(t) cannot raise the flanks while the adjacent maxima stay at 6.5 dB.

**Literature.** Eqs. (D3)-(D4) are the standard interference law and are not in question.

**Alternatives.** Compression of the amplified quadrature, a third coherent tone at Ω0 (C-06), phase that moves faster near the nulls, or processing of the trace could each distort the shape; the paper tests none.

**Standard practice.** Fit parameters and residuals are normally shown (P-6, P-12).

**Strongest reading.** The gain is phase dependent with period near 20 s and extremes consistent with the model; the plotted law does not describe the trace between the extremes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; App. D
- **Would settle it:** The raw complex transmission against time, a fit with residuals and the fitted δΦ(t), Gmax(t), Gmin(t); or a repeat with stepped phase and the carrier leakage measured.
- **Summary:** Between extrema the data lie about 3 to 9 dB above the plotted Eq. (D7) curve, and the dips are about half as wide.

### D-03: Maxima reach the signal-idler limit

**Check.** Maxima read about +6.5 dB. The bound 6.02 dB holds for |gi| = |gs|; with the hanger expressions |gi/gs| is about 1.05-1.07, giving 6.2-6.3 dB (review recomputation).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Eqs. (B33), (B34)
- **Summary:** Measured maxima near 6.5 dB agree with the hanger model, where |gi| slightly exceeds |gs|.

### D-04: Depth of deamplification

**Claim (verbatim).** "The deamplification minima reach approximately −25 dB relative to GPI , i.e., −7 dB relative to the pump-off transmission." (Sec. III B, p. 5)

**Internal evidence.** One circle near 62.5 s sits at about -25 dB; the other dips bottom out in samples at about -9 to -19.5 dB. The fitted curve reaches -23.7 dB. With GPI about 18 dB, -25 dB is -7 dB relative to unity, but -9 to -19.5 dB is +9 to -1.5 dB relative to unity. Sparse sampling of a sharp null explains scatter, so the true null may be deeper.

**Literature.** Not needed.

**Alternatives.** Sampling of a sharp null.

**Standard practice.** Quote a typical value with its spread (P-2).

**Strongest reading.** At least one sample shows -7 dB net deamplification; typical sampled minima are shallower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Minima from a densely sampled or phase-stepped trace with repeat statistics.
- **Summary:** Only one sample reaches -25 dB; the other sampled minima lie between about -9 and -19.5 dB.

### D-05: Cause of the uneven spacing

**Claim (verbatim).** "residual phase noise in the independent pump and probe synthesis chains, multiplied by their passive ×6 frequency multipliers, together with slow phase drift in the non-common paths before the directional coupler, causes Φ(t) to deviate slowly from linear growth." (Sec. III B, pp. 5-6)

**Internal evidence.** Spacings of the fitted-curve minima are 19.9, 18.4, 23.7, 18.4, 23.5 and 18.1 s (±0.4 s). After the first, short and long alternate, with pairs summing to 41.6-42.1 s, close to 1/δf. No drift measurement is shown.

**Literature.** Not needed.

**Alternatives.** A coherent component at Ω0, such as mixer carrier leakage, repeats every 1/δf and could cause such an alternation. This is a hypothesis: in the simplest linear form it would also make alternate maxima unequal, which is not seen.

**Standard practice.** Isolate the drift with a measurement (P-5).

**Strongest reading.** Something departs from uniform phase accumulation; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; App. A
- **Would settle it:** A longer record with pumps on and probe off, and with δf changed: a pattern with period 1/δf points to a coherent tone at Ω0.
- **Summary:** The spacings alternate short and long, which random or slow drift does not explain, and no test of the cause is shown.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
