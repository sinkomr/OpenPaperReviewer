# Review of "Development and Commissioning of the Cryogenic Target Detectors for the Technical Run of the NUCLEUS Experiment"

| | |
|---|---|
| Paper | arXiv:2608.25595v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a compact module of CaWO4 cryogenic detectors with two transition-edge sensors each, built for the NUCLEUS Technical Run, and reports baseline resolutions for six detectors, a background simulation and a compatibility test with the germanium outer veto. The hardware, the transition temperatures, the arithmetic of the resolution table and the simulated radioactive background hold up. The absolute resolutions and the factor by which they beat the goal hold only on one energy scale: a fit to saturated 55Fe pulses. The paper's own LED value for the best detector is 2.94 eV against 2.16 eV, and the abstract quotes only the statistical error of the smaller one. The cross-talk statement rests on one sensor channel, one veto crystal and two example events, stability is stated without data, and Fig. 10 exchanges detectors E and F relative to Table 1.

**In plain language.** The team built very sensitive thermometer-based detectors and showed that they work well in the laboratory. How sensitive they are in absolute energy units is less certain than the headline number suggests, because two ways of calibrating them disagree by about a third. They probably still meet their target, but some tests needed to show readiness are only described, not shown.

## 2. What the paper establishes

- The module, its mass and the fabrication homogeneity (A-01, A-02); all selected films have narrow transitions (within A-03).
- On the 55Fe scale the resolution table is arithmetically consistent: mean 2.79 eV, spread 0.60 eV, mean 2D-filter gain 13.5 % (E-04, E-05).
- The 4 eV goal is met for detector D on both calibrations (E-06, E-08).
- The value is below the published CaWO4 resolutions checked here (E-09).
- In simulation, module radioactivity is not the dominant background (B-03, B-06), with unscreened parts disclosed.
- Switching the veto bias on does not raise the noise of the tested channel by more than about 10 % (F-02).
- Done well: the LED comparison and the 3 % Kβ offset are reported openly (D-01, D-03), and the screening table gives upper limits.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Headline resolutions rest on one disputed energy scale (D-02, E-05, E-06, E-08)

The 55Fe pulses saturate near 0.35 V; a fit to the part below 0.2 V extrapolates to 0.78 V, and one factor is applied linearly down to eV energies (Fig. 9, p. 18). For detector D the LED calibration gives 2.94 ± 0.05 eV, 36 % above the 55Fe value (Sec. 5.5). The companion analysis of the same detector quotes 2.94 ± 0.05(stat) ± 0.74(syst) eV and states that 55Fe was not used because the pulses are saturated; its ~25 % systematic is taken from the LED–55Fe comparison in the present paper, so it is not an independent estimate, and with it the lower end (2.20 eV) approaches 2.16 eV [C-002]. An earlier study found a linear model wrong by up to 18 % at baseline [C-006]. The paper discusses the systematic, including nonlinearity and the truncated fit, in Secs 5.3 and 5.5, but the abstract and conclusions give 2.16 ± 0.02(stat) eV and "a factor of two". The factor is 4/2.16 = 1.85, or 4/2.94 = 1.36. If the ratio for D applied to all detectors, the mean would be about 3.8 eV; only D has both calibrations, so this is an assumption. The per-channel values of the two analyses (3.51 and 2.53 eV here, about 3.8 and 3.6 eV there) also differ by unequal factors, which is not discussed.

*Would resolve it:* a calibration line inside the linear range, and total uncertainties on the headline values.

#### I-2: The state-of-the-art superlative has no comparison (E-10)

"Best reported performance of a cryogenic CaWO4 detector" is not backed by a comparison. The values found in this review are higher (4.6 eV, 23.6 g [C-007]; 6.2 eV, 0.76 g [C-001]), so the result is competitive; the search was not exhaustive, so "best" is not shown. *Would resolve it:* a table of published values with mass and calibration method.

#### I-3: Stability is stated without data (E-01)

"Stable operation ... up to 21 days" and "10 %-level or better", observed with test pulses, come with no time series, duration per detector or stated statistic (p. 19). *Would resolve it:* response and resolution against time for A, B, C and E.

#### I-4: Veto compatibility is shown narrowly (F-01, F-03)

