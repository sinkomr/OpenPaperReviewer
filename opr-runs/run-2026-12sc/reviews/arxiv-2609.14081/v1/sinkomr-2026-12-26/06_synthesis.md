# Review of "Broadband Purcell Filter for Fast Superconducting Qubit Reset and Readout"

| | |
|---|---|
| Paper | arXiv:2609.14081v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a distributed coplanar-waveguide Purcell filter with two notches, a readout passband and an added reset mode, and reports for one flip-chip transmon a Purcell limit above 1 ms, 500 ns readout without a parametric amplifier and a 100 ns reset. The core demonstration holds in a narrower form. No finding is Critical. The main limits are that the quoted 1.2 GHz band includes about 0.25 GHz that only simulation covers, the seventy-fold dephasing comparison comes from a separate sample with an unstated photon calibration and a slope far from theory, and no interaction between qubits is measured. One caption value, the 17.6 ns reset envelope, is contradicted by the plotted data; it does not change the measured 100 ns result.

**In plain language.** The authors built an on-chip filter meant to keep a qubit from leaking energy while still letting it be read and reset quickly. For one qubit this works well. Some of the wider statements, about the frequency range covered, about protection between neighbouring qubits and about scaling, go further than what was measured.

## 2. What the paper establishes

- Two notches and a reset mode appear in measured transmission as designed (A-01, A-02), and the simulated compensation keeps the readout frequency fixed (A-06).
- Q1 has T1 near 35 µs in the protected band (B-01), and the extracted Purcell limit follows the circuit simulation over about five decades (B-02). It exceeds 1 ms from about 4.71 to 5.63 GHz (part of B-04).
- A 100 ns reset leaves 0.37 % excited-state assignment in single-shot readout, with a ground-state control (C-06).
- The swap is underdamped as expected (C-03), and residual thermal photons in the reset resonator should cause little dephasing (C-10).
- Readout in 500 ns without a parametric amplifier, about 96 % mean assignment fidelity (D-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 1.2 GHz band is partly simulation (B-04)

The abstract says the authors "experimentally demonstrate" 1 ms across 1.2 GHz; Sec. III gives 4.7–5.9 GHz. Q1 cannot be tuned above 5.664 GHz (Table I), and the extracted points in Fig. 3 run from about 4.25 to 5.63 GHz, crossing 1 ms at 4.71 GHz. The measured span above 1 ms is 0.92 ± 0.04 GHz (reading uncertainty). The simulation reaches 5.85 GHz. Quoting the two ranges separately resolves it.

![Fig. 3 of the paper, cropped](figures/fig3_band.png)

*Orange circles (extracted Purcell limit) stop near 5.63 GHz; only the dashed simulation continues to the 1 ms crossing near 5.85 GHz. From Fig. 3 of Zhao et al., arXiv:2609.14081v1; cropped, otherwise unchanged.*

#### I-2: The seventy-fold dephasing comparison (C-09)

Fig. 4(e) comes from a separate sample (κrst/2π = 14.4 MHz, χrst/2π = 0.16 MHz). The standard result Γφ/n̄ = κ(2χ)²/(κ² + (2χ)²) [C-002, C-003] gives 0.045 µs⁻¹ for the reset resonator; 1.02 µs⁻¹ is measured, about 23 times more. The readout slope of 70.4 µs⁻¹ needs a readout linewidth of at least 11 MHz, and that sample's value is not given (Q1's is 7.58 MHz). The calibration of added photons is not described. The factor of 70 is what was plotted, but it cannot yet be tied to the stated parameters. The excess is on the reset side, which would make the suppression conservative only if the photon calibration of both lines is right. Reporting both resonators' κ and χ and the Stark-shift calibration would settle it. C-10 is unaffected: both theory and the measured slope give little dephasing.

#### I-3: Suppression of qubit–qubit interaction is not shown (C-01)

