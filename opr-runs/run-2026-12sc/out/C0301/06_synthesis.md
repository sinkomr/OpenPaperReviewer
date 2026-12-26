# Review of "Parametric amplification in a Kerr Oscillator based on Ne FIB Nanobridges"

| | |
|---|---|
| Paper | arXiv:2608.29435v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a coplanar resonator terminated by a Nb nanobridge SQUID at 15 mK: a pumped frequency shift giving a Kerr factor of about 2 mHz per photon, measurable up to 2.48 mT, and, with a red-detuned pump, an idler resonance and up to 15 dB transmission gain. The observations themselves stand. Two things do not stand as written. The agreement with the Kerr model is qualitative: with the paper's own parameters the model misses the signal-dip depth and the bandwidth at the gain point. And the attribution of the gain to the nanobridges is not shown: the photon numbers and frequency shifts at the operating point exceed what the stated bridges can supply as Josephson elements at zero flux, on assumptions this review states, and no control or flux dependence separates other power-dependent effects.

**In plain language.** The authors built a tiny superconducting circuit and showed that, when driven with a strong microwave tone, it can boost a weak signal about thirtyfold in power. That part is clearly seen. Their mathematical model matches the general shape of the data but not the details. It is also not yet shown that the special nanoscale bridges, rather than something else in the circuit, produce the amplification.

## 2. What the paper establishes

