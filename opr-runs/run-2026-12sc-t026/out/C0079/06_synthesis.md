# Review of "A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors"

| | |
|---|---|
| Paper | arXiv:2612.01104, v1 |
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

The paper proposes reading an SNSPD through a small coupling capacitor with a matched series resistor and inductor to ground, and reports a stable bias limit up to about 12 Mcps, jitter of 29 ps instead of 45 ps near 10 Mcps, and 254 Mcps on a 200 nH device. The design rule is exact for ideal parts, and the measured bias-limit and jitter differences are clear in the figures. Several things do not hold as written. The most important: the bias-point stability follows from the DC path through the added branch, not from matching the readout memory to the detector. The statements that the readout no longer limits count rate, and that this architecture is new, are stronger than the evidence, since no control was measured on the fast device and closely related circuits are already published and cited by the paper itself. Separately, the stated cause of the faster autocorrelation recovery (51 against 47 ohm) is too small by a wide margin.

**In plain language.** The added circuit appears to let this light detector work better when photons arrive often. The paper's explanation of why is only partly right. It is not shown that the electronics have stopped being the speed limit.

## 2. What the paper establishes

- A small capacitor turns the output pulse bipolar (A-02), and the rule R_RL = R_L, L_RL = C_tot R_L^2 leaves the detector seeing a pure resistance (A-03, A-04, A-05).
- On the first device, the circuit keeps the maximum bias current at about 27.0 uA up to about 12 Mcps while the conventional readout falls to about 22.2 uA (C-01, C-02), consistent with the known charge-accumulation effect (A-01, C-03).
- Near 10 Mcps jitter is about 29 ps against 45 ps, each at 0.92 of its own maximum bias (C-05), with equal jitter at low rate (B-04, B-08) and similar normalized efficiency (B-03).
- The 200 nH device was counted up to 254 Mcps, with 130 Mcps at half efficiency (D-01, D-02).
- The amplitude ratio (B-01) and the lower-bandwidth consequence for amplifiers (E-03) follow from the data and circuit.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Bias stability is credited to memory matching (C-04)

With the paper's own design rule the detector load is R_L at all frequencies (Methods, Topic 1), so the detector current is independent of C_tot, and the RL branch gives it a DC return. The removal of the bias shift therefore comes from the branch, for a short or a long capacitor. Fig. 4 changes capacitor and branch together. L-R paths to ground and DC-coupled loads are already reported to remove this effect [C-001, C-002]. A measurement with each element alone would settle it.

#### I-2: Why jitter improves is not shown (C-06)

No baseline is measured. The paper cites ref. [18] for the benefit of mitigating baseline fluctuations, but the preprint of [18] reports that shortening the readout time constant (capacitors 2.2 to 100 nF, 10 Mcps) raises baseline noise and jitter, from about 38 to 140 ps [C-004]. MCR uses 33 to 100 pF with a bipolar waveform, well outside that range, so [18] decides nothing about MCR. It does show that baseline fluctuations add jitter, not that this readout suppresses them. The published version of [18] was not opened. The measured jitter difference (C-05) is not affected.

#### I-3: "Readout no longer the dominant limit" is untested (D-03)

254 Mcps is the last point at the largest flux, with the curve still rising. Its closeness to R_L/L_k = 250 MHz is not a test: that rate is not a ceiling for an exponentially recovering detector, and normalized efficiency there is 0.12. No other readout was measured on this device, and no model of count rate against flux is compared.

#### I-4: Novelty is stated more broadly than shown (E-01)

Ref. [25] places a series L-R path to ground before a capacitively coupled amplifier, to damp ringing, shorten the pulse and provide a DC path [C-001]. The DSOC readout was tuned to put the undershoot within the recovery time [C-003]. Ref. [27] reports an R-L filter that raises count rate and lowers high-flux jitter (abstract) [C-005]. What remains is the matched rule that decouples C_tot from the detector current, and its demonstration.

## 4. Minor and cosmetic points

