# Review of "Neural-network-assisted photon-number-resolving detection of nanosecond optical pulses"

| | |
|---|---|
| Paper | arXiv:2612.15220v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reads the single output of a 28-pixel parallel SNSPD with a CNN trained on synthetic waveforms, and characterises it by detector tomography for long optical pulses. The demonstration holds, and so does the qualitative result that the network recovers photon-number information that peak-amplitude thresholding loses. The headline numbers hold only relative to an assumed detector model with efficiency 0.90, which the paper does not measure. Over an efficiency range of 0.85 to 0.95 the reviewer's refit moves the gain in mean diagonal probability from about 10 to 36 points, and the fidelity gain from about 3 to 20 points. The most important reason is that the reference efficiency enters both numbers strongly and is carried with no uncertainty.

**In plain language.** The authors use a neural network to count photons in light pulses that are too long for the usual method. The network clearly does better than the usual method. How much better, as a number, depends on an assumption about the detector that the paper did not measure. The paper also does not compare the network's results on real data with what its simulations predict.

## 2. What the paper establishes

- Peak-amplitude readout degrades badly for these long pulses (A-01).
- A working full-waveform CNN readout of a 28-pixel parallel SNSPD, characterised by tomography with 140 probe intensities of 1e5 shots each (G-01).
- On the same waveforms, the network's outcomes are far more selective for photon number than threshold outcomes, shown by F_m, which needs no detector model (D-05, F-01, G-02, G-03).
- On synthetic data the network classifies click number with 97 % macro-averaged recall (C-01, C-03).
- The noise model reproduces the measured autocorrelation (B-05), and the photon-number calibration passes a count-rate check (B-01).

The reviewer reproduced the three quoted fidelities from the pixels of Fig. 4.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline numbers depend strongly on an assumed efficiency (D-03, E-01)

Both the fidelity and the effective readout map are measured against C(28, 0.90). The value 0.90 is described as manufacturer-provided; the cited device paper reports at most 88 % for its unit [C-001]. The paper's own count-rate check fixes efficiency times photon number only to about ±5 %.

| η assumed | 0.85 | 0.875 | 0.90 | 0.925 | 0.95 |
|---|---|---|---|---|---|
| Fidelity, LP threshold / NN (%) | 87.7 / 90.6 | 85.0 / 92.3 | 81.9 / 93.5 | 78.2 / 94.0 | 74.0 / 93.8 |
| Mean T_cc, LP threshold / NN | 0.585 / 0.680 | 0.560 / 0.754 | 0.535 / 0.810 | 0.509 / 0.844 | 0.485 / 0.848 |

These are reviewer calculations from digitised Fig. 4 (method in the methods section). The direction of the NN advantage holds across this range; its size does not. Also, the NN selectivities F_m of Fig. A5 for m = 2 to 5 exceed what any readout placed after C(28, 0.90) can produce, so the chosen reference cannot describe the NN data. The threshold levels of the baseline are not stated, and neither headline number has an uncertainty; the bootstrap intervals of Fig. 5(d) cover tomography resampling, not the reference.

What would resolve it: a measured efficiency with its uncertainty, a stated threshold rule, and both numbers reported across that uncertainty.

## 4. Minor and cosmetic points

- A note, not a lowered verdict (D-01): the paper says tomography lets the model prediction TC be evaluated but does not show the comparison. From Table I and Eq. (10) with η = 0.90 the reviewer's prediction has 99.6 % fidelity to the nominal model, against 93.5 % measured (95.4 % between measurement and prediction). Synthetic recall at 6 and 7 clicks (0.94, 0.91) is therefore not evidence of performance on real waveforms; the paper labels it synthetic and takes its experimental numbers from tomography. Efficiency, re-firing pixels, afterpulsing or the network's response to real waveforms could account for the difference.
- "Higher than short-pulse thresholding" (E-02) and T_66 = 0.608 (E-03) reverse or move widely with the assumed efficiency.
- The fit residual of Eq. (28) is announced and not reported (E-05).
- The recovery and afterpulsing explanation is untested and omits over-counting by the network (E-06).
- Of refs. [28]-[30], only [29] shows nanosecond-scale pulsed squeezing [C-005, C-006, C-007] (A-02).
- Ref. [13] is about a Bell-state analyzer and does not support its sentence [C-003] (cosmetic; A-03 stands).
- 15 ns is the full recovery time; efficiency is 96 % recovered at 5 ns [C-001] (A-05).
- The dark-count probability is 1e-5, not 1e-6, for the 100 ns window (B-06).
- Coverage of the amplitude spread by ±10 % and the robustness benefit of uniform sampling are not shown (B-03, B-04).
- F_m assumes a flat prior over photon number (F-02).
- No latency estimate supports the FPGA outlook (G-04).
- The MLP accuracy is 66.85 % in Fig. A4 and about 71 % at 200k in Fig. A3 (stated to be different test sets; the size of the gap is not discussed).
- "15 ns" is not defined; I(t) in Fig. 2(a) has a half-maximum width of about 9 ns.
- Fig. 4 has no colour bar; [32] lacks volume and article number; no data or code statement.

## 6. References

[26], [29] and [34] support their use. [27] supports it in part (dead time). [12] supports A-03 (abstract). [13], [28] and [30] do not support the sentences they are cited for; [28] and [30] were judged from abstracts. Related work not cited: a principal-component readout of full SNSPD traces [C-009], a natural simpler baseline.

