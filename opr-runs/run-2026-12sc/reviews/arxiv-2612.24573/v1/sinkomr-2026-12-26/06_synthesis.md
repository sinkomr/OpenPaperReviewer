# Review of "Gigacount-per-second single-photon detection with sub-50-ps timing jitter using superconducting nanowires"

| | |
|---|---|
| Paper | arXiv:2612.24573, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a superconducting nanowire single-photon detector system with 32 channels (31 run together) and an AC-coupled "memory-configurable" readout. The measurements show a fast, working array: a 3-dB count rate of 2.2 Gcps, a recorded 4.5 Gcps, and, at 1 Gcps, a 62 ps half-maximum timing width after offline time-walk correction. The headline numbers are narrower than the abstract suggests: 47 ps is what remains after subtracting approximate laser and timing-electronics widths from records taken one channel at a time; 17.1 ps is the average of channels measured alone; and 54.8% efficiency is a product of two separately plotted values. The most important gap is that nothing measured on this array isolates what the new readout contributes.

**In plain language.** The detector can count billions of single light particles per second and time them precisely. Some of the quoted precision and efficiency figures are estimates or were obtained under easier conditions than normal operation. The paper does not show, on this device, that the new electronic circuit is the reason for the performance.

## 2. What the paper establishes

- The device and its per-channel behaviour: dead time about 7 ns and recovery about 10 ns (B-01), per-channel means (B-02), geometry (A-01).
- High count rate: 2.2 Gcps at 3 dB (C-01) and a point near 4.5 Gcps at about 7% relative efficiency (C-02), consistent with a simple dead-time estimate (C-03).
- Offline time-walk correction narrows every channel to near a pile-up-free reference (D-04). This internal comparison is a good check.
- Thermal crosstalk is shown and suppressed at the chosen bias (D-07). The reduced background fraction is as stated (B-06).
- Measured and instrument-subtracted widths are both given, the channel exclusion is disclosed, and Fig. 5 marks estimated points (E-04). The cited figures for the QKD and DSOC detectors check against their sources (E-06, E-07).

![Timing width against count rate](figures/fig3c_jitter_vs_rate.png)

*What to look at: the solid red (instrument-subtracted) width rises from about 26 ps to about 125 ps with count rate. From Fig. 3c of Wang et al., arXiv:2612.24573; cropped.*

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 47 ps and "sub-50-ps under simultaneous operation" figures are derived, offline values (D-05, E-03)

The combined width measured at 1 Gcps is 62 ps (83 ps before correction). 47 ps follows from subtracting a ~30 ps laser and ~27 ps timing-converter width in quadrature, although the shapes are not Gaussian and neither width has an uncertainty; a laser width of 25–35 ps would give about 50–44 ps. Timestamps were recorded channel by channel (2 s each, all 31 channels live) and combined offline after a further alignment (Sec. 2.3, App. C). Channel 25 was not operated. No corrected values are given above 1 Gcps, where uncorrected widths exceed 100 ps. A real-time combined measurement with a characterised instrument response would settle it.

#### I-2: The role of the readout and the "resolved" trade-off are not shown on this array (A-02, A-03, A-04, E-01, E-09)

No conventional-readout control, baseline trace, bias scan at several rates or burst test is reported. The component values follow the design rule of [C-001], but the nanowire's recovery constant, to which the readout memory is said to be matched, is not given. The output pulse's negative tail lasts 20 ns or more against a 10 ns efficiency recovery; this does not disprove the matching, which is simply not measured. The cited preprint [C-001] does show a benefit for single detectors (about 29 against 45 ps near 10 Mcps and a stable bias limit), which supports the direction but not the array. The conclusion says the trade-off is resolved, but the paper's own instrument-subtracted width rises from about 26 ps to 79 ps at 1 Gcps, and to 47 ps after correction against 28 ps at 5 Mcps. A same-array comparison with and without the readout would settle it.

#### I-3: 17.1 ps is a single-channel average, not the system's low-rate jitter (B-03)

It was measured one channel at a time, with a different laser and an oscilloscope, near switching current. The operating array measured 49 ps at 5 Mcps, 28 ps after instrument subtraction. The abstract attaches 17.1 ps to "the fabricated detector system"; the conclusion's wording ("average channel timing jitter") is accurate.

#### I-4: The 54.8% efficiency at 1 Gcps is a product with an unstated bias (C-05)