Dedicated reset resonators are said to suppress filter-mediated interactions. No coupling, ZZ or crosstalk is measured or calculated. The resonators still share one filter. A two-qubit measurement, or the transfer impedance from the circuit of Fig. 9, would settle it.

#### I-4: Independence and scalability go beyond one qubit (A-07, D-02)

Reset and readout frequencies can be moved nearly independently in simulation, but linewidths are tied to the stub and compensation lengths (Appendix B), only one design is measured, no multiplexed or simultaneous operation is shown, and no qubit coherence is measured after a reset. The narrower statement, a compact filter giving protection, fast readout and fast reset to one qubit, stands.

## 4. Minor and cosmetic points

- C-02 (Contradicted): the caption gives a 17.6 ns decay of the swap trace and κrst/2π ≈ 18 MHz from it. The oscillation maxima (read from the vector data of Fig. 10, the same trace as the red curve of Fig. 4(c)) are 0.58 at 24 ns, 0.38 at 38 ns and 0.12 at 66 ns, against 0.26, 0.11 and 0.023 for exp(−t/17.6 ns). Fits give 25–30 ns. Flux-pulse detuning may explain this; a fit with detuning would show whether κrst is as quoted. The 100 ns histogram stands (C-06).

![Fig. 10 of the paper, cropped](figures/fig10_envelope.png)

*Orange maxima near 24, 38 and 66 ns; compare 0.26, 0.11 and 0.02 expected for a 17.6 ns envelope. From Fig. 10 of Zhao et al., arXiv:2609.14081v1; cropped, otherwise unchanged.*

- A-03: upper notch quoted as 5.6 GHz, ≈5.46 GHz (Fig. 3) and ≈5.55 GHz (Fig. 7).
- A-04, A-05: band linewidths and the 800 MHz bandwidth have no extraction method or definition.
- B-03: one power calibration over 4.25–5.63 GHz without a line-flatness check [C-001].
- B-05: multiplexed readout not demonstrated.
- B-06: Fig. 8 period is about 124 MHz, not 110 MHz.
- B-07: drive-line loss is part, not all, of the T1 limit.
- C-04, C-05: residual near 90 ns and at the 20 ns setting is at the few-percent level.
- C-07: the residual's sources are not separated.
- C-11: "eliminating the need to wait" for photon depletion is not measured; Sec. IV's "may allow" is the supported wording.
- C-08: the filter comparison spans two cool-downs.
- D-03, D-04: comparisons with earlier designs are worded more strongly than the sources read.
- References [11] and [33] are the same paper; [4] and [5] lack authors and titles.
- Sec. I gives an approximately 20 ns decay constant and Sec. IV says 100 ns is more than ten decay times; the two use different definitions (1/κ ≈ 8.8 ns, 2/κ ≈ 17.7 ns).

## 6. References

[11]/[33] supports the extraction method and also shows the attenuation check the paper omits [C-001]. [39] supports the protocol and supplies the formula used in I-2 [C-002]. [31] names crosstalk as a concern [C-005]. For [30] and [40] the preprints do not contain the specific statements (stray interactions; drive–T1 anticorrelation) and the published versions were not opened [C-004, C-006].

## 7. Methods

The extraction method is established and its agreement with simulation is good; the drive-line transfer function is missing. The reset study has a ground-state control and a chevron, but no fit, shot number or uncertainty. The dephasing study lacks calibration and parameters for its sample. Nothing is measured on two qubits. No data or code statement is given.

## 8. What would settle the open questions

