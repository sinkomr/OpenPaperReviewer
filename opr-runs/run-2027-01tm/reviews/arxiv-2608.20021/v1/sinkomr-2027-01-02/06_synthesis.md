# Review of "Amorphous and Nanocrystalline Topological Semimetal YPtBi/W/CoFeB Heterostructures for BEOL-Compatible Spin-Orbit Torque Devices"

| | |
|---|---|
| Paper | arXiv:2608.20021v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that sputtered YPtBi/W/CoFeB stacks on oxidised Si stay mostly disordered up to 400 °C, show a large negative effective spin Hall angle (about -2 to -10), and that W mixed into the top of the YPtBi controls it. The structural result holds in broad terms. The torque result is not established: no fit or separation of the second-harmonic signal is shown, the traces have the steep 1/H-like shape expected from field-like and Oersted terms, the quoted sizes do not appear in the high-field signal under the reviewer's estimate, and the sign is opposite to earlier YPtBi work with no reference sample. The W correlation rests on six points that cannot be matched to the torque data in Fig. 5, with one profiled sample left out.

**In plain language.** The authors made thin layered films meant to flip tiny magnets with an electric current, without high-temperature processing. The films do look mostly non-crystalline. But the paper does not show that the electrical signal it measured really is the large effect it reports, because other effects can produce similar signals. The explanation about tungsten therefore has no firm footing yet.

## 2. What the paper establishes

