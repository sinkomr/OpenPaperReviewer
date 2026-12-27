# Review of "Magnetotransport experiments on side-contacted topological insulator three-terminal Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2610.40083v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport on two side-contacted BiSbTeSe2 three-terminal Josephson devices: critical-current contours and single-junction arms, in-plane interference patterns, a non-convex deformation of the contour under small out-of-plane fields in one device, and an unexpected gate dependence of one junction. The observations are visible in the figures and mostly supported. Two conclusions need narrowing. The out-of-plane model reproduces the shapes but not, on the paper's own numbers, an independently established field scale. The statement that surface states alone carry the supercurrent is not tested against a bulk or side channel. The hedged suggestion that the gate anomaly is a genuine multiterminal effect also has no measurement or model behind it. The single most important reason is that the comparisons with models rest on chosen parameters without a test that could have failed.

**In plain language.** The team built tiny three-legged superconducting devices and measured how much current they carry without resistance as a magnetic field and a gate voltage are varied. The measured patterns look real. The explanation for how a small field reshapes them is reasonable but not pinned down, and the idea that one odd gate result reveals new three-way quantum behaviour is a guess.

## 2. What the paper establishes

- Both devices behave as three-terminal Josephson devices with a closed contour and three arms (A-03, A-06), and cuts in current space can probe junction A alone (A-07), verified with two cut directions.
- Junction A shows a Fraunhofer pattern with a period consistent with its size (B-01, B-02), a SQUID-like oscillation whose period matches the cross-section (B-03), and decays under other field directions (B-05, B-06). A two-surface semiclassical model agrees semi-quantitatively (B-08).
- The in-plane evolution of the full maps follows single-junction behaviour (C-02, C-03).
- Device 2 shows a clear non-convex contour deformation that reverses with increasing field, far larger than single-junction suppression can explain (D-01, D-02, D-05). Its cyclic shape sequence reflects a loop-flux phase constraint (D-06).
- Junction A's critical current rises toward negative gate voltage (E-03), and arm widths change accordingly (E-06).
- Methods done well: two grounding-independent views, a second device, angle alignment of the magnet, listed simulation parameters, and stated limits of the RCSJ model.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The out-of-plane model is not tied to an established field scale (D-03, D-07)

The paper's Table S1 area for device 2 (2.5 µm²) makes 800 µT equal to 0.97 flux quanta, where its own model (Eq. S6) gives an essentially undeformed contour, while the data show the maximum deformation there. The text notes that the model peaks at half a quantum and the device at a full one, and offers a multi-loop picture as a possibility. The sequence itself (mirrored about 800 µT, restored by 1900 µT) suggests a period near 1.6 mT, which would be half a quantum for an area near 1.3 µm². No independent estimate of the area is given, device 1 does not show the predicted non-convex regime, and the device-2 simulation uses Ic,A = 650 nA although junction A switches near 1.2 µA in Fig. S6 (Table S1's labels may be permuted). What stands: a pairwise network with a flux-controlled loop phase reproduces the qualitative shape evolution. A fine two-direction field sweep over two periods, with measured inputs, would settle it.

#### I-2: Surface states alone are not demonstrated (B-09)

The SQUID period supports two separated channels, but about half of the critical current does not oscillate and is assigned to surface asymmetry by a model with no bulk channel. The predecessor nano-SQUID work [29] excluded bulk using Ic reaching zero; nothing comparable is shown here. Topological character is taken from the material. The data support transport dominated by top and bottom channels. A fit with a bulk channel, or gate balancing to reach Ic near zero, would settle it.

## 4. Minor and cosmetic points

- B-04: stated top/bottom currents (225 and 75 nA) do not match the plotted model (about 350/175 nA envelope).
- B-07: Fig. 2(d) is asymmetric already at zero field, and its model curve carries an unstated offset.
- A-08: the zero-current slope formula is inverted relative to the junction labels (or RB and RC are swapped in Table S1).
- A-01: the reduction of hybridized end-states is not tested.
- A-05: MAR is asserted without voltage analysis.
- B-10: the cited work does not find the Zeeman term negligible.
- C-01: rotational equivalence is not shown with data.
- D-04, D-08: the device flux value and "largely reproduces" for device 1 are stronger than shown.
- E-02, E-07, E-08: thickness explanation and literature comparisons are only partly supported.
- E-09: the multiterminal reading of the gate anomaly is not established. It rests on one junction's Ic rising while the other two fall, in one device; bias-point heating, current partition, disorder or resonances and drift are not tested, and the cited precedent [37] does not state what is attributed to it (E-07). The paper words it as speculation. A repeat on device 2, a two-terminal control and bias-point variation would test it. The use of [12] here is unverified (published version not reachable).
- E-05: "little tunability" at positive gate is contradicted by the paper's own panels: zero-bias dV/dI rises about threefold (B) and twofold (C) from 0 to +38 V.
- E-04: junctions B and C never reach zero resistance, so no Ic is measured; only the weakening of their dips is seen.
- F-04: the data deposit could not be reached.

## 6. References

