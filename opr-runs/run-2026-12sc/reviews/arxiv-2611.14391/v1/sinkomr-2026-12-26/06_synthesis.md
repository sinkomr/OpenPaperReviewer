# Review of "Implementing rapid reset of superconducting qubits with on-chip dissipation"

| | |
|---|---|
| Paper | arXiv:2611.14391v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples each tunable transmon to a resonator that decays into a shared line terminated by on-chip PdAu resistors, and reports reset on 20 qubits of a 72-qubit processor. The reset is well shown: moving a qubit onto resonance shortens its relaxation from tens of microseconds to well under a microsecond, and after a 400 ns pulse the median probability of reading the excited state is below 1% for either preparation. Three headline statements are stronger than the data. The 30 mK "bath temperature" is a population equivalent from one uncorrected number; leakage removal is shown on one qubit, not several; and "simple, reproducible, easy to integrate" rests on 20 qubits of one chip, selected on an unstated basis, with no data on what the added structure costs. The most important reason is that the abstract states these more broadly than the measurements behind them.

**In plain language.** A quantum bit has to be emptied of energy before it can be reused. This design does that with a small on-chip "drain", and it does work. How cold the result is, whether it also works on many qubits for the higher "leaked" state, and how well it would scale are less firmly established than the abstract suggests.

## 2. What the paper establishes

