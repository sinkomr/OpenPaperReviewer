# Review of "Accurate gap control of 3D-integrated superconducting quantum circuits using asymmetric indium architecture and multi-angle flip-chip bonding"

| | |
|---|---|
| Paper | arXiv:2610.21435v2 |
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

The paper presents a flip-chip process with 20 µm indium bumps on one chip only and 200 nm pads on the qubit chip, bonded in four compressions with 90° rotations. The main hardware results hold on the evidence shown: residual tilt of a few tens of µrad against a few hundred after one compression, about 64 nm rms spacing variation, low-loss and low-resistance joints, and T1 near 160 µs. The main problems are in what is drawn from them. The text says that the change in parameter errors (measured against simulation) on bonding is not significant and stays below the 20 µrad simulation limit; the paper's own Table A1 shows a systematic shift, with every change in qubit-frequency error above that limit. That rotation averaging is the mechanism is not isolated from repeated compression, and "no added loss" is shown for T1 values taken at apparently different qubit frequencies.

**In plain language.** The team stacked two quantum-computer chips and found a simple way to keep them very nearly parallel. The measurements of tilt and of the qubits look good. Some statements go further than the numbers: the table in the paper shows that, after stacking, the gap between measured and predicted frequencies shifted a little, in the same direction for every qubit.

## 2. What the paper establishes

- The two fabrication flows, with no thick resist on the qubit chip after junction fabrication (A-01).
- Low post-bonding tilt with the four-step rotated sequence with spacers, on four 6×8 mm² assemblies, and the removal of the tilt common to single-step bonds (B-06, B-08, B-10, B-11). Tilts are also reported low on four 14.3 mm assemblies, without data shown (B-12).
- Joints that are superconducting with less than about 10 nΩ each (D-01, D-02), and resonators crossing up to six joints that keep single-photon Q near 10⁶ (E-09).
- Single-photon Q of about 1.9×10⁶ on the qubit chip and 0.9×10⁶ on the control chip (E-02, E-04).
- T1 = (159 ± 14) µs and T2,echo = (294 ± 42) µs, similar in value to the planar reference (F-01, F-02).

Methods done well: the same spacing reconstruction applied to all three groups; qubits designed to be measured before and after assembly, with per-qubit tables; reference resonators beside the transition resonators; repeated coherence measurements over 24 h.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The effect of bonding on circuit parameters is understated (C-04, C-05, C-06)

Table A1(a) gives the same six qubits before and after. Errors here are signed deviations from the simulated target of each geometry. All resonator and all qubit-frequency errors move in the positive direction: mean +0.54 % (t = 4.0, p ≈ 0.01) and +0.87 % (t = 5.8, p ≈ 0.002). Sec. IV calls the difference not significant by comparing across-qubit spreads, which ignores the pairing. For the resonators the difference of means (0.54) is not even smaller than the flip-chip spread (0.34). The text also says the changes stay below the 20 µrad simulation limit, quoted as 0.2 % for frequencies; all six changes in qubit-frequency error (0.56-1.57 percentage points) exceed it. On the silicon-facing device every qubit-frequency error moves by +2.5 to +3.1 points. What survives: errors against simulation remain at the few-percent level. The cause of the shift (simulation of the two geometries, junction ageing, tilt or spacing) is open. Resolving it needs paired analysis, predicted shifts with uncertainties, and more than one device.

#### I-2: Averaging over orientations is not isolated as the cause (B-09)

The multi-angle group differs from the single-step spacer group by three extra compressions and by rotation. Repeated compression at one orientation, or sequential seating of one side after another on the hard stops, could give the same result. Indium deforms plastically, so successive tilts do not average linearly. The procedure works as a whole (B-08); why it works is not shown. A group with four compressions without rotation would decide it.

#### I-3: "Coherence-preserving" and "no added loss" go further than the comparison (F-03, G-01)

The flip-chip qubits average 3.75 GHz. The planar coherence reference is described as a separate sample fabricated without flip-chip integration (Secs. V, VI), and its frequencies are not given. If it has the planar design of Sec. IV (4.5 GHz, about 4.4 GHz after the measured offset), its quality factor is about 4.6×10⁶ against 3.7×10⁶ after flip-chip integration, so similar T1 would allow roughly 25 % more loss (not resolved statistically, p ≈ 0.08). The paper says its conclusion holds within the measurement sensitivity but gives no sensitivity figure. App. G says the qubit design permits coherence to be compared before and after bonding, but no such comparison of the same qubits is reported as such. A large loss channel is excluded. The robustness and scalability wording rests on hand rotation on a handful of assemblies.