Of the deep-dived works, [36] supports its use; [29], [32], [37] and [41] support their use in part; [12] could not be checked in its published form. All records looked up agree apart from small differences (a transliteration, two arXiv years).

## 7. Methods

The cut method is verified for junction A; B⊥ zero is not checked for the key sweep; model parameters are listed but their provenance is not; gate data are from one device with no defined Ic for two junctions.

## 8. What would settle the open questions

1. Fine B⊥ sweep of the device-2 contour over at least two periods, both directions, zeroed magnet (smallest set for I-1, with a simulation using measured Ic).
2. Two-surface fit with an added bulk channel, or gate tuning of the asymmetry (I-2).
3. Gate sweeps on device 2 and a two-terminal control, with bias-point variation (E-09).
4. State Ic criterion, lock-in settings, sweep direction, RB and RC.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: multiterminal Josephson features | established |
| B-08: agreement with two-surface semiclassics | established |
| B-09: surface states suffice | established in part |
| C-03: in-plane response single-junction-like | established |
| D-01: non-convex deformation | established |
| D-06: deformation reflects loop flux | established |
| D-07: simple model sufficient | established in part |
| F-01: suitable platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Side contacts: proximity effect and end states | 1 | Partially Supported | Minor | Medium |
| A-02 | Surface transport as cited | 1 | Supported | none | Medium |
| A-03 | Multiterminal Josephson features | 2 | Supported | none | High |
| A-04 | Resistor-network picture of the arms | 1 | Supported | none | Medium |
| A-05 | MAR attribution | 1 | Unsupported | Minor | Medium |
| A-06 | No multiplet signatures | 1 | Supported | none | Medium |
| A-07 | Cut isolates junction A | 1 | Supported | none | Medium |
| A-08 | Zero-current line slope | 1 | Partially Supported | Minor | Medium |
| B-01 | Fraunhofer regularity | 1 | Supported | none | Medium |
| B-02 | Fraunhofer period | 1 | Supported | none | Medium |
| B-03 | Surface-state depth | 2 | Supported | none | Medium |
| B-04 | Top and bottom critical currents | 2 | Partially Supported | Minor | Medium |
| B-05 | BI suppression | 1 | Supported | none | Medium |
| B-06 | Mixed field decays faster | 1 | Supported | none | High |
| B-07 | Asymmetry in Fig. 2(d) | 1 | Partially Supported | Minor | High |
| B-08 | Semiclassical agreement | 2 | Supported | none | Medium |
| B-09 | Surface states alone | 2 | Partially Supported | Major | Medium |
| B-10 | Zeeman term neglected | 1 | Partially Supported | Minor | High |
| C-01 | Rotational equivalence | 1 | Unsupported | Minor | Medium |
| C-02 | In-plane maps from single junctions | 2 | Supported | none | Medium |
| C-03 | In-plane response is single-junction-like | 1 | Supported | none | High |
| D-01 | Non-convex CCC observed | 2 | Supported | none | High |
| D-02 | Not single-junction suppression | 2 | Supported | none | Medium |
| D-03 | 800 µT as one flux quantum | 2 | Unsupported | Major | Medium |
| D-04 | Model and device flux values | 2 | Partially Supported | Minor | Medium |
| D-05 | Cyclic reversal | 2 | Supported | none | Medium |
| D-06 | Deformation reflects loop flux | 2 | Supported | none | Medium |
| D-07 | Model sufficiency | 2 | Partially Supported | Major | Medium |
| D-08 | Device 1 and model | 1 | Partially Supported | Minor | High |
| E-01 | n-type regime | 1 | Supported | none | Medium |
| E-02 | Thickness explanation | 1 | Unsupported | Minor | Low |
| E-03 | Junction A rises | 2 | Supported | none | High |
| E-04 | B and C fall at negative gate | 1 | Partially Supported | Minor | High |
| E-05 | Positive-gate tunability | 1 | Contradicted | Minor | Medium |
| E-06 | Arm widths | 1 | Supported | none | Medium |
| E-07 | Ref. 37 comparison | 2 | Partially Supported | Minor | Medium |
| E-08 | p-type patches | 2 | Partially Supported | Minor | Medium |
| E-09 | Multiterminal origin of gate anomaly | 3 | Unsupported | Minor | Medium |
| F-01 | Platform suitability | 1 | Supported | none | Medium |
| F-02 | Simulation geometry | 1 | Supported | none | Medium |
| F-03 | Remanent field | 1 | Supported | none | Low |
| F-04 | Data availability | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [32] Chen et al. 2018 | full_text | confirmed |
| C-002 | [37] Graziano et al. 2022 | full_text | confirmed |
| C-003 | [12] Pankratova et al. 2020 (arXiv v1 read) | full_text | unverified |
| C-004 | [41] Schmidt et al. 2018 | full_text | confirmed |
| C-005 | [29] Nikodem et al. nano-SQUID | full_text | confirmed |
| C-006 | [36] Gupta et al. 2023 | full_text | confirmed |

## Appendix C: Limits of this review

Values were read from embedded figure images, not raw data. The Zenodo deposit and the published version of [12] were not reachable; [34] and other background references were checked by record only. No simulation was rerun.
