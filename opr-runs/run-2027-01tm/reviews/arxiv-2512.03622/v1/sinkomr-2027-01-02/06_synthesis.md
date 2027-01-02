# Review of "From fractional Chern insulators to topological electronic crystals in moiré MoTe2: quantum geometry tuning via remote layer"

| | |
|---|---|
| Paper | arXiv:2512.03622v1 |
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

The paper reports that adding a MoTe2 layer to a 3.7° twisted bilayer (region "A-AB") replaces the composite-Fermi-liquid and fractional anomalous Hall states of the plain bilayer with topological electronic crystals at hole fillings 1/2, 2/3 and about 0.53, and that the cause is a change in quantum geometry. The added layer clearly changes the behaviour, and the state near 0.53 has a good integer quantum anomalous Hall signature. At 1/2 and 2/3 the Hall resistance reaches h/e², but the longitudinal resistance stays large and no plateau in the line cuts or temperature-activated gap is shown. The most serious problem is the mechanism: nothing measured probes quantum geometry, and in the model the measure of non-ideal geometry changes by only about 0.4% between the liquid and crystal cases.

**In plain language.** The team stacked very thin crystal sheets and found that an extra sheet changes how the electrons behave. Some of the new behaviour is convincing. The claim that electrons have frozen into a crystal at two particular densities is not yet shown, and neither is the explanation offered for why it happens.

## 2. What the paper establishes

- A device with bilayer and trilayer regions from one flake, with a density calibration that recomputes (A-01, A-02).
- A layer-occupation phase diagram supported by transport and optics together, and the placement of the new features in the first moiré band before holes enter the B layer (B-05, B-08, E-05).
- A magnetic response that differs between the two regions (B-02, B-03), with a band alignment consistent with DFT (B-04).
- The ν = 1 quantum anomalous Hall state (C-01) and Hall resistance of ±h/e² with hysteresis at nearly zero field at ν = 1 and, at one field setting, 1/2 (C-04).
- An integer quantum anomalous Hall state near ν ≈ 0.53 with vanishing longitudinal resistance, hysteresis and a temperature series (C-05), with a strongly anomalous field dependence that the paper reports openly (C-09).
- A half-filled liquid without the added-layer potential in the model, as in earlier work (D-01, E-09), and with it a fourfold C = 1 manifold consistent with a crystal, on one cluster and one parameter set (D-02).

## 3. Main problems

### 3.1 Critical

#### I-1: Quantum geometry is not shown to drive the change (E-02, D-03, D-05, E-08)

The experiment compares stacks with and without an extra layer. That changes band dispersion, screening, layer symmetry and disorder together, and no measurement is sensitive to Berry curvature or quantum metric. The argument therefore rests on the model. In ED Fig. 8f the integrated trace deficit is about 3.447 at V_B = 1 meV and extrapolates to about 3.433 at V_B = 0, the two cases the exact diagonalization compares: a change of about 0.4%. The same potential also changes the dispersion, which is not reported or held fixed. The value 1 meV appears only in captions, with no derivation or phase; an independent DFT-fitted model of this stack gives A-layer potentials of 18.0 and 9.2 meV [C-005], a different parametrization that cannot be compared one to one but suggests the asymmetry should be fitted. Theory of the plain bilayer finds a liquid-to-crystal transition near 4° with twist angle alone [C-003], so the model at 3.7° may sit near a level crossing that a small change of any kind can cross (an inference of this review). The authors word the mechanism as a proposal in one place (p.7), but the title, abstract and closing paragraph state it as experimentally evidenced. What stands is that the added layer changes the states (E-01); geometry as the cause remains a hypothesis. Resolution: diagonalize with the V_B = 0 dispersion and V_B = 1 meV form factors and the converse, with V_B fitted to DFT.

### 3.2 Major

#### I-2: Gapped crystal states at ν = 1/2 and 2/3 are not demonstrated (C-02, C-03, E-01, E-06)

At ν = 1/2 the zero-field sweep (Fig. 3g) shows Rxy = ±h/e² while Rxx is 0.82-1.05 h/e², about 21-27 kΩ. With the probe geometry the paper gives (L = 2.2 µm, W = 1.2 µm), this is roughly σxy ≈ 0.8 e²/h and σxx ≈ 0.4 e²/h, which is not the response of a gapped state.

![Fig. 3g, middle panel](figures/fig3g_half.png)

*Rxy (red) reaches ±h/e² while Rxx (blue, right axis) stays near h/e². From Fig. 3g of Liu et al., arXiv:2512.03622v1, CC BY 4.0; cropped.*

