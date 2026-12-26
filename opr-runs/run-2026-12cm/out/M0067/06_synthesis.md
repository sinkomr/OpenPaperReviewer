# Review of "Development and Applications of a Cryogenic Noise Tunneling Microscope"

| | |
|---|---|
| Paper | arXiv:2612.36413v1 (B.A. Polyak, V.S. Khrapai) |
| Notices on the paper | none found (arXiv page and Crossref record lookup) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a 4.2 K scanning tunneling microscope with capacitive positioning and a MHz shot-noise channel. The hardware works as an integrated instrument: capacitance maps, topography, I-V curves and current-proportional noise are all shown, and the calibration model follows the detector response over more than two decades of load resistance. What is not established is that the noise scale is right in absolute units. The two measurements give Fano factors of 0.61 (Au) and 0.78 (Bi2212), without uncertainties, where 1 is expected and has been reported by other STM noise setups. The double-junction explanation offered for this is untested, and the inference that linear noise shows inelastic processes to be absent does not follow.

**In plain language.** The authors built a microscope that can touch a chosen spot on a tiny structure and listen to the "crackle" of the electric current there. It clearly hears the crackle, and the crackle grows with the current as it should. But it is quieter than basic physics predicts, and the paper does not show whether that comes from the sample, the tip or the instrument's own volume setting. Until that is checked, the absolute noise values it reports should not be relied on.

## 2. What the paper establishes

- The instrument combines STM/STS, capacitive positioning and RF noise measurement (A-01), with a current converter of about 20 kHz at 0.1 V/nA (A-02) and a 9.9 MHz tank with about 33 kOhm load (A-04).
- Capacitive maps follow lithographic structures at the micrometre scale (B-01, B-02); touch scanning resolves 20 nm steps at 300 K and 77 K (B-06) and grain-scale topography (B-07).
- The calibration accounts for load-dependent gain, amplifier current noise and background, and fits the data in Fig. 5(d) (C-04, C-06). The sweep and averaging scheme is sound (C-01, C-02).
- Noise linear in current is observed on Au and across the superconducting gap of Bi2212 (D-01, D-05), with stable junctions over more than an hour (D-04).
- The background statements D-06, D-08, E-04 and A-05 stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute noise scale is not validated (C-05, D-02, D-03)

Fig. 5 calibrates against Johnson noise 4kT/R, which fixes an absolute scale if T = 4.2 K, R and the model are right; calibration is at one temperature and no independent measurement tests the result against a known value. From Fig. 6, at -18.5 mV, I = 14.0 nA and S_I = 2.76e-27 A^2/Hz against 2eI = 4.49e-27, so F = 0.61; Fig. 7(c) gives about 0.78. Points near zero bias on Au also scatter below the fitted thermal floor 4kT/R = 0.18e-27 A^2/Hz. No uncertainty is stated for any calibration term or for F. A gold junction is the usual F = 1 reference: Massee et al. calibrate on it and then find F = 1 within a few percent on Bi2212 outside the gap [C-003]; Bastiaans et al. report Poissonian noise on Au(111) [C-004]. The paper does note that F is surprisingly low and offers an explanation (I-2); it is not tested.

