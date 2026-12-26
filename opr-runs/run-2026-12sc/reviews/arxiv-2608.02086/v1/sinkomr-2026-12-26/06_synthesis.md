# Review of "Adaptive Spectroscopy of Fast Two-Level-System Dynamics in Superconducting Qubits"

| | |
|---|---|
| Paper | arXiv:2608.02086v1 (main text and supplement) |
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

The paper uses FPGA-based adaptive T1 estimation on flux-tunable transmons to map decay rate against frequency at about 1 s intervals, and finds defect features that jump within seconds. That observation stands, on two devices, as does a correlation between the tracked relaxation and gate error at one operating point. The weaker part is how the diffusing feature is quantified and compared. Its diffusivity comes from a fit that cannot distinguish diffusion from jumps between levels, which are visible in the map, and the "3 × 10²" factor compares a short-lag slope of one feature with hour-scale spreads of earlier ensembles. Smaller points: the reported state populations do not match the map, and one cited experiment sampled every 10 s, not every tens of minutes.

**In plain language.** The authors built a fast way to watch tiny material defects that disturb quantum bits, and they show these defects can change within seconds. Some of the numbers describing how, and how much faster than before, are less firm than presented.

## 2. What the paper establishes

- Frequency- and time-resolved relaxation maps with about 0.78 s per 500-point sweep (A-01, A-03).
- A defect feature that alternates between two frequencies, complementary in the raw map (B-01), on a timescale of seconds (B-02).
- Qualitatively similar jumps on three qubits of one device and one qubit of another (D-01, D-02, D-03).
- RB infidelity that follows the relaxation-limited trend on resonance and not off resonance (E-01, E-02, E-03), with an off-resonance control and a permutation test.
- Frequency-resolved dynamics at a timescale not mapped in the earlier work read here (F-01).
- A conditional outlook for control loops (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Diffusion and its diffusivity (C-01, C-02)

The Ornstein–Uhlenbeck MSD has the same form as that of a two-level jump process, and Fig. 2(b) shows jumps, so the fit does not show diffusion. D depends on a tracker whose penalty has no stated units; the track touches the window edge; in a reconstruction, D varied from 0.56 to 2.7 MHz² s⁻¹ with the penalty (levelling near 0.5 only at large values), although the paper's own grid (factor four in λ, units of its own) found 0.90–0.93. What would resolve it: recovery of known D from synthetic data with measured noise, and a comparison with a discrete-level model.

#### I-2: Comparison with conventional spectroscopy (C-04)

The factor 3 × 10² is arithmetically reproducible (0.93 against about 3.5 × 10⁻³ MHz² s⁻¹) [C-001, C-002], but the earlier values are ensemble spreads at lags of 15 minutes and more, while the present process saturates within about a minute. The paper converts the units, not the lag. The abstract also applies the factor to the telegraphic timescale, for which no conventional value is computed. What would resolve it: a like-for-like comparison, for example the same defect sampled slowly.

## 4. Minor and cosmetic points

- B-03: τsw = 2.20 +0.24/−0.22 s is one pipeline's posterior width. The paper's own count gives 3.59 s (Sec. IV calls 2.2 s "nominal"), and this review's reconstruction gives about 1.3 to 4.6 s across methods. "A few seconds" stands (B-02).
- B-04: the populations (0.52, 0.48) do not match Fig. 2(a), where the upper state is on about 73% of sweeps and the lower 24%. Eq. (S.2) subtracts the median over time, which removes most of the majority state (visible in Figs. S3 and S4(b)). In the reconstruction this changes populations and band correlation but not materially τsw, and no main-text conclusion uses the populations.
- C-05: Ref. [9], cited for sampling intervals of tens of minutes, used 10 s [C-003]; tens of minutes against 0.78 s would also be about three orders of magnitude, not two. The novelty (frequency resolution) is unaffected.
- A-02: the ">100× faster" figure is not shown for c = 0.1; a calculation gives about 60% relative error per map point. Ref. [27] used c ≈ 0.51 [C-005].
- B-05: a humped Allan deviation does not exclude several timescales.
- B-06: the Allan "confirmation" uses the hysteresis trajectory, which itself counts to 3.59 s.
- C-03: the robustness grid covers λ only from 5 to 20.
- C-06: an earlier spectrum took about 15–20 minutes; hours is a whole data set.
- F-03: for independent qubits, the probability of at least one TLS-limited qubit saturates; it does not grow exponentially.
- E-04 (cosmetic): Fig. S9 panel labels (0.118, −0.002) differ from the text (0.618, −0.0507) without explanation.
- The Fig. 2(b) data have a time step near 1.02 s, so "sub-second" does not describe every data set (noted in A-01).
- No data or code statement; no rule for choosing the features shown.

![Fig. 2(a) region before and after median subtraction](figures/median_subtraction.png)

*What to look at (B-04): the dense upper band (top panel) almost vanishes after the subtraction (bottom panel), while the sparse lower band survives. From the Fig. 2(a) image of Berritta et al., arXiv:2608.02086v1; cropped to 150–370 MHz below the top frequency, converted to a darkness scale, smoothed by one pixel and replotted; lower panel additionally median-subtracted.*

## 6. References

[30] and [49] support their use. [28], [17] and [27] support it in part (different lags; different waiting-time setting). [9] contradicts the sampling statement it is cited for. The DOI given for [17] returned no registry record, though the work exists as arXiv:2506.00193. All six were read as arXiv versions, not as published.

## 7. Methods

Sound: interleaved frequency check, independent priors per point, block bootstrap in place of fit covariance, an off-resonance control with a permutation test. Gaps: estimator precision and calibration unstated; median baseline contains the signal; no discrete-jump alternative and no tracker validation; cross-study comparison at unequal lags; no selection rule or data deposit.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Compare discrete-level and diffusive models, and validate the tracker on synthetic data with known D (I-1).
2. Measure or downsample to conventional intervals on the same defect (I-2).
3. Publish the Γ1 arrays, α, β, prior and posterior widths.
4. Redo the telegraph decoding with a baseline that excludes the signal.
5. Alternate on- and off-resonance RB runs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: sub-second frequency-resolved maps | established |
| B-02: switching in a few seconds | established |
| C-01: spectral diffusion | established in part |
| C-02: D ≈ 0.9 MHz² s⁻¹ | established in part |
| C-04: 3 × 10² faster than conventional | established in part |
| D-01: similar dynamics across devices | established |
| E-03: correlation with gate errors | established |
| F-01: previously inaccessible regime | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sub-second resolved maps | 2 | Supported | — | High |
| A-02 | More than 100× faster | 2 | Unsupported | Minor | Medium |
| A-03 | 1.5 ms per estimate | 1 | Supported | — | High |
| B-01 | One TLS switching between two frequencies | 2 | Supported | — | High |
| B-02 | Few-second switching | 2 | Supported | — | High |
| B-03 | τsw = 2.20 s with 68% interval | 2 | Partially Supported | Minor | Medium |
| B-04 | State populations 0.52 and 0.48 | 1 | Contradicted | Minor | High |
| B-05 | A single timescale, not a distribution | 2 | Unsupported | Minor | Low |
| B-06 | Allan deviation confirms the HMM rates | 2 | Partially Supported | Minor | High |
| C-01 | Feature undergoes diffusion | 2 | Partially Supported | Major | Medium |
| C-02 | D ≈ 0.9 MHz² s⁻¹ | 2 | Partially Supported | Major | Medium |
| C-03 | D insensitive to analysis choices | 1 | Partially Supported | Minor | Low |
| C-04 | 3×10² times faster than conventional spectroscopy | 3 | Partially Supported | Major | High |
| C-05 | Earlier sampling: tens of minutes | 1 | Contradicted | Minor | High |
| C-06 | Conventional spectroscopy needs hours | 1 | Partially Supported | Minor | High |
| D-01 | Similar dynamics across devices | 2 | Supported | — | Medium |
| D-02 | Mixed regime on Q3 | 1 | Supported | — | High |
| D-03 | Device B: three configurations | 1 | Supported | — | Medium |
| E-01 | RB follows the relaxation-limited trend | 2 | Supported | — | Medium |
| E-02 | Correlation on and off the TLS | 2 | Supported | — | Medium |
| E-03 | TLS-induced fluctuations correlate with gate errors | 2 | Supported | — | Medium |
| E-04 | Correlation printed in Fig. S9 panel | 1 | Partially Supported | Cosmetic | High |
| F-01 | Previously inaccessible regime | 3 | Supported | — | Medium |
| F-02 | Could feed control loops | 1 | Supported | — | Medium |
| F-03 | Probability of a TLS-limited qubit grows exponentially | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. V. Klimov et al., Fluctuations of Energy-Relaxation Times in Superconducting Qubits, Phys. Rev. Lett. 121, 090502 (2018) | full_text | confirmed |
| C-002 | S. Weeden et al., Statistics of Strongly Coupled Defects in Superconducting Qubits, arXiv:2506.00193 (2025) | full_text | confirmed |
| C-003 | S. Schlör et al., Correlating Decoherence in Transmon Qubits: Low Frequency Noise by Single Fluctuators, Phys. Rev. Lett. 123, 190502 (2019) | full_text | confirmed |
| C-004 | M. Carroll et al., Dynamics of superconducting qubit relaxation times, npj Quantum Information 8, 132 (2022) | full_text | confirmed |
| C-005 | F. Berritta et al., Real-time adaptive tracking of fluctuating relaxation rates in superconducting qubits, arXiv:2506.09576 (2025) | full_text | confirmed |
| C-006 | P. J. J. O'Malley et al., Qubit Metrology of Ultralow Phase Noise Using Randomized Benchmarking, Phys. Rev. Applied 3, 044009 (2015) | full_text | confirmed |

## Appendix C: Limits of this review

- The Γ1 arrays, code, α, β and prior were not available. Reanalyses use colour-clipped images embedded in the PDF; they indicate direction and size of effects, not replacement values.
- Removing or replacing the median baseline did not materially change τsw in the reconstruction.
- The tracker test could not use the paper's units for λ.
- All outside sources were read as arXiv versions; the published versions were not opened.
- Refs. [29] and [31], cited with others for hour-scale diffusion, were checked for their records only.
- No search for further prior work on fast TLS dynamics beyond the paper's references and three web searches.
