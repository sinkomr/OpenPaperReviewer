# Review of "Unveiling the impact of anti-site defects in magnetic transitions of few-layer MnBi2Te4 by operando heating"

| | |
|---|---|
| Paper | arXiv:2602.07976v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares RMCD loops of MnBi2Te4 flakes from crystals with low and high antisite density, then heats flakes in vacuum up to 90 °C and compares them with evaporated-contact devices. The heating series is the solid result: on the same flakes, odd- and even-layer signals move toward each other, with clear changes at 60-90 °C. The weaker part is what is built on it. Heated flakes match the devices in loop height and spin-flop field (Hc2) but not in spin-flip field (Hc1), so the attribution of device behaviour to heating during evaporation rests on a partial resemblance, with no deposition temperature and no before/after measurement on one flake. The link to antisite density rests on two batches, and no RMCD quantity is calibrated against density. One stated result, a quantized Hall resistance at -30 V, does not match the plotted trace (0.87 h/e²). The most important reason for caution is the mismatch in Hc1.

**In plain language.** Gently warming very thin flakes of a magnetic material changes how they respond to a magnet, and the changes grow with temperature. The authors argue that the same warming happens when metal contacts are deposited on devices. That is possible, but not yet shown.

## 2. What the paper establishes

- For the flakes shown, type-A (low-defect) even layers have no zero-field loop and type-B ones do (B-02), and the type-A behaviour fits A-type antiferromagnetic order (B-03).
- Odd and even layers have clearly different spin-flop fields (B-01, in a narrower form).
- Transport and RMCD transitions coincide in a 5SL and a 4SL device (C-03), and RMCD does not change with gate voltage there (C-04).
- The 4SL device has a spin-flip loop and a higher Hc2 than fresh 4SL flakes (C-08, C-09); glovebox-made devices still show non-ideal behaviour (C-11).
- On heating, the zero-field splitting falls monotonically in odd layers and rises in even layers (D-03), and odd-even differences shrink (D-04).

Done well: heating in situ under vacuum and following the same flakes; showing every flake's values in Fig. 4e-g; measuring transport and RMCD on the same devices; imaging the defects of both batches at atomic resolution.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Device behaviour is not reproduced by heating, and evaporation heating is not shown (C-10, D-09, D-10, D-12)

Spin-flip field: the 4SL device has Hc1 of about 0.3 T (Fig. 3i), while heated 4SL flakes have 0.7-1.2 T at every temperature where Hc1 is defined (Fig. 4e). The 5SL device has about 0.57 T against 0.30-0.38 T for most heated 5SL flakes at 90 °C. The introduction says these fields are reproduced; the figures show they are not. Loop height (device 1.0 % and 0.6 %, heated 1.0 % and 0.47 % at 90 °C) and Hc2 do agree. The estimated equivalent temperature of about 90 °C is therefore a match in two quantities, not a temperature of the process. No flake temperature is given for evaporation, no flake is measured before and after it, and other damage routes are not tested. Others report stencil-evaporated MnBi2Te4 devices with zero-field quantization (6 of 11 there) [C-007], so deposition does not necessarily degrade flakes.

Resolution: same-flake measurements before and after deposition, a run with mask and chamber but no metal, and a chip thermometer.

![Heated-flake and device spin-flip fields](figures/hc1_compare.png)

*What to look at: heated 4SL flakes (blue circles) lie well above the 4SL device line. Redrawn by this review from values read (±0.05 T) from Figs. 3c, 3i and 4e of Chen et al., arXiv:2602.07976v1; each heated point is the mean of the plotted flakes, with bars showing their range.*

#### I-2: Two crystal batches do not establish the role of antisites, or the topological consequence (B-05, B-06)

The batches differ in the whole growth schedule; BiTe density also differs five-fold, and carrier density and vacancies are not reported. The 5SL loop height (1.5 % and 1.4 %) does not distinguish them. No topological measurement on type-B material is shown, so "therefore the topological state" has no direct evidence here. Lai et al. support antisite-driven ferrimagnetism [C-006], and Yang et al. attribute even-layer loops to surfaces [C-004]. A contribution of antisites is likely; "essential" and "unambiguously" need a graded series with matched devices.

#### I-3: The proposed gauge of quality or defect density is not calibrated (E-01)

Heated flakes have no STM, and two batches give no calibration. Fresh type-B 4SL (split 1.3 %, Hc1 0.25 T) does not look like any heated 4SL flake (at most 0.47 %, 0.7-1.2 T). An even-layer loop can flag a non-ideal flake; it does not give a density.

#### I-4: The 45 °C sensitivity is not compared with repeatability (D-08)

