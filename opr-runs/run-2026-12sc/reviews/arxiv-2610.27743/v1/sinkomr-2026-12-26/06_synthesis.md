# Review of "Multimode Parametric Amplifier for K-Band Quantum Measurements"

| | |
|---|---|
| Paper | arXiv:2610.27743v1 |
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

The paper reports a 500-SNAIL distributed resonator used as a nondegenerate three-wave-mixing amplifier with about 20 dB on/off gain between 19.6 and 25.6 GHz. The gain range, the 2.6–11.7 MHz bandwidth, the best compression power of −100.9 dBm and the breadth compared with four cited K-band amplifiers hold up. Three things need narrowing. The absolute added noise (0.73 quanta) reproduces from the figure but rests on a chain calibration that is only partly described and for which no uncertainty value is given. The agreement of bandwidth with the two-mode model is not an independent test. No qubit readout is demonstrated. The most important reason is the noise calibration.

**In plain language.** The authors built an amplifier for very faint microwave signals around 20–26 GHz, and its amplification and tuning range are well shown. How little noise it adds, one of its main selling points, depends on a calibration the paper does not document well enough to check. It has not yet been tried on a quantum bit.

## 2. What the paper establishes

- Modes of the array tune with flux and give sum-frequency-pumped gain with a lower-frequency partner (B-01, F-04).
- About 20 dB on/off gain at every sampled setting across 19.6–25.6 GHz, with 2.6–11.7 MHz bandwidth (C-01, C-03). Filling between settings is inferred from tuning.
- The textbook two-mode model fits the two displayed gain traces (C-04). The model equations are written out; the high-gain bandwidth factor was re-derived here.
- A best P1dB of −100.9 dBm under the stated calibration (D-01), with a Kerr calculation giving the level to about 2 dB median (D-03).
- A range broader than each of the four cited K-band amplifiers (F-01), and near-quantum-limited noise at the better 7–3 points under plausible calibration error (E-05).
- The averages of Fig. 4(c) reproduce: 0.73 and 1.83 quanta.
- The cited background (A-01 to A-03) holds.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute noise scale is not established (E-01, E-03)

The added noise follows from the fitted intercept b as N_add + N_sig = b (N_sig + N_rest)/H_off, so it scales with the chain noise N_rest. A 0.5 dB calibration error moves 0.73 quanta by about ±0.14 quanta, 1 dB by +0.32/−0.25. Supplement III.A says PCB and component losses were measured, and cable losses estimated from manufacturer data and extrapolated to low temperature. Eq. S21 refers N_rest to the 50 Ω source plane and the analysis uses it at the SPA input plane, without saying these coincide. The drawn error bars are said to include the N_rest uncertainty, but neither N_rest nor that uncertainty is given. The paper notes systematics on p. 5 but the abstract quotes 0.73 without them. The windows (20–22 GHz for this average) also leave out higher-noise points: all 7–3 points average about 0.88 quanta. Resolution: N_rest(f) with a loss budget on one reference plane, or a calibrated source at the SPA input (the method of [C-010] uses a shot-noise tunnel junction).

#### I-2: The bandwidth "prediction" is not independent (C-05)

The abstract says the model "describes" the behaviour, and the paper says how κ_i was obtained; that much holds. But in Fig. 2(c), κ_i in the predicted width is obtained by fitting the same gain traces whose widths it predicts (p. 2; supplement I.B), and all points are at about 20 dB. The agreement shows self-consistency of fit and formula. An independent κ_i from spectroscopy of the idler modes, or sqrt(G)·BW measured over several pump powers, would test it.

#### I-3: No readout is demonstrated (F-03)

The abstract calls the device a practical solution for state-of-the-art qubit readout. No qubit, readout efficiency, backaction, stability or pump-leakage data are given. The figures support a candidate first-stage amplifier. A dispersive readout with measured efficiency would settle it.

## 4. Minor and cosmetic points

- C-02: no pump frequency is reported. A model estimate gives about 32.5 GHz at the top of the 7–3 branch, against the stated ceiling of 32.2 GHz (reading error about 0.3 GHz); the idler modes are not measured, so this is a question, not a contradiction.
- C-06: κ, α_s and H_off are never given, so the net gain referred to the input, below the on/off 20 dB, is unknown.
- D-02: ±0.26 dB excludes the background-reflection and source-power systematics, as the supplement states.
- E-02: 1.83 ± 0.91 quanta reproduces; same calibration limits.
- E-04: a fit to Fig. 4(a) gives slope 0.985 and intercept 0.0288; the stated model requires a slope of at most 0.971. G_rel is undefined. The intercept, and so N_add, is unaffected.
- B-02: L_geo, L_J0 and α have no uncertainties; the Fig. 1(d) caption and the text differ on which mode frequencies entered the fit.
- F-02: "balanced combination" has no criterion; one cited amplifier reports about 16 dB higher compression power [C-002].
- The text's reference [3] studies the frequency dependence of transitions but not suppression far above the qubit; [4] carries that statement.

