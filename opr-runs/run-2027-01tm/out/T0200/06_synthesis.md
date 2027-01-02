# Review of "Van Hove Singularity-Driven Topological Magnetism in Twisted MoTe2"

| | |
|---|---|
| Paper | arXiv:2604.23587v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport, optical magnetometry and local magnetometry on twisted bilayer MoTe2 at 4.2°, 4.5° and 4.8°. The measurements establish a twist-angle evolution away from the quantum anomalous Hall state, a spontaneous anomalous Hall hot spot near ν ≈ -1 at 4.8°, and a field-induced C = -1 state. The proposed topological Hall effect from a noncoplanar spin texture is not established. The main reason is that the decomposition assumes the anomalous Hall resistance follows the magnetization alone, while the longitudinal resistance changes about fivefold over the same fields; that change accounts for most of the fall of the Hall signal above its peak. The excess at low field is compared with magnetization measured at a different temperature. The intervalley-coherent antiferromagnetic and canted states are plausible candidates taken from theory, not identified by the data.

**In plain language.** The authors stacked two atom-thin crystals with a small twist and measured how electricity and light respond. They clearly see magnetism that switches on at a particular electron density, and an insulating state in a strong magnet. They also argue that the electrons' magnetic moments form a twisted three-dimensional pattern. The evidence for that pattern has a simpler possible explanation that was not ruled out.

## 2. What the paper establishes

- The evolution with twist angle: integer quantum anomalous Hall state at 4.2° (A-02, A-03), its loss near D = 0 and field-assisted return at 4.5° (A-04, A-05, A-06), fractional-filling insulators at 4.8° (A-08), on a calculated band picture (A-01).
- At 4.8°, a fishtail pattern in Rxx (B-01), consistent with reconstruction near a van Hove line (B-03), and a spontaneous, hysteretic Hall hot spot (B-04, B-05) seen in both transport and RMCD (C-01, C-04), with RMCD growing along an arc in small fields (C-02).
- A field-driven step and high-Rxy state (D-01, D-02) that becomes a |C| = 1 Chern state with the expected Středa slope (D-03).
- The raw shapes of the field traces (E-01, E-02).

Done well: three twist angles measured with the same protocol; contact conductances shown; hysteresis checked by two independent probes; Landau fans to 13 T.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological Hall component and spin chirality are not shown (E-05, E-07, E-03, E-06)

Rxy is split into a part proportional to RMCD and a remainder called topological. At ν = -0.93, from 0.1 to 1 T, digitized Fig. 4A–C give Rxy 2.56 → 0.99 kΩ, RMCD 6.9 → 14.4 % and Rxx 14.6 → 3.1 kΩ. An anomalous Hall resistance normally depends on ρxx as well as magnetization [C-010]. Rxy/M falls by 5.4 times, Rxy/(M·Rxx) by only 1.15 (1.75 after removing a linear Hall term); an ordinary law Rxy ∝ M·Rxx^1.1 connects the two fields (about 1.4 after removing a linear Hall term). At ν = -0.95, M·Rxx follows Rxy to within about 16 % from 100 to 900 mT. Below 100 mT this scaling does not account for the signal: the remainder contains most of the zero-field jump, where Rxx is nearly flat and RMCD (1.6 K or above, against below 0.1 K for transport) is small. That excess may be real, but these data do not isolate it. The works cited to exclude ordinary origins warn that humps of this kind arise from inhomogeneous or two-component anomalous Hall effect [C-001 to C-004]. No spin texture or net chirality is measured or calculated; on geometry alone, a uniformly canted 120° state has opposite chirality on up and down triangles.

![Measured Hall resistance against magnetization times longitudinal resistance](figures/hall_scaling.png)

*Left: measured Rxy with M·Rxx and M·Rxx², matched at 100 mT. Middle: Rxy/M against Rxy/(M·Rxx). Right: σxy relative to 100 mT for three geometry factors. Redrawn by the reviewer from values digitized from Fig. 4A–C of Park et al., arXiv:2604.23587v1 (reading error about ±0.1 kΩ, ±0.3 kΩ, ±0.5 %). The RMCD is used as M although its temperature differs from that of transport.*

What would resolve it: a residual that survives a fit with ρxx dependence, using magnetization and transport at one temperature, with minor loops and a temperature series.

### 3.2 Major

#### I-2: The magnetic orders are inferred rather than identified (C-07, C-09)

At ν = -1 the data show no zero-field moment and a field-driven transition. The plotted Curie-Weiss temperature there is -0.1 ± 0.15 K, consistent with zero; it is clearly negative from about ν = -1.01 to -1.06 (a Minor caveat, C-05). No probe is sensitive to intervalley coherence, 120° order or canting. Theory for related models predicts such states [C-005, C-006], which makes them candidates.