From 21 to 45 °C the 3SL splitting falls from 3.73 to 3.48 % (one flake), 4SL Hc2 rises about 0.1 T, and other changes are near the 0.1 % offset floor. No unheated or repeat measurement is shown, and time at temperature accumulates through the sequence. The large changes are at 60-90 °C.

#### I-5: The "long-standing hidden factor" claim is broader than the evidence (E-02)

No controversy is reanalysed. Fabrication damage from polymers [C-003] and its mitigation [C-011] were already studied, and the cited preprint ref. 48 already removes heating steps because they degrade samples [C-007].

## 4. Minor and cosmetic points

- B-01: odd-layer Hc2 is 2.8-3.5 T, not "about 3.5 T", especially in type B.
- B-04: antiparallel antisite moments alone do not give an even-layer loop; a layer asymmetry is needed.
- A-01: defect percentages lack sampling, normalization and uncertainty.
- A-03: ref. 48 (v1) does not contain the type-A growth parameters.
- C-01: from the scale bar of Fig. 3b, |Ryx| at ±6.5 T is 0.87±0.02 h/e² at -30 V, still rising, although the text calls it quantized there; at -20 V it is 0.98. Rxx has no zero level. Correct the voltage label or the statement; no stated conclusion rests on it.
- C-05: gate independence does not show RMCD reads magnetization only; doping changes RMCD in another study [C-001].
- C-06: "single domain" holds to the optical resolution.
- C-07: the -25 to 15 V Chern range depends on a missing figure.
- C-08 (label only): Fig. 3g,h list -12 V where 3i lists -25 V.
- D-01: the 60 °C and 75 °C onsets are at the noise floor, with no visible loop.
- D-02: trends are not monotonic.
- D-03 (definition): Fig. 4g plots the full splitting, not the usual remanence.
- D-05: at 90 °C layers are closer but still distinguishable; nothing was measured above 90 °C.
- D-06, D-14: depend on missing supplementary figures.
- D-07, D-11, D-15: pinning explanation, irreversibility and antisite accumulation are asserted without measurements.
- D-13: loop height may serve as a rough indicator; Hc1 does not.
- E-03: no controlled engineering is shown.
- E-04: the 4SL device has a spin-flip loop, which the paper itself describes as a departure (p. 6-7); "conforms to the layer parity" holds for the spin-flop field and needs that caveat.
- E-05: source data are not attached to the arXiv version.
- Fig. 1d is at 2 K although the cryostat is described as reaching 6 K.

## 6. References

Refs. 26, 27, 28, 29 and 41 support the uses checked. Ref. 37 supports antisite ferrimagnetism but not the even-layer loop by itself. Ref. 48 does not contain the promised growth details. Ref. 20, cited in the introduction, reports doping-dependent RMCD, which bears against the general statement in C-05. The versions read are named in Appendix B. Most background references were not opened, and record checks were not run on many of them, including ref. 31.

## 7. Methods

RMCD loops are shown in full and agree with transport, but the extracted quantities are undefined. The heating protocol is clean but lacks a sham cycle and confounds temperature with time. The deposition attribution lacks a before/after test. STM sampling is unstated. Quantization is claimed from offset traces without zero levels. Supplementary figures and source data are not available.

## 8. What would settle the open questions

Smallest set for the Major points (none is Critical): items 1-3.