- YPtBi deposited on a buffered, oxidised Si wafer is predominantly amorphous or weakly nanocrystalline from room temperature to about 400 °C, and crystallises visibly at 450 °C (A-01, A-05). Two independent probes, XRD and TEM, are used.
- Every stack gives a Hall signal, and hot-cap stacks have lower resistance at 300-450 °C (B-01, B-06). The reported angles do not scale simply with resistance (B-08).
- EELS over seven samples shows a graded interface, Pt-rich towards YPtBi and Co-rich towards CoFeB (C-04), and the fitted W-layer density rises with the Pt fraction (C-06).
- A positive Pt-W alloy would not by itself give a negative angle; the sign of such alloys is supported by the cited study (D-02).
- The two-source formula and the earlier large angles in YPtBi are cited correctly (E-02, E-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The large negative damping-like torque is not established (B-02, B-03, B-04)

Fig. 4 shows second-harmonic traces with no fits, and no fit function, fit range or term list is given. For an in-plane magnetised film with the field along the current, the field-like and Oersted terms enter through the planar Hall effect as 1/H, and thermoelectric terms also contribute (Avci et al., C-011; Hayashi et al., C-007). In Bi-based films an ordinary Nernst signal can imitate a damping-like torque (C-012). The measured traces are steep near zero field, which is the 1/H shape.

Calculation (reviewer, assumptions in B-02). An angle of 9.7 (RT hot-cap) at J = 1.5×10¹⁰ A/m² means a damping-like field of about 520 Oe. With the hard-axis slope of Fig. 4 (about 24 µΩ/Oe), the damping-like signal would be about 6 mΩ near zero field and about 3 mΩ at 10 kOe. The measured antisymmetric part at 10 kOe is about 0.35 mΩ. The gap is about ninefold for this film and about fourfold for the cold-cap RT film. It scales with the assumed current density, and an unreported Nernst term of opposite sign could hide part of it. Traces at different currents also coincide more than a signal linear in current would allow in some panels (not in the RT cold-cap one, whose peaks do scale), unless they were normalised by current, which is not stated.

The sign is opposite to earlier YPtBi reports (C-001, C-002, C-003), the sign convention is not defined, and no Pt or W reference is shown. A real sign reversal at a thin interface layer is possible, so this is not a statement that the sign is wrong.

What would resolve it: angle scans at several currents with fits that include all terms, HDL against J, and reference stacks.

#### I-2: The link to interfacial W is not established (D-03, D-05, C-03, C-05)

Fig. 10 has six points with W between 14 and 17 % (integer values, no uncertainty, integration limits not given). The correlation is r ≈ -0.90, but -0.38 without the two strongest points (calculation from read values). Fig. 8 shows seven samples; the one marked SHA "-0" is absent from Fig. 10 with no reason given, although its W level on the YPtBi side is no lower than that of a plotted sample (read from the figure). The angles used in Figs. 6-10 mostly do not appear in Fig. 5d (400 °C: -8.6, against -3.2 and -7.0), so the reader cannot tell which films these are.

The room-temperature film, one of the two points carrying the trend, has broader profiles for every element, not only W, which is what a wavier interface in projection would give (C-05). Its fitted W-layer density, 19.3 g/cc, equals pure W, while a rough estimate from the EELS composition gives about 14.5 g/cc or less (C-03; additive atomic volumes; indicative only, since a pure Pt-W core could reach about 20). No plot of roughness against angle supports "much more strongly". The step from "Pt-W cannot explain it" to "W in YPtBi does" is elimination: no experiment varies W independently, and W-layer density, which rises with Pt fraction, tracks the response too. The electronic-structure mechanism is offered as untested.

What would resolve it: one table of all samples, uncertainties, the omitted sample, and a series that changes W at fixed deposition temperature.

### 3.2 Major

#### I-3: Independence from crystallisation is weaker than stated (B-05)

At 450 °C the cold-cap angles are larger in size than the disordered ones and the hot-cap angles are smaller (Fig. 5d). There is no common trend, but with one or two points per condition, no uncertainties and I-1 open, this is not evidence of independence.

#### I-4: The size of the interlayer term is an unsourced input (D-01)

The angle 0.005-0.015 and conductivity 5-8×10⁵ S/m have no derivation. The interlayer contains much Co, and Fig. 2c labels β-W, which has a negative angle, in the room-temperature trace. The positive-alloy argument is supported (C-008) for the sign only.

#### I-5: BEOL compatibility is shown for deposition only (E-06)

Deposition at or below 400 °C with a mostly disordered layer is shown. A working torque source (I-1), switching, and stability under later annealing are not. The paper says manufacturability is not yet proven.

## 4. Minor and cosmetic points

- Fig. 2b shows a (220) peak at 400 °C, against "no strong YPtBi diffraction peak" up to 400 °C (A-02).
- The (111)/(220) mixture stated for cold-cap 450 °C is not in Fig. 2b, which shows only (111) (A-03).
- The stack has an unidentified buffer; YPtBi is not shown to be "directly" on Si/SiOx (A-04).
- Hot-cap Hall loops never saturate (B-07): Hk near 10 kOe (Fig. 5c) and the Hall amplitude (Fig. 5e) are not determined by the data, and the Ms method is not given. The ordering (hot-cap larger than cold-cap) holds; the hot-cap angles depend on the values.
- TEM shows an interface that is not abrupt but quantifies no broadening (C-01); Fig. 7a is one sample and shows no variation (C-02).
- The Fig. 10 trend is not monotonic (D-04); the mechanism is a hypothesis (D-06).
- Sec. 3.7 says earlier high angles needed sapphire; Ref. 18 reports 1.3 on oxidised Si (E-01).
- Ref. 15 reports non-dispersive states for nanocrystalline Bi2Se3 (E-03); Ref. 9 concerns crystals, not local order (E-04); Ref. 22 studies Au-Pt, not Pt-W (D-02).
- Fig. 1d is in Ω and Fig. 4 in mΩ; Hk has the unit Ω in Fig. 5c; the Fig. 5 caption labels two panels (d); "two-spin source analysis" should read "two spin-source analysis".
- Unstated: AC frequency, Hall-bar size, current densities, Ms method, cap temperatures, buffer.

## 5. Concerns raised at intake

None: standard review (the run was not interactive).

## 6. References

Refs. 4, 5, 7, 21 and 23 support their use. Ref. 17 supports the formalism in part: which expression was used is not said. Ref. 18 contradicts the sapphire statement. Ref. 15 supports the amorphous half only (published version and its Author Correction read; the correction concerns Fig. 2e and does not change this). Ref. 9 does not support the local-order sentence and Ref. 22 does not support a Pt-W statement. Refs. 18, 22 and 23 were read as abstracts. All checked records match.

## 7. Methods

XRD with TEM is a sound basis for the disorder result, and the seven-sample EELS set is informative. The main gap is the harmonic Hall analysis (no fits, no term separation, no reference stacks). Hot-cap loops are unsaturated. XRR and EELS results lack fit curves and uncertainties. Samples cannot be traced between figures. Data are available on request only.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Raw first- and second-harmonic angle and field scans at several currents, fitted with damping-like, field-like/Oersted and Nernst terms, with Pt and β-W reference stacks (I-1).
2. A sample table linking torque, XRR and EELS, including the omitted sample, with uncertainties; a W series at fixed temperature (I-2).
3. Replicates at each temperature (I-3).
4. A YPtBi-free interlayer stack, or a sourced two-source calculation (I-4).
5. Switching and 400 °C post-anneal tests (I-5).
6. Loops to saturation and a stated Ms method (B-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: disordered to 400 °C | established |
| B-02: large damping-like SOT | not established |
| B-03: negative spin Hall angle | not established |
| B-05: no correlation with crystallisation | established in part |
| D-01: interlayer term small and positive | established in part |
| D-03: response tracks surface W | not established |
| D-05: W incorporation is dominant | not established |
| E-06: BEOL-compatible route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Disordered window to 400 °C | 2 | Supported | none | Medium |
| A-02 | No diffraction peak up to 400 °C | 1 | Contradicted | Minor | High |
| A-03 | Cap-dependent texture at 450 °C | 1 | Partially Supported | Minor | Medium |
| A-04 | Direct deposition on Si/SiOx | 1 | Partially Supported | Minor | High |
| A-05 | Disorder from TEM | 1 | Supported | none | Medium |
| B-01 | AHE loops and ferromagnetism | 1 | Supported | none | Medium |
| B-02 | Large damping-like SOT preserved | 3 | Unsupported | Critical | Medium |
| B-03 | Negative spin Hall angle | 3 | Unsupported | Critical | Medium |
| B-04 | Response before crystallisation | 3 | Unsupported | Major | Medium |
| B-05 | No correlation with bulk crystallisation | 2 | Partially Supported | Major | Medium |
| B-06 | Hot-cap conductivity | 1 | Supported | none | High |
| B-07 | Hot-cap magnetic retention | 2 | Partially Supported | Minor | High |
| B-08 | No 1/R scaling | 1 | Supported | none | Medium |
| C-01 | Interfacial broadening in TEM | 1 | Partially Supported | Minor | Medium |
| C-02 | Roughness location | 1 | Partially Supported | Minor | High |
| C-03 | W-layer density tracks the response | 2 | Partially Supported | Major | Medium |
| C-04 | Graded Pt-rich and Co-rich interlayer | 1 | Supported | none | High |
| C-05 | W penetration into upper YPtBi | 2 | Partially Supported | Major | Medium |
| C-06 | Pt fraction and density | 1 | Supported | none | Medium |
| D-01 | Interlayer term is a small correction | 2 | Partially Supported | Major | Medium |
| D-02 | Sign of the Pt-W alloy | 1 | Supported | none | High |
| D-03 | Response tracks W at the upper surface | 2 | Unsupported | Critical | Medium |
| D-04 | Monotonic trend | 1 | Contradicted | Minor | High |
| D-05 | W incorporation is the dominant control variable | 3 | Unsupported | Critical | High |
| D-06 | Electronic-structure mechanism | 3 | Unsupported | Minor | High |
| E-01 | Prior work needed sapphire | 1 | Contradicted | Minor | High |
| E-02 | Amorphous YPt comparison | 1 | Supported | none | Medium |
| E-03 | Momentum-resolved states in disordered materials | 1 | Partially Supported | Minor | High |
| E-04 | Local order citation | 1 | Unsupported | Minor | High |
| E-05 | Earlier large angles at 300-600 °C | 1 | Supported | none | High |
| E-06 | BEOL-compatible route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shirokura et al., Efficient spin current source using a half-Heusler alloy topological semimetal with Back-End-of-Line compatibility, Sci. Rep. 12, 2426 (2022) | full_text | confirmed |
| C-002 | Shirokura, Hai, Giant spin Hall effect in half-Heusler alloy topological semimetal YPtBi grown at low temperature, AIP Adv. 12, 125116 (2022) | full_text | confirmed |
| C-003 | Kagami et al., Realization of perpendicular magnetic anisotropy and high spin Hall angle in topological semimetal YPtBi/Ta/CoFeB junctions, Jpn. J. Appl. Phys. 64, 12SP07 (2025) | full_text | confirmed |
| C-004 | Shirokura, Khang, Hai, High-efficient spin orbit torque generated by topological semimetal YPtBi deposited on oxidized Si substrates, Appl. Phys. Lett. 124, 052402 (2024) | abstract | confirmed |
| C-005 | Liu et al., Observation of unusual topological surface states in half-Heusler compounds LnPtBi (Ln=Lu, Y), Nat. Commun. 7, 12924 (2016) | full_text | confirmed |
| C-006 | Ciocys et al., Establishing coherent momentum-space electronic states in locally ordered materials, Nat. Commun. 15, 8141 (2024) | full_text | confirmed |
| C-007 | Hayashi et al., Quantitative characterization of the spin-orbit torque using harmonic Hall voltage measurements, Phys. Rev. B 89, 144425 (2014) | full_text | confirmed |
| C-008 | Uchida et al., Combinatorial investigation of spin-orbit materials using spin Peltier effect, Sci. Rep. 8, 16067 (2018) | full_text | confirmed |
| C-009 | Obstbaum et al., Tuning Spin Hall Angles by Alloying, Phys. Rev. Lett. 117, 167204 (2016) | abstract | confirmed |
| C-010 | Shirokura, Fujiwara, Hai, Spin Hall effect in amorphous YPt alloy, Appl. Phys. Express 14, 043002 (2021) | abstract | confirmed |
| C-011 | Avci et al., Interplay of spin-orbit torque and thermoelectric effects in ferromagnet/normal-metal bilayers, Phys. Rev. B 90, 224427 (2014) | full_text | confirmed |
| C-012 | Roschewsky et al., Spin-orbit torque and Nernst effect in Bi-Sb/Co heterostructures, Phys. Rev. B 99, 195103 (2019) | full_text | confirmed |
| C-013 | Ciocys et al., Author Correction: Establishing coherent momentum-space electronic states in locally ordered materials, Nat. Commun. 15, 9675 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data, fit curves or supplementary material exist to check; values were read from figures.
- The size estimate in B-02 assumes the current density of Fig. 1d applies to the Fig. 4 films, an in-plane macrospin response, and Hk near the Fig. 5c values. It is not a re-fit.
- The density estimate in C-03 assumes additive bulk atomic volumes.
- Refs. 18, 22, 23 were read as abstracts only; Refs. 4, 5, 9, 17 and the two added methods papers as arXiv versions.
- Background references were checked for record only, or not read.
- XRR and EELS checklist items are reviewer judgement without a verified benchmark.