- A blue-detuned pump pulls the resonance down, and fits give |K|/2π of about 2 mHz per photon at zero field (B-01; B-02 to within an unstated power calibration). The fits follow the data at three fields (B-04), and the pumped response persists at 2.48 mT (B-05, B-06).
- Beyond a pump threshold an idler resonance with net gain appears, seen on the VNA and as a generated tone on a spectrum analyser (C-01, C-02, C-03).
- Stepping the pump down reaches a regime with 15 dB gain over the off-resonant baseline and a −3 dB width of about 316 kHz (D-01 to D-05). Both numbers recompute from Fig. 4(b).
- The linearised signal–idler equations are correct (E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model agrees qualitatively, not quantitatively (E-01, E-02)

Fig. 4(c) reproduces the jump pump frequency (5.62587 GHz against about 5.62586 GHz measured) and the tracking of the two features. Running Eqs. 3–6 with the caption's parameters, this review finds near the jump a signal dip of about 0.5 dB below baseline, where Fig. 4(b) shows 10–15 dB, and at 15 dB gain a width of about 165 kHz against 316 kHz. The fading dip is visible in Fig. 4(c) against Fig. 4(a). The introduction's "quantitatively reproduced" is contradicted by these panels; Sec. 3.3 itself claims only the same qualitative features. Overlaid line cuts, with a pump-dependent loss if needed, would resolve it.

#### I-2: Origin of the gain in the nanobridges is not established (D-06)

At the gain point the paper's parameters need about 4.1 × 10^8 intracavity photons, 13 times the largest number at which K was fitted. Assumptions: λ/4 resonator of 50 Ω (not stated in the paper), two bridges of 330 µA each, sinusoidal or series-inductance-skewed current–phase relation. Then:

- Peak current: I0 = √(4 nc h f / Ltot), Ltot = 2.2 nH, gives 1.7 mA against a SQUID critical current of 0.66 mA. This depends on the on-chip power: 8 dB less than nominal would remove the excess.
- Frequency shift (zero flux): the Josephson inductance moves f0 by at most about 1.3 MHz in total, and its increase up to Ic shifts the pumped mode by about 0.35 MHz. The model's upper branch needs about 0.88 MHz; the 2.25 MHz dip in Fig. 3(a), a probe frequency, implies about 1.3 MHz through Eq. 5. This does not depend on power calibration. It scales as 1/(Z0 Ic): about 0.5 MHz at 235 µA, and 0.9 MHz only for Z0 near 25 Ω as well. A flux bias suppressing the SQUID's Ic about 2.5-fold would admit the shift but widen the current excess; the field of Figs. 3 and 4 is not stated.

A related rf-SQUID device from the same process tuned by 300 kHz over its whole flux range [C-003]. Film kinetic inductance, quasiparticle heating or phase slips could give the large shifts; none is tested. The low-power Kerr factor is consistent with a Josephson estimate (about 2.4 mHz), so the finding concerns the high-power regime where the gain is taken. Gain versus flux, and the same pump sweep on a SQUID-free resonator of the chip, would decide it.

## 4. Minor and cosmetic points

- A-03: bulk critical field is not what limits a thin-film CPW in perpendicular field.
- A-04: in-plane field tolerance is a design argument; the cited work concerns tunnel junctions [C-007].
- A-05: the cited earlier work gives ξ ≈ 30 nm, so a 50 nm bridge meets l ≲ 3.5 ξ but is not short compared with ξ [C-003].
- A-07: "no systematic variation" in κint is not shown; 76 kHz (−105 dBm) and 38 kHz (−125 dBm) are both quoted.
- B-02: no uncertainty or line calibration for K.
- B-03: the printed lumped formula with Ic = 330 µA and a 50 Ω resonator gives about 59 mHz, not 2.13 mHz; it also differs from the formula in the cited source [C-002].
- B-07: vortex attribution of the frequency jumps is asserted without data.
- C-04: Fig. 3(c) puts the pump at 5.626573 GHz; the text says 5.62645 GHz.
- C-05: the noise-floor explanation of the idler threshold is not shown.
- E-04: the initial photon-number formula has ħ where h is needed [C-006].
- F-01, F-02: high saturation power and the resulting applications are not measured; gain in a magnetic field is not reported.
- Text: "15 mT" for 15 mK (Sec. 1); "45 dBm" difference for 45 dB; unlabelled frequency ticks in Fig. 3(c); reference [36] repeats [3].

## 5. Concerns raised at intake

None: standard review.

## 6. References

Records of the references looked up match. [9] and [30] support their use. [17] supports the gain phenomenon and equations, but its Kerr formula differs from the one the paper prints. [29] supports Josephson-like behaviour under l ≲ 3.5 ξ, not the wording "short compared with". [33] has h where the paper prints ħ. [27] supports only the premise of the in-plane argument. [31], the source of Ic = 330 µA, could not be opened; its value is close to the 235–320 µA in [29].

## 7. Methods

- Power calibration and Kerr extraction: fits follow the data; no calibration or uncertainties.
- Gain: referenced to a stated baseline and recomputable; one trace, probe power and field for Fig. 4 not stated, maximum set by the step size near the fold; no noise or compression data.
- Model comparison: by eye only.
- Controls: one resonator, no bare-resonator control, no f0-versus-flux curve.
- Reporting: a few inconsistencies listed above. No data or code statement.

## 8. What would settle the open questions

1. Gain and pumped shift versus flux, and the same sweep on a SQUID-free resonator (I-2). This is the smallest set for the most consequential finding.
2. Model and data line cuts at several pump frequencies with one parameter set (I-1).
3. Cryogenic calibration of the input line; L, C, Z0.
4. Pump-off references, probe-power dependence, noise and 1 dB compression, gain at 1–3 mT.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: red shift under blue pump used to estimate K | established |
| B-05: Kerr response up to 2.48 mT | established |
| C-01: idler mode with net gain | established |
| D-03: maximum amplification 15 dB | established |
| D-05: operates as a four-wave-mixing amplifier | established |
| D-06: amplification based on the nanobridges' Kerr nonlinearity | established in part |
| E-01: agreement of Kerr model and spectrum | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al critical field | 1 | Supported | none | Low |
| A-02 | Al resonators below about 100 µT | 1 | Supported | none | Medium |
| A-03 | Nb bulk critical field as motivation | 1 | Partially Supported | Minor | High |
| A-04 | In-plane field tolerance from nanobridges | 1 | Partially Supported | Minor | Medium |
| A-05 | Bridges short against the coherence length | 2 | Partially Supported | Minor | High |
| A-06 | Resonator parameters | 1 | Supported | none | High |
| A-07 | Internal linewidth unchanged with pump power | 1 | Unsupported | Minor | High |
| B-01 | Red shift under a blue pump | 1 | Supported | none | High |
| B-02 | Zero-field Kerr factor value | 2 | Partially Supported | Minor | Medium |
| B-03 | Agreement with the lumped-element estimate | 2 | Unsupported | Minor | Medium |
| B-04 | Fits to detuning data | 1 | Supported | none | Medium |
| B-05 | Response persists to 2.48 mT | 2 | Supported | none | High |
| B-06 | Tenfold higher than conventional Al | 2 | Supported | none | Medium |
| B-07 | Jumps attributed to vortices | 2 | Unsupported | Minor | Medium |
| C-01 | Idler mode with net gain | 2 | Supported | none | High |
| C-02 | Four-wave-mixing symmetry in Fig. 3(b) | 1 | Supported | none | Medium |
| C-03 | Idler tone on the spectrum analyser | 1 | Supported | none | High |
| C-04 | Pump frequency of the mixing experiment | 1 | Contradicted | Minor | High |
| C-05 | Noise floor sets the idler threshold | 1 | Unsupported | Minor | Medium |
| D-01 | Switch to the high branch | 2 | Supported | none | High |
| D-02 | Tracking and broadening | 1 | Supported | none | High |
| D-03 | Maximum amplification of 15 dB | 2 | Supported | none | Medium |
| D-04 | Bandwidth about 300 kHz | 2 | Supported | none | High |
| D-05 | Operates as a four-wave-mixing parametric amplifier | 2 | Supported | none | Medium |
| D-06 | Gain attributed to a Kerr oscillator based on the nanobridges | 2 | Partially Supported | Major | Medium |
| D-07 | First four-wave-mixing gain with Nb nanobridges | 2 | Supported | none | Low |
| E-01 | Agreement between the model and the measured spectrum | 2 | Partially Supported | Major | High |
| E-02 | Quantitative reproduction | 2 | Contradicted | Major | High |
| E-03 | Linearised signal and idler frequencies | 1 | Supported | none | High |
| E-04 | Initial estimate of nc | 1 | Contradicted | Minor | High |
| F-01 | High saturation power | 2 | Unsupported | Minor | Medium |
| F-02 | Application potential | 2 | Unsupported | Minor | Medium |
| F-03 | Follow-up possibilities | 1 | Supported | none | Medium |
| F-04 | Squeezing outlook | 1 | Supported | none | Medium |
| F-05 | Overcoupling to improve bandwidth | 1 | Supported | none | Medium |
| F-06 | Ways to a larger Kerr factor | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Yurke and E. Buks, Performance of cavity-parametric amplifiers employing Kerr nonlinearities in the presence of two-photon loss, J. Lightwave Technol. 24, 5054 (2006) | full_text | confirmed |
| C-002 | F. Fani Sani, I. C. Rodrigues, D. Bothner, G. A. Steele, Level attraction and idler resonance in a strongly driven Josephson cavity, Phys. Rev. Research 3, 043111 (2021) | full_text | confirmed |
| C-003 | J. A. Potter, L. Meti, G. Chapman, E. Romans, J. Gallop, L. Hao, Millikelvin Nb nanoSQUID-embedded tunable resonator fabricated with a neon focused-ion-beam, Appl. Phys. Lett. 126, 012601 (2025) | full_text | confirmed |
| C-004 | K. Uhl, D. Hackenbeck, J. Peter, R. Kleiner, D. Koelle, D. Bothner, Niobium quantum interference microwave circuits with monolithic three-dimensional nanobridge junctions, Phys. Rev. Applied 21, 024051 (2024) | full_text | confirmed |
| C-005 | P. Bhandari et al., Nonlinear microwave circuit based on niobium nanobridges fabricated with Ne FIB, IEEE Trans. Appl. Supercond. 36, 1101705 (2026) | metadata | unverified |
| C-006 | S. Geaney et al., Near-field scanning microwave microscopy in the single-photon regime, Sci. Rep. 9, 12539 (2019) | full_text | confirmed |
| C-007 | L. M. Janssen et al., Magnetic-field dependence of a Josephson traveling-wave parametric amplifier and integration into a high-field setup, Phys. Rev. Applied 22, 054018 (2024) | full_text | confirmed |
| C-008 | C. E. Murray, Material matters in superconducting qubits, Mater. Sci. Eng. R 146, 100646 (2021) | full_text | confirmed |
| C-009 | C. Braggio et al., A haloscope amplification chain based on a traveling-wave parametric amplifier, Rev. Sci. Instrum. 93, 094701 (2022) | full_text | confirmed |
| C-010 | J. Kim et al., Near-quantum-noise axion dark matter search at CAPP around 9.5 ueV, Phys. Rev. Lett. 130, 091602 (2023) | full_text | confirmed |
| C-011 | C. Song et al., Microwave response of vortices in superconducting thin films of Re and Al, Phys. Rev. B 79, 174512 (2009) | full_text | confirmed |
| C-012 | I. Nsanzineza and B. L. T. Plourde, Trapping a single vortex and reducing quasiparticles in a superconducting resonator, Phys. Rev. Lett. 113, 117002 (2014) | full_text | confirmed |
| C-013 | O. Naaman, D. G. Ferguson, R. J. Epstein, High saturation power Josephson parametric amplifier with GHz bandwidth (2017) | full_text | confirmed |
| C-014 | T. C. White et al., Readout of a quantum processor with high dynamic range Josephson parametric amplifiers, Appl. Phys. Lett. 122, 014001 (2023) | full_text | confirmed |
| C-015 | M. A. Castellanos-Beltran and K. W. Lehnert, Widely tunable parametric amplifier based on a superconducting quantum interference device array resonator, Appl. Phys. Lett. 91, 083509 (2007) | full_text | confirmed |

## Appendix C: Limits of this review

- [31] was not opened (OpenAlex, arXiv title search, one web search: no copy). The statement that Ic = 330 µA comes from it is the paper's.
- Other sources were read as arXiv preprints, not the published versions, and several only in the passages relevant to their use.
- References given only background use were checked for record match, not content; [3]=[36] excepted.
- The model numbers and the current and shift estimates are this review's calculations; the resonator impedance, L and C are assumed because the paper does not give them, and the D-06 estimates take the SQUID at zero flux.
- No raw data were available; values were read from embedded figure images.
- The novelty claim (D-07) rests on a limited search.