- B-07 (Contradicted): the faster autocorrelation recovery with MCR is put down to 51 against 47 ohm, which can compress the time axis by at most 1.085. Read from Fig. 3d, the conventional curve takes 1.20, 1.56 and 1.66 times as long to reach 0.5, 0.9 and 0.95 (14.3/11.9, 25.7/16.5, 31/18.7 ns). The runs differed (bias, temperature, discriminator) or the recovery is not the assumed exponential. No conclusion in Sec. 4 rests on it, but it bears on how far the measured circuits match Fig. 2d.
- B-02: the 81% amplitude is attributed to branch insertion loss without evidence; a finite rise time through a 5 ns high-pass would give a similar reduction.
- B-05: low-frequency noise suppression is asserted without a noise measurement.
- B-06: g2 on an efficiency plateau would hardly show a current overshoot; the bias used is not stated.
- The flux axis of Fig. 6 is not the incident photon rate; it equals the count rate at unit normalized efficiency.
- Fig. 6 writes 254 Mcps as approximately L_k/R_L; a rate should be R_L/L_k.
- Circuit values for Figs. 3-5, the conventional capacitor, and absolute efficiency are not given.
- The measured MCR undershoot (about 22% of peak, 8 ns after it) is deeper and earlier than in the Fig. 2c design (12.5%, about 14 ns after the step).
- Ref. [17] is dated 2005 (record: 2006); ref. [5] repeats the doi.org prefix; ref. [15] has a garbled page range.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs. [14], [17], [20] and [25] support their use (read as preprints), [27] on its abstract. Ref. [18] does not support the Sec. 3.2 use (preprint). Refs. [9] and [24] support it in part: their RL branches are on chip, against crosstalk (preprints). Ref. [21] could only be read as an abstract, which does not settle the full sentence. Uncited but relevant: count-rate-dependent jitter and its software correction [C-010].

## 7. Methods

The ideal circuit analysis is correct and the two-readout comparisons in Figs. 3-5 are informative. Gaps: no control that separates the branch from the capacitor, no control readout on the fast device, no baseline measurement, unfitted recovery curves, missing circuit values, no uncertainties, and no supplement or data.

## 8. What would settle the open questions

Smallest set for the main problems: items 1, 2 and 3.