- Resonant relaxation through the dissipator, with a sharp dip at the dissipator frequency and nearly flat lifetimes far from it, on all 20 qubits shown (B-02, B-03). Raw maps and time traces are given for every one of them.
- A reset time of about 48 ns from exponential fits (B-01); the raw traces fall below 1/e at a median of about 55 ns (read from Fig. S7 by this review).
- Suppression of the dissipator's own Purcell loss off resonance, with the terminations on chip (A-03).
- Median assignment probabilities after a 400 ns pulse of 0.29% (prepared g) and 0.67% (prepared e), from 0.70% and 94.74% without it (C-01, C-03, C-05).
- On one qubit, a 400 ns pulse reduces assigned f population from 77.54% to 0.51%, mostly into e (D-01, D-03).
- A circuit model for the decay rate, consistent between lumped, finite-line and EM forms; its quoted numbers recompute (A-04, A-05, A-06, B-07).
- The reset needs no extra cryogenic port; it uses the flux line and a self-terminated line (A-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 30 mK bath temperature is not measured (C-02)

30.6 mK follows from reading 0.29% of g-prepared shots as e at 3.724 GHz and treating this as thermal. The same formula on the e-prepared residual (0.67%) gives 35.8 mK, so the data do not show the equilibrium the estimate assumes; readout error is not corrected. The body text lists these assumptions; the abstract does not. What stands: a population-equivalent temperature near 30 mK for g-prepared qubits under those assumptions. Resolve with readout correction and residual versus reset duration for both preparations.

#### I-2: Leakage removal is shown on one qubit (D-02)

The abstract says reset "and leakage removal over multiple transmon qubits". The only leakage data are for Q0 (Fig. 4, p. 4, conclusion). Reset is multi-qubit; leakage removal is not. Resolve with more qubits or a narrower sentence.

#### I-3: Scalability and ease of integration rest on one chip (E-02)

The 20 qubits are not said to be how many of 72 were tried or why; preparation, reset and readout are grouped to reduce crosstalk; no full-array simultaneous reset, T2, gate or repeat-device data. Nothing measures what the reset line, resistors and fabrication steps add. The processor design cited by the paper reports average T1 of 68.8 us [C-003], against 24.6 us here, on another chip and study; that is not a control, but it leaves the question open. What stands: the design works similarly on 20 qubits of one chip. Resolve with all-qubit statistics, full simultaneous reset and a reference chip without reset lines.

## 4. Minor and cosmetic points

- B-04: fitted g and kappa_r have no uncertainties; the wings constrain mainly kappa_r g^2.
- B-05: the model-data gap compares unlike quantities. Fitting the model traces the same way as the data gives about 22 ns, not 28.9 ns (this review, on the time points of Fig. S7).
- D-04: the rise of P(g|f) to 18.36% is larger than the dissipator's off-resonant Purcell decay would give (about 2% at an assumed 200 MHz); other channels, which the text allows for, must dominate.
- Note on B-01 (no verdict penalty): the resonant traces are not exponential, so 48 ns does not predict the residual at later times. A stated time-to-residual would.
- "Q0" is not identified (its fit values match L6Q0, an inference); how T1off was obtained and the value of the fit offset c are not stated.
- Some traces in Fig. S7 (L5Q2) sit well above Pe = 1.
- Fig. S2 fits M = 132 pH against the design 140 pH without comment.
- No data or code availability statement.
- The abstract calls assignment probabilities "populations".

![Resonant fits from Fig. S7](figures/figS7_resonant_fits.png)

*Look at the "+0 MHz" column (B-01, B-05): points hold near the start, fall in a step and rebound, while the red exponential does not follow. From Fig. S7 of Li et al., arXiv:2611.14391v1; cropped to two columns and six rows and rescaled.*

## 6. References

Refs [26], [29] and [32] support their use (read as arXiv versions); [28] supports the design statement; [30] supports in part (dephasing of a defect mode). PdAu resistor references [24], [25] report (non-superconducting) PdAu resistors. Other references were checked as records only. A concurrent preprint on resistive-dissipator reset [C-009] does not change the paper's hedged novelty statement.

## 7. Methods

Sound: on/off resonance comparison, classifier fixed on no-reset data, per-qubit raw data for all 20 qubits, consistent circuit modelling. Gaps: exponential fit of non-exponential traces, no uncertainties, no readout correction, no dissipator-free control, unstated selection.

## 8. What would settle the open questions

1. Confusion-matrix-corrected residuals versus reset duration for g and e (I-1).
2. Leakage removal on many qubits (I-2).
3. All-qubit yield, simultaneous reset, and T1/T2 on a reference chip without reset lines (I-3).
4. Dense resonant time traces with time-to-residual and coupled-mode fits (B-01, B-05).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Purcell protection and isolation | established |
| B-01: 48 ns reset time constant | established, as an approximate fit-defined time |
| C-01: residuals 0.29% and 0.67% | established |
| C-02: 30 mK bath temperature | established in part |
| D-01: f residual 0.51% (one qubit) | established |
| D-02: reset and leakage removal over multiple qubits | established in part |
| E-02: scalable, reproducible, easy to integrate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Motivation for reset | 1 | Supported | none | High |
| A-02 | External dissipators expose qubits to noise | 1 | Supported | none | Medium |
| A-03 | Purcell protection and isolation | 2 | Supported | none | Medium |
| A-04 | Circuit decay-rate formula | 1 | Supported | none | High |
| A-05 | Simulation agrees with lumped model | 1 | Supported | none | Medium |
| A-06 | Tolerance to termination resistance | 1 | Supported | none | High |
| A-07 | Termination films | 1 | Supported | none | Medium |
| A-08 | No extra ports or control | 1 | Supported | none | High |
| B-01 | 48 ns reset time constant | 2 | Supported | none | Medium |
| B-02 | Frequency dependence of T1 | 1 | Supported | none | High |
| B-03 | Strong coupling | 1 | Supported | none | High |
| B-04 | Fitted g and kappa_r | 2 | Partially Supported | Minor | Medium |
| B-05 | Model-measurement lifetime gap | 2 | Partially Supported | Minor | Medium |
| B-06 | Possible causes of the gap | 2 | Supported | none | Low |
| B-07 | Selectivity design route | 1 | Supported | none | High |
| C-01 | Residuals after 400 ns reset | 2 | Supported | none | Medium |
| C-02 | 30 mK bath temperature | 2 | Partially Supported | Major | Medium |
| C-03 | Assignment statistics | 1 | Supported | none | High |
| C-04 | Cause of the e-prepared tail | 2 | Supported | none | Low |
| C-05 | Reset efficiency | 1 | Supported | none | High |
| C-06 | Lower temperature and excess over base | 2 | Supported | none | Low |
| D-01 | Leakage removed on one qubit | 2 | Supported | none | Medium |
| D-02 | Leakage removal over multiple qubits | 2 | Partially Supported | Major | High |
| D-03 | Where the f population goes | 1 | Supported | none | High |
| D-04 | Origin of the ground-state rise | 2 | Partially Supported | Minor | Medium |
| E-01 | Selection of qubits and device | 1 | Supported | none | Medium |
| E-02 | Scalable, simple, reproducible | 2 | Partially Supported | Major | Medium |
| E-03 | Prior integration-friendly demonstrations are limited | 1 | Supported | none | Medium |
| E-04 | Outlook | 1 | Supported | none | Low |
| E-05 | Suggested improvements | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Heinsoo et al. 2018 | full_text | confirmed |
| C-002 | Neeley et al. 2008 | full_text | confirmed |
| C-003 | Chen et al. 2025 | full_text | confirmed |
| C-004 | Kim et al. 2025 | full_text | confirmed |
| C-005 | Gao et al. 2026 | full_text | confirmed |
| C-006 | Ding et al. 2025 | full_text | confirmed |
| C-007 | Yohannes et al. 2023 | full_text | corrected |
| C-008 | Olaya et al. 2023 | full_text | confirmed |
| C-009 | Tian et al. 2026 | full_text | confirmed |
| C-010 | Partanen et al. 2018 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened; arXiv or PMC copies were read, mostly only in the passages relevant here.
- Refs [34]-[37] and other background references were checked as records only; the review does not rely on their content (claim E-04 judges a statement of potential applications). Ref. [1]'s DOI was not looked up successfully.
- No raw data: resonant trace values and time points were read from the graphics of Fig. S7, so the threshold times carry reading and sampling error (about five points per decade).
- The anharmonicity used for D-04 (200 MHz) is assumed.
