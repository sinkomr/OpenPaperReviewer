# Review of "Engineering Synaptic Dynamics in Ag-Modified TaOx Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2609.37204v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the pulse amplitude alone sets whether depression in an Ag-modified TaOx memristor is gradual, abrupt or spread over more than a hundred pulses. For the main device the raw conductance traces show this clearly: the early conductance drop is largest at 1.5 V and much smaller both below and above (C-03, C-08). What does not stand as written is narrower but important. The second device's "abrupt" trace was recorded for only 10 pulses against 90-100 for the others, and at equal windows no consistent gradual-abrupt-broad sequence remains (D-01). Repeatable switching between regimes is not shown (C-04). The coupled-state model matches the rescaled curves as claimed, but readers should know that its conductance barely changes at 1.5 V (E-01, E-02). The most important single reason for caution is that several conclusions rest on traces normalized over unequal windows.

**In plain language.** The researchers made a tiny switch whose conductance can be turned down by electrical pulses, and the pulse voltage changes how quickly that happens. One device shows this convincingly, once. A second device does not clearly show the same pattern, and the computer model offered to explain it does not reproduce how much the conductance actually changes. The machine-learning results are simulations.

## 2. What the paper establishes

- Fabrication, structure and a same-film reference: A-01 to A-04, A-06.
- Reference devices switch conventionally with one-pulse depression; Ag-step devices show symmetric table-with-legs loops with wing states, retention and 500-cycle two-level endurance (B-01, B-02, B-04 to B-08).
- In the main device, one train per condition shows gradual (1.3 V), abrupt (1.5 V) and broad (1.6-1.7 V) depression on both polarities, visible without any normalization (C-03, C-05 to C-12).
- Ag-nanoparticle deposition changes the switching qualitatively against a same-film reference (F-01). The data do not separate Ag itself from the oxide reduction that came with it.
- The model matches the normalized trajectory shapes within the measured windows (E-01), and its held-out and leave-one-out predictions are as reported (E-03, E-04).
- The simulated accuracies and their ordering, including a window-matching control, are as reported (G-02 to G-06). The explanation through effective update resolution is supported (G-05).
- Methods done well: raw G(N) is plotted for both devices, normalization limits are tested (Fig. S7, common reference), and model limitations are partly disclosed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Second-device crossover depends on unequal pulse windows (D-01)

The ±1.25 V trains are 10 pulses long and still falling; the others are 90-100 pulses (Fig. S6a). Normalizing each to its last point forces a small width at 1.25 V. Rescaling all second-device traces at pulse 10 (review calculation from digitized Fig. S6a; negative/positive polarity) gives W10-90 = 6.3/6.0 (1.1 V), 4.7/5.8 (1.25 V), 2.6/7.6 (1.6 V) pulses. No consistent narrow-then-broad sequence remains. The paper's own N50 is 0.70 at -1.6 V and 0.74 at -1.25 V. The ±1.35 V traces, 100 pulses long, have W10-90 = 28.8 and 50.0 (Fig. S9). What survives is that the drop in the first 10 pulses is largest at 1.25 V (13.6/11.9 mS against 6-8 mS). The 1.25 V traces also fall further in 10 pulses than the others do in 90-100, so depression is fastest there; a completed abrupt transition is what is not shown. The main-text device does not have this problem, because all its traces reach the same floor. Resolution: run ±1.25 V for 100 pulses.

#### I-2: "Reconfigurable" is shown once per condition (C-04)

One train per signed amplitude, order not stated, none repeated (Fig. 4b). The traces differ and both polarities agree, which shows selection by amplitude; return to a regime after visiting another is not shown. Resolution: interleaved repeats.

## 4. Minor and cosmetic points

