# Review of "CCAT: LED mapping of the 850 GHz instrument module for Prime-Cam on FYST"

| | |
|---|---|
| Paper | arXiv:2611.35296v1 |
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

The paper describes a cryogenic charlieplexed LED mapper for an 850 GHz TiN kinetic-inductance array and reports that it assigned 11,576 of 11,608 designed resonators on 11 of 12 networks to pixels, with frequency maps and collision numbers. The hardware and the position-resolved map are shown and are a solid result. The accompanying numbers need work: the yield comes from a manually curated pipeline with no accuracy test, the "frequency scatter" is not the offset its definition describes, and the abstract's coupling-quality-factor result has no data at all. The missing Qc evidence is the one Critical finding.

**In plain language.** The authors built a grid of tiny lights to find out which electrical resonance belongs to which detector on a large camera chip. The lights and the resulting map are shown and look convincing. Some headline numbers are less clear than stated, and one result mentioned in the summary is never shown. Several sections announced at the start are not in the paper.

## 2. What the paper establishes

- A 24-wire charlieplexed LED mapper with three boards and a collimator was built and operated with a 100 mK array (F-01, A-05).
- On the 11 working networks, 11,576 resonators were found and given a pixel, 99.7% of the designed number (C-01, in that restricted sense).
- The frequency departures from design vary coherently over the wafer, with gradients, bands and diagonal stripes (D-04), and network 6 is an outlier (D-03).
- Dark collisions are about 11% under the criterion given in Sec. 5.3 (E-01), and Fig. 9 indicates a much higher loaded fraction (E-02).
- Network 9's exclusion and its physical cause are stated openly (C-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The Qc result in the abstract has no data (E-04)

The abstract, Sec. 5.4 and the conclusion state that Qc follows an alternating-row pattern. No figure, table, value or fit for Qc appears anywhere. The pattern may well exist; the paper does not show it. A Qc map and the two row-parity distributions would resolve it. The causal account that follows (E-05) is listed under the Minor points.

### 3.2 Major

#### I-2: The yield and robustness statements go beyond what was measured (C-01, C-02, C-05, F-06)

The 99.7% is mapped over designed for 11 networks after manual curation of detections and manual resolution of ambiguities (Secs. 4.3-4.4). Network 9 is left out; counted as lost with 1,056 designed resonators, the figure would be 91.4%, consistent with the "greater than 90%" in the body of a companion paper on the same array, whose abstract says 99% [C-005]. No assignment was verified independently, no number of dead LEDs or separated overlaps is given, and design frequencies are used to break ties, so yield says nothing about correctness. The conclusion that the maps ensure mitigation of collisions is not tested, since nothing was trimmed. A masked-LED or repeat-mapping error rate, the automatic-pass fraction and a trimmed remeasurement would settle these.

#### I-3: "Frequency scatter" is not what its definition says (D-01)

"Scatter" is defined as the normalized fractional offset. Points read from the designed-versus-made panel of Fig. 7 for network 1 give offsets of about −6% to −16%, each well above the 2.9% of Table 1 for that network. The number is probably a dispersion after removing a mean (Fig. 8 has pixel-type medians subtracted), but the formula is not given. The "± 0.92%" is the spread of 11 network values, set mostly by network 6 (3.16 ± 0.31% without it), not the spread over resonators. A definition and per-network offset and dispersion would resolve it.

## 4. Minor and cosmetic points

- A-02: the record detector-per-wafer claim has no comparison.
- A-03: 0.2-1.2 GHz is 2.6 octaves; Fig. 7 designed frequencies span about 0.23-0.90 GHz.
- A-04: x = 1.001 gives 1.5 octaves over 1,056 channels, and the comb has a gap.
- A-06: "23x10" should be 23x12 (Fig. 2; 529 LEDs).
- A-07: LED uniformity is asserted only.
- A-08: "(Xinglight, 2026)" is missing from the reference list.
- A-09: the collimator is MIC6 in Sec. 3.4 and 7075 in Sec. 4.1.
- A-10: the fit of a 0.4 mm contraction budget in 1 mm holes is not explained.
- A-11: the cited feedhorn paper reports no cross-talk measurement.
- A-12: cross-talk suppression is not quantified.
- B-01: an identical frequency grid does not by itself exclude drift.
- B-03: no example of a separated overlapped pair.
- C-03: the mean measured count is 1052.4, not 1052.6.
- C-04: network 9 numbers are not given.
- C-06: the TiN-versus-Al statement has no data.
- D-02: "high fabrication fidelity" needs the local residual in channel spacings.
- D-05: the gradient follows the network layout, but capacitor geometry is not shown to be its cause; a radial contribution is not excluded.
- D-06: the shorted/unshorted origin of the stripes is plausible, not shown.
- E-01: the text counts lower-frequency neighbours only and the Table 1 caption any neighbour; the values average 11.2 ± 2.4%, not 11.1 ± 2.6%.
- E-02: the method behind Fig. 9 and the Qc used are not described.
- E-03: the below-10% expectation has no simulation.
- E-05: the finger-length explanation of Qc has no data or simulation.
- F-02, F-03: the announced signal model, confidence framework, uniformity measurements, trimming pipeline and Secs. 7 and 9 are absent; add them or remove the statements.
- F-04: the "more systematic" novelty statement rests on absent content.

## 6. References

