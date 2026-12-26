# Review of "Energy resolving optical transition-edge sensor approaching fundamental limits"

| | |
|---|---|
| Paper | arXiv:2611.17350v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports tungsten transition-edge sensors (TES) on 75 nm SiNx membranes that resolve single photons with 34 to 61 meV FWHM from 1550 to 471 nm, and attributes the gain to reduced loss of athermal phonons, estimating about 90% "phonon trapping" for the best design. The measured resolutions and the gain over the unreleased device are shown, and 34 meV at 0.8 eV is about half the previous optical TES value the paper cites. The attribution is weaker than stated. The main reason: the zero-photon peaks, which contain no down-conversion phonon noise, are 32.5 and 38.4 meV wide, against the 21 meV noise-limited value on which the phonon analysis rests, and the paper does not discuss them.

**In plain language.** The team built very sensitive light sensors that measure the colour of single particles of light more sharply than earlier sensors of this kind. That result holds. Their explanation that the remaining blur comes mostly from vibrational energy leaking out of the sensor is not established, because the sensor shows a similar blur when no light is detected, and the paper does not say why.

## 2. What the paper establishes

- TES MC resolves single photons with 34.0, 33.8, 36.1 and 61.2 meV FWHM at 0.80 to 2.63 eV (B-01); photon numbers up to five are separated at 1550 nm (B-03).
- The two other devices give 40 and 54 meV, though their histograms are not shown (B-02).
- The single-block noise model matches the measured spectrum of TES MC without an excess-noise term (A-02). The review recovered the 21 meV noise-limited value by digitizing Fig. 2 (20.7 meV), and the loop gains and full-trapping values of Table I from the listed parameters (C-02).
- The 34 meV value is below the lowest earlier optical TES value found (D-02, D-03), on a device with a 20 × 18 µm² area (D-06), and is in the range of MKID results (D-04).
- The membrane devices come much closer to the noise-based prediction than the bare-Si benchmark the paper quotes (D-05). The cut-out design is as described (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The zero-photon widths are not accounted for, so the phonon budget is not established (C-01, C-03, C-04)

*Calculation.* Fig. 3 gives 32.5 meV for zero photons and Fig. 4 gives 38.4 ± 0.2 meV, against a quoted noise-limited 21 meV. In Fig. 3 the one-photon peak (41.1 meV) leaves 25 meV in quadrature over the zero-photon peak, which is what the paper's model gives for down-conversion noise at 88% trapping. In Fig. 4 the zero-photon peak is broader than the one-photon peak (34.3 ± 0.4 meV), leaving no resolved photon-induced term; independent noise added to a linear, unchanging response cannot do this.

*The authors' best reply.* Sec. III A (p. 4) normalizes the noise-limited value by the fraction κ of energy captured, so phonon loss would itself widen the baseline. This accounts for the zero-photon widths only with κ ≈ 0.55 to 0.65. The 90% estimate implies κ ≈ 0.94, and at κ ≈ 0.6 Eq. 1 predicts more than 60 meV for one photon. So phonon loss may well be a large contributor (C-03 is Unsupported, not contradicted), but neither the budget nor the figure of 90% (C-04) is established. X in Eq. 1 is an interpolation parameter resting on literature κ and J (source not opened), not a measured phonon fraction.

*Possible explanations (hypotheses).* (a) Pulse records carry noise absent from the 200-trace spectrum. (b) Zero-photon events are selected or filtered differently. (c) The TES response or noise changes during a pulse. (d) κ is well below the model value. A measured κ and baseline widths from random triggers would separate these.

*Falsifier.* If identically processed baseline records give about 21 meV/κ, with κ measured and near 0.93, this issue disappears.

![Fig. 4 histogram with legend widths](figures/fig4_baseline.png)

*Compare the legend's zero-photon and one-photon widths. From Fig. 4 of Swordy et al., arXiv:2611.17350v1; cropped.*

#### I-2: The improvement is not apportioned between noise and phonons, and the cut-out benefit is not shown (C-05, D-01)

*Calculation from Table I.* The noise-based resolution differs between devices (30, 28, 21 meV for substrate, membrane, membrane with cut-outs). Removing it in quadrature from 54, 40 and 34 meV leaves 45, 29 and 27 meV. The substrate-to-membrane step is clear; the further step with cut-outs is mostly the noise difference. Each design is represented by one device. Replicate devices with baseline widths would resolve this.

## 4. Minor and cosmetic points

- A-03: Eq. A6 with Table I inputs gives τ = 4.97, 5.06, 5.68 µs, not 5.56, 6.76, 8.55 µs; the deviations from measurement are then 7, 22 and 25% (relative to the measured values), not 4, 4 and 11%; input inductance would lower τ⁻, not raise it.
- C-06: agreement with the noise-based value is better on membranes than on the substrate, but the ratios (1.80, 1.43, 1.62) do not improve from M to MC.
- A-04: the change of thermal bottleneck is read from n values without uncertainties; G does not fall with isolation.
- B-04: isolated counts between peaks are visible in Fig. 3a; the < 1/1000 miscount figure is not backed by a count.
- B-05: the bias of Fig. 3 is not stated, so the 7 meV difference cannot be assigned to bias.
- B-06: the paper's own J·E term would also broaden the 471 nm peak, so saturation is not shown to be the sole cause.
- C-07, C-08: the acoustic-mismatch and stress-relief explanations are not tested.
- D-07: measurements cover 471 to 1550 nm of the quoted 400 to 2000 nm band.
- D-08: R > 100 at 760 nm needs ∆E < 16 meV; the full-trapping value is 19 meV and the photon exceeds E_max ≈ 1.3 eV.
- Eq. A10 lacks a factor (L−1)² and uses (1+2β) and τ; the plotted shunt curve has the expected size.
- J(E) = 1.22 × 10³ is called unitless but reproduces Fig. 7 only as µeV.
- The text says three separate measurements where the Fig. 5 caption says four; "4,16" is a typo; "increased the TES energy resolution (∆E)" means reduced ∆E.

## 6. References

Hattori et al. [C-001], de Visser et al. [C-002] and Zobrist et al. [C-003] support their use (read as arXiv versions). Lita et al. [C-004] supports the stress statement in part: it does not study membrane release. Kozorezov et al. [C-005], the source of κ and J, and the authors' 2026 IEEE paper [C-006], the basis of the hybrid model and the bare-Si result, could not be read; statements resting on them are unverified. The Irwin-Hilton chapter [C-007], the Gerrits et al. chapter [C-008] and Kaplan's paper [C-009] were not opened; no verdict of this review takes anything from them beyond what the paper itself states.

## 7. Methods

Noise characterization of TES MC is sound and reproducible from the figures and table. The pulse analysis gives consistent peak widths but is described too briefly to explain the zero-photon widths. The phonon model can be reconstructed, but its inputs are unchecked, κ is not measured and no uncertainty is given. The design comparison rests on one device each. No data or code statement is made.

## 8. What would settle the open questions

1. Baseline widths from randomly triggered records, same filter and calibration, for all three devices (smallest set, with item 2, for I-1 and I-2).
2. κ per device from the electrothermal-feedback pulse energy.
3. Several devices per design, ideally with one membrane device measured before and after cutting.
4. Resolution against photon energy at one stated bias, to fit J.
5. The inputs behind τ_calc and a corrected Eq. A10.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: enhancement by mitigating phonon loss | established in part |
| B-01: 34-61 meV, R = 24-43 | established |
| D-02: new optical TES record | established |
| C-04: trapping factor approaching 90% | established in part |
| D-05: closer to theory than bare-Si devices | established, with the bare-Si value as the paper quotes it (sources not opened) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cut-out design | 1 | Supported |  | High |
| A-02 | noise model matches spectrum | 2 | Supported |  | High |
| A-03 | computed time constants | 1 | Contradicted | Minor | High |
| A-04 | bottleneck change from n | 2 | Partially Supported | Minor | Medium |
| B-01 | 34-61 meV, R 24-43 | 2 | Supported |  | High |
| B-02 | M 40 meV, S 54 meV | 2 | Supported |  | Medium |
| B-03 | about five photons | 1 | Supported |  | High |
| B-04 | miscount < 1/1000 | 2 | Partially Supported | Minor | Medium |
| B-05 | bias penalty 6 meV | 1 | Partially Supported | Minor | High |
| B-06 | saturation broadens 471 nm | 2 | Partially Supported | Minor | Medium |
| C-01 | noise-limited floor | 2 | Unsupported | Major | Medium |
| C-02 | full-trapping values equal | 2 | Supported |  | High |
| C-03 | phonon loss primary noise | 2 | Unsupported | Major | Medium |
| C-04 | about 90% trapping | 2 | Partially Supported | Major | Medium |
| C-05 | trapping rises with isolation | 2 | Partially Supported | Major | Medium |
| C-06 | agreement improves with isolation | 2 | Partially Supported | Minor | High |
| C-07 | acoustic mismatch | 2 | Unsupported | Minor | Medium |
| C-08 | stress raises Tc | 2 | Unsupported | Minor | Medium |
| D-01 | gain from phonon mitigation | 2 | Partially Supported | Major | Medium |
| D-02 | resolution record | 2 | Supported |  | Medium |
| D-03 | previous best R 12 | 1 | Supported |  | High |
| D-04 | comparable with MKIDs | 2 | Supported |  | High |
| D-05 | closer to theory than bare Si | 2 | Supported |  | Medium |
| D-06 | no area reduction | 1 | Supported |  | High |
| D-07 | spans HWO band | 2 | Partially Supported | Minor | High |
| D-08 | R > 100 achievable | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hattori et al. 2022 | full_text | confirmed |
| C-002 | de Visser et al. 2021 | full_text | confirmed |
| C-003 | Zobrist et al. 2022 | full_text | confirmed |
| C-004 | Lita et al. 2005 | full_text | confirmed |
| C-005 | Kozorezov et al. 2006 | metadata | unverified |
| C-006 | Swordy et al. 2026 | none | unverified |
| C-007 | Irwin and Hilton 2005 | none | unverified |
| C-008 | Gerrits et al. 2016 | metadata | unverified |
| C-009 | Kaplan 1979 | metadata | unverified |

## Appendix C: Limits of this review

- Kozorezov et al. and the 2026 IEEE paper were not read (searches in the reference files).
- Arxiv versions were read for C-001 to C-003 and a repository manuscript for C-004.
- No raw data, pulse records or code are available. Values read from figures carry reading uncertainty.
- ξ = 1+2β and F = 0.5 in the Eq. 1 reconstruction are the review's inference.
- The record claim rests on the cited paper and one web search.
