# Review of "Highly uniform first-electron position in qubit arrays fabricated on dedicated QSOI® 300mm commercial platform"

| | |
|---|---|
| Paper | arXiv:2609.20043v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares qubit-array devices made in a modified 28nm FD-SOI process (QSOI) with the standard process, and reports wafer-level charge sensing of few-electron dots. The large improvement in room-temperature transfer characteristics and the formation of few-electron dots across a wafer stand. The pooled spread of the detected first-electron voltage, 35 mV, is reproduced by the histogram. What does not yet stand as written is the strength of the uniformity conclusion: the spread is about 1.6 times the addition voltage read from the paper's own examples, it is taken over the 69% of maps that succeeded, and no validation shows that the last visible transition is the first electron in all of them. Separately, the die counts in the text and the wafer map disagree, and the FD-SOI threshold values in Fig. 2b/c conflict with the curves of Fig. 2a.

**In plain language.** The new manufacturing recipe clearly makes these devices behave much better and more alike than the old one. Single electrons can be detected in about two thirds of the tries. But the devices still differ by more than the voltage step that separates one electron from two, so "highly uniform" is stronger than the data show. Some numbers in the paper do not add up and need to be checked.

## 2. What the paper establishes

- QSOI transfer characteristics are far steeper and more tightly grouped than those of the standard process across 28 dies (B-01, B-02, B-04, B-12, B-14, B-18); the QSOI tuning factors follow from the plotted medians (B-07).
- A wafer-scale charge-sensing protocol in which each plunger serves as detector and as dot (C-01), with raw diagrams shown, finds few-electron dots (C-05).
- The 377 detected positions have mean about 20 mV and standard deviation about 35 mV (C-07), well inside the 500 mV scan (C-10).
- The low-temperature body-effect non-linearity is followed by TCAD (B-17).
- Also standing: A-01, A-02, B-13, C-13, D-01.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The uniformity conclusions are not set against the addition voltage (C-08, C-09, D-02, D-03)

The evidence is one pooled spread in volts. Spacings read from Figs. 4 and 6d give a 1e-2e addition voltage of about 22 mV (20 to 26 mV), so σ is about 1.6 addition voltages. Neyens et al. [C-001] report larger spreads in volts (61 to 63 mV, random component) but (0.8 to 1.0)e in addition-voltage units. The paper's "lowest variability" holds in millivolts against that reference, not as uniformity in the sense that sets electron occupation; no survey establishes a record. A Gaussian with σ = 35 mV puts only about 25% of dots within ±11 mV of one common voltage (a rough calculation, not a measured fraction). The estimate rests on three example dots and compares a pooled spread with a random-component spread, so it is indicative. Ensemble addition voltages or lever arms and a matched-pair σ would resolve it.

#### I-2: First-electron identification and yield are not validated (C-03, C-06)

No detection rule or margin statistic is given for the 377 dots. The scan leaves room of at least 0.14 V below every reported position, and the example in Fig. 4 has a clear margin, so the concern is narrower: transitions that may be too slow or weak to see, and a success criterion that is nowhere stated. The denominator of the 69% also cannot be fixed from the paper: the text counts 91 dies and 546 maps, while the Fig. 5 map holds 77 diagrams and 4 blank measured sites (C-02). The stated 546 is the larger count, so this does not suggest the yield is overstated. A per-die, per-gate table with the detection criterion, and a slow-sweep check, would resolve these.

## 4. Minor and cosmetic points

- A-03: "sub-2K" against a wafer temperature estimated near 2 K.
- B-03: Fig. 2a shows the standard-process arrays conducting at much lower gate voltage than QSOI, but Fig. 2b/c give them a median threshold near +0.7 V, above QSOI. No extraction criterion is stated. The figures or the criterion need correcting; the QSOI improvement does not depend on it.
- B-08: the FD-SOI tuning factors (-1013 and -491 mV/V) are not the slopes of the plotted medians (about -830 and -590 mV/V), and rest on the same extraction, on partly floor-limited values.
- C-02: 91 dies in the text against 81 positions in the Fig. 5 map (77 diagrams, 4 blank). Contradicted by the paper's own figure; needs a correction.
- C-04: array yield is not reported; a 69% per-dot rate would give about 11% for six dots if failures were independent. The paper words the yield as a prospect with room for improvement.
- B-05: the 385 mV FD-SOI spread rests on the same unexplained extraction.
- B-06: cause assigned to design although changing the process removes much of the effect; [14] not read.
- B-09: screening as cause of weak via coupling is untested.
- B-10: no evidence that 300 K metrics predict cryogenic behaviour.
- B-11: ± values undefined; the "average" is the median.
- B-13 (note): the matched-pair threshold spread here (101 mV) is larger than in [7] (59 mV).
- B-15: dopant diffusion is untested; [7] attributes the outer-gate shift to reservoir electrostatics.
- B-16: TCAD comparison covers a 3-gate linear array, with offsets near 40 mV at 300 K.
- C-11, C-12: qubit reproducibility is extrapolated; one double-dot example. [15] was not read.
- C-14, D-04: rest on a forthcoming reference.
- Back-gate, barrier and access-gate voltages of the single-dot maps are not stated.

## 6. References

[7] was read in full: it supports the numbers cited for it, and supports the "lowest variability" comparison only in volts. [14] was confirmed only as a record. [16] is forthcoming and was not available. [13] and [15] were confirmed only as records, as were [1]-[6] and [8]-[12]. The 15 references with identifiers match their records.

## 7. Methods