1. Parameters (κ, χ of both resonators), n̄add calibration and Stark-shift slopes for the dephasing sample (I-2).
2. ZZ or exchange between neighbouring qubits, or the calculated transfer impedance (I-3).
3. Separate measured and simulated band widths, and a drive-line transfer function (I-1).
4. Simultaneous readout and reset of several qubits (I-4).
5. A fit of the swap trace with detuning, residual against duration with many shots, and coherence after reset (C-02, C-04, C-11).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: two notches give broadband protection | established |
| A-02: reset stub creates a reset mode | established |
| A-07: reset and readout independently optimized | established in part |
| B-04: 1 ms over 1.2 GHz, experimentally | established in part |
| C-01: dedicated resonators, interactions suppressed | established in part |
| C-06: 100 ns reset, 99.6 % | established |
| C-09: 70-fold lower dephasing | established in part |
| D-01: 500 ns readout without JPA | established |
| D-02: scalable solution to the trade-off | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | two notches give broadband protection | 1 | Supported |  | High |
| A-02 | reset stub creates a low-frequency mode | 1 | Supported |  | High |
| A-03 | notch frequencies | 1 | Partially Supported | Minor | High |
| A-04 | band linewidths | 1 | Partially Supported | Minor | Low |
| A-05 | readout bandwidth up to 800 MHz | 2 | Unsupported | Minor | Medium |
| A-06 | compensation of the readout frequency | 1 | Supported |  | Medium |
| A-07 | reset and readout independently optimized | 2 | Partially Supported | Major | Medium |
| B-01 | measured T1 near 35 µs | 1 | Supported |  | High |
| B-02 | extracted T1,P agrees with simulation | 2 | Supported |  | Medium |
| B-03 | one-point power calibration | 2 | Partially Supported | Minor | High |
| B-04 | 1 ms over 1.2 GHz, experimentally | 2 | Partially Supported | Major | High |
| B-05 | multiplexed readout bandwidth | 2 | Partially Supported | Minor | Medium |
| B-06 | oscillation period and its cause | 1 | Partially Supported | Minor | High |
| B-07 | T1 limited by the drive line | 2 | Partially Supported | Minor | Medium |
| C-01 | dedicated resonators suppress qubit interactions | 2 | Partially Supported | Major | High |
| C-02 | swap envelope and reset-resonator linewidth | 1 | Contradicted | Minor | High |
| C-03 | underdamped swap | 1 | Supported |  | High |
| C-04 | excitation reaches baseline within 100 ns | 1 | Partially Supported | Minor | High |
| C-05 | 20 ns reset at the first minimum | 2 | Partially Supported | Minor | Medium |
| C-06 | 100 ns reset with 99.6 % efficiency | 2 | Supported |  | Medium |
| C-07 | origin of the residual population | 2 | Unsupported | Minor | High |
| C-08 | effect of the high-pass filters | 2 | Partially Supported | Minor | High |
| C-09 | seventy-fold lower dephasing sensitivity | 2 | Partially Supported | Major | Medium |
| C-10 | mismatch protects against residual photons | 1 | Supported |  | Medium |
| C-11 | no need to wait for depletion | 2 | Partially Supported | Minor | Medium |
| D-01 | 500 ns readout without JPA | 1 | Supported |  | High |
| D-02 | scalable solution resolving the trade-off | 2 | Partially Supported | Major | Medium |
| D-03 | design flexibility beyond earlier multimode filters | 2 | Partially Supported | Minor | Medium |
| D-04 | stray interactions in previous architectures | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sunada et al. (2022) | full text (preprint) | confirmed |
| C-002 | Yan et al. (2016) | full text (preprint) | confirmed |
| C-003 | Wang et al. (2019) | full text (preprint) | confirmed |
| C-004 | Ding et al. (2025) | full text (preprint) | confirmed |
| C-005 | Gu et al. (2025 preprint) | full text (preprint) | confirmed |
| C-006 | Houck et al. (2008) | full text (preprint) | confirmed |
| C-007 | McEwen et al. (2021) | full text (preprint) | confirmed |

## Appendix C: Limits of this review

All outside sources were read as arXiv preprints. No raw data or code is available. Values read from figures carry the stated reading uncertainties; the shot number of 3000 is an inference from histogram bin heights and percentages. No circuit simulation was rerun. References not on the reading list were checked by record only or not at all.
