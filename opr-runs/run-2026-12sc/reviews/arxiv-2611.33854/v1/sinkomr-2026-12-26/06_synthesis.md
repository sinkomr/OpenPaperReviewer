# Review of "Reproducible distributions of energy-relaxation times in superconducting qubits from broadband SWAP spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.33854v1 |
| Notices on the paper | none found on the arXiv abstract page, 2026-12-26 |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pools the quality factor Q = 2πf01·T1 measured at about 3,000 frequencies across 2.7 GHz of a flux-tunable transmon and proposes the resulting distribution as a reproducible measure of fabrication quality. The central repeatability result holds: over 3 days on one qubit, the medians of the pooled distribution spread by 6 %, against 37 % for a 50 MHz sweep and 74 % for one frequency, and only the broad sweep comes near its statistical sampling floor. Broader statements go further than the data. The fourth thermal cycle, run in a different refrigerator, is higher at every quantile by about 0.2 M, and reshuffling of two-level-system (TLS) defects is not shown to be the cause. Copies of the qubit are told apart within one cooldown, but the two dies are not resolved from each other above qubit-to-qubit scatter. No comparison of fabrication processes is made. The single most important reason for caution is that the unexplained offset on one qubit (about 17 %) is larger than the spread among qubit copies that the metric is said to resolve (about 14 %).

**In plain language.** Measuring a qubit's lifetime at many frequencies and looking at all the values together gives a much steadier answer than measuring at one frequency. That is shown well for one qubit over a few days. It is not yet shown that the number stays the same when the equipment changes, or that it can show a difference between two chips.

## 2. What the paper establishes

