# Review of "Toward a quantum resistance standard above liquid nitrogen temperature"

| | |
|---|---|
| Paper | arXiv:2611.34069v1 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2611.34069v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports precision Hall resistance measurements on one graphene/CrOCl Hall bar, with a deviation from RK/2 of (15 ± 23)×10^-9 at 50 K, 12 T and 10 µA, and about 2×10^-6 at 100 K, and proposes a route to a resistance standard above liquid-nitrogen temperature. The measured 50 K value is reproduced by the instrument panel shown in the paper, and the plateau is broad. It is not shown that the device is reproducibly quantized at the 10^-8 level. The main reason is in the paper's own Fig. 3d: six of the other seven temperatures, measured the same way, depart from RK/2 by 10^-7 to 10^-6, many times their error bars, and none of the standard tests of quantization (longitudinal resistance at the operating point, current and contact-pair dependence, repeats) is shown. The headline uncertainty of 23 ppb is one term of the paper's own 34 ppb budget, and the "2 ppm uncertainty" at 100 K is an offset from the expected value.

**In plain language.** A quantum resistance standard must give the same exact value again and again. This study saw a value very close to the exact one at 50 K (-223 °C), but at most other temperatures the same device was off by much more than the claimed precision. More tests are needed before the close result can be trusted, and nothing shown works at standard grade above liquid-nitrogen temperature.

## 2. What the paper establishes

- A wide ν = -2 plateau with low Rxx at graphical resolution, and broad -2 and -6 regions (A-01, A-04), consistent with earlier work on this system.
- A DCC reading at 20 K of (-61 ± 16)×10^-9 as plotted (C-04), and one at 50 K consistent with RK/2 at 34×10^-9 (narrower form of C-01). Reaching this with a room-temperature bridge, against a traceable standard and with current reversal, is a substantial measurement.
- At 100 K the Hall resistance lies within about 2×10^-6 of RK/2 (narrower form of C-03).
- The background statements on SiC graphene, QAHE conditions, the 100 kBT rule and the lack of earlier ppb results above 30 K hold (D-04, E-01, E-02, E-03).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Reproducible quantization at 50 K and above is not shown (A-02, C-01)

Fig. 3d gives, in units of 10^-6 (±0.03 reading): +1.42 (1.5 K), +0.64 (10 K), -0.06 (20 K), -0.45 (30 K), -0.18 (40 K), +0.02 (50 K), -0.35 (60 K), -1.98 (100 K), with bars of about 0.02-0.07. A budget of 3.4×10^-8 does not contain this. The quoted Rxx minimum of 100 mΩ is 7.7×10^-6 of RH; staying within budget would need a Hall-longitudinal coupling |s| < 0.0044, which is not measured, and Rxx is not shown at 50 K at all. The paper notes the scatter (p. 4), but its abstract and conclusion do not carry it; the suggested cause (gate-point selection, density shift) is untested (C-05, minor). With scatter of ~5×10^-7, one or two settings landing near zero is what chance or operating-point selection could also give (hypothesis, not demonstrated). Resolution: repeated runs at fixed, pre-chosen gate points with Rxx, current, contact-pair and cooldown checks.

#### I-2: The quoted uncertainties are not what the paper's data give (B-03, C-02, C-03)

The abstract's 23 ppb is only the repeatability term; p. 3 gives 34 ppb combined. That term matches the "0.02315 ppm" on the Fig. 2c panel, which shows 66 readings (Fig. 3 says 50) spanning 621 ppb; 66 values with a 23 ppb standard deviation cannot span more than 264 ppb, so the meaning of the figure (standard deviation, standard error, or a different set) needs to be stated. The budget has no dissipation term. At 100 K the "2 ppm of relative uncertainty" is the deviation itself (-1.98×10^-6 ± about 0.07).

#### I-3: Leakage is not bounded at the needed level (A-05)

Gate currents of 10^-11 A (colour scales to about 10^-10 A), measured at 5 T, are 10^-6 to 10^-5 of the 10 µA bias. Current reversal cancels the static part, so this does not show a large error; it also does not bound the bias-dependent part, which must be below about 10^-13 A for 10^-8. The 2002 draft of the QHR guidelines asks for 10^14 Ω leakage resistance in gate leads where the gate voltage far exceeds the Hall voltage.

#### I-4: The mechanism and the gap are carried over, not measured (D-01, D-03)

No vF, mass or gap is measured here. Earlier work on other devices gives m* 3-5 times smaller, so vF a few times higher, and an estimate that scales to about 550 meV at 12 T; theory gives more than twice. The stated 600-700 meV needs vF ≈ 5×10^6 m/s, the top of that range or beyond. Values of 3-5 times give 380-630 meV, all below the 100 kBT ≈ 660 meV rule at 77 K that the paper invokes.

#### I-5: Operation above liquid-nitrogen temperature without a compressor is not indicated (C-06, E-05)

The highest temperature with a 10^-8-level reading is 50 K; 60 K is off by 3.5×10^-7 and 100 K by 2×10^-6, with nothing at 77 K. All data are at 12 T, and no way of producing that field without cryocooling is given. What stands is that the system is a candidate for study.

## 4. Minor and cosmetic points

