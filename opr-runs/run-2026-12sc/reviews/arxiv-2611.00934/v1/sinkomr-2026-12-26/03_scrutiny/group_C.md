# Phase 3: Group C, Calibration and squeezing

### C-01: Squeezing is demonstrated

**Claim (verbatim).** "Here, we demonstrate single-mode squeezing in a flux-tunable, dual-pump Traveling-Wave Parametric Amplifier" (Abstract; Figs. 4-6)

**Internal evidence.** Fig. 4 shows phase-dependent ON−OFF histograms. Figs. 5 and 6 show the minimum quadrature below the pump-off reference over a wide, continuous power range, starting from vacuum at low power and returning above it at high power. Purity (Fig. 10) tends to 1 at low power and stays below 1, so S−·S+ ≥ 1 (P-9). From E11, at flux 0.0, S− = 0.565 and μ = 0.668 give S+ = 3.97 (6.0 dB); a loss-only model then needs transmission η ≈ 0.5, a plausible value.

**Literature.** Dual-pump degenerate squeezing was shown before in a dispersion-engineered TWPA [C-001], with the same interleaved 10 µs ON/OFF scheme.

**Alternatives.** A pump-induced drop of output-chain gain would also lower ON noise. With n_add = k_B·2.97 K/(h·5.15 GHz) = 12.0 photons, faking the minima needs only 0.054 dB (flux 0.5) or 0.075 dB (flux 0.0) of compression: Δ(S−)/2/(12.0+0.5). Pumps pass the 4 K and room-temperature amplifiers before any filter (Fig. 7). Against this: compression acts equally on both quadratures and should be tiny at the lowest powers, where squeezing already appears; the smooth, pure-state-like onset is not what a threshold-like compression gives. No direct control is shown.

**Standard practice.** A pumps-on, no-squeezing control (pumps detuned so 5.15 GHz is not the degenerate point) would settle it (P-6, P-16). It is desirable, not required for the qualitative result.

**Strongest reading.** Single-mode (quadrature) squeezing of the measured field is observed; its absolute depth is treated in C-02 and C-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 5, 6, 10; C-001
- **Summary:** Phase-dependent noise below the pump-off level follows power smoothly at both biases.

### C-02: Depth at zero flux

**Claim (verbatim).** "it reaches −2.48 ± 0.18 dB at approximately 3 dB gain" (Abstract; Sec. IV; Sec. V; Figs. 5-6)

**Internal evidence.** The value matches Figs. 5 and 6 at flux 0.0. It follows from E8 with Gsys from Fig. 8. The normalization divides noise power by Gsys·h·fs·BW, so ON−OFF scales inversely with the bandwidth used. The calibration uses 1 MHz; the squeezing acquisition only says "up to 1 GS/s, with an effective bandwidth set by the applied filtering". The Fig. 4 difference histograms imply a quadrature σ ≈ 1.8 mV (read to about ±20 %). Into 50 Ω that is σ²/R ≈ 6×10^-8 W (twice that for an rms convention), against k_B·1 MHz·Gsys·(Tadd+T) ≈ 2.3×10^-10 W: 300 to 600 times more, as for a bandwidth of hundreds of MHz. Appendix B gives Presto an instantaneous bandwidth of 500 MHz, so the histograms are probably of unfiltered samples; that explains the voltage scale, but then the data span far more than the 1 MHz at which Gsys was calibrated. The paper does not say how the two are matched or which temporal mode is measured. Uncertainty: propagating σ(Gsys) = 0.26 dB alone gives σ = 0.26·(1/S − 1) = 0.20 dB (quoted 0.18); systematic terms (thermometry, reference plane, chain gain ON versus OFF, 0.075 dB would equal the whole signal) are absent.

**Literature.** Calibrating against an in-situ noise source and stating the measurement bandwidth is the practice in [C-001] (125 kHz).

**Alternatives.** See C-01. A bandwidth mismatch would rescale the value in either direction.

**Standard practice.** P-13, P-14, P-15.

**Strongest reading.** Squeezing of order 1–3 dB; the stated value and error bar hold if the calibration bandwidth and reference plane apply to the data, which the paper does not show.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Figs. 4, 7, 8, App. C, E; C-001
- **Would settle it:** State the demodulation filter and noise bandwidth, show the pump-off noise power against the Fig. 8 intercept, and add the systematic budget with a pumps-on control.
- **Summary:** The value rests on an unstated acquisition bandwidth and a fit-only uncertainty without systematics.

### C-03: Depth at half flux

**Claim (verbatim).** "The strongest measured squeezing was −1.62 ± 0.20 dB at Φext /Φ0 = 0.5" (Abstract; Sec. IV; Sec. V; Figs. 5-6)