- Pooling a broad sweep gives a far more repeatable distribution than single-frequency or 50 MHz measurements on the same qubit, with interleaved acquisition (C-02, C-03, C-04, C-05, C-06).
- The single-frequency comparison is large: the spread of medians differs by a factor of 12 (relative) to 22 (absolute) (C-04).
- Within a cooldown and across TC#1–TC#3 the pooled medians agree within 10 % (D-03).
- The measurement sequence and the 1/f01 baseline are consistent with the cited method and the data (B-01, B-02, B-03).
- Within one cooldown, copies of the qubit differ from one another by more than they change over one day (E-01, E-02, E-05).
- The empirical permutation floor is a sound way to say what "repeatable" means at finite sample size (C-06, C-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cross-cycle offset is not shown to come from TLS reshuffling (D-01, D-06, F-02)

The abstract states reproducibility over four thermal cycles "up to the reshuffling of strongly coupled TLSs", and the conclusion calls the metric stationary within and across cycles. TC#1–TC#3 agree. TC#4 does not: read from Fig. 3b,c it exceeds TC#3 by 0.20 to 0.29 M (±0.04) at CDF levels from 0.10 to 0.90, and the Kolmogorov-Smirnov (KS) distance is 0.13 against 0.03 within a cycle. TC#4 is also the only cycle in a different refrigerator (p. 3).

Three points weaken the reshuffling explanation. First, losing a few resonances mainly lifts the low end of a distribution. To explain the 90th percentile that way, at least about 45 % of TC#3 points would have to be affected (D-06; this assumes TC#4 is the baseline and the affected frequencies are a typical sample of it). Second, the convergence under χ²r < 2 can arise from cutting 30 % of TC#3 and 8 % of TC#4 points: removing exactly the lowest fractions from the digitised curves gives 1.48 M for both (D-05). Third, the "baseline unchanged" statement rests on one pair of sweeps and is illustrated by one window picked for small D; a window near 4.57 GHz without a strong resonance reads about 0.17.

In the authors' favour, above about 4.5 GHz the two sweeps agree (D 0.04 to 0.08), which a uniform setup offset would not produce. This does not show that the baseline did change. The data do not decide between TLS reshuffling and a frequency-dependent setup or device change.

*What would resolve it:* the same qubit back in the first refrigerator, or a reference qubit in both; per-window signed quantile differences over all TC#3 × TC#4 pairs.

#### I-2: Usefulness as a fabrication-quality metric is not yet shown (F-01)

Repeatability is shown for one qubit. No two processes, materials or designs with a known difference are compared, and the value on one qubit moved by about 17 % between TC#3 and TC#4. A frequency-averaged snapshot that predicts long-time T1 [C-001] and electric-field stabilisation of Q [C-002] are earlier routes to the same goal. The supported statement is that the pooled broadband distribution is a promising and repeatable descriptor of one tunable qubit in one setup.

*What would resolve it:* the same devices measured in two setups, and two processes with a known difference.

## 4. Minor and cosmetic points

- E-04: a difference between the two dies is not resolved, although E-01 holds as a statement about qubits. Die means of the per-qubit medians (Fig. 4d) are 1.18 and 1.13 M; with the qubit as replicate the difference is 0.04 ± 0.06 M. The pooled KS distance between dies on day 1 (0.04) equals die d2's 1-day repeat. What holds is that qubit copies differ by more than their 1-day changes (E-05); word the Fig. 4 caption that way.
- F-03: that narrower measurements "would have masked" the differences is a fair inference from Fig. 2 for one-off measurements, not a test on the six qubits.
- A-04: "require long measurement times per qubit" conflicts with the preprint of ref. 20, which reports minutes [C-002], and with the roughly 20-minute snapshot of ref. 13 [C-001]. The published ref. 20 was not opened.
- D-02: the low-Q tails of TC#1–TC#2 sit about a factor of 2 above TC#3 in the Fig. 3b inset.
- D-05: the stricter cut is not an independent test of stationarity; see I-1.
- E-03: "the two dies differ by 10% at a fixed qubit index" is the largest of six differences (0 to 10 %); write "at most".
- The duration of a sweep, shots per delay and the fit's offset and amplitude terms are not given; the frequency step (about 0.9 MHz by division) is not stated. No data or code statement was found.
- The fraction of points removed by the main filters, and by the all-eight-sweeps condition of Fig. S3, is not stated.

## 6. References

All 35 records match. Ref. 5 carries a correction notice (not opened). Refs. 5, 11, 12 and 21 support the statements checked. Ref. 13 supports the averaging statements in part; it and ref. 20's preprint report minutes-scale measurements, against the statement about long measurement times. Ref. 17 reports a 20-minute scan repeated over 24 hours. Other references were checked for their records only.

## 7. Methods

The interleaved bandwidth comparison and the permutation floor are sound. The gaps are undisclosed sweep duration and fit details, a quality cut that cannot test robustness independently, point-wise permutation of correlated data, no qubit-level null for the die comparison, and a refrigerator change with no bridging control.

## 8. What would settle the open questions

1. Return the same qubit to the first refrigerator, or carry a reference qubit (smallest set for I-1, with item 2).
2. Publish per-point Q for all sweeps and report signed per-window differences between cycles.
3. To claim die differences, test them with qubits as replicates and more qubits (E-04).
4. Measure the six qubits with single-frequency and 50 MHz protocols for equal time.
5. Compare two processes with a known difference (I-2).
6. State sweep duration, shots, step and fit function.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: medians spread an order of magnitude less than single-frequency over 3 days | established |
| C-06: only broadband sweeps come close to the sampling floor | established |
| D-01: reproducible across four thermal cycles up to TLS reshuffling | established in part |
| E-01: resolves small differences between qubits on two dies | established |
| F-01: a reproducible metric for fabrication quality | established in part |
| F-02: stationary within and across thermal cycles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The distribution of the qubit energy-relaxation time (T1) in … | 1 | Supported | none | Medium |
| A-02 | reports on qubit fabrication quality focus on the median … | 1 | Supported | none | Medium |
| A-03 | This variability is due to two-level system (TLS) defects … | 1 | Supported | none | Medium |
| A-04 | These methods, however, require long measurement times per qubit | 1 | Contradicted | Minor | Medium |
| A-05 | and have focused on the frequency-averaged T1, drawn from … | 1 | Supported | none | Medium |
| B-01 | Switching the fast flux off during energy relaxation reduces … | 1 | Supported | none | Medium |
| B-02 | The baseline falls as 1/f01, as predicted by the … | 1 | Supported | none | Medium |
| B-03 | fitting that coherent oscillation with an exponential decay returns … | 1 | Supported | none | Medium |
| B-04 | retaining only fits with χ2r < 2 preferentially removes … | 1 | Supported | none | High |
| C-01 | Each experiment used 3,000 points and the same measurement … | 1 | Supported | none | Medium |
| C-02 | the broadband sweeps show a tighter overlap of their … | 2 | Supported | none | High |
| C-03 | medians of the eight repeats spread by 1.54 M … | 2 | Supported | none | High |
| C-04 | In contrast to repeated measurements at a single frequency, … | 2 | Supported | none | High |
| C-05 | the median KS distance is 0.57 for the single-frequency … | 2 | Supported | none | Medium |
| C-06 | The distance between the cumulative distributions of repeats comes … | 2 | Supported | none | Medium |
| C-07 | Sampling the broadband sweeps with a coarser frequency step … | 1 | Supported | none | Medium |
| C-08 | The broadband floor falls below it at 0.77 σ0, … | 1 | Supported | none | Medium |
| D-01 | the cumulative distribution of Q pooled over the sweep … | 2 | Partially Supported | Major | Medium |
| D-02 | the broadband Q distributions remain stable across TC#1, TC#2 … | 2 | Partially Supported | Minor | Medium |
| D-03 | The medians spread by 10% across TC#1 to TC#3, … | 2 | Supported | none | High |
| D-04 | Tightening the cut to χ2r < 2 discards the … | 2 | Supported | none | Medium |
| D-05 | The stationarity of Fig. 3 is therefore not an … | 2 | Partially Supported | Minor | Medium |
| D-06 | The disagreement is therefore confined to the neighborhood of … | 2 | Partially Supported | Major | Medium |
| E-01 | The broadband Q distribution further resolves small coherence differences … | 2 | Supported | none | Medium |
| E-02 | the 1-day repeat moves each median by at most … | 1 | Supported | none | High |
| E-03 | the two dies differ by 10% at a fixed … | 2 | Partially Supported | Minor | High |
| E-04 | The CDFs separate further in KS distance between dies … | 2 | Partially Supported | Minor | High |
| E-05 | Therefore, one-time sweeps on several copies of a qubit … | 2 | Supported | none | Medium |
| F-01 | These results establish the broadband Q distribution as a … | 2 | Partially Supported | Major | Medium |
| F-02 | we have established the Q distribution pooled from a … | 2 | Partially Supported | Major | Medium |
| F-03 | broadband Q distributions resolved coherence differences that single-frequency or … | 2 | Partially Supported | Minor | Medium |
| F-04 | our method trades the simplicity of a fixed-frequency transmon … | 1 | Supported | none | High |
| F-05 | A device built for characterization could instead trade baseline … | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Carroll et al. 2022 (preprint read) | full_text | confirmed |
| C-002 | Dane et al. 2026 (preprint read) | full_text | confirmed |
| C-003 | Minguzzi et al. 2026 | full_text | confirmed |
| C-004 | Klimov et al. 2018 (preprint read) | full_text | confirmed |
| C-005 | Burnett et al. 2019 (preprint read) | full_text | corrected |
| C-006 | Colao Zanuz et al. 2025 (preprint read) | full_text | confirmed |
| C-007 | Weeden et al. 2026 (preprint read) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of refs. 5, 11, 12, 13, 17 and 20 were not opened; arXiv versions were read, mostly in the passages bearing on the claims. Ref. 20's title differs between versions.
- The correction to ref. 5 was not read.
- Values from Figs. 2–4 were read from rendered figures, typically to ±0.02–0.05 M; the digitised curves of Fig. 3b are cycle envelopes, not single sweeps.
- No raw data were available.
- Citation verification covers the sources this review relies on (Appendix B). The paper's other references were checked for their records only.