In the line cuts, ν = 2/3 (1 T) shows Rxy touching h/e² at a rounded maximum with Rxx ≈ 9 kΩ, and ν = 1/2 (1 T) shows Rxy ≈ 1.06 h/e² on a steep slope at the Rxx minimum of ≈4.7 kΩ. At 0.1 T and −5.7 mV/nm (Fig. 3e) there is no Rxx minimum at 1/2.

![Fig. 3c,d](figures/fig3cd.png)

*Compare the flat plateaus at ν = 1 with the shapes at 2/3 (c) and 1/2 (d). From Fig. 3c,d of Liu et al., arXiv:2512.03622v1, CC BY 4.0; cropped.*

The authors could reply that Rxy holds at ±h/e² across the field sweep with hysteresis, that the 2/3 feature follows the C = 1 line (Fig. 4a), and that the first fractional state at −2/3 in plain tMoTe2 also had Rxx near 20 kΩ [C-002]. That work showed a plateau in filling and a temperature series; these are what is missing here. No temperature dependence is shown at either filling, and no probe of charge order. The contrast with the plain bilayer, where 1/2 is compressible with Rxy near 2h/e² [C-001], is real, so a narrower statement stands: the added layer produces integer-Chern tendencies at these fillings. The switch claim (E-01) and the "first TEC in a TMD moiré system" claim (E-06) depend on more than that. The A-A control on the same chip was measured only optically. Resolution: temperature dependence at 1/2 and 2/3 showing activated Rxx and a plateau, a second contact pair, and A-A transport on this device.

## 4. Minor and cosmetic points

- The abstract counts the 0.53 state among the crystal (TEC) states, while the Discussion says it is distinct from them and that such states occur only at commensurate fillings. The label should follow the Discussion (E-03, judged Contradicted).
- The calculation does not test charge order: no structure factor or pair correlation, one 28-site cluster, one V_B. Its momenta match the 2×2 crystal of comparable work [C-003], so "consistent with a TEC" stands (D-02).
- The electrostatic estimate of the dipole moment does not follow from its inputs: (3.7/9)×0.7 nm = 0.29 e·nm, not 0.17 (A-04).
- The "highest mobility" statement has no comparison (A-03).
- The A-A PL data do not separate C = 2/3 from other values (B-01).
- The 100 Ω residual cannot be read from Fig. 3g, and symmetrized Rxx dips to about −1.5 kΩ near ±0.03 T (C-06).
- The 0.53 and 1/2 states are separated at 1 T with only a small Hall dip, not at 0.1 T (C-07).
- Lines labelled |C| = 1 are about 11% shallower than the stated density implies (C-08).
- Curvature redistribution and metric variance are asserted, not shown (D-04).
- Stripe order is speculative (E-07).
- The anomalous dispersion at 0.53 might involve bias of the Rxx-minimum slope by a neighbouring peak, as argued for similar states [C-006] (C-09, which is judged Supported).
- The field axis of ED Fig. 4b is labelled "B (T)" with a range of ±300; it is presumably mT.
- Reference [4] does not report the composite Fermi liquid it is partly cited for (E-09).
- There is no data or code availability statement.

## 6. References

Refs [3] and [50] support their use. Refs [4], [18] and [36] support theirs in part: [4] does not report a CFL; [18] tunes twist angle and does not isolate geometry; [36] supports the band alignment and also finds a Γ-valley band close to the top K band. Ref [23] was not opened and no verdict rests on it.

## 7. Methods

Density calibration, the layer phase diagram and the ν = 1 state are sound. Gaps: no temperature series or second contact set at 1/2 and 2/3; no fitted Streda slopes; no same-chip transport control; one device; ED without charge-order diagnostics or derived V_B; no data statement.

## 8. What would settle the open questions

1. Rxx(T) and Rxy(T) at ν = 1/2 and 2/3, with plateau and activation, on two contact sets. (Needed for I-2.)
2. ED separating dispersion from wavefunction effects, with DFT-fitted V_B. (Needed for I-1.)
3. A-A transport on the same chip. (I-2)
4. S(q) of the ED manifold on two cluster sizes. (D-02)
5. Fitted Streda slopes; a second device.