One TES channel of detector D, not one of the four to be deployed, and one of six veto crystals were analysed; the pulse cross-talk evidence is two example events with no count, coincidence analysis or limit (Fig. 11a). For the reverse direction there is one example TES pulse with a flat veto trace, and no veto noise or resolution data. *Would resolve it:* averaged traces triggered on each side, for all deployed channels and crystals.

#### I-5: Readiness of the deployed set is not fully documented (F-04)

The resolutions are each detector's best configuration, not shown to be the joint one; stability data, measured trigger thresholds (only 5σ estimates are given) and an LED calibration (the planned in-situ method) are not shown for the deployed detectors. *Would resolve it:* one table of A, B, C, E in the run configuration.

## 4. Minor and cosmetic points

- Fig. 10 and Table 1 exchange detectors E and F (E-03): E is 3.13 eV in the table and 3.29 eV in the figure.
- Sec. 5.1 says templates average several hundred pulses; the Fig. 8 caption says 11 for detector D (C-01).
- The sigmoid and T50 are evidently defined on ISQ/IB, while Eq. 1 is written in resistances; at T50 the resistance is about 65 mΩ, far below the resistance midpoint (A-04).
- The "29 %" improvement over Ref. [7] is not traceable; its preprint reports an Al2O3 prototype (E-11).
- Single-channel resolutions span 2.38–6.02 eV, not "homogeneous" (E-02).
- Thresholds are 5σ estimates; no trigger efficiency, and a 2D-filter trigger has not been studied [C-002] (E-12).
- D's 2.16 eV and A's 2.18 eV do not differ within errors, so the optimisation is not shown to be the cause of the best value (E-07).
- τin/τath is about 3, so the calorimetric labelling is assumed rather than separated (C-03). The 120 µs window and 4 % dead time are a scaling estimate (C-05).
- Table 2 has no 210Pb value for the flex PCB (B-02); the factor of five over the physics phase is not documented here or in the preprint of Ref. [16] (B-04).
- Slopes (A-03), heater interchangeability (A-05), the thermal-conductance method (A-06) and the joint-run values (F-05) are asserted.

## 6. References

Refs. [6], [8], [10], [48] support their use. Ref. [44] supports the method and the LED value, not the 55Fe scale. Ref. [7] does not contain a value giving 29 %. Ref. [16] supports the procedure and signal-to-background, but its preprint gives no Technical Run rate. Refs. [17] (no open copy found) and [27] were not opened; no finding rests on them.

## 7. Methods

Calibration is the main gap: a described but unvalidated extrapolation. The optimum-filter analysis is standard and its arithmetic consistent, with gaps in template and selection details. Thresholds and stability are not measured or not shown. The veto test is sound for noise and thin for pulse cross-talk. The simulation and screening are clearly presented without a systematic budget. Data are available on request only.

## 8. What would settle the open questions