## 7. Methods

Sound: large tomography data set; the same waveforms for both long-pulse readouts; bootstrap intervals; a checked noise model; an explicit calibration chain with an independent count check. Gaps: reference efficiency not measured or varied; synthetic signal model not validated; thresholds, regularizer, fit residual, data and code not given.

## 8. What would settle the open questions

1. Measure the system efficiency with uncertainty and propagate it (smallest set for I-1, with 2).
2. State and optimise the thresholds.
3. Compare Π(LP,NN) with T_syn C and report residuals (note on D-01).
4. Compare synthetic and measured waveform statistics; test on known-click data.
5. Add a non-neural waveform baseline; release data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: peak amplitude fails for long pulses | established |
| D-03: fidelity 81.9 % to 93.5 % | established in part |
| D-05: network recovers waveform information | established |
| E-01: mean diagonal 53.3 % to 80.6 % | established in part |
| G-01: NN readout of 15 ns pulses demonstrated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Peak amplitude fails for long pulses | 1 | Supported | none | High |
| A-02 | Pulses longer than 1 ns in squeezing experiments | 1 | Partially Supported | Minor | Medium |
| A-03 | PNR discrimination matters for protocols | 1 | Supported | none | Medium |
| A-04 | P-SNSPD efficiencies near limits for short pulses | 1 | Supported | none | High |
| A-05 | Pixel dead time | 1 | Partially Supported | Minor | High |
| B-01 | Count-rate check of calibration | 1 | Supported | none | High |
| B-02 | Training on synthetic data from measured h(t), I(t), noise | 1 | Supported | none | High |
| B-03 | ±10 % covers amplitude variation | 1 | Unsupported | Minor | Medium |
| B-04 | Uniform amplitudes improve robustness | 1 | Unsupported | Minor | Medium |
| B-05 | AR(7) noise autocorrelation | 1 | Supported | none | High |
| B-06 | Dark-count probability and neglect | 1 | Partially Supported | Minor | High |
| C-01 | Synthetic recall | 1 | Supported | none | High |
| C-02 | Accuracy saturates with data size | 1 | Supported | none | Medium |
| C-03 | CNN better than MLP in every class | 1 | Supported | none | High |
| D-01 | Tomography and the model comparison | 2 | Supported | none | Medium |
| D-02 | Short-pulse fidelity 95.1 % | 2 | Supported | none | Medium |
| D-03 | Fidelity gain over peak readout | 2 | Partially Supported | Major | Medium |
| D-04 | Recovers most of the agreement in multiphoton regime | 2 | Supported | none | Medium |
| D-05 | NN recovers information from the waveform | 2 | Supported | none | High |
| E-01 | Mean diagonal of effective readout map | 2 | Partially Supported | Major | High |
| E-02 | NN diagonals above short-pulse thresholding | 2 | Partially Supported | Minor | Medium |
| E-03 | Values at c = 6 | 2 | Partially Supported | Minor | Medium |
| E-04 | Differences are not intrinsic efficiency changes | 1 | Supported | none | High |
| E-05 | Fit quality assessed | 1 | Unsupported | Minor | High |
| E-06 | Recovery and afterpulsing raise outcomes | 2 | Unsupported | Minor | Medium |
| F-01 | Two-photon selectivity | 2 | Supported | none | Medium |
| F-02 | Independent of input distribution | 1 | Partially Supported | Minor | High |
| F-03 | Wigner negativity reproduced | 1 | Supported | none | Medium |
| G-01 | Demonstration of NN readout | 2 | Supported | none | High |
| G-02 | Controlled comparison on same waveforms | 1 | Supported | none | High |
| G-03 | Improvement is from readout | 1 | Supported | none | High |
| G-04 | FPGA real-time heralding | 2 | Unsupported | Minor | Medium |
| G-05 | Extension to other detectors | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Stasi et al., ACS Photonics 12, 320 (2025); arXiv:2406.15312 | full_text | confirmed |
| C-002 | Stasi et al., Phys. Rev. Applied 19, 064041 (2023); arXiv:2207.14538 | full_text | confirmed |
| C-003 | Lee et al., Quantum Inf. Process. 20, 149 (2021); arXiv:2009.08584 | full_text | confirmed |
| C-004 | Provazník et al., Opt. Express 28, 14839 (2020) | abstract | confirmed |
| C-005 | Arnbak et al., Opt. Express 27, 37877 (2019) | abstract | confirmed |
| C-006 | Madsen et al., Nature 606, 75 (2022) | full_text | confirmed |
| C-007 | Xu et al., Opt. Express 34, 697 (2026) | abstract | confirmed |
| C-008 | Lundeen et al., Nature Physics 5, 27 (2009); arXiv:0807.2444 | full_text | confirmed |
| C-009 | Kuijf et al., arXiv:2511.13475 (2025; v3 2026) | abstract | corrected |

## Appendix C: Limits of this review

- Π and T values were digitised from figures (n up to 15 only); no raw data or code exist to the reviewer's knowledge. The refit's constraints are the reviewer's choice; the paper does not state its own.
- The sensitivity sweep varies the reference efficiency with Π fixed. It does not redo tomography.
- [12], [28], [30] read as abstracts only; [26], [27], [29] read in the relevant sections of the full text. Optica's site was not reachable from this session.
- Background references were checked as records only.