#### I-3: "Not magnetization alone" rests on comparing a resistance with a magnetization (C-03)

Rxy is confined to the region where Rxx is about ten times larger than along much of the RMCD arc, so equal Hall conductivity would give a far smaller Rxy outside. The two measurements are also at different temperatures. σxy maps would decide.

#### I-4: The Hartree-Fock comparison does not match the experiment (E-11, E-10)

The calculated σxy peaks at a Zeeman energy of 4–5 meV (of order 5–20 T for g between 4 and 16), vanishes at zero field, and is computed at D/ε0 = 300 mV/nm; the measured hot spot is spontaneous and its hump lies at 0.1–0.3 T at 194 mV/nm. The qualitative match holds only in the ±100 mT window of Fig. 4F: over 0.1–1 T, σxy from Fig. 4A,B rises 5–8 times. The model's fully polarized state has C = 0, but a C = -1 state is observed at 194 and 324 mV/nm; the paper assigns it to a competing solution (p.6) whose energy is not shown (E-08, Minor).

#### I-5: The magnetization maps are not homogeneous (E-04)

Fig. S16B–F shows several-fold variation in M across the imaged device. This leaves inhomogeneity open as a source of the Hall hump. An overlay of the channel outline would show how much of the pattern is geometry.

#### I-6: The headline framing goes beyond the results (F-01, F-02)

The link to the van Hove singularity is a resemblance in the D–ν plane to a line calculated at a different angle. The field-induced Chern transition is shown; a route to chiral magnetism is not.

## 4. Minor and cosmetic points

- A-07: the "isolated, weakly mixed band" explanation is not shown; the supplement says mixing matters at finite D.
- B-02: uniqueness of the lower branch is not established.
- C-05: Curie-Weiss temperature at ν = -1.00 is consistent with zero; no fit-window test.
- C-06: TCW changes sign at ν ≈ -0.99, hysteresis starts near -0.95.
- C-08: no criterion for the 3 K scale.
- D-04: "fully" valley polarized is not measured. D-05: no sign of first order.
- E-08: the C = 0 result and the competing C = -1 solution are not plotted.
- E-09: the plotted Hartree-Fock solution has no zero-field valley polarization.
- Wording: "Rxx vanishes above ~9 T" (data end at 9 T); Fig. 4B,C insets label both ticks "-20"; RTH maximum is -0.94 in the text and -0.93 in the caption; Fig. 4I begins at -0.95.

## 6. References

[27] supports its use as theory. [26] supports the IVC-AFM prediction for WSe2 only. [52]–[54] do not support excluding ordinary origins; they describe such origins. [55] supports that the cases can be told apart, by tests not done here. [9], [62], [63] support their use. Other references were checked at record level only; [2] and [25] were not checked.

## 7. Methods