## 6. References

[10], [11], [12], [13], [15] and [4] support their use (all read as arXiv versions). [3] supports its sentence only in part. No record mismatch or notice was found among the references checked.

## 7. Methods

Sound: model and normalisation written out; the noise-intercept algebra is correct; the compression supplement states what its uncertainty excludes. Gaps: noise calibration; independent idler linewidth; absolute power budget and compression traces; selection of averaging windows; no fabrication or wiring description; data only on request.

## 8. What would settle the open questions

1. N_rest(f) with loss budget and reference plane, or a calibration at the SPA input.
2. A parameter table per operating point: pump frequency and power, κ_s, κ_s,ext, κ_i, H_off.
3. Spectroscopy of modes 2 and 3, or a gain-bandwidth sweep.
4. A qubit readout with measured efficiency.
5. Compression traces and an input-power budget.

There is no Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: 20 dB from 19.6 to 25.6 GHz | established |
| C-02: pump below 32.2 GHz | not established |
| C-03: bandwidth 2.6–11.7 MHz | established |
| C-04: model describes gain response | established |
| C-05: model describes gain–bandwidth behaviour | established in part |
| D-01: P1dB reaches −100.9 dBm | established |
| D-03: Kerr model captures the scale | established |
| E-01: 0.73 quanta, 20–22 GHz | established in part |
| E-05: near-quantum-limited at selected points | established |
| F-01: broadest range among cited amplifiers | established |
| F-03: practical readout solution | established in part |
| F-04: effective strategy | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | qubits above 200 mK | 1 | Supported | none | High |
| A-02 | high readout frequency suppresses transitions | 1 | Supported | none | High |
| A-03 | prior K-band paramps | 1 | Supported | none | High |
| B-01 | multimode resonator | 1 | Supported | none | High |
| B-02 | fitted circuit parameters | 1 | Partially Supported | Minor | Medium |
| C-01 | 20 dB, 19.6–25.6 GHz | 2 | Supported | none | Medium |
| C-02 | pump below 32.2 GHz | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | bandwidth range | 1 | Supported | none | High |
| C-04 | model fits gain | 1 | Supported | none | Medium |
| C-05 | model gain–bandwidth | 2 | Partially Supported | Major | Medium |
| C-06 | internal loss non-negligible | 1 | Unsupported | Minor | High |
| D-01 | P1dB −100.9 dBm | 2 | Supported | none | Medium |
| D-02 | ±0.26 dB budget | 2 | Partially Supported | Minor | Medium |
| D-03 | Kerr scale | 1 | Supported | none | Medium |
| E-01 | 0.73 quanta | 2 | Partially Supported | Major | Medium |
| E-02 | 1.83 quanta | 2 | Partially Supported | Minor | Medium |
| E-03 | N_rest calibration | 2 | Partially Supported | Major | Medium |
| E-04 | gain-sweep extraction | 1 | Partially Supported | Minor | Medium |
| E-05 | near-quantum-limited | 2 | Supported | none | Medium |
| F-01 | broadest range | 2 | Supported | none | Medium |
| F-02 | balanced combination | 2 | Unsupported | Minor | High |
| F-03 | practical readout solution | 2 | Partially Supported | Major | High |
| F-04 | effective strategy | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hao et al. 2026 | full_text | corrected |
| C-002 | Wang et al. 2026 | full_text | corrected |
| C-003 | Zhao et al. 2026 | full_text | confirmed |
| C-004 | Gilles et al. 2026 | full_text | confirmed |
| C-005 | Frattini et al. 2018 | full_text | confirmed |
| C-006 | Anferov et al. 2024 | full_text | confirmed |
| C-007 | Kurilovich et al. 2025 | full_text | confirmed |
| C-008 | Nesterov and Pechenezhskiy 2024 | full_text | confirmed |
| C-009 | Sivak et al. 2020 | full_text | confirmed |
| C-010 | Simoen et al. 2015 | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions, mostly in the passages relevant to the claim; published versions were not opened.
- Plot values were read by this review from renders; Fig. 3 points were located by eye (about 0.2 dB).
- No raw data or code were available.
- References [17], [19] and two supplement references were not record-checked.
- The search for other K-band amplifiers was a single web search.
