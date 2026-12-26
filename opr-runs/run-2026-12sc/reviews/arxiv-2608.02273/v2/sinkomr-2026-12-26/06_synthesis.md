# Review of "Spatial Mapping and Capacitor Trimming Developments to Improve Usable Pixel Yield in PRIMA FIRESS Kilo-Pixel Arrays"

| | |
|---|---|
| Paper | arXiv:2608.02273v2 |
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

The paper describes an LED mapper that reimages its light onto a kilopixel kinetic inductance detector array, followed by laser trimming of capacitor tines to spread resonant frequencies. The central result is well shown: after trimming one array, far more resonators are clear of their neighbours (Fig. 5). Frequency noise shows no detectable penalty for trimmed pixels relative to untrimmed ones. What is not shown is the cause of the array-wide noise drop, which the paper gives as reduced crosstalk; an order-of-magnitude estimate puts crosstalk far too small to do it, the two noise runs are a month apart with unstated conditions, and resonators that were never trimmed also look different afterwards. Detector performance beyond frequency noise, and repeatability over more than one array, are also not reported.

**In plain language.** The team labels which electrical resonance belongs to which pixel, then nicks tiny capacitors with a laser so the resonances stop overlapping. That works convincingly on the array shown. The detectors also got quieter afterwards, but the paper has not shown that the laser step is why. Whether the pixels are as sensitive as before was not fully measured.

## 2. What the paper establishes