Sound: die-resolved room-temperature statistics with raw curves; a wafer-scale SET/dot protocol; TCAD calibrated on separate transistors and compared at two temperatures. Gaps: extraction criteria; first-electron detection rule; bias conditions; selection and denominators; normalisation by addition voltage; no data statement.

## 8. What would settle the open questions

No Critical finding was made. In order of weight:

1. Ensemble addition voltages or lever arms, and matched-pair and per-gate σ of the first-electron voltage.
2. A die list per gate pair reconciling 91, 81 and 4; counts of attempted, rejected and successful maps; dots per die.
3. The detection criterion, scan-margin histogram, sweep-rate check and all gate voltages.
4. The threshold criterion and FD-SOI curves with extracted values marked.
5. A measured electron temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: striking room-temperature improvement | established |
| B-02: reduced wafer-level variability | established |
| C-03: 69% first-electron yield | established in part |
| C-05: few-electron dots at wafer scale | established |
| C-06: last transition is the first electron | established in part |
| C-07: 21 ± 35 mV | established |
| C-08: lowest variability observed | established in part |
| C-09: highly uniform first-electron position | established in part |
| D-01: promising platform | established |
| D-02: very small dispersion, low disorder | established in part |
| D-03: landscape required for scalable devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QSOI platform | 1 | Supported |  | Medium |
| A-02 | Screening sample size | 1 | Supported |  | Low |
| A-03 | Sub-2K measurement | 1 | Partially Supported | Minor | High |
| B-01 | Room-temperature improvement | 2 | Supported |  | High |
| B-02 | Reduced wafer-level variability | 2 | Supported |  | High |
| B-03 | FD-SOI threshold sign | 2 | Partially Supported | Minor | Medium |
| B-04 | QSOI array threshold spread | 2 | Supported |  | Medium |
| B-05 | FD-SOI threshold spread | 2 | Partially Supported | Minor | Medium |
| B-06 | Cause of FD-SOI degradation | 2 | Partially Supported | Minor | Medium |
| B-07 | QSOI tuning factors | 2 | Supported |  | Medium |
| B-08 | FD-SOI tuning factors | 2 | Partially Supported | Minor | Medium |
| B-09 | Why vias couple weakly | 1 | Partially Supported | Minor | Medium |
| B-10 | 300 K as predictor of 2 K | 2 | Unsupported | Minor | High |
| B-11 | Subthreshold swing | 2 | Partially Supported | Minor | Medium |
| B-12 | Internal plunger matching | 2 | Supported |  | High |
| B-13 | Matched-pair comparison | 2 | Supported |  | Medium |
| B-14 | Access-gate threshold | 1 | Supported |  | High |
| B-15 | Doping explanation | 1 | Partially Supported | Minor | Medium |
| B-16 | TCAD reproduces transistor metrics | 2 | Partially Supported | Minor | Medium |
| B-17 | Body-effect non-linearity | 1 | Supported |  | High |
| B-18 | Arrays work as MOSFETs | 1 | Supported |  | High |
| C-01 | SET/QD protocol | 1 | Supported |  | Medium |
| C-02 | 91 dies mapped | 1 | Contradicted | Minor | High |
| C-03 | 69% first-electron yield | 2 | Partially Supported | Major | Medium |
| C-04 | High array yield | 2 | Unsupported | Minor | Medium |
| C-05 | Few-electron dots | 2 | Supported |  | Medium |
| C-06 | Last transition is first electron | 2 | Partially Supported | Major | Medium |
| C-07 | First-electron statistics | 2 | Supported |  | Medium |
| C-08 | Lowest variability | 3 | Partially Supported | Major | Medium |
| C-09 | 'Highly uniform' title claim | 3 | Partially Supported | Major | Medium |
| C-10 | Scan range can shrink | 1 | Supported |  | High |
| C-11 | Reproducible electrostatics | 2 | Partially Supported | Minor | Medium |
| C-12 | Double-dot first electrons | 2 | Partially Supported | Minor | Medium |
| C-13 | Weak interdot coupling | 1 | Supported |  | Low |
| C-14 | Tunnel-coupling tunability | 2 | Cannot Evaluate | Minor | High |
| D-01 | Promising platform | 1 | Supported |  | Medium |
| D-02 | Low disorder, high uniformity | 3 | Partially Supported | Major | Medium |
| D-03 | Meets scalable-device requirement | 3 | Partially Supported | Major | Medium |
| D-04 | Spin qubits realised | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Neyens et al. 2024 [7] | full_text | confirmed |
| C-002 | Mazurier et al. 2014 [14] | metadata | unverified |
| C-003 | Arnaud et al., IEDM 2026 [16] | none | unverified |
| C-004 | Elbaz et al. 2025 [13] | metadata | unverified |
| C-005 | Zwolak et al. 2024 [15] | metadata | unverified |
| C-006 | [1], record only | metadata | unverified |
| C-007 | [2], record only | metadata | unverified |
| C-008 | [3], record only | metadata | unverified |
| C-009 | [4], record only | metadata | unverified |
| C-010 | [5], record only | metadata | unverified |
| C-011 | [6], record only | metadata | unverified |
| C-012 | [8], record only | metadata | unverified |
| C-013 | [9], record only | metadata | unverified |
| C-014 | [10], record only | metadata | unverified |
| C-015 | [11], record only | metadata | unverified |
| C-016 | [12], record only | metadata | unverified |

## Appendix C: Limits of this review

No underlying data or code is available. [13], [14], [15] and [16] were not read. [1]-[6] and [8]-[12] were checked as records only. Values read from plots carry the stated reading uncertainty. The addition voltages come from three example dots. No search was exhaustive enough to confirm or refute a record. No supplementary material exists.