- A-05: the Ag device's top layer reads nearer TaO1.4 than TaO1.2 from Fig. 1c.
- B-03: no data for forming-free behaviour.
- B-09: lower resistance is not tied to stress-driven Ag entry.
- C-02: ±0.7 V potentiation traces are not "nearly identical" before pulse 5.
- D-02: the second device's abrupt voltage is not established.
- F-02, F-03, F-04: mechanism statements go beyond pristine-state and indirect evidence; F-04 is hedged by the paper.
- E-02 (with E-01): with Table S1 the main-device model loses 100 % of its conductance range at 1.3 V but 1.1-1.4 % at 1.5 V, 5.4 % at 1.6 V and 7.7 % at 1.7 V (review calculation), while the data lose essentially the whole measured range. Its 1.5 V minimum in N50 and width comes from the 4-7 pulse window. The paper states that common windows and common conductance maps fail, but not this size. The fit supports shapes, not an account of the conductance.
- G-01: Eq. S14 lags the -1.5 V data by one to two pulses; Eq. S11 "experimental" constants saturate at 20 mS, matching no Fig. 4a curve.
- G-07: the 87 % Fashion-MNIST reference value is not in the accessible preprint of Ref. 7.
- G-08: the functional link is a simulation with idealized tables.
- H-01: the text and SI Table S2 describe Ref. 9 differently.
- H-03 (cosmetic): Ref. 34 does not show the reservoir role in this stack.

Hypothesis of this review (not tested): above about 1.4 V the second interface begins to switch the opposite way (Fig. 3a), which could slow net depression without any Ag state. It assumes the wing branch and the slow depression share a cause. It would be falsified if a device or protocol with only one active interface showed the same slowing at high amplitude.

## 6. References

Ref. 17 supports its use; Ref. 34 supports it in part (complementary switching yes, reservoir role in this stack no); Ref. 7 (preprint) supports the framework and the 97 % MNIST value but has no Fashion-MNIST result; Ref. 9 could not be opened. Ref. 24 [C-005], abstract only, is earlier work on Ag nanoparticles in TaOx synapses.

## 7. Methods

Pulsed measurements are sound in kind but unreplicated. Normalization is safe for the main device and not for the second device or the model. Series resistance and compliance are not stated, which matters at 25-40 Ω. The same-film control is good but not matched for process exposure. The simulation reports spread and a window control. No data or code availability statement was found.

## 8. What would settle the open questions