- **Trimming spreads the frequencies (D-03, D-04, D-05, D-06).** 90% of resonators were at least about 8e-5 from a neighbour before and 8e-4 after. The measured curve sits mostly between the simulated scatter cases of 0 and 3e-4.
- **Yield rises (D-07).** With a five-linewidth threshold of about 3e-4 (this review's estimate of the linewidth), resonators passing go from about 581 to about 908. The paper does not quote such a number, though its Fig. 5 supports it. A few per cent of pairs remain close.
- **Margin and frequency-space crosstalk (D-08, D-09)** improve as a consequence of the wider spacing. Neither was measured directly.
- **Mapping (B-01, D-01).** A reimaging design that keeps metal away from the array, with 914 of 921 resonances matched. The good post-trim agreement is indirect evidence that the map was largely right, since trim lengths are assigned to physical pixels through it.
- **Methods done well:** the full cumulative spacing distribution with two reference curves; the split of the noise change into trimmed and untrimmed pixels; joint fitting of optics alignment and frequency schedule; trimming in the flight-like housing without cleanroom steps (C-01, C-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cause of the noise improvement is not shown (E-03, E-04)

The text says the improvement is "likely due to" reduced crosstalk and separated resonances; the Fig. 6 caption states the crosstalk benefit without "likely". The evidence is that trimmed and untrimmed pixels improved alike, which is what any common cause would produce.

Estimate (derivation). The leakage amplitude between two resonances is about c = 1/(1 + 4 Q_r² δx²). With Q_r = 1.6e4 (estimated from Fig. 2, a different frequency band) and the pre-trim median δx ≈ 5e-4, c ≈ 0.004. The extra noise is about 1.5e-5 of S_xx for independent neighbour noise and at most 0.8% if fully correlated. The median fell by 14% to 36%. At Q_r = 5e3 the bounds are 0.15% and 8%. The estimate would fail if Q_r under the noise conditions were far below 5e3, or if some other coupling dominated.

The post/pre ratio also changes with frequency (0.86 at 3 Hz, 0.70 at 100 Hz, 0.64 at 280 Hz), so the spectral shape changed, not only the level. In Fig. 5 (top) the dips of resonators that were not trimmed are also deeper in the later sweep: the median of minimum over baseline is about 0.095 before and 0.04 after (21 resonators, read from pixel positions; 18 deeper, 1 shallower). Something other than trimming therefore differed between those sweeps, whether internal loss or sweep settings; the paper states neither, nor whether the sweeps and noise runs share dates. Separating collided pairs may well remove noisy outliers and narrow the spread, as Sec. 3 argues; that does not account for the shift of the median. A change of readout power, optical loading, temperature or calibration between 2026-03-06 and 2026-04-02 would act on every pixel; this is a hypothesis, not a finding about what happened.

To resolve it: bin the change in S_xx by pre-trim δx (crosstalk predicts a gain concentrated in close pairs), state the conditions of both runs, or repeat the noise run with no trim in between.

#### I-2: Performance after trimming is shown only as frequency noise (E-02)

The claim of no adverse effect on detector performance rests mainly on S_xx. The control is real: trimmed and untrimmed medians agree to roughly 15% of the noise level, and trimmed pixels were not preferentially lost. Fig. 5 (top) shows post-trim dips as deep as or deeper than before, so no large loss of quality factor is visible in the range plotted, and only Nb capacitor tines are cut, not the Al inductors. But untrimmed dips deepen too, so that comparison does not isolate the trim, and no values of internal quality factor, responsivity or noise-equivalent power are reported. A published trimming study reports quality factors as well as noise [C-001]. The narrower statement established is: no detectable added frequency noise and no evident pixel loss. Q_i is already a fit output of the paper's analysis and could be shown at once.

#### I-3: Maturity and accuracy at high throughput rest on one array (F-01)

Durations for one kilopixel array are reported, but no mapping accuracy figure, no second array and no throughput record. The established statement is that the chain worked well on one array. A per-array table for the other arrays the paper says were trimmed would address it.

## 4. Minor and cosmetic points

- **B-05.** Stable matching does not give a minimum-total-cost ("optimal global") assignment; Gale–Shapley returns a proposer-optimal stable matching [C-011]. With symmetric costs it is a greedy pairing. A Hungarian-type solver would minimize the total.
- **B-02.** That the mapper no longer perturbs resonant frequencies is expected from the geometry but not measured.
- **B-03.** No spillover measurement supports "strongly reduces"; Fig. 3 shows a neighbouring cell at about half the peak colour level.
- **B-06.** No old-pipeline figure supports faster and more confident.
- **C-02.** Cross-device consistency of the trim corrections is stated without data.
- **A-01.** Mission gain factors unchecked (ref. 1 not reachable).
- **A-02.** PRIMAger's preprint gives 264 µm, not 261 µm [C-013].
- **A-03.** NIKA2 has about 140 detectors per feed line, not about 1000 [C-003].
- **A-04.** "All previous LED-mapped arrays" overlooks the paper's own earlier FIRESS mapper.
- **A-05.** Oxide-driven drift is stated without data or reference.
- **A-06.** Ref. 14 states a plan to trim lithographically [C-008]; demonstrations are [C-001] and [C-002].
- **Also:** Fig. 5 shows about 932 resonators after trimming against 921 identified before, unexplained; the 643-pixel noise sample has no selection rule; no collision criterion or yield number is quoted although the title is about usable yield; "separation overlapping resonances" lacks "of"; ref. 3's author string is garbled.

## 6. References

Refs. 7 and 9 support the detectors-per-line statement; ref. 8 does not. Ref. 14 supports only a plan. Refs. 4, 5, 13, 15 and 16 were read as preprints and fit their use, except the band edge in ref. 4. Refs. 1, 10, 12, 17 and 19 were not read. Ref. 11's preprint did not yield the figure. Two uncited works are directly relevant: Liu et al. 2017 [C-001] and Shu et al. 2018 [C-002], both on mapping plus capacitor trimming.

## 7. Methods

- Mapping: sound design; confidence criterion, accuracy and spillover not quantified.
- Trimming: convincing before/after distribution; no criterion, residuals or correction terms.
- Noise: good trimmed/untrimmed control; conditions, selection and cause open.
- Performance: frequency noise only.
- Sample and availability: one array; no data or code statement.

## 8. What would settle the open questions

1. Change in S_xx binned by pre-trim δx, with readout power, loading and temperature for both runs (I-1).
2. Q_i before and after, and NEP or responsivity on trimmed and untrimmed pixels (I-2).
3. Per-array table of match fraction, usable pixels and post-trim residuals for several arrays (I-3).
4. Usable-pixel count at a stated linewidth criterion, and a histogram of frequency error.
5. Frequencies of one array with and without the mapper.

No finding is Critical. Items 1 to 3 address the three Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: improved mapper designed to preserve the map | established |
| D-01: 914 of 921 matched, 876 high-confidence | established |
| D-03: spacing much more uniform | established |
| D-04: high degree of tuning control | established |
| D-07: trimming increases operating yield | established |
| D-08: reduces crosstalk | established |
| D-09: reduces sensitivity to drift | established |
| E-02: no adverse effect on detector performance | established in part |
| F-01: mature, efficient, accurate at high throughput | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sensitivity and mapping-speed gains | 1 | Cannot Evaluate | Minor | Low |
| A-02 | wavelength range | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | detectors per feed line | 1 | Partially Supported | Minor | High |
| A-04 | "all previous LED-mapped arrays" | 1 | Partially Supported | Minor | Medium |
| A-05 | drift from oxide growth | 1 | Unsupported | Minor | Low |
| A-06 | lithographic trimming elsewhere | 1 | Partially Supported | Minor | High |
| B-01 | mapping system designed to preserve the map | 2 | Supported |  | Medium |
| B-02 | coupling issue solved | 2 | Partially Supported | Minor | Medium |
| B-03 | gasket and spillover | 1 | Unsupported | Minor | Medium |
| B-04 | all-aluminium alignment | 1 | Supported |  | Medium |
| B-05 | "optimal global matching" | 1 | Contradicted | Minor | High |
| B-06 | faster and more confident pipeline | 2 | Unsupported | Minor | High |
| C-01 | laser ablation instead of cleanroom etching | 1 | Supported |  | High |
| C-02 | consistency across devices | 2 | Unsupported | Minor | High |
| C-03 | one housing for mapping, trimming, calibration | 1 | Supported |  | Medium |
| D-01 | match counts | 2 | Supported |  | Medium |
| D-02 | trimmed pixels and laser shots | 1 | Supported |  | High |
| D-03 | spacing far more uniform | 2 | Supported |  | High |
| D-04 | degree of tuning control | 1 | Supported |  | Medium |
| D-05 | post-trim 90% spacing | 2 | Supported |  | High |
| D-06 | pre-trim 90% spacing | 1 | Supported |  | High |
| D-07 | operating yield | 2 | Supported |  | High |
| D-08 | reduced crosstalk | 2 | Supported |  | Medium |
| D-09 | less sensitivity to drift | 2 | Supported |  | Medium |
| E-01 | median and variance of noise decreased | 2 | Supported |  | Medium |
| E-02 | no adverse effect of tine removal | 2 | Partially Supported | Major | High |
| E-03 | noise improvement attributed to crosstalk and overlaps | 2 | Unsupported | Major | Medium |
| E-04 | array-wide crosstalk benefit | 2 | Unsupported | Major | Medium |
| E-05 | trimmed and untrimmed alike | 1 | Supported |  | Medium |
| F-01 | maturity, efficiency, accuracy at high throughput | 2 | Partially Supported | Major | High |
| F-02 | mapping and analysis time | 1 | Supported |  | Medium |
| F-03 | trimming time without cleanroom steps | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al. (arXiv:1711.07914) | full_text | confirmed |
| C-002 | Shu et al. (doi:10.1063/1.5040968) | full_text | confirmed |
| C-003 | Adam et al. (arXiv:1707.00908) | full_text | confirmed |
| C-004 | Meeker et al. (arXiv:1803.10420) | full_text | confirmed |
| C-005 | Walter et al. (arXiv:2010.12620) | full_text | confirmed |
| C-006 | CCAT-Prime Collaboration et al. (doi:10.3847/1538-4365/ac9838) | full_text | unverified |
| C-007 | Wilson et al. (doi:10.1117/12.2562331) | metadata | unverified |
| C-008 | Vavagiakis et al. (doi:10.1117/12.2630115) | full_text | confirmed |
| C-009 | Albert et al. (doi:10.1117/12.3020503) | metadata | unverified |
| C-010 | Gale et al. (doi:10.1080/00029890.1962.11989827) | metadata | unverified |
| C-011 | Faenza et al. (arXiv:1904.05974) | full_text | confirmed |
| C-012 | Glenn et al. (doi:10.1117/1.jatis.11.3.031628) | metadata | unverified |
| C-013 | Ciesla et al. (doi:10.1117/1.jatis.11.3.031625) | full_text | confirmed |
| C-014 | Bradford et al. (doi:10.1117/1.jatis.11.3.031627) | full_text | confirmed |
| C-015 | Noroozian et al. (doi:10.1109/tmtt.2012.2187538) | full_text | confirmed |
| C-016 | Liu et al. (doi:10.1063/1.4994170) | full_text | confirmed |
| C-017 | Shroyer et al. (doi:10.1063/5.0103968) | full_text | confirmed |
| C-018 | Liu et al. (doi:10.1007/s10909-024-03123-z) | full_text | confirmed |
| C-019 | Cothard et al. (doi:10.1364/ao.510409) | metadata | unverified |
| C-020 | Dahal et al. (doi:10.1109/tasc.2026.3680833) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 1, 2, 3, 6, 10, 12, 17 and 19 were not read; publisher and several repository hosts are blocked in this session. No Major finding rests on them.
- Preprint versions were read for all other sources with a journal version.
- The linewidth (Q_r) is estimated from one example in Fig. 2, at a different frequency from the data of Fig. 5; it is the main assumption behind I-1 and the yield numbers.
- Values read from Figs. 5 and 6 carry about ±5 counts and ±5%; dip depths from Fig. 5 (top) are rougher and depend on the unstated frequency sampling.
- No raw data or code is available; the noise analysis could not be repeated.
- The device in Figs. 2 and 3 is not identified in the paper.
- The draft was checked by a separate agent; no person has checked it.