1. A low-energy calibration inside the linear range on one or more detectors, compared with 55Fe and LED (I-1).
2. Coincidence-averaged traces for all deployed channels and veto crystals (I-4).
3. Stability, resolution and trigger-efficiency data for A, B, C, E in the joint configuration (I-3, I-5).
4. A comparison table of published CaWO4 resolutions (I-2).
5. Corrected Fig. 10 or Table 1, and template pulse counts.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: module of four detectors, 6.96 g | established |
| B-06: module radioactivity not dominant (simulation) | established |
| E-05: mean 2.79 ± 0.60 eV | established in part |
| E-06: best 2.16 ± 0.02(stat) eV | established in part |
| E-08: factor of two over the goal | established in part |
| E-09: state-of-the-art result | established |
| E-10: best reported CaWO4 performance | established in part |
| F-01: no measurable cross-talk | established in part |
| F-04: ready for the Technical Run | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | module of four detectors, 6.96 g | 1 | Supported | none | High |
| A-02 | 15/16 TESs, T50 14.49 ± 0.31 mK | 1 | Supported | none | High |
| A-03 | widths below 1 mK, slopes like CRESST | 1 | Partially Supported | Minor | High |
| A-04 | example transition fit values | 1 | Partially Supported | Minor | Medium |
| A-05 | either heater sets both TESs | 1 | Unsupported | Minor | Medium |
| A-06 | copper sheet conductance | 1 | Partially Supported | Minor | Medium |
| B-01 | MDM PCB largest contamination | 1 | Supported | none | Medium |
| B-02 | Kapton, incl. 210Pb, dominates PCB | 2 | Unsupported | Minor | High |
| B-03 | contamination 20 % of background | 2 | Supported | none | Medium |
| B-04 | five times physics-phase rate | 2 | Unsupported | Minor | Medium |
| B-05 | S/B about 1 in physics phase | 2 | Supported | none | Medium |
| B-06 | module not a dominant background | 2 | Supported | none | Medium |
| C-01 | template from several hundred pulses | 1 | Contradicted | Minor | High |
| C-02 | six-detector time constants | 2 | Supported | none | Medium |
| C-03 | calorimetric design | 2 | Partially Supported | Minor | Medium |
| C-04 | faster than Ref. [8] | 2 | Supported | none | High |
| C-05 | 4 % muon dead time | 2 | Partially Supported | Minor | Medium |
| D-01 | Kβ reconstructed 3 % high | 1 | Supported | none | High |
| D-02 | truncated-fit 55Fe calibration | 2 | Partially Supported | Major | Medium |
| D-03 | 55Fe against LED difference | 2 | Supported | none | High |
| D-04 | 25 % scale uncertainty acceptable | 2 | Supported | none | Medium |
| E-01 | stable up to 21 days | 2 | Unsupported | Major | High |
| E-02 | single TESs excellent, homogeneous | 2 | Partially Supported | Minor | High |
| E-03 | Fig. 10 shows per-detector values | 1 | Contradicted | Minor | High |
| E-04 | 2D filter gains 14 % | 2 | Supported | none | High |
| E-05 | mean 2.79 ± 0.60 eV | 2 | Partially Supported | Major | Medium |
| E-06 | best 2.16 eV | 2 | Partially Supported | Major | High |
| E-07 | optimisation gave best result | 2 | Partially Supported | Minor | High |
| E-08 | factor of two over goal | 2 | Partially Supported | Major | High |
| E-09 | state-of-the-art result | 3 | Supported | none | Medium |
| E-10 | best reported CaWO4 | 3 | Partially Supported | Major | Medium |
| E-11 | 29 % better than Ref. [7] | 2 | Unsupported | Minor | Medium |
| E-12 | mean threshold below 20 eV | 2 | Partially Supported | Minor | High |
| E-13 | competitive searches | 2 | Supported | none | Medium |
| F-01 | no cross-talk with COV | 2 | Partially Supported | Major | High |
| F-02 | COV bias adds no TES noise | 2 | Supported | none | Medium |
| F-03 | COV unaffected by TESs | 2 | Unsupported | Major | High |
| F-04 | ready for Technical Run | 2 | Partially Supported | Major | Medium |
| F-05 | deployed four operated together | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Abele et al., Phys. Rev. D 112, 072013 (2025), read as arXiv:2508.02488v2 | full_text | confirmed |
| C-002 | Cappelli, Wallach et al., arXiv:2603.28276v2 | full_text | confirmed |
| C-003 | Strauss et al., Eur. Phys. J. C 77, 506 (2017), read as arXiv:1704.04320v2 | full_text | confirmed |
| C-004 | Abele et al., Phys. Rev. D 114, 012016 (2026), read as arXiv:2603.24450v3 | full_text | confirmed |
| C-005 | Abele et al., arXiv:2509.03559v2 | full_text | confirmed |
| C-006 | Abele et al., J. Low Temp. Phys. (2025), read as arXiv:2505.17686v2 | full_text | confirmed |
| C-007 | Abdelhameed et al., Phys. Rev. D 100, 102002 (2019), read as arXiv:1904.00498v1 | full_text | confirmed |
| C-008 | Angloher et al., IEEE Trans. Appl. Supercond. 36 (2026), read as arXiv:2605.07592v1 | full_text | confirmed |
| C-009 | Strauss et al., Phys. Rev. D 96, 022009 (2017), read as arXiv:1704.04317v2 | full_text | confirmed |

## Appendix C: Limits of this review

Raw data are not public. Published versions were not opened where a preprint is listed; E-11 rests on the preprint of Ref. [7]. Ref. [17] (no open copy found) and Ref. [27] were not read. The literature search for lower CaWO4 resolutions was a web search, not a systematic survey. No supplementary material exists. Figure values were read by eye from rendered pages.