54.8% is the normalized value 0.73 (Fig. 2g) times the 75.1% plateau (Fig. 2f). The parallel system is biased at 0.77 of switching current, where the array curve of Fig. 2f reads about 71%, which would give about 52%. The single-channel curves (Figs. A1c, A2) sit close to their plateaus at the working point, so the shortfall may be smaller. The paper states neither the bias for Fig. 2g nor an uncertainty; the value is best read as about 52–55% for TE light.

## 4. Minor and cosmetic points

- B-04 (Supported): no SDE calibration method or uncertainty is given for the 75.1% maximum.
- A-05: the anti-latching and disturbance robustness is untested.
- B-05: the cause of the 1.2 polarization ratio is not isolated. B-07: the blackbody origin of dark counts is untested.
- C-04: the model matches the 3-dB point, but the loss at 1 Gcps is 27% against 23% predicted.
- D-01: subtracted widths are estimates. D-02: causes of the excess jitter are not separated. D-03: no electrical-crosstalk data. D-06: the laser-tail controls are not shown.
- D-08 (cosmetic): crosstalk delay is given as 2–5 ns; plotted peaks are about 0.9–1.7 ns.
- E-02: no comparison supports "without the noise penalty of DC coupling". E-05 (cosmetic): the cited work reports 11.7 Gcps by per-pixel characterization. E-08: Fig. 5 mixes subtracted and measured widths, labelled FWHM. E-10: multimode operation was tested only with a single-mode launch into the fibre.
- Channels 7 and 30 stay near 140 ps at 1 Gcps without explanation.

## 6. References

[32], [8], [5], [42], [34], [37] and [36] support their use ([36] on the abstract). [39] supports the design principle and single-detector benefit only. [23] supports a statement close to but not the same as the one made; [24] is a co-citation whose figures are in [5]. The jitter value plotted for [33] could not be checked. The record checks of references with DOIs or arXiv identifiers found no missing work; [12] carries a published correction and is background only.

## 7. Methods

Sound: the pile-up-free reference, disclosure of the excluded channel, the event-divider description and the thermal-crosstalk study. Gaps: instrument-width subtraction without uncertainty or tail widths; offline sequential combination; no efficiency calibration or uncertainty; no readout control; data on request only and no code.

## 8. What would settle the open questions