1. Same flakes measured before and after contact deposition, with a no-metal run and a chip thermometer.
2. A table of Hc1, Hc2, splitting, Ryx and Rxx for every device and heated flake, with uncertainties.
3. An unheated control carried through identical cycles, including the 45 °C step.
4. Several crystal batches with STM statistics, carrier density and several flakes each; matched devices.
5. STM or STEM occupancy before and after heating.
6. Supplementary Figs. 1-6, source data and the type-A growth schedule.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: antisites play an essential role | established in part |
| C-10: device non-ideality results from evaporation heating | established in part |
| D-04: heating makes odd and even layers converge | established |
| D-08: highly susceptible even at 45 °C | established in part |
| D-09: heated flakes behave like devices | established in part |
| E-01: heating evolution gauges quality or antisite density | established in part |
| E-02: identifies the long-standing hidden factor | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Defect percentages | 1 | Partially Supported | Minor | Medium |
| A-02 | Defect identification | 1 | Supported | none | Medium |
| A-03 | Growth recipe pointer | 1 | Unsupported | Minor | High |
| B-01 | Spin-flop fields | 1 | Partially Supported | Minor | High |
| B-02 | Type-A versus type-B loops | 2 | Supported | none | High |
| B-03 | Agreement with A-type order | 1 | Supported | none | High |
| B-04 | Antisite mechanism for the loop | 2 | Partially Supported | Minor | Medium |
| B-05 | Anti-site defects control ideal magnetic states | 2 | Partially Supported | Major | Medium |
| B-06 | Defects determine the topological state | 2 | Partially Supported | Major | Medium |
| C-01 | Quantized Hall resistance at -30 V | 2 | Contradicted | Minor | High |
| C-02 | AHE sign reversal explanation | 1 | Supported | none | Medium |
| C-03 | Transitions coincide in transport and RMCD | 1 | Supported | none | High |
| C-04 | RMCD gate independence in these devices | 1 | Supported | none | High |
| C-05 | RMCD reads magnetization only | 2 | Unsupported | Minor | Medium |
| C-06 | Single domain in the 5SL device | 1 | Partially Supported | Minor | High |
| C-07 | Gate range of the 4SL Chern state | 1 | Cannot Evaluate | Minor | Medium |
| C-08 | Spin-flip loop in the 4SL device | 1 | Supported | none | High |
| C-09 | Spin-flop shift 1.7 to 2.0 T | 1 | Supported | none | Medium |
| C-10 | Heating during evaporation causes device non-ideality | 2 | Partially Supported | Major | Medium |
| C-11 | Nonideal states in glovebox-made devices | 1 | Supported | none | High |
| D-01 | Onset temperatures of even-layer loops | 2 | Partially Supported | Minor | High |
| D-02 | Opposite trends of Hc1 and Hc2 | 2 | Partially Supported | Minor | High |
| D-03 | Monotonic remnant signal | 2 | Supported | none | High |
| D-04 | Convergence of odd and even layers | 2 | Supported | none | High |
| D-05 | Loops alike at 90 °C or higher | 2 | Partially Supported | Minor | High |
| D-06 | Reproduction on three substrates | 2 | Cannot Evaluate | Minor | High |
| D-07 | Cause of field scatter | 1 | Unsupported | Minor | High |
| D-08 | Susceptibility at 45 °C | 2 | Partially Supported | Major | Medium |
| D-09 | Heated flakes behave like devices | 2 | Partially Supported | Major | High |
| D-10 | Spin-flip fields reproduce devices | 2 | Contradicted | Major | High |
| D-11 | Irreversibility | 1 | Unsupported | Minor | High |
| D-12 | Equivalent heating temperature for Au | 2 | Partially Supported | Major | Medium |
| D-13 | Reference guide for electrode deposition | 2 | Partially Supported | Minor | Medium |
| D-14 | Ti/Au gives a higher equivalent temperature | 2 | Cannot Evaluate | Minor | Medium |
| D-15 | Accumulation of antisites on heating | 2 | Unsupported | Minor | High |
| E-01 | Gauge of sample quality and antisite density | 2 | Partially Supported | Major | High |
| E-02 | Long-standing hidden factor | 2 | Partially Supported | Major | Medium |
| E-03 | Controllable engineering outlook | 1 | Unsupported | Minor | Medium |
| E-04 | Transport-magnetism link conforming to layer parity | 2 | Partially Supported | Minor | High |
| E-05 | Source data availability | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cai et al. 2022, Nat. Commun. (published, PMC) | full_text | confirmed |
| C-002 | Ovchinnikov et al. 2021 (arXiv:2011.00555v1) | full_text | confirmed |
| C-003 | Li et al. 2024, Nat. Commun. (published, PMC) | full_text | confirmed |
| C-004 | Yang et al. 2021 (arXiv:2006.07216v1) | full_text | confirmed |
| C-005 | Chen et al. 2024 (arXiv:2404.03032v1) | full_text | confirmed |
| C-006 | Lai et al. 2021 (arXiv:2102.05797v2) | full_text | confirmed |
| C-007 | Guo et al. 2025 (arXiv:2507.03342v1) | full_text | confirmed |
| C-008 | Zhang et al. 2020 (arXiv:1905.04839v1) | full_text | confirmed |
| C-009 | Garnica et al. 2022, npj Quantum Mater. (published) | full_text | confirmed |
| C-010 | Huang et al. 2020, Phys. Rev. Materials | abstract | confirmed |
| C-011 | Wang et al. 2025, Nat. Commun. (published, PMC) | full_text | confirmed |
| C-013 | Sass et al. 2020, Nano Lett. | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-6 and source data were not supplied; the arXiv record has no ancillary files and no published version was found by a web search.
- Values read from figures come from images of about 220 ppi; uncertainties are stated where used.
- Several sources were read as arXiv versions, not the published versions; several only as abstracts.
- Searches for earlier heating studies were limited; no claim of priority either way is made.
- Core-checklist benchmark sources were not opened; no finding rests on them.