References 5 and 6 support their use. Reference 8 supports the technique in part (no KID measurement). Reference 17 supports beam control but not a measured low cross-talk. Reference 11 could not be read. A companion paper on apparently the same array, arXiv:2608.05072, is not cited; it has overlapping authors, so agreement with it is not independent.

## 7. Methods

The hardware is documented with schematic, layout and photographs, and the network exclusion is disclosed. Gaps: no accuracy test or thresholds for the assignment; summary statistics without definitions; resonator accounting incomplete; collision criterion ambiguous; no Qc data; no data or code statement.

## 8. What would settle the open questions

The smallest set for the Critical finding is item 1.

1. Qc map and row-parity distributions.
2. Assignment error rate from masked LEDs or a repeat cooldown, and the automatic-pass fraction.
3. Definitions of scatter and collision, with a resonator table (designed, measured, pixel, Qc, Qi).
4. Radial versus design-frequency fit of offsets, or a film Tc and sheet-resistance map.
5. Trim the array and remap.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Mapping yield | established in part |
| C-02: Automated and robust | established in part |
| C-05: Ambiguities resolved | established in part |
| D-01: Frequency scatter value | established in part |
| D-04: Spatial gradients and stripes | established |
| E-04: Alternating-row Qc pattern | not established |
| F-01: Mapper built and used at 100 mK | established |
| F-06: Baseline for eliminating collisions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Array format | 1 | Supported | none | Medium |
| A-02 | Record detector count per wafer | 3 | Cannot Evaluate | Minor | Low |
| A-03 | Readout band | 1 | Contradicted | Minor | High |
| A-04 | Logarithmic spacing | 1 | Partially Supported | Minor | High |
| A-05 | Charlieplex capacity | 1 | Supported | none | High |
| A-06 | Rectangle split | 1 | Contradicted | Cosmetic | High |
| A-07 | Parallel LED uniformity | 1 | Unsupported | Minor | Medium |
| A-08 | Only suitable LED size | 1 | Cannot Evaluate | Cosmetic | Low |
| A-09 | Collimator alloy | 1 | Contradicted | Minor | High |
| A-10 | Thermal-contraction tolerance | 1 | Cannot Evaluate | Minor | Medium |
| A-11 | Feedhorns limit cross-talk | 1 | Partially Supported | Minor | Medium |
| A-12 | Collimator suppressed cross-talk | 2 | Partially Supported | Minor | Medium |
| B-01 | Sweep differencing | 1 | Partially Supported | Minor | Medium |
| B-02 | Linewidth oversampling | 1 | Supported | none | Medium |
| B-03 | LED-induced separation of overlapped resonators | 2 | Unsupported | Minor | Medium |
| C-01 | Mapping yield | 2 | Partially Supported | Major | High |
| C-02 | Automated and robust | 2 | Partially Supported | Major | High |
| C-03 | Mean resonators per network | 1 | Contradicted | Cosmetic | High |
| C-04 | Network 9 mapped | 1 | Cannot Evaluate | Minor | Medium |
| C-05 | Ambiguities resolved | 2 | Partially Supported | Major | Medium |
| C-06 | TiN more uniform than Al | 2 | Unsupported | Minor | Medium |
| D-01 | Frequency scatter value | 2 | Partially Supported | Major | Medium |
| D-02 | High fabrication fidelity | 2 | Partially Supported | Minor | Medium |
| D-03 | Network 6 outlier | 1 | Supported | none | High |
| D-04 | Spatial gradients and stripes | 2 | Supported | none | High |
| D-05 | Cause of the intra-network gradient | 2 | Partially Supported | Minor | Medium |
| D-06 | Cause of diagonal striping | 2 | Partially Supported | Minor | Low |
| E-01 | Dark collision rate | 2 | Partially Supported | Minor | High |
| E-02 | Loaded collision estimate | 2 | Partially Supported | Minor | Medium |
| E-03 | Future loaded collision rate | 2 | Unsupported | Minor | Medium |
| E-04 | Alternating-row Qc pattern | 2 | Unsupported | Critical | High |
| E-05 | Cause of the Qc pattern | 2 | Unsupported | Minor | Medium |
| F-01 | Mapper built and used at 100 mK | 2 | Supported | none | High |
| F-02 | Announced analysis content | 2 | Contradicted | Minor | High |
| F-03 | Announced trimming pipeline | 2 | Contradicted | Minor | High |
| F-04 | More systematic than earlier work | 2 | Unsupported | Minor | Medium |
| F-05 | Previous viability | 1 | Supported | none | High |
| F-06 | Baseline for eliminating collisions | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Middleton et al. 2025 (arXiv:2410.21396) | full_text | confirmed |
| C-002 | Martsen et al. 2025 (arXiv:2411.17878) | full_text | confirmed |
| C-003 | Shroyer et al. 2022 (arXiv:2206.09840) | full_text | confirmed |
| C-004 | Austermann et al. 2026 (arXiv:2604.22075) | full_text | confirmed |
| C-005 | Huber et al. 2026 (arXiv:2608.05072) | full_text | confirmed |
| C-006 | Huber et al. 2025, IEEE TASC | metadata | unverified |

## Appendix C: Limits of this review

- The published SPIE version was not opened; the arXiv v1 was reviewed.
- Reference 11 was not readable. References 5, 6, 8 and 17 were read as preprints.
- Records of background references were checked by identifier only; references 10 and 15 were not checked.
- Values from Figs. 7, 8 and 9 were read from rendered images.
- No resonator data were available, so no statistic could be recomputed below the network level.
