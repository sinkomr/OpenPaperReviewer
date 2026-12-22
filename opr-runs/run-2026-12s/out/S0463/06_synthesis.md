# Review of "Zeptojoule Microwave Calorimetry with Nanosecond Recovery in Graphene"

| | |
|---|---|
| Paper | arXiv:2610.33414v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper calibrates a graphene Josephson-junction microwave detector with nanosecond pulses, extracts its relaxation time, cooling and heat capacity, and argues that enhanced thermal parameters explain why it is less sensitive than predicted. The switching data are clear and the qualitative conclusion holds: the device switches for absorbed energies of order 17–18 meV, relaxes on a scale of tens of nanoseconds, and cools and stores heat far more than the clean-graphene estimate. Several numbers are weaker than stated. The most clear-cut problem is that the "50 times" coupling ratio divides a coefficient of a T³ law by one of a T⁴ law. The model–data agreement is also looser than "quantitative". No finding was rated Critical.

**In plain language.** The researchers built a tiny graphene thermometer that clicks when a very small burst of microwave energy heats it. It works and cools quickly. It is less sensitive than theory hoped, and the data support that it holds more heat and sheds it faster than the simple theory says, though the exact factors are less certain than stated.

## 2. What the paper establishes

- Sharp, well-sampled switching curves against pulse energy and bias, with 10,000 trials per point (B-04), and the expected trade-off with dark counts (B-03).
- Pulses are long compared with the resonator response (A-03), and the 2 ns threshold is within about 20% of the zero-width extrapolation (A-04), following a slope consistent with cooling (A-06).
- Relaxation speeds up with temperature (C-04).
- A contact heat-blocking argument that holds by a wide margin (D-06), and agreement with other reports of strong cooling in graphene (D-07).
- Measuring threshold, relaxation and bolometry on one device is a useful design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The electron–phonon comparison mixes a T³ and a T⁴ coefficient (C-09, C-10)

The paper fits P = ΣA(Te³ − T0³), Σ = 1.03 W m⁻² K⁻³, and calls it about 50 times the predicted 0.021 'W m⁻² K⁻³' of [20]. That source gives a T⁴ law (δ = 4) [C-001], so 0.021 is in W m⁻² K⁻⁴ and the ratio of the two numbers has units of kelvin. Taking 0.021 as that T⁴ coefficient, the cooling-power ratio is about 230 at 190 mK and 110 at 460 mK; conductance ratio about 330 at 110 mK and 80 at 460 mK. The excess over the clean-limit estimate is therefore larger than stated, about two orders of magnitude. If 0.021 instead came from a disorder-assisted estimate, which the main text does not say, [20] would be the wrong source and the figure not an ideal, clean-limit one. A disorder-assisted T³ law is the like-for-like theory [C-007] [C-008], and [14] found its devices far above that too [C-003]. Fix: compare powers at a stated temperature.

#### I-2: The model agrees less well than stated (D-02, B-05)

In Fig. 2(d) the simulated Emid lies above the data by about 33% at 2.55 µA, 31% at 2.60 µA and 23% at 2.67 µA, meeting them only near 2.73–2.75 µA. The 21.2 meV prediction is 17% above the quoted 18.1 meV and 22% above the plotted 17.4 meV. Fig. 3(c) is matched well, but with α = 8.9 obtained from those data, while the abstract's α is 12.4. Fix: one parameter set, uncertainty bands, residuals.

#### I-3: The absolute energy scale is not tested (A-01, B-01)

Ep rests on a reflectometry calibration whose details are in unsupplied SI, and the main text gives no uncertainty. Multiplying input power, Σ and α by the same factor leaves Eq. (1) unchanged, so the simulation–data agreement would survive a calibration error of any size. The internal consistency is also partial (I-2; α = 8.9 against 12.4). Also, Fig. 2(d) gives 17.4 meV at the stated bias, not 18.1 (B-02, Minor). The procedure works, and a median-switching absorbed energy of roughly 17–18 meV stands as an estimate. Fix: an error budget or an independent in-situ power calibration.

