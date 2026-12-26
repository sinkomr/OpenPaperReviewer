# Review of "Flux jump correction in the QUBIC TES data pipeline"

| | |
|---|---|
| Paper | arXiv:2609.00249, v1 |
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

The paper presents a pipeline that finds steps in QUBIC bolometer timestreams caused by SQUID flux jumps, measures each step, shifts the later data and fills the transition samples. The basic result holds: the measured steps cluster at one, two and about three times a common value near 4.7×10^5 ADU, and the examples shown are visibly repaired at a few seconds of computing per detector. What is not established is how well the pipeline works. There is no measure of missed or false detections, the correction is scored on nine jumps out of 648, and no test shows the corrected data are fit for CMB analysis. There is a sizeable population below one flux quantum in 2025 (Fig. 8), although the text says there is none of substance, and the claim that the second stage concentrates the amplitudes holds for 2023 but in 2025 only for the peak bin (Fig. 12).

**In plain language.** The detectors' readout sometimes jumps by a fixed step, and the authors wrote software to undo the jumps. The examples shown work, and the step sizes make physical sense. The paper does not show how often the software gets it wrong. Its own plots suggest that for a noticeable share of events in 2025 the step is measured poorly or is not a real jump.

## 2. What the paper establishes

- The mechanism and scale: flux jumps arise from the periodic SQUID response (A-01), appear as large steps (A-02), and the nominal electronics give 4.36×10^5 ADU per quantum (A-07), which the reviewer reproduces.
- Steps cluster at multiples of a common size in both campaigns (D-01, D-02, D-06).
- The pipeline is described and run on 24 datasets (F-01); shifting the data removes the staircase in the examples (E-01).
- With the tree stage the residual step falls for all nine jumps tabulated (E-05).
- Computing cost is low (F-05).
- Good practice: raw and corrected traces are shown side by side, the with and without comparison of the second stage is shown, and the saturation selection effect is stated (B-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Success of detection and correction is not measured (C-05, F-02, F-03)

The abstract says the pipeline "successfully corrects these events"; Sec. 3.3 and Sec. 5 say it rejects false positives and improves reliability. The evidence is example traces (Figs. 6, 9–11) and Table 2, which covers 9 jumps in 4 detectors, about 1 % of the events in Figs. 7 and 8. No missed-jump or false-alarm rate, injected-jump test, residual distribution over all events, or power spectrum or map of corrected data is given. What would resolve it: inject steps of known size and time into jump-free timestreams and report recovery, false alarms and amplitude error; show |R_k|/σ_k for every event; compare noise spectra of corrected and jump-free data.

#### I-2: The gain from the tree stage is not shown beyond examples, and it is not clear in 2025 (E-03, E-04)

Sec. 4.2 says that in both campaigns the tree-based amplitudes are more concentrated around one quantum. Bar heights read from Fig. 12 show this for 2023. For 2025, 227 of 329 with the tree (69 %) lie within 4.2–5.3×10^5 ADU, against 232 of 312 without (74 %); below 4.0×10^5 there are 30 with and 22 without. Only the peak bin is higher (98 against 82), and it covers about the range the figure marks as expected; that much of the claim stands. The two histograms in each panel also hold different numbers of events and omit anything outside the plotted range, so they are not a paired comparison. The no-tree baseline subtracts two single samples, which most averaging estimators would beat, and the formula that converts tree segments into an amplitude is not given. Resolve with paired amplitudes on the same events, a windowed-mean comparison and an injection test.

![Figure 12 of the paper](figures/fig12.png)

*What to look at: in the right panel (2025) the blue (with tree) peak bar is higher than the red one, but most blue bars below 0.41×10^6 are also higher. From Fig. 12 of Costanza et al., arXiv:2609.00249v1; cropped to the two panels.*

#### I-3: Many 2025 events lie below one flux quantum (D-07)

Sec. 4.1 refers to "the absence of a substantial population below the nominal single quantum peak". In the vector data of Fig. 8, 46 of 357 events (13 %) are below 4.0×10^5 ADU and 61 (17 %) below 4.2×10^5, extending to 2.4×10^5. That is more than the group at two quanta. For a fixed step per channel these cannot be true single jumps of that size; they may be mis-measured amplitudes, false detections above the 2×10^5 threshold, or channels with very different gain. Showing their timestreams and channels would decide which.

## 4. Minor and cosmetic points

- r < 0.036 is cited to papers giving 0.037 and 0.032; it is the BICEP/Keck 2021 value (A-03).
- Simons Observatory's target is σ(r) = 0.003 (A-04).
- The statement about existing change-point libraries has no benchmark; a regression tree on time is itself a greedy recursive segmentation (A-09).
- The 2023 I–V rejection count cannot be checked (B-04).
- A one-sample difference of a moving median, as worded, may not give the full-height peaks of Fig. 4 (C-01).
- No false-negative, DBSCAN or parameter-robustness measurement (C-02, C-03, C-04).
- A boundary tolerance of about 10^2 ADU against noise of about 10^4 ADU looks too tight or misprinted (C-06).
- The measured step is 8–9 % above nominal, with no tolerance stated (D-03); finite loop gain lowers the step, so it cannot explain an excess (D-04).
- The two campaigns share peaks but not widths or tails (D-05); their agreement shows repeatability, not accuracy (D-08).
- Event-to-event variation in step size is not demonstrated; a quantized correction should be tried (D-09).
- The dashed lines in Fig. 12 are labelled as a range around theory but exclude 4.36×10^5 (D-10).
- Gap filling is not tested on a spectrum (E-02); one averaging window is used (E-07).
- Transfer to other experiments is untested (F-04).
- Appendix C implies about 75 jumps per dataset; Figs. 7 and 8 give 26–29 (F-06).
- The code was not inspected (F-07).

## 6. References

[29] supports its use. [4], [5], [12] and [26] support narrower statements than the sentences they are attached to. [27] and [36] could not be read. Two sources the paper does not cite were used: the BICEP/Keck 2021 limit and a review of change-point methods.

## 7. Methods

Detector selection is clear for saturation; the I–V rule is unstated. Detection and segmentation are simple and cheap but unscored. The amplitude clusters at multiples of a common step are good evidence that real jumps are measured, while the absolute scale is 8–9 % off nominal. Validation rests on nine jumps and a metric computed on the data used for the estimate. Event counts differ between Fig. 12 variants and Appendix C. A code URL is given; datasets are not identified.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Injection test at fixed parameters: hit rate, false alarms, amplitude and boundary error, tree against a windowed mean (settles I-1 and I-2).
2. Table and plots of the below-quantum 2025 events by detector and dataset (I-3).
3. Residual-step distribution over all events and noise spectra of corrected data (I-1).
4. Per-channel step fit and integer-quantum correction for comparison.
5. The amplitude formula, the filter lag, the boundary tolerance, dataset identifiers and parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: flux jumps arise from the periodic SQUID response | established |
| C-05: the two stages identify real jumps and reject false positives | established in part |
| E-04: the tree stage improves amplitude estimation | established in part |
| F-01: an automated pipeline identifies and corrects jumps | established |
| F-02: it successfully corrects them and enables CMB analysis | established in part |
| F-03: robust, scalable, more accurate and reliable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Origin of flux jumps | 1 | Supported | none | High |
| A-02 | Jumps propagate if uncorrected | 1 | Supported | none | High |
| A-03 | Current bound on r | 1 | Partially Supported | Minor | High |
| A-04 | Sensitivity goals | 1 | Partially Supported | Minor | High |
| A-05 | Stability of operating points | 1 | Supported | none | High |
| A-06 | Finite gain shortens the jump | 1 | Supported | none | Medium |
| A-07 | Conversion factor | 1 | Supported | none | High |
| A-08 | EBEX real-time correction | 1 | Supported | none | High |
| A-09 | Existing libraries are unsuited | 2 | Unsupported | Minor | Medium |
| B-01 | Saturation limit | 1 | Supported | none | High |
| B-02 | Saturation selection effect | 1 | Supported | none | High |
| B-03 | 2025 I–V cut | 1 | Supported | none | Medium |
| B-04 | 2023 I–V cut | 1 | Cannot Evaluate | Minor | High |
| C-01 | The Haar-like filter | 1 | Partially Supported | Minor | Medium |
| C-02 | Minimizing missed jumps | 2 | Unsupported | Minor | High |
| C-03 | DBSCAN settings perform well | 2 | Unsupported | Minor | High |
| C-04 | Thresholds perform robustly | 2 | Unsupported | Minor | High |
| C-05 | Rejecting false positives | 2 | Partially Supported | Major | High |
| C-06 | Precise jump boundaries | 2 | Partially Supported | Minor | Medium |
| C-07 | Tree depth rule | 1 | Supported | none | High |
| D-01 | Events in the grey band | 1 | Supported | none | High |
| D-02 | Two clusters | 1 | Supported | none | High |
| D-03 | Agreement with the expected value | 2 | Partially Supported | Minor | Medium |
| D-04 | Causes of the offset | 2 | Partially Supported | Minor | Medium |
| D-05 | Campaigns are alike | 1 | Partially Supported | Minor | High |
| D-06 | Cluster at three quanta | 1 | Supported | none | Medium |
| D-07 | No population below one quantum | 1 | Contradicted | Major | Medium |
| D-08 | Consistency shows robustness | 2 | Partially Supported | Minor | High |
| D-09 | Event-to-event variation | 2 | Unsupported | Minor | Medium |
| D-10 | Expected range in Fig. 12 | 1 | Contradicted | Minor | High |
| E-01 | Shift restores continuity | 1 | Supported | none | High |
| E-02 | Gap filling and Fourier artefacts | 2 | Unsupported | Minor | Medium |
| E-03 | Tree stage concentrates amplitudes | 2 | Partially Supported | Major | Medium |
| E-04 | Tree stage improves amplitudes | 2 | Partially Supported | Major | High |
| E-05 | z-scores fall | 1 | Supported | none | High |
| E-06 | Noise not reduced | 1 | Supported | none | High |
| E-07 | 4000-sample window | 1 | Unsupported | Minor | Medium |
| F-01 | An automated pipeline | 1 | Supported | none | High |
| F-02 | Successful correction and recovery | 2 | Partially Supported | Major | High |
| F-03 | Robust and scalable solution | 2 | Partially Supported | Major | High |
| F-04 | Applies to other experiments | 2 | Unsupported | Minor | High |
| F-05 | Run time is low | 1 | Supported | none | High |
| F-06 | Jumps per dataset | 1 | Contradicted | Minor | Medium |
| F-07 | Code is public | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Campeti and Komatsu 2022 [4] | full text (arXiv) | confirmed |
| C-002 | Tristram et al. 2022 [5] | full text (arXiv) | confirmed |
| C-003 | BICEP/Keck 2021 | full text (arXiv) | confirmed |
| C-004 | Simons Observatory 2019 [12] | full text (arXiv) | confirmed |
| C-005 | MacDermid et al. 2014 [29] | full text (arXiv) | confirmed |
| C-006 | Killick et al. 2011 [26] | full text (arXiv) | confirmed |
| C-007 | Truong et al. 2018 | full text (arXiv) | confirmed |
| C-008 | Prêle et al. 2016 [27] | metadata | unverified |
| C-009 | Ganon and Hoffman 1993 [36] | metadata | unverified |

## Appendix C: Limits of this review

- The code repository was not opened (attaching it was refused by the session's permission control), so nothing here says what the code does.
- No raw data are available; counts and amplitudes come from the paper's vector figures. Phase 7 recomputed them independently and corrected the event totals to 291 (2023) and 357 (2025).
- [27] and [36] were not read after searching OpenAlex and arXiv (and, for [27], the web). No finding rests on them.
- Published versions of [4], [5], [12], [29] were not opened; arXiv versions were read.
- [33] and the other references without identifiers were not checked.
- The loop-gain and boundary-tolerance estimates are the reviewer's simplified models (static linear loop; white Gaussian noise).