Transport and contacts are sound (one device per angle). Hysteresis and TC analysis are sound. The Hall decomposition lacks ρxx dependence and a stated fit. The Curie-Weiss fit lacks a window test. The nanoSQUID maps need an outline. Model parameters are not matched to the data. Only plotted data are available.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. Refit Rxy with a(M)ρxx + b(M)ρxx², same-temperature M, and show the residual with uncertainty for all fillings.
2. Minor loops and a temperature series of the residual.
3. A calculated net chirality for the Hartree-Fock state at the experimental ν and D, with field in tesla.
4. A probe of in-plane or intervalley order near ν = -1.
5. σxy(ν, D) maps at 20 and 100 mT; Curie-Weiss window test; outlined M maps; a second 4.8° device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: spontaneous AHE hot spot near ν ≈ -1 | established |
| C-03: regime not governed by magnetization alone | established in part |
| C-07: IVC-AFM correlated state | established in part |
| C-09: canted phase on doping | established in part |
| E-05: topological Hall component | not established |
| E-07: noncoplanar texture and emergent gauge field | not established |
| D-03: C = -1 Chern insulator | established |
| F-01: vHS-driven topological magnetism | established in part |
| F-02: route to chiral magnetism and topological transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | vHS in the first valence band, moved by D | 1 | Supported | none | High |
| A-02 | Integer QAH state at 4.2° | 1 | Supported | none | High |
| A-03 | Insulating regime at large D | 1 | Supported | none | Medium |
| A-04 | No QAH or ferromagnetism at 4.5° near D = 0 | 2 | Supported | none | High |
| A-05 | 4.5° AHE of about 8 kΩ at intermediate D | 2 | Supported | none | High |
| A-06 | Field evolution to C = -1 at 4.5° | 2 | Supported | none | High |
| A-07 | Why tMoTe2 shows clearer Chern signatures than tWSe2 | 2 | Partially Supported | Minor | Medium |
| A-08 | Fractional-filling insulators | 1 | Supported | none | Medium |
| B-01 | Fishtail pattern in Rxx | 1 | Supported | none | Medium |
| B-02 | Lower branch unique to tMoTe2 | 2 | Partially Supported | Minor | Medium |
| B-03 | Rxx maxima as vHS reconstruction | 2 | Supported | none | Medium |
| B-04 | AHE centre and extent | 1 | Supported | none | High |
| B-05 | Spontaneous anomalous Hall hot spot at 4.8° | 2 | Supported | none | High |
| C-01 | Zero-field RMCD tracks the AHE hot spot | 1 | Supported | none | High |
| C-02 | Field-induced RMCD along the vHS arc | 2 | Supported | none | Medium |
| C-03 | Regime not governed by magnetization alone | 2 | Partially Supported | Major | Medium |
| C-04 | Hysteresis window and TC | 2 | Supported | none | High |
| C-05 | Negative Curie-Weiss temperature near ν = -1 | 2 | Partially Supported | Minor | High |
| C-06 | Positive TCW coincides with onset of hysteresis | 1 | Contradicted | Minor | High |
| C-07 | Correlated intervalley-coherent antiferromagnetic state | 3 | Partially Supported | Major | Medium |
| C-08 | 3 K onset consistent with antiferromagnetic ordering | 2 | Partially Supported | Minor | High |
| C-09 | Doping gives a canted phase | 3 | Partially Supported | Major | Medium |
| D-01 | AHE at -0.93, suppressed toward ν = -1 | 1 | Supported | none | High |
| D-02 | Field threshold to a high-Rxy state | 2 | Supported | none | High |
| D-03 | C = -1 Chern insulator at high field | 2 | Supported | none | Medium |
| D-04 | Fully valley-polarized final state | 2 | Partially Supported | Minor | Medium |
| D-05 | First-order transition | 2 | Unsupported | Minor | High |
| E-01 | RMCD near ν = -1 rises from zero and saturates | 1 | Supported | none | High |
| E-02 | Finite-field peak in Rxy | 1 | Supported | none | High |
| E-03 | The peak rules out a simple ferromagnetic origin | 2 | Unsupported | Major | High |
| E-04 | Homogeneous magnetization from nanoSQUID | 2 | Contradicted | Major | Medium |
| E-05 | Topological Hall component | 3 | Unsupported | Critical | High |
| E-06 | RTH(ν) peaks with the AHE hot spot | 2 | Unsupported | Major | Medium |
| E-07 | Noncoplanar texture, scalar chirality, emergent gauge field | 3 | Unsupported | Critical | High |
| E-08 | Fully polarized state is a C = 0 insulator | 2 | Partially Supported | Minor | Medium |
| E-09 | Residual valley polarization explains remanent RMCD | 2 | Unsupported | Minor | Medium |
| E-10 | Hot spot is an intermediate-field canted state | 2 | Unsupported | Major | High |
| E-11 | Experimental σxy agrees with Hartree-Fock | 2 | Unsupported | Major | High |
| F-01 | Magnetism driven by vHS, correlations and valley topology | 2 | Partially Supported | Major | Medium |
| F-02 | A route to chiral magnetism and topological transitions | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kimbell et al. 2022 | full_text | confirmed |
| C-002 | Gerber 2018 (arXiv:1812.07433) | full_text | confirmed |
| C-003 | Sabri et al. 2025 (arXiv:2411.07369) | full_text | confirmed |
| C-004 | Tai et al. 2022 (arXiv:2103.09878) | full_text | confirmed |
| C-005 | Muñoz-Segovia et al. 2025 (arXiv:2503.11763) | full_text | confirmed |
| C-006 | Wang et al. (arXiv:2306.02501) | full_text | confirmed |
| C-007 | Guo et al. (arXiv:2512.06265) | full_text | confirmed |
| C-008 | Sun et al. (arXiv:2603.16412) | full_text | confirmed |
| C-009 | Wu et al. (arXiv:2603.16374) | full_text | confirmed |
| C-010 | Nagaosa et al. 2010 (arXiv:0904.4154) | full_text | confirmed |

The benchmark sources printed on the core checklist cards organize the review; no verdict rests on them and they were not opened.

## Appendix C: Limits of this review

- Numbers marked as digitized or read come from figures; no raw data are available.
- Sources read on arXiv were not compared with their published versions. "Full text" means the text was obtained and the relevant passages read.
- References [6], [15], [44], [45] and others outside the reading list were not opened; [2] and [25] were not record-checked; supplementary references [64]–[77] were not checked by script.
- The Hartree-Fock and DFT calculations were not reproduced. The g-factor used for field estimates is an assumed range.
- The listing abstract was compared through a paraphrase.