1. Fig. 4 and Fig. 5 with the branch alone (large capacitor) and the small capacitor alone (I-1, I-2).
2. On the 200 nH device, a control readout and a count-rate model from measured SDE(I) and L_k/R_L (I-3).
3. Pre-event baseline distributions against rate and C_tot down to the MCR value (I-2).
4. A comparison with refs. [25], [27] and a DC-coupled readout (I-4).
5. Both g2 curves at stated, equal bias and temperature, fitted to L_k/R, with a threshold scan (B-07).
6. The supplement, circuit values, threshold and counting details.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: small capacitor gives a bipolar pulse | established |
| A-04: matched RL rule gives monotonic recovery | established |
| B-08: low-rate performance preserved | established |
| C-01: stable maximum bias with MCR | established |
| C-04: memory matching removes bias drift | established in part |
| C-05: jitter 45 to 29 ps at 10 Mcps | established |
| D-02: 254 Mcps maximum measured | established |
| D-03: readout no longer the dominant limit | established in part |
| E-01: new architecture and design degree of freedom | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Readout memory can exceed detector recovery | 1 | Supported | none | High |
| A-02 | Small C gives a bipolar pulse | 1 | Supported | none | High |
| A-03 | Critical capacitance | 1 | Supported | none | High |
| A-04 | Matched RL rule | 1 | Supported | none | High |
| A-05 | Simulated amplitude maintained | 1 | Supported | none | High |
| B-01 | Measured amplitude ratio | 1 | Supported | none | High |
| B-02 | Cause of the amplitude loss | 2 | Unsupported | Minor | Medium |
| B-03 | SDE and DCR unchanged | 1 | Supported | none | Medium |
| B-04 | Low-rate jitter unchanged | 1 | Supported | none | High |
| B-05 | Low-frequency noise suppression | 2 | Unsupported | Minor | Medium |
| B-06 | Monotonic recovery seen in the experiment | 2 | Partially Supported | Minor | Medium |
| B-07 | Cause of the faster autocorrelation recovery | 2 | Contradicted | Minor | High |
| B-08 | Low-rate performance preserved | 1 | Supported | none | High |
| C-01 | Stable maximum bias current with MCR | 2 | Supported | none | High |
| C-02 | Conventional readout compresses the range | 1 | Supported | none | High |
| C-03 | Charge accumulation explains the compression | 1 | Supported | none | High |
| C-04 | Short memory credited with removing bias drift | 2 | Partially Supported | Major | High |
| C-05 | Jitter at 10 Mcps | 2 | Supported | none | Medium |
| C-06 | Jitter gain attributed to suppressed baseline fluctuation | 2 | Unsupported | Major | Medium |
| D-01 | 3-dB count rate | 2 | Supported | none | Medium |
| D-02 | Maximum measured count rate | 2 | Supported | none | Medium |
| D-03 | Readout no longer the dominant limit | 2 | Partially Supported | Major | High |
| E-01 | Novelty of the architecture and design degree of freedom | 2 | Partially Supported | Major | Medium |
| E-02 | Prior RL networks cited | 1 | Supported | none | Medium |
| E-03 | Easier amplifier design | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Cahall, D. J. Gauthier, J. Kim, Scalable cryogenic readout circuit for a superconducting nanowire single-photon detector system, Rev. Sci. Instrum. 89, 063117 (2018) | full_text | confirmed |
| C-002 | A. J. Kerman, D. Rosenberg, R. J. Molnar, E. A. Dauler, Readout of superconducting nanowire single-photon detectors at high count rates, J. Appl. Phys. 113, 144511 (2013) | full_text | confirmed |
| C-003 | E. E. Wollman et al., An SNSPD-based detector system for NASA's Deep Space Optical Communications project, Opt. Express 32, 48185 (2024) | full_text | confirmed |
| C-004 | D.-P. Wang et al., Timing jitter induced by stochastic baseline fluctuations in high-count-rate superconducting nanowire single-photon detectors, Phys. Rev. Applied 26, 024049 (2026) | full_text | confirmed |
| C-005 | C.-M. Li et al., Practical High-Efficiency SNSPD Balanced High Speed and Low Jitter on Filter Circuit, IEEE Trans. Appl. Supercond. 34 (2024) | abstract | confirmed |
| C-006 | L. Stasi et al., Enhanced Detection Rate and High Photon-Number Efficiencies with a Scalable Parallel SNSPD, ACS Photonics 12, 320 (2025) | full_text | corrected |
| C-007 | M. Perrenoud et al., Operation of parallel SNSPDs at high detection rates, Supercond. Sci. Technol. 34 (2021) | full_text | corrected |
| C-008 | Q.-Y. Zhao et al., Counting rate enhancements in superconducting nanowire single-photon detectors with improved readout circuits, Opt. Lett. 39, 1869 (2014) | abstract | confirmed |
| C-009 | A. J. Kerman et al., Kinetic-inductance-limited reset time of superconducting nanowire photon counters, Appl. Phys. Lett. 88 (2006) | full_text | confirmed |
| C-010 | A. Mueller et al., Time-walk and jitter correction in SNSPDs at high count rates, Appl. Phys. Lett. 122 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material (derivation, setup, jitter fit, waveforms) was not available.
- Refs. [9], [14], [17], [18], [20], [24], [25] were read as arXiv versions; published texts not opened. Refs. [21], [27] and Mueller et al. as abstracts only. Refs. [26], [28] were not judged for claim E-02, and other background references were checked only as records.
- Values from plots carry reading errors; the 3D projection of Fig. 4 was undone by hand.
- The rise-time estimate (B-02) assumes rise times that the paper does not give.
- No data or code were available.