## 4. Minor and cosmetic points

- Tilt ± values are divide-by-n spreads of two or four samples; for group (b) the n−1 value is 115, not 84 µrad (B-03). The "more than an order of magnitude" factor is 10 with a large uncertainty (B-07). The coherence-time ± use a different convention (n−1).
- The linear mean of azimuths, (−0.01 ± 1.71) rad, is not meaningful for angles (B-10, verdict Supported).
- Attribution of the common tilt to the bonder is untested (B-04).
- No uncertainty is given for a fitted tilt; by the reviewer's estimate 20 µrad is near the floor (B-06).
- The 2.6 % qubit-frequency sensitivity does not follow from the quoted formula, which gives about 3 % (C-01), and 2.6 % per 2 µm implies about 0.26-0.3 % at 20 µrad, not "below 0.2 %" (C-02, Contradicted).
- The SU-8 compression estimate is elastic strain under load and does not explain a spacing reduction measured after unloading (B-13).
- The loss bound δIn < 10⁻⁷ is 1σ; 95 % is about 1.5-1.9×10⁻⁷, and leaving out one resonator moves the fit from 0.15 to 1.15×10⁻⁷ (E-08, E-10).
- The cause of the control/qubit-chip loss difference is not isolated (E-05).
- The critical-current bound is shown, but "exceeding previously reported values" is not established by the cited works as read, and bump size is not given (D-03).
- No data for pad degradation (A-03) or x-y alignment (A-04).
- Appendix G's conclusion about the etched silicon window is not supported; the silicon-facing device's errors shift more on assembly (C-08).
- Planar-state offsets may come from the simulation model as well as fabrication (C-07).
- The paper's reference [12] reports (76 ± 35) µrad with SU-8 spacers in one compression, much lower than the 209 µrad single-step spacer result here; bonding force (10-40 N/mm² of indium, spacers sized for 200 N, against 16 N in total here) and layout differ. Readers would benefit from that comparison.

## 6. References

[11], [12] and [23] support the uses checked, and [35] supports the modulus (abstract). [9] supports the resistance comparison but no critical current was found in the preprint read. [39] could not be judged from its abstract. [40] and [8] were not opened. [33] supports the regression method.

## 7. Methods

Metrology is two-technique and applied evenly, but has no tilt uncertainty. The bonding comparison confounds rotation with repetition. Uncertainty conventions are unstated and mixed, and the before/after comparison is unpaired. The simulation convergence limit (below 1 %) is coarser than the sub-percent bounds discussed. Resonator measurements are sound; the loss fit is small. Coherence statistics are sound; the planar reference is underdescribed. No data statement.

## 8. What would settle the open questions

The smallest set for the Major findings is items 1-3. There are no Critical findings.