- D-02: m* "near an order of magnitude smaller" against 3-5 times in the cited source.
- C-05: the explanation of the 1.5 K departure is offered as a suggestion and not tested.
- B-01: the ±1.1 ppb on the reversal test treats visibly correlated points as independent, and the test is at 1:1, not 12.9:1.
- B-02: standard and bridge calibrations are not documented; the Fig. 2c fields "Rs 999.431 Ω" and "Is 0.115 mA" are unexplained (10 µA × 12.906 = 0.129 mA).
- A-03: contact resistances of "tens of Ohms" are asserted, above the usual 10 Ω recommendation.
- C-07: "different magnetic fields", but all DCC data are at 12 T.
- E-04: the radar plot puts one 50 K run, with a combined uncertainty of 34×10^-9, beside established standards under a "10 nΩ/Ω level or below" heading.
- Fig. 1d: RH is flat near 12.9 kΩ where Rxx is several kΩ (ntot ≈ -0.18 to +0.1×10^13 cm^-2), not discussed (noted under A-01).
- 77 K corresponds to 6.6 meV, not 6.4 meV. References 1 and 12 are the same paper; reference 33's author and page fields are garbled.

## 6. References

Refs. 9, 29, 31, 33 and 34 support their use. Ref. 22 supports enhanced vF but gives 3-5 times, not an order of magnitude, for m*. Ref. 25 is theory and supports an enhancement of more than twice. Ref. 18 (read as its 2002 draft) is a measurement guideline, cited in a list of QHE systems. No reference on the reading list was unreachable; several were read as preprints.

## 7. Methods

Sound: room-temperature DCC against a traceable 1000 Ω standard, current reversal, a bridge test, a written budget. Gaps: no quantization tests at the operating point, ambiguous Type A estimate, leakage characterised only by DC gate current at another field, one device with undisclosed operating-point choice, raw data not yet available.

## 8. What would settle the open questions

The first three are the smallest set that would decide the main question.

1. Rxx on both sides, at 10 µA, at the operating gates at 20, 50 and 77 K, and a measured s.
2. Repeated 50 K runs after thermal cycling, at gate points fixed beforehand, at several currents and two or more contact pairs.
3. The raw reading series with Allan deviation, and which readings form N = 50.
4. Leakage resistance of gates and leads at 12 T and 50 K.
5. An activation-gap or Shubnikov-de Haas measurement on Sample-S23.
6. A second device, and a CCC comparison of the QHR device itself.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: (15 ± 23)×10^-9 at 50 K | established in part |
| C-02: 23 ppb relative uncertainty | established in part |
| C-03: QHR with 2 ppm uncertainty at 100 K | established in part |
| D-01: enhanced vF, robust gap | established in part |
| E-01: no high-precision QHR above 30 K before | established |
| E-05: platform above 77 K, compressor-free | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Broad ν = -2 plateau | 1 | Supported | - | Medium |
| A-02 | Minimum Rxx ≈ 100 mΩ | 2 | Unsupported | Major | High |
| A-03 | Contacts tens of Ω | 1 | Cannot Evaluate | Minor | High |
| A-04 | ν = -2, -6 regions | 1 | Supported | - | High |
| A-05 | Leakage does not matter | 2 | Unsupported | Major | Medium |
| B-01 | Reversal error 4.9 ± 1.1 ppb | 1 | Partially Supported | Minor | High |
| B-02 | Standard and bridge calibration | 1 | Cannot Evaluate | Minor | High |
| B-03 | Combined 34 ppb | 2 | Partially Supported | Major | Medium |
| C-01 | (15 ± 23)×10^-9 at 50 K | 3 | Partially Supported | Major | High |
| C-02 | 23 ppb uncertainty | 3 | Partially Supported | Major | High |
| C-03 | 2 ppm at 100 K | 3 | Partially Supported | Major | High |
| C-04 | -61 ppb at 20 K | 2 | Supported | - | Medium |
| C-05 | Cause of 1.5 K departure | 2 | Unsupported | Minor | High |
| C-06 | Only system at 10^-8 near liquid temperature | 3 | Unsupported | Major | High |
| C-07 | Different magnetic fields | 1 | Unsupported | Minor | High |
| D-01 | Enhanced vF and gap | 2 | Partially Supported | Major | High |
| D-02 | m* order of magnitude smaller | 2 | Contradicted | Minor | High |
| D-03 | Gap 600-700 meV | 2 | Partially Supported | Major | Medium |
| D-04 | 100 kBT rule | 1 | Supported | - | High |
| E-01 | Nothing precise above 30 K | 2 | Supported | - | Medium |
| E-02 | SiC graphene few ppb | 1 | Supported | - | High |
| E-03 | QAHE at mK and nA | 1 | Supported | - | High |
| E-04 | Distinctive T and current | 2 | Partially Supported | Minor | Medium |
| E-05 | Platform above 77 K | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al. 2022 | full_text | confirmed |
| C-002 | CCEM companion guide 2026 | full_text | confirmed |
| C-003 | Delahaye and Jeckelmann (2002 draft) | full_text | confirmed |
| C-005 | Lu et al. 2023 (preprint) | full_text | confirmed |
| C-006 | Poirier et al. 2019 (preprint) | full_text | confirmed |
| C-007 | Ribeiro-Palau et al. 2015 (preprint) | full_text | confirmed |
| C-008 | Patel et al. 2024 (preprint) | full_text | confirmed |
| C-009 | Tzalenchuk et al. 2010 (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- References 25, 29, 31, 34 and 9 were read as arXiv versions; reference 18 only as the 2002 BIPM working draft.
- References 32 and 30 were not read; no claim verdict rests on them.
- The statement that no precise result above 30 K exists (E-01) rests on a web search, which cannot prove absence.
- Plot values were read from the embedded figure images; no raw data are available.
- The benchmark sources cited inside the core checklist cards were not opened and no finding rests on them.
- No supplementary material exists for this version.
