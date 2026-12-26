# Review of "All-Optical Physical Reservoir Computing Across Nine Decades of Time Enabled by Hybrid Perovskite Opto-Ionics"

| | |
|---|---|
| Paper | arXiv:2612.17082v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives a MAPbBr₃/PEO composite film with a binary-modulated 400 nm LED, records the photoluminescence with a photodiode, and uses the history dependence as a reservoir computer. The core demonstrations hold on the data shown: the emission depends on recent illumination, short bit histories can be decoded from 10 Hz to 1 MHz, NARMA2 is solved well beyond what a linear readout of the input would manage, and a surrogate-guided encoding reaches about 83% on a 400-recording spoken-digit subset. A filter-bank model predicts held-out PL closely. The broader statements are stronger than the evidence. "Nine decades" is largely a span of fitted model features, compared against other devices' task-operating ranges. The NARMA2 figure in the abstract is a trimmed, best-of-grid error. The mechanism section states that one lifetime follows the light and the other does not, while the paper's own Fig. 6D shows both stepping with it. The single most important reason for narrowing the conclusions is that the longest timescales and the physical mechanism are not tested directly.

**In plain language.** A thin film that glows under blue light remembers for a while how it was lit, and the authors use that memory to do simple computing tasks. The experiments show that this works for the tasks tried. They do not show as firmly that the memory is useful over a billion-fold range of time scales, or why the film behaves this way.

## 2. What the paper establishes