Items 1 and 2 are the smallest set; item 2 alone addresses the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: switch from CFL/FQAH to TEC | established in part |
| E-02: quantum geometry drives it | not established |
| C-02: gapped integer state at 1/2 | established in part |
| C-03: gapped integer state at 2/3 | established in part |
| C-05: integer QAH near 0.53 | established |
| B-08: features in the first moiré band | established |
| D-02: ED gives a C = 1 TEC-like state | established |
| D-03: V_B degrades band geometry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two regions, one twist angle | 1 | Supported | none | High |
| A-02 | Twist angle calibration | 1 | Supported | none | High |
| A-03 | Record mobility | 2 | Unsupported | Minor | Medium |
| A-04 | Dipole moment estimate agrees with optics | 1 | Contradicted | Minor | High |
| B-01 | A-A region reproduces known FM and FCI behaviour | 2 | Partially Supported | Minor | Medium |
| B-02 | A-AB magnetic response differs | 1 | Supported | none | Medium |
| B-03 | Contrast reflects the B layer | 2 | Supported | none | Medium |
| B-04 | B band is remote | 2 | Supported | none | Medium |
| B-05 | Layer-transfer phase diagram | 1 | Supported | none | Medium |
| B-06 | Charge-transfer gaps | 2 | Supported | none | Medium |
| B-07 | Heavier first moiré band | 1 | Supported | none | Medium |
| B-08 | States lie in the first moiré band | 2 | Supported | none | Medium |
| C-01 | QAH at filling 1 | 1 | Supported | none | High |
| C-02 | Gapped integer state at filling 1/2 | 3 | Partially Supported | Major | High |
| C-03 | Gapped integer state at filling 2/3 | 3 | Partially Supported | Major | High |
| C-04 | Quantized Rxy near zero field at 1 and 1/2 | 2 | Supported | none | Medium |
| C-05 | Integer QAH near 0.53 | 3 | Supported | none | High |
| C-06 | Quality of quantization at 0.53 | 2 | Partially Supported | Minor | Medium |
| C-07 | 0.53 and 1/2 are separate states | 2 | Partially Supported | Minor | High |
| C-08 | Streda dispersion gives C = 1 | 2 | Partially Supported | Minor | Medium |
| C-09 | Anomalous dispersion of 0.53 | 3 | Supported | none | Medium |
| D-01 | CFL-like manifold without B-layer potential | 1 | Supported | none | Medium |
| D-02 | B-layer potential gives C = 1 TEC-like ground state | 2 | Supported | none | Medium |
| D-03 | V_B degrades the trace condition | 2 | Partially Supported | Major | High |
| D-04 | Berry curvature and metric variance | 2 | Unsupported | Minor | High |
| D-05 | Origin and size of the remote-layer potential | 2 | Partially Supported | Major | Medium |
| E-01 | Switch from CFL/FQAH to TEC | 3 | Partially Supported | Major | High |
| E-02 | Quantum geometry drives the switch | 3 | Unsupported | Critical | High |
| E-03 | The 0.53 state is a TEC | 3 | Contradicted | Minor | High |
| E-04 | 0.53 may be a reentrant IQAH state | 2 | Supported | none | Medium |
| E-05 | B layer acts without charge transfer | 2 | Supported | none | Medium |
| E-06 | First TEC in a TMD moiré system | 3 | Unsupported | Major | Medium |
| E-07 | Possible stripe order at 1/2 | 3 | Unsupported | Minor | Medium |
| E-08 | Remote layer as a geometry tuning knob | 2 | Partially Supported | Major | High |
| E-09 | Half filling is a CFL in A-A tMoTe2 | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., Nature 2023 (arXiv:2308.02657) | full_text | confirmed |
| C-002 | Xu et al., Phys. Rev. X 2023 (arXiv:2308.06177) | full_text | confirmed |
| C-003 | Sheng et al., Phys. Rev. Lett. 2024 (arXiv:2402.17832) | full_text | confirmed |
| C-004 | Xu et al., arXiv:2504.06972 | full_text | confirmed |
| C-005 | Qi et al., arXiv:2510.12127 | full_text | confirmed |
| C-006 | Huang et al., arXiv:2506.10965 | full_text | confirmed |
| C-007 | Laturia et al., Author Correction, npj 2D Mater. Appl. 2020 (notice on ref [62]) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of refs [3], [4] and [18] were not opened; arXiv versions were read. Sources were read in the passages relevant to the claims, found by search, not from start to end.
- Ref [23] and most background references were not opened or checked.
- Values from figures were read from rendered crops; uncertainties are reading estimates.
- Raw data and code are not available.
- A correction to ref [62], the source of the dielectric constants, updates its table values. The A-04 finding uses the paper's own stated inputs and does not depend on it.
- The literature search for earlier crystal states in TMD moiré systems was not exhaustive.