To first order F scales with the assumed calibration temperature: F = 1 would need about 6.9 K (Au) or 5.4 K (Bi2212) instead of 4.2 K (this review's estimate); no thermometer reading is reported.

**Would resolve it:** noise on a junction of known F = 1 with a clean tip or a planar tunnel junction in place of the tip, at several resistances, or a calibration at two temperatures, with an error budget.

#### I-2: The double-junction explanation is untested (D-07)

Tip contamination is offered as the cause of the low F. No tip change, resistance dependence or Coulomb feature is reported. In a simple series-resistor picture, F = 0.61 or 0.78 would need 27 % or 13 % of the bias across the second barrier (this review's estimate). A calibration error or a parallel conduction path would give the same numbers. It would be supported if F returned to 1 on the same setup with a cleaned tip, and falsified if F stayed near 0.6-0.8 across tips while a reference junction also read low.

#### I-3: Linear noise does not show that inelastic processes are absent (D-10)

The paper says that linearity up to about 100 mV shows inelastic processes are absent. Noise proportional to current is expected for a single weak barrier and, in the models reviewed by Blanter and Buttiker, for a double barrier with or without inelastic scattering [C-001]. The sweep in Fig. 7 ends near 80 mV. Elasticity is the condition the paper itself sets for local noise spectroscopy, so it needs its own test.

#### I-4: Local noise spectroscopy of devices is not yet demonstrated (E-01, E-02)

The stated goal is the three-terminal measurement of Gramespacher and Buttiker [C-007]. Figs. 1(a) and 5(a) show one sample lead, to the current converter; no bias of a device is described. Noise is measured on an Au film and a Bi2212 crystal, not on a device located capacitively. What stands is a working instrument recording tip-sample noise at a chosen point. A measurement on a test wire carrying its own current, with a validated scale, would close this.

## 4. Minor and cosmetic points

- A-03: Fig. 4(a) values (1 MOhm, 18 pF) give 8.8 kHz; the measured step gives about 19 kHz.
- A-06, A-07, B-03, B-04, B-05, C-03: temperature, hold time, scan area, loop time, tip-safety and trace-rejection statements are given without data.
- B-08: Fig. 3(c) axes read um where nm must be meant.
- D-09: "the exact value of the Fano factor is not important" holds if F is measured at the point of use and stays stable, as the cited method requires [C-002]; the paper should say so.
- C-07: the nonlinear-load correction is about 0.2 % in the only nonlinear example.
- C-08: Fig. 5(c) units (1e-7 W/Hz) imply about 0.04 W against 1.47 uW in Fig. 5(d); the circuit suggests about 1e-11 W/Hz.
- E-03: noise is shown at one point per sample.
- E-05: "signal-to-noise ratio can no longer be improved simply by increasing the averaging time" is contradicted by the paper's own long averaging.
- Other: noise data are cited as Fig. 7(b) but are in 7(c); NbSe2 is in panel b.3 (text) or b.2 (caption); the 2.0 ms period in Fig. 5(b) is not one of the stated sweep frequencies; no data availability statement; whether V is corrected for the 100 kOhm bias resistor is not stated.

## 6. References

[2], [19], [20], [21], [28] support the uses made of them. [27] supports the calibration principle (its supplement was not read). [14] supports D-09 only in part. Massee et al. [20] report F = 1 on the same superconductor, which the paper does not discuss. Bastiaans et al. (2018), a Au(111) STM noise benchmark, is not cited. All were read as arXiv versions.

## 7. Methods

Sound: transistor-based load sweep, integer-period acquisition, forward/backward agreement, step-response test of the converter. Gaps: no absolute noise check or uncertainties; rejection thresholds and fraction not given; one junction per material; image length calibration and resolution not quantified; unit and label errors in Figs. 3(c) and 5(c).

## 8. What would settle the open questions

1. Known-F junction or temperature-series calibration with an error budget (smallest set for I-1 and I-2).
2. F against junction resistance, sites and freshly prepared tips.
3. Noise on a current-biased test wire, located capacitively.
4. Rejection thresholds, rejected fraction, F without rejection.
5. Corrected units and built component values; data deposit.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: integration of STM, capacitive positioning and noise | established |
| B-01: capacitive search at micrometre scale | established |
| B-07: nanometre-scale topographic resolution | established (with the Fig. 3(c) unit error) |
| C-04: calibration accounts for load, amplifier and background terms | established |
| C-05: full calibration of the noise chain | established in part |
| D-01: shot noise on Au | established |
| E-02: path to local noise spectroscopy of devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Integration of four functions | 1 | Supported | none | High |
| A-02 | Converter bandwidth and gain | 1 | Supported | none | High |
| A-03 | Schematic values against bandwidth | 1 | Partially Supported | Minor | High |
| A-04 | Tank parameters | 1 | Supported | none | High |
| A-05 | Cryogenic first stage | 1 | Supported | none | Medium |
| A-06 | Temperature of sample and amplifier stage | 1 | Unsupported | Minor | High |
| A-07 | Hold time | 1 | Unsupported | Minor | High |
| B-01 | Capacitive search resolution | 1 | Supported | none | Medium |
| B-02 | Smallest distinguished features | 1 | Supported | none | Medium |
| B-03 | Maximum scan area | 1 | Unsupported | Minor | High |
| B-04 | Feedback response time | 1 | Unsupported | Minor | Medium |
| B-05 | Robustness of touch scanning | 1 | Unsupported | Minor | Medium |
| B-06 | Imaging of test structure | 1 | Supported | none | High |
| B-07 | Lateral resolution of topography | 2 | Supported | none | Medium |
| B-08 | Units of Fig. 3(c) | 1 | Partially Supported | Minor | High |
| C-01 | Integer samples per period | 1 | Supported | none | High |
| C-02 | Throughput and averaging time | 1 | Supported | none | High |
| C-03 | Trace rejection | 1 | Unsupported | Minor | High |
| C-04 | Calibration accounts for three contributions | 2 | Supported | none | High |
| C-05 | Full calibration of the noise chain | 2 | Partially Supported | Major | Medium |
| C-06 | Background extrapolation | 1 | Supported | none | Medium |
| C-07 | Extraction in nonlinear regime | 1 | Partially Supported | Minor | Medium |
| C-08 | Units of the resonance spectra | 1 | Partially Supported | Minor | High |
| D-01 | Shot noise on Au | 1 | Supported | none | High |
| D-02 | F = 0.61 on gold | 2 | Partially Supported | Major | Medium |
| D-03 | F = 0.78 on Bi2212 | 2 | Partially Supported | Major | Medium |
| D-04 | Junction stability on Bi2212 | 1 | Supported | none | High |
| D-05 | Linear noise across the gap | 1 | Supported | none | High |
| D-06 | d-wave explanation | 1 | Supported | none | Medium |
| D-07 | Double-junction explanation | 2 | Unsupported | Major | High |
| D-08 | Double-barrier Fano range | 1 | Supported | none | High |
| D-09 | Whether F matters | 2 | Partially Supported | Minor | Medium |
| D-10 | Linearity and inelasticity | 2 | Unsupported | Major | High |
| E-01 | Suitability for three-terminal measurement | 2 | Partially Supported | Major | Medium |
| E-02 | Path to local noise spectroscopy | 2 | Partially Supported | Major | Medium |
| E-03 | Nanometer-scale noise spectroscopy | 2 | Partially Supported | Minor | Medium |
| E-04 | Prior STM noise work | 1 | Supported | none | Medium |
| E-05 | Averaging and signal-to-noise | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Blanter and Buttiker 2000 | full_text (arXiv) | confirmed |
| C-002 | Tikhonov et al. 2020 | full_text (arXiv) | confirmed |
| C-003 | Massee et al. 2018 | full_text (arXiv) | confirmed |
| C-004 | Bastiaans et al. 2018 | full_text (arXiv) | confirmed |
| C-005 | Tikhonov et al. 2014 | full_text (arXiv) | confirmed |
| C-006 | Shpagina et al. 2026 | full_text (arXiv) | confirmed |
| C-007 | Gramespacher and Buttiker 1999 | full_text (arXiv) | confirmed |
| C-008 | Bastiaans et al. 2021 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened (publisher page returned HTTP 503); the arXiv listing says it differs in figures and typos.
- All sources were read as arXiv versions. The supplement of [27] was not available.
- No raw data or code; values read from figures carry reading uncertainty of a few percent.
- Ad hoc checklist item P-14 (resolution measurement) is unverified judgement.