- Optical write and read of a contact-free film (A-01), with a band gap of 2.29 eV from absorption (A-02).
- Mirror runs show the instrument's quadratic interaction terms are much weaker than the sample's (A-04). This is a useful control.
- Paired-pulse ratios change with delay and pulse length (B-01); about 3.4 to 4.75 bits of binary history are decodable at each of 11 rates from 10 Hz to 1 MHz (B-04), with separable state-space clusters for short words (B-05).
- NARMA2 is computed with usable accuracy (D-01). A reviewer simulation, assuming a standard input on [0, 0.5], gives NMSE ≈0.38 for a linear fit to u(t) and ≈0.15 for ten lags (1%-trimmed, as in the paper; 0.42 and 0.17 untrimmed), against 0.04-0.07 measured.
- 83% spoken-digit accuracy (E-01) with an encoding found on a surrogate model that raised hardware accuracy from 0.47 (E-02).
- A bank of linear filters with a static nonlinearity predicts on-state PL closely on a chronologically held-out segment (C-01).
- The speech reservoir beats a linear classifier on the input by about 0.25 (E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The nine-decade range and the comparison with other reservoirs (C-07, G-01, G-02, G-03)

Past bits are recovered directly for bit times of 1 µs to 100 ms (Fig. 2F). The extension to 1000 s comes from R² against the longest filter included (Fig. S3), computed over all samples, 90% of them training data, with mutually correlated filters. That curve is nearly flat above 10²-10³ s. The linear model also gains between 10 s and 1000 s, so long history does help the fit, but no held-out or direct long-delay test shows it. The assignment of the range to trapping, screening and ion migration rests on literature timescales; no measurement here separates them. The comparison "four orders wider" subtracts the task-operating range of an ion-gating reservoir (NARMA2 error below 0.03 from 1 µs to 50 ms, about 4.7 decades; Nishioka et al., C-001, read as preprint) from a fitted-dynamics span. On task-based ranges the present device shows about 3-5 decades. What would resolve it: delayed-recall or step-recovery measurements at 1-1000 s with a mirror control, Fig. S3 on held-out data, and one definition of range for all devices.

#### I-2: The mechanism from time-resolved PL (F-01, F-02, F-03)

The caption of Fig. 6 and §2.6 say τ₂ follows the background light and τ₁ does not. The expanded view of Fig. 6D shows τ₁ stepping in phase with τ₂ (levels 1.66 and 1.77 ns, about 6%, against about 22% for τ₂), and Fig. 6E gives 33% of τ₁ variance to short-term illumination features. Most of each τ₂ step also occurs at the switch, within the 60 s scan, so the slow tail does not exclude a direct effect of the added light. The offset argument is not quantitative (C ≈ 0.009 is about half the τ₂ amplitude of about 0.02, though about an eighth of the total peak). No fit uncertainties, parameter correlations, fluence or CW intensity are given, and the experiment has no methods section. The defect-mediated reading may be right; it is not shown.

![Expanded view of Fig. 6D: both fitted lifetimes step when the LED switches](figures/fig6d_tau.png)

*What to look at: left panel, the orange τ₁ trace steps at the same times as the red τ₂ trace. From Fig. 6D of Kollenz et al., arXiv:2612.17082v1; cropped and enlarged.*

#### I-3: Interactions beyond second order (C-02)

A tree model beating a quadratic ridge on held-out data (Fig. 3D) does not by itself show high-order interactions between timescales: higher powers of single features, a saturating function of one combination, or the different features and penalties of the two fits (§4.5) would do the same. Depth-1 against depth-5 trees, and cubic ridge on identical features, would separate these.

#### I-4: The headline NARMA2 error (D-02)

The "below 7×10⁻²" figure is an NMSE after removing the worst 1% of squared errors, taken as the best of 12 read times, with shuffled folds on a time series. Trimming is stated in §4.6 and figure labels but not in the abstract, and the highest points (0.066, 0.068) are close to the threshold. Untrimmed, block-cross-validated errors at each point would settle it.

## 4. Minor and cosmetic points

- Real-time operation: the optical step takes about 44 ms per clip (§4.7, Fig. 5B), but the front end is computed on the host from whole recordings and no end-to-end latency is reported (E-05).
- The forward model has no quoted hold-out error and covers one run (C-01); the speech protocol was not run on a mirror (E-04).
- Fig. S5 states the instrument response stays below 0.5%; the plot shows about 0.7% (A-03).
- Fig. 2B's colour bar shows higher response at long delay, the caption says the opposite (B-02).
- Film-to-film agreement rests on two films, with the strongest map features at timescales longer than the 1 h runs (A-05).
- The facilitation-depression crossover is not assigned by any measurement (B-03).
- Only first- and second-order kernels were tried, so "any low-order kernel" is not shown (C-03); slow drift is part of the fit, as the text notes (C-04).
- SHAP: the text does not mention the large feature near 10 s, and cites a nonexistent Fig. 3I (C-05); the off-diagonal weights are not evenly spread (C-06).
- p. 8 gives filters from 10⁻⁶ to 10⁶ s; Methods and SI give 5×10⁻⁷ to 5×10⁵ s (C-08).
- NARMA2 is comparable to the three cited values (0.023-0.062), but the 0.0073 reported in another cited paper is not mentioned (D-03).
- "Any desired data rate between 10² and 10⁶ microseconds" fails at the short end (NMSE ≈0.25) and mixes rate with period (D-04).
- The surrogate was retrained for the speech task, although p. 12 says "trained once" (E-03); Fig. S2D lists 8 channels and 32 time bins, matching neither encoding.
- Coupling in the lifetime fit is read from weights without hold-out skill (F-04); "any data set" rests on one (G-04).
- No data or code availability statement.

## 6. References

Nishioka 2025 (ACS Nano) supports its use only in part, because it defines range by task performance. Huang 2025 (abstract only) supports "a few orders". The three NARMA2 benchmarks and the three perovskite PL memory papers support their use. Other references were not checked.

## 7. Methods

Sound: contact-free optical access; mirror runs for the random-telegraph analysis; chronological hold-out for the forward model; a surrogate-optimised encoding tested on hardware. Also sound: a linear-classifier reference for speech. Gaps: benchmarks not repeated with a mirror (instrument history is bounded only by the telegraph runs); single runs without sample identifiers or uncertainties; trimming and best-of-grid selection in the headline NARMA2 figure; no methods for the time-resolved PL; NARMA2 input range and equation not stated; no data or code.

## 8. What would settle the open questions

1. Measure delayed recall at 1-1000 s, and recompute Fig. S3 on held-out data.
2. Report TRPL conditions and fit covariance for τ₁, τ₂ and C per illumination state.
3. Report untrimmed, contiguous-fold NARMA2 errors with step periods.
4. Compare depth-1 and depth-5 trees and cubic ridge on identical features.
5. Run bit memory, NARMA2 and speech with a mirror at matched signal.
6. Repeat one benchmark on a second film; report hold-out model errors and end-to-end latency; deposit data and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: 3.5 bits of memory, 10 Hz-1 MHz | established |
| C-01: filter bank plus static nonlinearity | established |
| C-02: interactions beyond second order | established in part |
| C-07: history information 1 µs-1000 s | established in part |
| D-02: NARMA2 error below 7×10⁻² | established in part |
| E-01: 83% spoken-digit accuracy | established |
| E-02: surrogate-based encoding optimisation | established |
| G-01: processes jointly give nine decades | established in part |
| G-02: broader than previous physical reservoirs | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | All-optical write and read | 1 | Supported | none | High |
| A-02 | Band gap | 1 | Supported | none | High |
| A-03 | Instrument-response amplitude | 1 | Contradicted | Minor | High |
| A-04 | Instrument interaction terms are 38 times weaker | 1 | Supported | none | Medium |
| A-05 | Reproducibility across samples and ageing | 2 | Partially Supported | Minor | Medium |
| B-01 | Paired-pulse ratio depends on delay and length | 1 | Supported | none | High |
| B-02 | Direction of the delay dependence in Fig. 2B | 1 | Contradicted | Minor | High |
| B-03 | Cause of the facilitation-depression crossover | 2 | Unsupported | Minor | Medium |
| B-04 | Transient memory of 3.5 bits from 10 Hz to 1 MHz | 2 | Supported | none | Medium |
| B-05 | Separable state space | 1 | Supported | none | Medium |
| C-01 | Filter bank plus static nonlinearity describes the response | 2 | Supported | none | Medium |
| C-02 | Interactions beyond second order | 2 | Partially Supported | Major | Medium |
| C-03 | No low-order kernel can capture the mapping | 2 | Unsupported | Minor | High |
| C-04 | Deterministic fading memory | 2 | Partially Supported | Minor | Medium |
| C-05 | SHAP peaks and their assignment | 2 | Unsupported | Minor | Medium |
| C-06 | Off-diagonal weights are even | 1 | Contradicted | Minor | Medium |
| C-07 | History information from 1 µs to 1000 s | 2 | Partially Supported | Major | Medium |
| C-08 | Filter time range | 1 | Contradicted | Cosmetic | High |
| D-01 | NARMA2 computing capability | 2 | Supported | none | Medium |
| D-02 | Error below 7×10⁻² from 1 to 1000 Hz | 2 | Partially Supported | Major | Medium |
| D-03 | Best NMSE and comparison with other reservoirs | 2 | Partially Supported | Minor | High |
| D-04 | Operating point for any data rate | 2 | Partially Supported | Minor | High |
| E-01 | 83% spoken-digit accuracy | 2 | Supported | none | Medium |
| E-02 | Surrogate-based encoding optimisation | 2 | Supported | none | Medium |
| E-03 | One-time surrogate transfers to hardware | 2 | Partially Supported | Minor | Medium |
| E-04 | Gain attributed to the reservoir | 2 | Supported | none | Medium |
| E-05 | Real-time processing rate | 2 | Partially Supported | Minor | Medium |
| F-01 | Only the slow lifetime follows the illumination | 2 | Contradicted | Major | High |
| F-02 | Modulation is not the direct effect of added carriers | 2 | Unsupported | Major | Medium |
| F-03 | Defect-mediated mechanism | 2 | Unsupported | Major | Medium |
| F-04 | Coupling across timescales in lifetimes | 2 | Unsupported | Minor | Medium |
| G-01 | Processes jointly produce nine decades | 2 | Partially Supported | Major | Medium |
| G-02 | Broader than any previous physical reservoir | 3 | Partially Supported | Major | Medium |
| G-03 | Four orders wider than other photonic or ionic reservoirs | 3 | Partially Supported | Major | Medium |
| G-04 | Rapid implementation on any data set | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nishioka et al., ACS Nano 19, 36896 (2025) | full_text | confirmed |
| C-002 | Huang et al., All physical reservoir computing system with tunable temporal dynamics for multi-timescale information processing, InfoMat 7, e12658 (2025) | abstract | confirmed |
| C-003 | Nishioka et al., Edge-of-chaos learning achieved by ion-electron-coupled dynamics in an ion-gating reservoir, Sci. Adv. 8, eade1156 (2022) | full_text | confirmed |
| C-004 | Shibata et al., Sci. Rep. 13, 21060 (2023) | full_text | confirmed |
| C-005 | Kan et al., Physical Implementation of Reservoir Computing through Electrochemical Reaction, Adv. Sci. 9, 2104076 (2022) | full_text | confirmed |
| C-006 | Marunchenko et al., Hidden Photoexcitations Probed by Multipulse Photoluminescence, ACS Energy Lett. 9, 5898 (2024) | full_text | confirmed |
| C-007 | Kumar et al., Classification of 5-bit Binary Light Pulse Sequences Using Photoluminescence of Metal Halide Perovskite Memlumors, ACS Energy Lett. 10, 3729 (2025) | full_text | confirmed |
| C-008 | Kollenz et al., Excited State Opto-Ionic Reservoir Computing in Hybrid Perovskite Electrochemically-Gated Luminescent Cells, Adv. Mater. 38, e12575 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

No data or code is available, so numbers were read from figures. Sources C-001, C-003 and C-006 were read as arXiv preprints; C-002 only as an abstract; C-004, C-005, C-007 and C-008 through a fetch agent that returns page text in part. Most of the paper's 45 references were not opened or record-checked. The NARMA2 baselines are a reviewer simulation with an assumed equation and input range. No systematic search for physical reservoirs of wider temporal range was made.