1. Second device, ±1.25 V for 100 pulses (I-1).
2. Interleaved, repeated trains at three amplitudes on several devices (I-2).
3. Fit of the model to G(N) on one conductance scale (E-02).
4. Ag-free, process-matched control; post-cycling EDS (F-01, F-03).
5. Series-resistance measurement and release of data and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: three regimes by amplitude in one device | established |
| C-04: electrically reconfigurable depression | established in part |
| C-08: non-monotonic, fastest at intermediate amplitude | established |
| D-01: crossover in a second device | established in part |
| E-01: model captures normalized trajectories | established (rescaled shapes only) |
| F-01: Ag incorporation changes the dynamics | established (Ag not separated from the oxide reduction) |
| G-02: MNIST 50, 85, 88 % (simulation) | established |
| G-03: broad regime best on Fashion-MNIST (simulation) | established |
| G-04: abrupt regime has larger spread (simulation) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nanoparticle size and coverage | 1 | Supported | — | Medium |
| A-02 | Same-film reference region | 1 | Supported | — | Medium |
| A-03 | Yields and size dependence | 1 | Supported | — | Medium |
| A-04 | Two-layer oxide | 1 | Supported | — | High |
| A-05 | Layer compositions | 2 | Partially Supported | Minor | Medium |
| A-06 | Ag near the top interface | 1 | Supported | — | Medium |
| B-01 | Reference loop | 1 | Supported | — | High |
| B-02 | Reference depression is abrupt | 1 | Supported | — | High |
| B-03 | Forming-free behaviour | 1 | Unsupported | Minor | Medium |
| B-04 | Table-with-legs loop | 1 | Supported | — | Medium |
| B-05 | Wings reproduced | 1 | Supported | — | Medium |
| B-06 | Wing-state retention | 1 | Supported | — | High |
| B-07 | Endurance | 1 | Supported | — | High |
| B-08 | No further transition | 1 | Supported | — | High |
| B-09 | Electrical stress and Ag incorporation | 2 | Partially Supported | Minor | Medium |
| C-01 | Potentiation is fast | 1 | Supported | — | High |
| C-02 | Potentiation identical for both polarities | 1 | Partially Supported | Minor | High |
| C-03 | Three regimes in one device | 2 | Supported | — | High |
| C-04 | Electrical reconfigurability | 2 | Partially Supported | Major | Medium |
| C-05 | Gradual regime at 1.3 V | 1 | Supported | — | High |
| C-06 | Abrupt regime at 1.5 V | 2 | Supported | — | High |
| C-07 | Broad regime at 1.6-1.7 V | 2 | Supported | — | High |
| C-08 | Non-monotonic kinetics | 2 | Supported | — | Medium |
| C-09 | N50 values | 2 | Supported | — | High |
| C-10 | Transition widths | 2 | Supported | — | Medium |
| C-11 | Five-pulse fraction | 1 | Supported | — | High |
| C-12 | Crossover under both polarities | 1 | Supported | — | High |
| D-01 | Crossover in a second device | 2 | Partially Supported | Major | High |
| D-02 | Abrupt voltage in the second device | 2 | Partially Supported | Minor | High |
| E-01 | Model captures normalized trajectories | 2 | Supported | — | Medium |
| E-02 | Model reproduces the metric trends | 2 | Partially Supported | Minor | Medium |
| E-03 | Held-out prediction, second device | 1 | Supported | — | Medium |
| E-04 | Leave-one-trace-out | 1 | Supported | — | High |
| F-01 | Ag incorporation changes the dynamics | 2 | Supported | — | Medium |
| F-02 | Wings linked to tunable depression | 2 | Partially Supported | Minor | Medium |
| F-03 | Against a metallic Ag filament | 2 | Partially Supported | Minor | Medium |
| F-04 | Vacancy network modified by Ag | 2 | Unsupported | Minor | Medium |
| F-05 | Joule heating not excluded | 1 | Supported | — | High |
| G-01 | Synthetic trajectories | 1 | Partially Supported | Minor | Medium |
| G-02 | MNIST accuracies | 1 | Supported | — | Medium |
| G-03 | Fashion-MNIST accuracy | 1 | Supported | — | Medium |
| G-04 | Run-to-run spread | 1 | Supported | — | Medium |
| G-05 | Coarse updates explain the ranking | 2 | Supported | — | Medium |
| G-06 | Ranking at matched window | 1 | Supported | — | High |
| G-07 | Earlier Fashion-MNIST value | 1 | Cannot Evaluate | Minor | Medium |
| G-08 | Functional connection | 2 | Partially Supported | Minor | Medium |
| H-01 | Update form is usually fixed | 1 | Partially Supported | Minor | Medium |
| H-02 | Contrast with the earlier study | 1 | Supported | — | High |
| H-03 | Bottom layer as vacancy reservoir | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ref. 7, preprint arXiv:2511.03858 | full_text | confirmed |
| C-002 | Ref. 17, preprint arXiv:2602.24168 | full_text | confirmed |
| C-003 | Ref. 34, preprint arXiv:1908.03056 | full_text | confirmed |
| C-004 | Ref. 9, Covi et al. 2015 | metadata | unverified |
| C-005 | Ref. 24, Ning et al. 2021 | abstract | confirmed |
| C-006 | Ref. 8, Zhu et al. 2024 | abstract | confirmed |
| C-007 | Lanza et al. 2019, recommended methods | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. 9 and the published version of Ref. 7 could not be opened; preprints were read for Refs. 7, 17 and 34. Most background references were not checked.
- Values from figures were read or digitized from embedded images (about ±0.2 mS for Fig. S6a, a few per cent elsewhere).
- The model was re-implemented from the SI equations; the original code and data are not available. The network simulation was not re-run.
- The literature was not searched systematically, so novelty statements were not tested.