#### I-4: The relaxation time is fitted outside the linear regime (C-01, C-02)

The fit starts where the simulated rise is about 150 mK on 110 mK. With Ce ∝ T and Gth ∝ T², the relaxation rate there is about 2.4 times its small-signal value. If the signal follows the residual heat, a true linear τ of 19.5 ns would be fitted as about 13–14 ns, so the small-signal τ may be up to about 1.5 times longer. The weak measured temperature dependence of τ suggests the effect may be milder, and a decay time of tens of ns stands. The level of Ib50 at large Δt (2.49 µA) is also not reconciled with the single-pulse data (about 2.55 µA for 26.8 meV). Fix: weaker pulses or a nonlinear fit.

#### I-5: The size of the heat-capacity enhancement is not pinned down (C-06)

Ce = Gthτth reproduces the plotted points, but area and carrier density are not stated, so α cannot be checked. Point-by-point α runs from about 9 at 110 mK to 18 at 370 mK; the pulse-width fit gives 8.9. Against the paper's 95% bars a single proportional law fits poorly (χ² ≈ 24 for 4 degrees of freedom). An excess of roughly an order of magnitude is indicated; 12.4 ± 1.8 is a fit error only.

#### I-6: No microscopic origin is identified (D-03)

α and Σ are effective parameters. Disorder, edges, contact doping and calibration error are not separated, and the text itself says 'may be'. Fix: compare devices or gate voltages.

#### I-7: Recovery and state-of-the-art framing are broader than the data (E-01)

About 20 ns is heat relaxation when the junction does not switch. After a count the junction latches until the bias is reset, and the reset time is not measured (tmeas = 130 µs in Fig. 4(e)). Slower schemes report lower energies [C-009] [C-010]. Fix: measure dead time and compare like with like.

## 4. Minor and cosmetic points

- A-02: The absorption estimate depends on SI Fig. S1, which was not supplied; off-resonance S11 ripple of several dB is visible.
- A-05: The delivery-chain explanation is offered without any measurement that tests it.
- B-02: Fig. 2(d) gives 17.4 meV at 2.67 µA; 18.1 meV is the point at 2.66 µA.
- B-03: The trade-off is shown; the quoted Ic0 of about 3.10 µA appears in no figure, where dark counts reach 1 at 2.75 µA.
- C-03: The bolometric data and the cubic-versus-quartic comparison are in SI Fig. S3, which was not supplied.
- C-05: Ce rises with Te, but a proportional law fits poorly against the paper's own 95% bars; the points give an exponent near 1.5.
- C-07: The pulse-width data give α = 8.9 against 12.4 and use the same Σ, so they are a partial, not independent, check.
- C-08: The 12.4 comes from two-pulse τth times bolometric Gth; the pulse-width data gave 8.9.
- D-04: Halbertal supports defect cooling; the edge-current and edge-transport papers concern transport, not heat capacity or cooling.
- D-05: The absorbed-fraction argument is one-sided for Σ, but attenuation error and fit-window bias in τth can act in either direction.
- E-03: The measured band is about 0.9 GHz at 7.64 GHz, a resonant and moderately broad absorber, not broadband in general.
- Reference [28], cited for MoRe contacts, is a niobium parametrisation (title only seen [C-019]).

## 6. References

The central theory reference [20] gives a T⁴ law [C-001], which does not support its use as a K⁻³ value. [14] [C-003], [38] [C-004], [23] [C-005] and [16] [C-006] support their use. [37] is a theory of defect-assisted cooling (abstract) [C-022]. [30] and [32] concern edge transport, not heat capacity or cooling [C-016] [C-017]. [28] was not read [C-019]. Many background references were not opened.

## 7. Methods

