# Review of "Wideband overlapped polyphase channelizer for kinetic inductance detector readout: split-path architecture and experimental characterization"

| | |
|---|---|
| Paper | arXiv:2608.24459v2 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a 4096-channel, 2/1-overlapped polyphase channelizer with 16 taps per path on a ZCU111 and characterises it with a two-chain set-up. The filter design numbers rebuild from the stated prototype, the channel response matches the model, and the attribution of image lines to the ADC is well tested. Two statements need narrowing. The -94 dBc isolation was measured essentially at one tone position (a second was tried for four channels), while a rebuild of the coefficient table allows about -82 dB at others. Exporting a 2 MHz channel at 1 MS/s lets noise and other signals in the channel alias onto the wanted one. No headline claim fails outright.

**In plain language.** The device splits a wide radio signal into thousands of narrow channels for superconducting detectors. It behaves as designed in what was tested. The isolation figure is not a worst case: at some tone frequencies the design would leak more. Neighbouring signals can also fold into a channel's output.

## 2. What the paper establishes

- A described split-path architecture that meets timing with stated resources (A-01, A-07), at the multiplication rate of the published 8-tap bank for a real input (A-02).
- Control rules that make the system correct and restartable as operated (A-08).
- Filter properties that rebuild independently: flatness, transition width, stopband, headroom (A-03 to A-06).
- Response of two adjacent channels matching the model to about 0.13 dB down to -28 dB, both at full gain across the common band (C-01, C-02, B-04).
- Restart-to-restart repeatability (C-03) and a 1 us export period (B-01).
- At the measured tone positions, far-channel leakage at or below -94 dBc and adjacent-channel response as predicted (part of D-01, D-02).
- Image lines traced to the interleaved ADC by position, chain, drift and calibration mode (D-03). This is a well-designed test.
- A source-off noise floor 1.7 dB from the data-sheet limit (D-04), phase noise consistent with it (E-03), and recovery of an emulated pulse (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Isolation is measured at essentially one tone position (D-01)

Fig. 7 uses a tone 125 kHz below a channel centre; Sec. 7.4 adds a centred tone for n = 2 to 5 only. The abstract and Sec. 9 quote "-94 dBc or lower" without that condition. Sec. 3 puts the table stopband only below -82 dB beyond 1.34 MHz. Rebuilding the table and moving the tone across one channel spacing, the worst channel at 1.875 MHz or more reaches -82.4 dB, and about 29% of positions exceed -94 dB (a model result, not a measurement). The rebuild agrees with the paper at both measured positions (-94.8 against -95.3 dB at n = -2 for the offset tone). Resolve by sweeping the leakage measurement over tone offset, or quote the worst case.

#### I-2: Exported series is aliased (B-02)

The channel passes +/-0.876 MHz and is exported at 1 MS/s with no further filter. The paper's own tone appears in channel 1192 at -0.1 dB, where after export it is indistinguishable from a tone 1 MHz lower. The modulation of a lone tone fits, as the paper says; noise and neighbours fold in, and the paper does not say so. The second- and third-generation readouts filter each tone before decimating to the same rate [C-004] [C-002]. Resolve with per-resonator filtering before decimation, or a two-tone test.

## 4. Minor and cosmetic points

- D-05: the converter is the largest noise term, but by the paper's numbers arithmetic is a substantial share: data-sheet converter noise is 0.456 counts against 0.554 measured, and the simulated 0.59 (11 frames) implies about 0.37 counts of arithmetic. Give a noise budget.
- A-02 (note): the equal multiplication rate holds because this input is real and half as wide (Sec. 4.1, Table 3); per GHz the rate doubles. Repeat this in the abstract and Sec. 9.
- A-08 (note): every exported frame has the same overlap state (Secs. 4.3, 4.4); the alternation rests on RTL simulation, and stop and restart without the periodic pulse are not reported.
- B-03 (note): the second-generation readout samples at the same rate only after low-pass filtering.
- E-02: expected decay times 29.70 and 76.20 us are not 2x and 5x 14.75 us; the computation is not described.
- F-04: the test method of the comparison bank could not be checked (abstract only).
- F-06: array operation rests on proceedings not opened.
- E-01 (note): all three decay times are 0.5-0.7% low, several standard uncertainties; the budget is Type A only.
- D-04 (note): SNR is defined with the source off; tone-on phase noise is about 0.7 dB above the idle prediction.
- The packet size implies 16-bit samples from an 18-bit output; say which bits are kept.
- Set-up slack at 512 MHz is exactly zero.

## 6. References

Records of the references with a DOI or arXiv identifier match, except one thesis DOI the lookup did not find. Preprints of [3], [8], [13], [17], [22], [29], [30] support their use as checked; [8] supports the rate, reached there after filtering. The Smith 2021 full text [12] and the AMD data sheet [37] could not be read.

## 7. Methods

Filter design: sound and reproducible. Two-chain reference and coherent estimator: sound. Gaps: isolation at essentially one tone position, one overlap state on hardware, no anti-alias step before decimation, no arithmetic noise budget, no systematic uncertainty for decay times, data only on request.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Leakage against tone offset.
2. Two-tone aliasing test, or per-resonator filtering.
3. Noise budget for truncation, and SNR with the source on.
4. A 2 MS/s board capture of both overlap states, including stop and restart.
5. Resource comparison at equal bandwidth.
6. Fit window and reference computation for the decay times.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: split-path architecture | established |
| A-02: 16 taps at 8-tap rate | established |
| A-08: rules make design correct and restartable | established |
| C-01: response follows model | established |
| C-02: full gain in common band | established |
| D-01: -94 dBc isolation | established in part |
| D-04: SNR within 1.7 dB | established |
| E-01: pulse decay | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Split-path architecture | 2 | Supported | none | High |
| A-02 | 16 taps at an 8-tap rate | 2 | Supported | none | Medium |
| A-03 | Flat region | 1 | Supported | none | High |
| A-04 | Depth comparison | 1 | Supported | none | High |
| A-05 | Integer table | 1 | Supported | none | High |
| A-06 | Full-scale headroom | 1 | Supported | none | High |
| A-07 | Timing closure | 1 | Supported | none | High |
| A-08 | Control rules | 2 | Supported | none | Medium |
| B-01 | Export period | 1 | Supported | none | High |
| B-02 | 1 MS/s export | 2 | Partially Supported | Major | Medium |
| B-03 | Comparison with [8] | 1 | Supported | none | High |
| B-04 | Passband ripple | 1 | Supported | none | High |
| C-01 | Response vs model | 1 | Supported | none | High |
| C-02 | Full gain in overlap | 1 | Supported | none | High |
| C-03 | Restart repeatability | 1 | Supported | none | High |
| D-01 | Far-channel leakage | 2 | Partially Supported | Major | Medium |
| D-02 | Adjacent channel | 1 | Supported | none | High |
| D-03 | Interleaving images | 2 | Supported | none | High |
| D-04 | SNR vs limit | 2 | Supported | none | Medium |
| D-05 | Channelizer no longer limiting | 2 | Partially Supported | Minor | Medium |
| D-06 | Estimator floor | 1 | Supported | none | High |
| E-01 | Pulse decay time | 2 | Supported | none | High |
| E-02 | Scaled pulses | 1 | Cannot Evaluate | Minor | High |
| E-03 | Phase noise | 1 | Supported | none | High |
| F-01 | Prior prototype lengths | 1 | Supported | none | Medium |
| F-02 | Longest prototype | 1 | Supported | none | Medium |
| F-03 | Only shared-FFT design | 1 | Supported | none | Medium |
| F-04 | Test method of [12] | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Phase-noise range | 1 | Supported | none | High |
| F-06 | Operation with array | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Smith et al. | abstract | confirmed |
| C-002 | Smith et al. | full_text | confirmed |
| C-003 | McHugh et al. | full_text | confirmed |
| C-004 | Fruitwala et al. | full_text | confirmed |
| C-005 | Yu et al. | full_text | confirmed |
| C-006 | Bracken et al. | full_text | confirmed |
| C-007 | Liu et al. | full_text | confirmed |
| C-008 | Ferreyro et al. | full_text | confirmed |
| C-009 | Price | full_text | corrected |
| C-010 | AMD | none | unverified |
| C-011 | Hernández Fernández et al. | metadata | unverified |
| C-012 | Hernández Fernández et al. | metadata | unverified |
| C-013 | Smith et al. | none | unverified |

## Appendix C: Limits of this review

- No raw data or code; measured values are read from the paper.
- The model checks use my own reconstruction of the coefficient table; it matches the stated path sum and responses but is not the authors' file.
- [12] read as abstract only; [18] and [37] not reached; [19], [20] metadata only; journal versions not opened where a preprint was read.
- No wider literature search for longer prototypes or prior use of the control rules.
- Benchmarks for checklist items P-10 and P-12 are unverified judgement.
