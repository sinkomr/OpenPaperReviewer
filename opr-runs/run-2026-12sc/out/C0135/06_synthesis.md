# Review of "Single-Mode Squeezing Using Degenerate Four-Wave Mixing in a Dual-Pump TWPA"

| | |
|---|---|
| Paper | arXiv:2611.00934, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-mode squeezing at 5.15 GHz from a reversed-Kerr SNAIL travelling-wave amplifier pumped at 3.8 and 6.5 GHz, at two flux biases: −2.48 ± 0.18 dB (zero flux) and −1.62 ± 0.20 dB (half flux). The observation of squeezing holds: phase-dependent noise appears, deepens and disappears smoothly with pump power. The depths are established in part: the noise bandwidth behind them is not tied to the calibration, and the error bars contain no systematic terms. The argument about balanced pumps is weaker than stated, because the half-flux "balanced" trajectory is an equal-power line on which single-pump gains differ by up to about 5 dB at high power. No finding is Critical.

**In plain language.** The device does reduce microwave noise below the empty-space level in one phase of the wave. Exactly how far below depends on calibration details the paper does not give. The explanation that matching the two pumps' strengths matters most is only partly shown.

## 2. What the paper establishes

- Single-mode (quadrature) squeezing is observed with this device at two flux biases (C-01), with a clear ON/OFF anisotropy (C-08) and a vacuum input (C-05).
- Squeezing turns around while dual-pump gain keeps rising (D-02), and different pump cuts reach similar minima (D-03).
- The system gain and added noise follow from the shown thermal sweep (C-04); the reconstruction formula is correct under its stated assumptions (C-06); no internal-loss correction inflates the values.
- The coupled-mode algebra and the loss and imbalance models are correct (A-02, E-03, E-04), with parameters missing.
- The paper states that the origin of the high-power upturn is open (D-05) and that residual three-wave mixing is not excluded (F-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The squeezing depths rest on an unstated bandwidth and an incomplete error budget (C-02, C-03)

The reconstruction divides ON−OFF noise power by Gsys·h·fs·BW. The calibration uses BW = 1 MHz (App. C); the squeezing data are described only as sampled at "up to 1 GS/s" with a bandwidth "set by the applied filtering" (Sec. III.B). The voltage scale of the Fig. 4 difference histograms (σ ≈ 1.8 mV, read to about ±20 %) implies 300 to 600 times the noise power of the 1 MHz calibration. This may be handled correctly in the analysis, but the paper does not show it. With n_add = 12 photons, 0.054 dB (half flux) or 0.075 dB (zero flux) of pump-induced gain compression would equal the whole signal; pumps pass both amplifier stages before any filter (Fig. 7), and no control is shown. The onset at very low power argues against compression explaining the effect, which is why the observation itself stands. Resolve with the bandwidth and mode definition, the pump-off noise level against Fig. 8, and a detuned-pump control.

#### I-2: Gain balance is only partly what the data test (B-02, D-01, D-04)

The star trajectory of Fig. 3(a) is P1 = P2. Fig. 9(a) gives single-pump gains on it of 1.1 and 0.5 dB at −77 dBm per pump, 2.5 and 1.1 dB at −75.5 dBm, and 8.5 and 3.6 dB at −72.5 dBm. The half-flux sweep is therefore roughly balanced at low power only. Fig. 6(a) colours its points as 4 dB or more unbalanced from about −73 dBm total, where Fig. 9(a) gives about 1 dB; the paper does not explain the difference. So the statement that the half-flux upturn persists under balanced gains is not shown (it is at zero flux). At the optima Fig. 9(a) gives differences under 1 dB, but the three trajectories meet in the same region, so balance is not isolated as the cause. The cited dual-pump work [19] chooses pumps to maximize dual-pump gain and minimize single-pump gain (read in its preprint). Resolve with the pump powers and imbalance values behind Fig. 6(a), and cuts of Fig. 5 at constant total power plotted against imbalance.

## 4. Minor and cosmetic points

- A-03: at equal power the half-flux dual-pump mismatch is above the single-pump one in Fig. 2; the sentence holds only against the single-pump saturation value.
- A-04: the plotted half-flux and zero-flux mismatches give about 12 and −18 rad over 700 cells near the optima; circuit parameters and coupling strength are needed to check the calculation.
- B-04: at (−77, −77) dBm Fig. 6(a) reads about 7 dB while the phase sweep of Fig. 3(c) peaks at 3.8 dB; state the probe phase behind the quoted 5.5 dB.
- F-04: single-pump gain is only a proxy for pump intensity, and the cited work suppresses it rather than balancing it.
- C-07: gain error alone predicts 0.20 dB at −2.48 dB and 0.12 dB at −1.62 dB; the quoted 0.18 and 0.20 dB do not follow that pattern.
- E-01: purities inherit the calibration; anti-squeezing levels (about 4.4 and 6.0 dB by inversion) are not quoted.
- F-01: "typically … three-wave mixing" is too broad for travelling-wave devices.
- F-03: refs. [10–12] are cited for two-mode squeezing; they report single-mode squeezing or none.
- F-05: frequency freedom is expected from the design but untested for squeezing.
- The current-to-power convention behind "−79 dBm (0.5 µA)" is not stated (A-05).
- Fig. 10 labels the star trajectory "Diagonal: P1 = P2"; its dotted line in (b) sits near −71 dBm against −72 dBm in Fig. 6(b). Fig. 11's caption says orange for a pink curve.

## 6. References

[17] supports the phase-matching mechanism and ripple claims (preprint read). [19] supports the dual-pump scheme and the extinction comparison, but not comparable single-pump gains as the way to choose pumps (preprint read). [36] supports the mention of spurious tones (abstract). [10], [11], [12] do not support the two-mode sentence (preprints read). [26] was not opened. Relevant uncited work: Chatterjee et al., doi:10.1103/9yqx-y9q5, three-wave-mixing squeezing of about 3 dB in an alternating-flux SNAIL TWPA (preprint read).

## 7. Methods

Sound: in-situ thermal calibration with a shown fit; interleaved ON/OFF pulses with transients removed; independent single-pump gain calibrations; error bars on squeezing and purity. Gaps: acquisition bandwidth and mode, control for chain-gain change, reference plane of pump powers, probe phase for gain, systematic uncertainties, model parameters, data only on request.

## 8. What would settle the open questions

The first two items resolve the most.

1. Noise bandwidth, demodulation filter and mode definition; pump-off noise power compared with Gsys·k_B·BW·(Tadd + T).
2. A detuned-pump control at the operating powers.
3. Constant-total-power cuts of Fig. 5 against measured imbalance, and a truly gain-balanced trajectory at half flux.
4. Probe phase for Figs. 3(a,b) and 6, and a repeat of Fig. 3(c) at the same session.
5. Circuit parameters, χ and Δk·N at the operating points.
6. An uncertainty table with anti-squeezing values.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: single-mode squeezing demonstrated | established |
| C-02: −2.48 dB at zero flux | established in part |
| C-03: −1.62 dB at half flux | established in part |
| D-01: optimum along balanced gains | established in part |
| D-02: optimum not at highest gain | established |
| F-09: architecture as a squeezing platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reversed-Kerr mechanism | 1 | Supported | none | High |
| A-02 | Model of coupling and mismatch | 1 | Supported | none | High |
| A-03 | Dual against single-pump mismatch | 1 | Partially Supported | Minor | Medium |
| A-04 | Phase matching preserved | 2 | Partially Supported | Minor | Medium |
| A-05 | Simulated single-pump profiles at half flux | 1 | Supported | none | Medium |
| A-06 | Simulated profiles at zero flux | 1 | Supported | none | Medium |
| B-01 | Maximum dual-pump gains | 1 | Supported | none | High |
| B-02 | Balanced-gain star trajectory | 1 | Partially Supported | Major | Medium |
| B-03 | Phase-sensitive extinction | 1 | Supported | none | High |
| B-04 | Gain at the squeezing optima | 1 | Partially Supported | Minor | Medium |
| C-01 | Squeezing is demonstrated | 2 | Supported | none | Medium |
| C-02 | Depth at zero flux | 2 | Partially Supported | Major | Medium |
| C-03 | Depth at half flux | 2 | Partially Supported | Major | Medium |
| C-04 | System gain and added noise | 1 | Supported | none | High |
| C-05 | Vacuum input | 1 | Supported | none | High |
| C-06 | ON-OFF reconstruction | 1 | Supported | none | High |
| C-07 | Dominant uncertainty | 1 | Partially Supported | Minor | Medium |
| C-08 | Circular off, elliptical on | 1 | Supported | none | High |
| D-01 | Optimum along balanced gains | 2 | Partially Supported | Major | Medium |
| D-02 | Optimum is not at highest gain | 1 | Supported | none | High |
| D-03 | Cuts reach similar minima | 1 | Supported | none | High |
| D-04 | Persistence at high power with balance | 2 | Partially Supported | Major | Medium |
| D-05 | Origin of the upturn is open | 1 | Supported | none | High |
| D-06 | Phase matching as a partial cause | 1 | Supported | none | Medium |
| D-07 | Flux dependence of the operating point | 1 | Supported | none | Medium |
| E-01 | Purity at the optima | 1 | Partially Supported | Minor | Medium |
| E-02 | Purity trend | 1 | Supported | none | High |
| E-03 | Model of pump imbalance | 1 | Supported | none | Medium |
| E-04 | Loss alone gives no upturn | 1 | Supported | none | High |
| F-01 | Typical route to single-mode squeezing | 1 | Partially Supported | Minor | Medium |
| F-02 | Dual pump separates the pumps | 1 | Supported | none | High |
| F-03 | Citations for two-mode squeezing in JPAs | 1 | Unsupported | Minor | High |
| F-04 | Balanced single-pump gains as criterion | 2 | Partially Supported | Minor | Medium |
| F-05 | Freedom of frequency choice | 2 | Partially Supported | Minor | Medium |
| F-06 | Reduced gain ripples | 1 | Supported | none | High |
| F-07 | Extinction against earlier reports | 1 | Supported | none | High |
| F-08 | Residual three-wave mixing | 1 | Supported | none | Medium |
| F-09 | Platform claim | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qiu et al., Nat. Phys. 19, 706 | full_text (preprint) | confirmed |
| C-002 | Ranadive et al., Nat. Commun. 13, 1737 | full_text (preprint) | confirmed |
| C-003 | Levochkina et al., IEEE TASC (2026) | abstract | confirmed |
| C-004 | Shaw et al., arXiv:2603.14123 | full_text | confirmed |
| C-005 | Chatterjee et al., doi:10.1103/9yqx-y9q5 | full_text (preprint) | confirmed |
| C-006 | Malnou et al., Phys. Rev. Applied 9, 044023 | full_text (preprint) | confirmed |
| C-007 | Krantz et al., New J. Phys. 15, 105002 | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- Published versions of [C-001], [C-002], [C-005], [C-006], [C-007] were not opened; preprints were read, in the parts relevant to the claims.
- Ref. [26] and refs. without identifiers were not opened or checked. Sources named in the paper but not relied on were checked for record only.
- No raw data or code; values from plots carry the reading uncertainties given.
- The bandwidth estimate from Fig. 4 (σ read to about ±20 %) assumes its mV axes are volts at the digitizer in 50 Ω.
- Internal loss of the TWPA and chain compression could not be evaluated from the paper.
