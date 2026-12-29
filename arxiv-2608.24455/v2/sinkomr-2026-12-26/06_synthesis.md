# Review of "Electronic cooling of a TiW alloy normal-metal island using Nb-based superconducting tunnel junctions"

| | |
|---|---|
| Paper | arXiv:2608.24455v2 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a single SINIS cooler with a TiW/Al normal island and Nb electrodes. The central experimental result holds: the island is cooled at bath temperatures from 0.6 to about 3.45 K, and a zero-bias-resistance thermometer calibrated from 0.5 to 8.3 K reads reductions up to about 0.2 K and at least 27 %. The main weakness is in the interpretation: the agreement between calculated and measured optimum voltage does not validate the fitted junction parameters. The same parameters predict heating at most temperatures where cooling is seen, and quite different parameters give a similar voltage (I-1). Separately, the reported loss of cooling at 1.3–1.5 K is not established: the raw resistance change has no dip there, and the dip appears on conversion through an irregular part of the calibration (a minor point, as no conclusion rests on it).

**In plain language.** The authors built a tiny solid-state refrigerator using a common chip-industry alloy, and it does lower the temperature of the electrons in that alloy. Their computer model does not yet explain why it works as well as it does, so the match they show for one voltage should not be read as understanding. One dip in performance that they report may come only from how the thermometer reading is converted to temperature.

## 2. What the paper establishes

- The TiW/Al electrode stays resistive to 0.3 K and works as the normal electrode of AlOx–Nb junctions (A-01, A-02, A-08); normal-state behaviour down to 20 mK is supported by the cited work (A-07).
- A monotonic zero-bias-resistance calibration from 0.5 to 8.3 K, with about 1 pW excitation heating (B-01, B-02, B-03).
- Cooling at every bath temperature from 0.6 to about 3.45 K (C-01); a largest reading of 217 mK at 1.7 K (C-02) and at least 27 % at 0.7 K (C-03).
- Cooler-junction IV fits that reproduce the plotted curves (A-06), a clear failure of the ideal BCS optimum-voltage estimate (D-01), and the statement that the fitted model gives no cooling below about 2.5 K (D-02), which I reproduced.

The supplement gives fit parameters and model equations in enough detail that the theory curve could be recomputed independently, and the paper states the model's failure at low temperature openly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement in V_Opt does not validate the fitted density-of-states parameters (D-03, D-06)

Re-evaluating Eqs. (S3)–(S4) with Table S1 reproduces the theory curve (0.92 mV at 2.5 K, 1.37 mV at 3.44 K). The model predicts net heating below about 2.5 K, including about 0.9 nW at the measured optimum (1.26 mV) at 1.5 K, where the parameters were fitted and where about 0.12 K of cooling is measured. A curve therefore exists for only 10 of 29 temperatures. The voltage is also a weak test. Lowering both Dynes parameters by a common factor until the model cools moves the optimum to about 1.8–2.2 mV, but keeping one junction at its fitted value and lowering only the other (to about 0.006–0.013) gives cooling at 1.5 K with an optimum of 1.06–1.27 mV. These lowered values contradict the IV fits, so they are not a proposed solution; they show that closeness in V_Opt does not single out the fitted set. The paper states that the model misses the low-temperature cooling (p. 6, Fig. 3 caption, summary); the abstract's "reproduce" carries no such limit, and p. 6 still infers that the parameters capture the voltage scale. Related: the first suggested origin, temperature dependence of the parameters, cannot explain the failure at the fit temperature (D-07, minor).

Resolving it: a model that reproduces the measured T_N(V), sign and size, at several temperatures; IVs at several temperatures.

## 4. Minor and cosmetic points

- **Dip at 1.3–1.5 K (C-04, B-05).** Inverting the calibration gives resistance changes at the cooling optimum of 1.45, 1.44, 1.57, 1.52 and 1.37 kΩ for bath readings 1.2–1.6 K: no dip. The δT dip (163, 125, 56, 123, 198 mK) follows from the steeper calibration there, above all the step of about 28 kΩ/K between 1.30 and 1.40 K with no point inside. If the step tracks island temperature the plotted δT is what interpolation gives; if it tracks lead or wiring temperature the dip is an artefact. The data do not decide. The paper flags the coincidence and draws no conclusion from it (pp. 5, 7–8).
- The calibration is irregular elsewhere and has no uncertainty: smooth refits change δT at 2.0 K from 192 to 147–159 mK and at 1.6 K from 198 to 205–251 mK (B-05).
- The low V_Opt does show no sign of a small gap, but its link to the fitted broadening holds only where the model cools, as the paper says (D-05).
- Fig. 1b caption says the calibration is of the top junction; the text makes the bottom junction the thermometer (B-04).
- 450–500 Ω µm² fits the cooler junctions (439 Ω µm²) but needs a 0.36–0.40 µm² thermometer junction, whose area is not given (A-05).
- The calculated curve's weak temperature dependence matches only above about 2.8 K; it rises 37 % from 2.5 to 3.4 K while the data are flat (D-04).
- The model fails already at its own fit temperature, so parameter temperature dependence cannot explain that (D-07).
- Fig. S2 shows 6.49 Ω/sq, the text 6.4 (A-03). The S2 text gives Nb 150 nm, the legend 100 nm (note to A-04).
- Fig. 2c shows 27.9 % at 0.7 K, a calibration-limited lower bound, against "27 %" in the text (note to C-03).
- δT and T_N carry no uncertainties; 217 mK should be read as about 0.2 K with tens of mK uncertainty (note to C-02).