Sound: counting statistics, pulse-width scan, two-pulse approach, several routes to the thermal parameters on one device. Gaps: no energy uncertainty; A, n and gate voltage unstated; relaxation fit outside the linear regime; simulation parameters differ between figures; SI, data and code not available.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. State the cooling comparison as powers at a given temperature, with A, n and the mean free path.
2. Give an energy-calibration error budget, ideally with an in-situ noise-thermometry check.
3. Re-measure τth with much weaker pulses, or fit the nonlinear equation.
4. Put uncertainty bands on the Fig. 2(d) simulation and state its parameters.
5. Measure Ce and Σ against gate voltage and on devices with different edge and contact geometry.
6. Measure the dead time after a switching event.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Self-consistent calibration framework | established in part |
| B-01: 18.1 meV switching-energy scale | established in part |
| C-01: Intrinsic relaxation time 19.5 ns | established in part |
| C-06: Ce 12.4 times the estimate | established in part |
| C-10: Coupling far above ideal (abstract) | established in part |
| D-02: Model predicts 21.2 meV and reproduces the response | established in part |
| D-03: Microscopic origin of the sensitivity gap | established in part |
| E-01: meV sensitivity with nanosecond recovery, at the forefront | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-consistent calibration framework | 2 | Partially Supported | Major | Medium |
| A-02 | Absorbed-energy calibration and 90% absorption | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Pulse much longer than resonator response | 1 | Supported | none | High |
| A-04 | Ep at 2 ns within 20% of the zero-width limit | 1 | Supported | none | High |
| A-05 | Origin of saturation below 2 ns | 2 | Unsupported | Minor | Medium |
| A-06 | Linear Ep–tp slope set by cooling | 1 | Supported | none | Medium |
| B-01 | 18.1 meV switching-energy scale | 2 | Partially Supported | Major | Medium |
| B-02 | Value at Ib = 2.67 µA | 1 | Contradicted | Minor | High |
| B-03 | Sensitivity and dark-count trade-off | 1 | Partially Supported | Minor | Medium |
| B-04 | Efficiency curves and statistics | 1 | Supported | none | High |
| B-05 | Model reproduces measured Emid | 2 | Contradicted | Major | High |
| C-01 | Intrinsic relaxation time 19.5 ns | 2 | Partially Supported | Major | Medium |
| C-02 | Linearisation justifies the fit range | 2 | Unsupported | Major | Medium |
| C-03 | Cubic cooling law and Σ = 1.03 | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | τth falls with temperature | 1 | Supported | none | Medium |
| C-05 | Ce linear in temperature | 1 | Partially Supported | Minor | Medium |
| C-06 | Ce 12.4 times the estimate | 3 | Partially Supported | Major | Medium |
| C-07 | Pulse-width fit corroborates the enhancement | 2 | Partially Supported | Minor | High |
| C-08 | Which measurement gave 12.4 | 1 | Contradicted | Minor | High |
| C-09 | Σ is 50 times the Viljas–Heikkilä value | 3 | Contradicted | Major | High |
| C-10 | Coupling far above ideal (abstract) | 3 | Partially Supported | Major | High |
| D-01 | Ideal threshold 1.28 meV | 2 | Supported | none | Medium |
| D-02 | Model predicts 21.2 meV and reproduces the response | 2 | Partially Supported | Major | High |
| D-03 | Microscopic origin of the sensitivity gap | 3 | Partially Supported | Major | Medium |
| D-04 | Disorder suggested as the cause | 2 | Partially Supported | Minor | Medium |
| D-05 | Extracted values are upper bounds | 1 | Partially Supported | Minor | Medium |
| D-06 | Contacts block heat at 500 mK | 1 | Supported | none | Medium |
| D-07 | Anomalous dissipation reported elsewhere | 1 | Supported | none | Medium |
| E-01 | meV sensitivity with nanosecond recovery, at the forefront | 3 | Partially Supported | Major | Medium |
| E-02 | GJJ single-photon calorimetry only at 1550 nm so far | 1 | Supported | none | Medium |
| E-03 | Broadband, compact architecture | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Viljas and Heikkilä, Electron-phonon heat transfer in monolayer and bilayer graphene, Phys. Rev. B 81, 245404 (2010) | full_text | confirmed |
| C-002 | Fong and Schwab, Ultra-sensitive and wide bandwidth thermal measurements of graphene at low temperatures, Phys. Rev. X 2, 031006 (2012) | full_text | confirmed |
| C-003 | Lee et al., Graphene-based Josephson junction microwave bolometer, Nature 586, 42 (2020) | full_text | confirmed |
| C-004 | Draelos et al., Supercurrent flow in multiterminal graphene Josephson junctions, Nano Lett. 19, 1039 (2019) | full_text | confirmed |
| C-005 | Borzenets et al., Phonon bottleneck in graphene-based Josephson junctions at millikelvin temperatures, Phys. Rev. Lett. 111, 027001 (2013) | full_text | confirmed |
| C-006 | Katti et al., Hot carrier thermalization and Josephson inductance thermometry in a graphene-based microwave circuit, Nano Lett. 23, 4136 (2023) | full_text | confirmed |
| C-007 | Song, Reizer and Levitov, Disorder-assisted electron-phonon scattering and cooling pathways in graphene, Phys. Rev. Lett. 109, 106602 (2012) | abstract | confirmed |
| C-008 | Chen and Clerk, Electron-phonon mediated heat flow in disordered graphene, Phys. Rev. B 86, 125443 (2012) | abstract | confirmed |
| C-009 | Govenius et al., Detection of zeptojoule microwave pulses using electrothermal feedback in proximity-induced Josephson junctions, Phys. Rev. Lett. 117, 030802 (2016) | abstract | confirmed |
| C-010 | Gunyhó et al., Zeptojoule calorimetry, Nature Electronics (2026) | abstract | confirmed |
| C-011 | Kokkoniemi et al., Bolometer operating at the threshold for circuit quantum electrodynamics, Nature 586, 47 (2020) | full_text | confirmed |
| C-012 | Huang et al., Thermal detection of single photons using Dirac fermions, Nature Communications 17, 3845 (2026) | full_text | confirmed |
| C-013 | Walsh et al., Josephson junction infrared single-photon detector, Science 372, 409 (2021) | full_text | confirmed |
| C-014 | Walsh et al., Graphene-based Josephson-junction single-photon detector, Phys. Rev. Applied 8, 024022 (2017) | full_text | confirmed |
| C-015 | Halbertal et al., Imaging resonant dissipation from individual atomic defects in graphene, Science 358, 1303 (2017) | abstract | confirmed |
| C-016 | Allen et al., Spatially resolved edge currents and guided-wave electronic states in graphene, Nature Physics 12, 128 (2016) | abstract | confirmed |
| C-017 | Jeong et al., Edge dependence of nonlocal transport in gapped bilayer graphene, Nano Lett. 24, 15950 (2024) | abstract | confirmed |
| C-018 | Viisanen and Pekola, Anomalous electronic heat capacity of copper nanowires at sub-kelvin temperatures, Phys. Rev. B 97, 115422 (2018) | abstract | confirmed |
| C-019 | Koechlin and Bonin, Parametrization of the niobium thermal conductivity in the superconducting state, Supercond. Sci. Technol. 9, 453 (1996) | metadata | unverified |
| C-020 | Aamir et al., Ultrasensitive calorimetric measurements of the electronic heat capacity of graphene, Nano Lett. 21, 5330 (2021) | full_text | confirmed |
| C-021 | Zgirski et al., Nanosecond thermometry with Josephson junctions, Phys. Rev. Applied 10, 044068 (2018) | abstract | confirmed |
| C-022 | Kong et al., Resonant electron-lattice cooling in graphene, Phys. Rev. B 97, 245416 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- SI Figs. S1–S5 were not available; claims resting on them are marked.
- Values from figures were read from 350 dpi renderings; no raw data were available.
- α(T), the fit-window bias and the cooling ratios are this review's own calculations; the bias estimate assumes a signal proportional to Te² − T0² (a signal linear in Te would give a bias of only about 1.1).
- Several sources were read as preprints or abstracts only; [28] was not read.
- The single-photon priority statement was not searched exhaustively.