1. Same array with a conventional readout: jitter and usable bias against count rate (I-2).
2. Real-time, all-channel jitter at 1 Gcps with a measured instrument response, plus tail widths (I-1).
3. Calibrated SDE with uncertainty at the operating bias, at 1 Gcps (I-4).
4. System jitter at low rate under parallel bias, quoted beside the single-channel mean (I-3).
5. Nanowire kinetic inductance and recovery constant.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: readout memory matched to recovery | established in part |
| A-03: suppresses degradation, stable, mitigates trade-off | established in part |
| B-03: 17.1 ps at low rate | established in part |
| B-04: 75.1% maximum SDE | established (TE light; uncertainty not given) |
| C-02: 4.5 Gcps | established |
| C-05: 54.8% at 1 Gcps | established in part |
| D-05: 47 ps at 1 Gcps | established in part |
| E-01: trade-off resolved | established in part |
| E-03: Gcps with sub-50 ps, simultaneous | established in part |
| E-09: opens a new route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device geometry | 1 | Supported | none | Medium |
| A-02 | Readout memory matched to recovery | 2 | Partially Supported | Major | Medium |
| A-03 | MCR suppresses readout-induced degradation | 2 | Partially Supported | Major | Medium |
| A-04 | Stable operating point without readjustment | 2 | Unsupported | Major | Medium |
| A-05 | Anti-latching robustness | 1 | Unsupported | Minor | Medium |
| B-01 | Dead time and recovery from g2 | 1 | Supported | none | High |
| B-02 | Per-channel means | 1 | Supported | none | High |
| B-03 | 17.1 ps at low count rates | 2 | Partially Supported | Major | High |
| B-04 | Maximum SDE 75.1% | 2 | Supported | none | Medium |
| B-05 | Weak polarization dependence and its cause | 1 | Partially Supported | Minor | Medium |
| B-06 | Background fraction | 1 | Supported | none | High |
| B-07 | Origin of dark counts | 1 | Unsupported | Minor | Medium |
| C-01 | 3-dB count rate | 2 | Supported | none | High |
| C-02 | Maximum count rate | 2 | Supported | none | Medium |
| C-03 | Agreement with dead-time estimate | 1 | Supported | none | High |
| C-04 | Readout adds no loss | 2 | Partially Supported | Minor | Medium |
| C-05 | Efficiency at 1 Gcps | 2 | Partially Supported | Major | Medium |
| D-01 | System jitter at three rates | 2 | Partially Supported | Minor | Medium |
| D-02 | Causes of excess over single-channel prediction | 2 | Partially Supported | Minor | Medium |
| D-03 | No electrical crosstalk | 1 | Unsupported | Minor | Medium |
| D-04 | Time-walk correction works per channel | 1 | Supported | none | High |
| D-05 | 47 ps at 1 Gcps | 3 | Partially Supported | Major | High |
| D-06 | Residual tail from laser | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Thermal crosstalk below 1% | 1 | Supported | none | Medium |
| D-08 | Crosstalk delay | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Trade-off resolved | 3 | Partially Supported | Major | High |
| E-02 | No DC-coupling noise penalty | 2 | Unsupported | Minor | Medium |
| E-03 | Gcps with sub-50-ps under simultaneous operation | 3 | Partially Supported | Major | High |
| E-04 | Benchmark conditions of Ref. 32 | 1 | Supported | none | High |
| E-05 | Prior 10 Gcps | 1 | Partially Supported | Cosmetic | Medium |
| E-06 | QKD detector figures | 1 | Supported | none | High |
| E-07 | DSOC figures | 1 | Supported | none | Medium |
| E-08 | Combined performance ranks high | 2 | Partially Supported | Minor | Medium |
| E-09 | New route | 2 | Partially Supported | Major | Medium |
| E-10 | Multimode-fibre compatibility | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Reference [39]: Wang et al., arXiv:2612.01104 (2026) | full text | confirmed |
| C-002 | Reference [32]: Craiciu et al., Optica 10, 183 (2023); read as arXiv:2210.11644v1 | full text (arXiv version) | confirmed |
| C-003 | Reference [8]: Wollman et al., Opt. Express 32, 48185 (2024); read as arXiv:2409.02356 | full text (arXiv version) | confirmed |
| C-004 | Reference [5]: Grünenfelder et al., Nat. Photonics 17, 422 (2023); read in PMC (PMC10162938) | full text | confirmed |
| C-005 | Reference [42]: Stasi et al., ACS Photonics 12, 320 (2025); read as arXiv:2406.15312v2 | full text (arXiv version) | confirmed |
| C-006 | Reference [33]: Tan et al., APL Photonics 10, 106113 (2025) | abstract | unverified |
| C-007 | Reference [34]: Kerman et al., J. Appl. Phys. 113, 144511 (2013); read as arXiv:1302.2852 | full text (arXiv version) | confirmed |
| C-008 | Reference [23]: Xiao et al., Optica (10.1364/OPTICA.608434) | abstract | confirmed |
| C-009 | Reference [37]: Mueller et al., Appl. Phys. Lett. 122 (2023); read as arXiv:2210.01271 | full text (arXiv version) | confirmed |
| C-010 | Reference [24]: Resta et al., Nano Lett. 23, 6018 (2023); read as arXiv:2303.17401v2 | full text (arXiv version) | confirmed |
| C-011 | Reference [36]: Wang et al., Phys. Rev. Applied 26, 024049 (2026) | abstract | confirmed |
| C-012 | Correction notice to reference [12], doi:10.1038/s41566-026-01927-x | metadata (Crossref relation) | unverified |

## Appendix C: Limits of this review

- Publisher versions of several sources were not read; arXiv versions were used where noted. [33] and [23] and [36] were read as abstracts only.
- [29], [38] and [40] and the background references were checked for their records, not their content ([38] abstract seen only as a database record).
- The correction to [12] is known from its Crossref record only; the notice was not read. [12] is background and no finding rests on it.
- No raw data or code were available. Values read from figures carry the stated reading uncertainties.
- The supporting control measurements mentioned for the laser tail are not in the paper.

## Citation verification

Citation verification: partial. Unverified: the jitter value the paper plots for [33] (abstract only, which gives none) and the text of the correction to [12]. No Critical or Major finding rests on either. Phase 7 was done in a separate context; see `07_verification.md`.