## 6. References

The cited works opened for this review ([3], [5]–[9], [11]–[13], [18]) support the statements attached to them, [13] in part (its normal electrode is a TiW/W bilayer). Each was read as an arXiv version. The record of [13] is listed under a company name, unlike the arXiv author list. The remaining references were checked only as records.

## 7. Methods

Sound: low thermometer excitation heating; monotonic calibration; IV fits that describe the data; a transparent model. Gaps: unresolved calibration step and scatter, no uncertainties, one device and no repeats, no lead-temperature or polarity control, fits at one temperature, data on request only.

## 8. What would settle the open questions

1. A heat-balance model (junction heat currents, electron–phonon load, electrode temperature) fitted to the full T_N(V) curves (I-1).
2. Cooler-junction IVs at several temperatures (I-1).
3. A finer, repeated thermometer calibration across 1.2–1.5 K, with a test of whether the step follows island or lead temperature (C-04).
4. Uncertainties on T_N and δT, a repeat sweep or second device, and the raw data.

No Critical findings were made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TiW works as the normal metal | established |
| B-01: thermometry over 0.5–8.32 K | established |
| C-01: cooling at 0.6–3.5 K | established |
| C-02: 217 mK maximum absolute reduction | established |
| C-03: 27 % maximum relative reduction | established |
| D-03: calculations reproduce the voltage scale | established in part |
| E-05: potential for scalable cooling and thermometry above 1 K | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TiW-Al works as the normal electrode | 2 | Supported | none | High |
| A-02 | Base electrode resistive to 0.3 K | 1 | Supported | none | High |
| A-03 | Sheet resistance value | 1 | Partially Supported | Cosmetic | High |
| A-04 | Wiring superconducts at 8.63 K | 1 | Supported | none | High |
| A-05 | Junction resistance-area product | 1 | Partially Supported | Minor | Medium |
| A-06 | Cooler junction fit parameters | 1 | Supported | none | High |
| A-07 | TiW non-superconducting to millikelvin | 1 | Supported | none | High |
| A-08 | Al layer enables the barrier | 1 | Supported | none | High |
| B-01 | Thermometry over 0.5–8.32 K | 2 | Supported | none | Medium |
| B-02 | Monotonic calibration | 1 | Supported | none | High |
| B-03 | Self-heating of 1.1 pW | 1 | Supported | none | High |
| B-04 | Which junction Fig. 1b calibrates | 1 | Contradicted | Minor | Medium |
| B-05 | Bath calibration and linear interpolation give T_N | 2 | Partially Supported | Minor | Medium |
| C-01 | Cooling from 0.6 to 3.5 K | 2 | Supported | none | High |
| C-02 | Maximum absolute reduction 217 mK | 2 | Supported | none | Medium |
| C-03 | Maximum relative reduction 27 % | 2 | Supported | none | High |
| C-04 | Reduced cooling at 1.3–1.5 K | 2 | Unsupported | Minor | Medium |
| C-05 | Literature comparison values | 1 | Supported | none | High |
| D-01 | Ideal BCS estimate fails | 1 | Supported | none | High |
| D-02 | No calculated cooling below about 2.5 K | 2 | Supported | none | High |
| D-03 | Calculation reproduces the voltage scale | 2 | Partially Supported | Major | Medium |
| D-04 | Weak temperature dependence reproduced | 1 | Partially Supported | Minor | High |
| D-05 | Low V_Opt attributed to subgap broadening | 2 | Partially Supported | Minor | Medium |
| D-06 | Agreement shows the parameters capture the voltage scale | 2 | Unsupported | Major | Medium |
| D-07 | Temperature dependence of fit parameters as origin | 2 | Partially Supported | Minor | High |
| D-08 | Non-equilibrium as alternative | 2 | Supported | none | Medium |
| D-09 | Large γ as effective description | 1 | Supported | none | High |
| E-01 | 1.4 K and the Al transition | 1 | Supported | none | High |
| E-02 | NIS junctions for thermometry and cooling | 1 | Supported | none | High |
| E-03 | Electrode compatibility has hindered integration | 1 | Supported | none | Medium |
| E-04 | Contrast with earlier Nb-based refrigerators | 1 | Supported | none | Medium |
| E-05 | Potential for scalable refrigeration above 1 K | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Giazotto et al. 2006 | full_text | confirmed |
| C-002 | Hätinen et al. 2024 | full_text | confirmed |
| C-003 | Luomahaara et al. 2026 | full_text | confirmed |
| C-004 | Quaranta et al. 2011 | full_text | confirmed |
| C-005 | Nevala et al. 2012 | full_text | confirmed |
| C-006 | Julin and Maasilta 2016 | full_text | confirmed |
| C-007 | Chaudhuri et al. 2013 | full_text | confirmed |
| C-008 | Mykkänen et al. 2020 | full_text | confirmed |
| C-009 | Young et al. (Northrop Grumman team) 2026 | full_text | confirmed |
| C-010 | Nguyen et al. 2016 | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data were not available; values were recovered from the vector graphics of the PDF.
- The model re-evaluation and calibration refits are my own calculations, with T_N = T_S = T_bath; no electron–phonon or overheating model was built. γ was varied, Δ and R_T were not.
- Sources were read as arXiv versions, not published versions, and only the passages relevant to each citation were read.
- References not listed in Appendix B were checked as records only.