**Internal evidence.** The value matches Figs. 5 and 6 at flux 0.5. It follows from E8 with Gsys from Fig. 8. The normalization divides noise power by Gsys·h·fs·BW, so ON−OFF scales inversely with the bandwidth used. The calibration uses 1 MHz; the squeezing acquisition only says "up to 1 GS/s, with an effective bandwidth set by the applied filtering". The Fig. 4 difference histograms imply a quadrature σ ≈ 1.8 mV (read to about ±20 %). Into 50 Ω that is σ²/R ≈ 6×10^-8 W (twice that for an rms convention), against k_B·1 MHz·Gsys·(Tadd+T) ≈ 2.3×10^-10 W: 300 to 600 times more, as for a bandwidth of hundreds of MHz. Appendix B gives Presto an instantaneous bandwidth of 500 MHz, so the histograms are probably of unfiltered samples; that explains the voltage scale, but then the data span far more than the 1 MHz at which Gsys was calibrated. The paper does not say how the two are matched or which temporal mode is measured. Uncertainty: propagating σ(Gsys) = 0.26 dB alone gives σ = 0.26·(1/S − 1) = 0.12 dB (quoted 0.20); systematic terms (thermometry, reference plane, chain gain ON versus OFF, 0.054 dB would equal the whole signal) are absent.

**Literature.** Calibrating against an in-situ noise source and stating the measurement bandwidth is the practice in [C-001] (125 kHz).

**Alternatives.** See C-01. A bandwidth mismatch would rescale the value in either direction.

**Standard practice.** P-13, P-14, P-15.

**Strongest reading.** Squeezing of order 1–3 dB; the stated value and error bar hold if the calibration bandwidth and reference plane apply to the data, which the paper does not show.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Figs. 4, 7, 8, App. C, E; C-001
- **Would settle it:** State the demodulation filter and noise bandwidth, show the pump-off noise power against the Fig. 8 intercept, and add the systematic budget with a pumps-on control.
- **Summary:** The value rests on an unstated acquisition bandwidth and a fit-only uncertainty without systematics.

### C-04: System gain and added noise

**Check.** From Fig. 8: −66.35 dBm at 0.11 K and −65.01 dBm at 1.25 K give a slope of 7.3×10^-11 W/K, so G = 67.25 dB, and Tadd ≈ 3.1 K, within the quoted uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8, Eqs. (C1)-(C5)
- **Summary:** The slope and intercept of Fig. 8 reproduce both values.

### C-05: Vacuum input

**Check.** h·fs/k_B = 0.247 K, so n = 1/(e^12.4 − 1) ≈ 4×10^-6 at 20 mK; Fig. 7 shows heavy cold attenuation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Summary:** At 20 mK and 5.15 GHz the occupation is about 4×10^-6.

### C-06: ON-OFF reconstruction

**Check.** E8 follows from E6 and E7. The text states that it assumes unchanged chain gain and added noise; that assumption is examined under C-01 to C-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (E6)-(E8)
- **Summary:** Algebra is correct under the assumptions the text states.

### C-07: Dominant uncertainty

**Claim (verbatim).** "The uncertainties are dominated by the system-gain calibration Gsys ." (Sec. IV)

**Internal evidence.** With E8, S − 1 scales as 1/Gsys, so σ(S in dB) = σ(Gsys in dB)·(1/S − 1). For S = 0.565 (−2.48 dB) this is 0.26 × 0.77 = 0.20 dB; for S = 0.689 (−1.62 dB), 0.26 × 0.45 = 0.12 dB. The quoted values are 0.18 and 0.20 dB, in the reverse order. At a common level of −1 dB, Fig. 6 bars are about ±0.17 dB (flux 0.5) and ±0.09 dB (flux 0.0); gain alone predicts 0.07 dB.

**Literature.** Not needed.

**Alternatives.** A second contribution (scatter between runs, a different calibration at half flux) may be present; none is described.

**Standard practice.** List the uncertainty components (P-13).

**Strongest reading.** Gain calibration dominates at flux 0.0; at flux 0.5 another, unnamed term of similar or larger size enters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Eqs. (C5), (E8)
- **Would settle it:** A table of uncertainty components for each flux.
- **Summary:** Holds at zero flux; at half flux gain error explains only about 0.12 of 0.20 dB.

### C-08: Circular off, elliptical on

**Check.** The upper panels look nearly circular by eye, as expected for a few-percent variance change on 12 noise photons; the difference panels show the anisotropy plainly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The ON-OFF difference histograms show clear anisotropy at both biases.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