1. Paired before/after analysis of Table A1 with predicted shifts for both geometries, on more than one device.
2. Four compressions without rotation on otherwise identical chips.
3. T1 as quality factor, for the same qubits before and after bonding, with frequencies.
4. Per-sample tilt and spacing with fit uncertainties, including the 14.3 mm assemblies.
5. The x values of Eq. (1), more transition resonators, and 95 % limits.
6. Spacer heights on the same die before bonding and after debonding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: asymmetric indium process | established |
| B-06: tilt (20 ± 12) µrad | established |
| B-08: systematic tilt largely eliminated | established |
| B-11: rms non-uniformity 64 nm | established |
| B-12: low tilt at 14.3 mm | established (values reported; no data shown) |
| D-02: low-resistance joints | established |
| E-02: single-photon Q values | established |
| E-09: low-loss joints | established |
| F-01: T1 and T2,echo | established |
| F-02: comparable to planar devices | established |
| F-03: coherence preserved, no added loss | established in part |
| G-01: robust, coherence-preserving route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Asymmetric indium architecture | 1 | Supported | none | High |
| A-02 | Spacer height | 1 | Supported | none | Medium |
| A-03 | Pads degrade under junction processing | 1 | Unsupported | Minor | Medium |
| A-04 | In-plane alignment unaffected | 1 | Unsupported | Minor | Medium |
| A-05 | Conventional processes | 1 | Supported | none | High |
| B-01 | Spacerless single-step bonding | 1 | Supported | none | Medium |
| B-02 | Spacers set a minimum spacing | 1 | Supported | none | Medium |
| B-03 | Tilt with spacers, single step | 2 | Partially Supported | Minor | High |
| B-04 | Tilt direction attributed to the bonder | 2 | Partially Supported | Minor | Medium |
| B-05 | Spacerless tilt agrees with literature | 1 | Supported | none | Medium |
| B-06 | Tilt after multi-angle bonding | 2 | Supported | none | Medium |
| B-07 | Factor of reduction | 2 | Partially Supported | Minor | High |
| B-08 | Systematic tilt largely eliminated | 2 | Supported | none | Medium |
| B-09 | Mechanism: averaging over orientations | 2 | Unsupported | Major | Medium |
| B-10 | No preferred direction after multi-angle bonding | 1 | Supported | none | Medium |
| B-11 | Spacing uniformity | 2 | Supported | none | Medium |
| B-12 | Larger chips | 2 | Supported | none | Low |
| B-13 | Target spacing recovered from spacer height | 2 | Unsupported | Minor | High |
| C-01 | Simulated sensitivity to spacing | 1 | Partially Supported | Minor | Medium |
| C-02 | Tilt-limited parameter error | 1 | Contradicted | Minor | Medium |
| C-03 | Resonator offset from simulation | 1 | Supported | none | High |
| C-04 | Change on assembly called not significant | 2 | Contradicted | Major | High |
| C-05 | Changes below the tilt-simulation limit | 2 | Contradicted | Major | High |
| C-06 | No unwanted parameter deviations | 2 | Partially Supported | Major | High |
| C-07 | Deviations come from before bonding | 1 | Partially Supported | Minor | Medium |
| C-08 | Etched window unnecessary | 2 | Unsupported | Minor | Medium |
| D-01 | Superconducting transitions | 1 | Supported | none | High |
| D-02 | Low interconnect resistance | 1 | Supported | none | High |
| D-03 | Critical current | 2 | Partially Supported | Minor | Medium |
| E-01 | High-power quality factors | 1 | Supported | none | High |
| E-02 | Single-photon quality factors | 2 | Supported | none | High |
| E-03 | Agreement with thick-indium literature | 1 | Supported | none | Medium |
| E-04 | Qubit-chip environment has lower loss | 2 | Supported | none | Medium |
| E-05 | Cause of the difference | 2 | Unsupported | Minor | Medium |
| E-06 | Reference resonators | 1 | Supported | none | Medium |
| E-07 | Three-parameter loss fit | 2 | Supported | none | Medium |
| E-08 | Loss bound per transition | 2 | Partially Supported | Minor | High |
| E-09 | Low-loss interconnects | 2 | Supported | none | Medium |
| E-10 | Loss dominated by the control chip | 2 | Partially Supported | Minor | Medium |
| F-01 | Coherence times | 2 | Supported | none | High |
| F-02 | Comparable to planar devices | 2 | Supported | none | High |
| F-03 | Coherence preserved, no added loss | 2 | Partially Supported | Major | Medium |
| G-01 | Robust, coherence-preserving route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kosen et al. 2022 | full_text | confirmed |
| C-002 | Norris et al. 2024 | full_text | confirmed |
| C-003 | Rosenberg et al. 2017 | full_text | confirmed |
| C-004 | Foxen et al. 2018 | full_text | confirmed |
| C-005 | Xu et al. 2016 | abstract | confirmed |
| C-006 | Akhtar et al. 2016 | abstract | confirmed |
| C-007 | Lucas et al. 2024 | metadata | unverified |
| C-008 | Wang et al. 2026 | metadata | unverified |
| C-009 | McRae et al. 2020 | full_text | confirmed |
| C-010 | Bruckmoser et al. | full_text | confirmed |
| C-011 | Li et al. 2023 | full_text | confirmed |

The checklist cards' generic methodological benchmarks are part of the method and are not used as support for any finding.

## Appendix C: Limits of this review

- [40] Lucas and [8] Wang could not be opened (publisher HTTP 503, also on retry in verification); no Critical, Major or Contradicted finding rests on them.
- [35] and [39] were read as abstracts only. Other sources were read as arXiv preprints.
- Values from Figs. 2e and 3 were read from rendered images.
- The paired tests, the loss refit and the tilt-resolution estimate are the reviewer's own calculations on values in the paper.
- References not listed above were not opened; most had no record check.
- No raw data are available.
