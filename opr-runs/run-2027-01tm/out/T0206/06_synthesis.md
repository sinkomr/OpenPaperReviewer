# Review of "Proximity Magnetism in Mn(Bi,Sb)2Te4–(Bi,Sb)2Te3/MnTe Natural Heterostructures"

| | |
|---|---|
| Paper | arXiv:2604.18935, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that MnBi2Te4-type septuple layers form in (Bi,Sb)2Te3 grown on MnTe, that they mediate an interfacial magnetism ordering above 200 K, and that this allows field-free spin-orbit torque switching at 3e5 A cm^-2. The measurements show a layered film, two-step hysteretic Hall loops at low temperature, hysteresis up to at least 100 K, and current-driven two-state resistance loops up to 200 K. The explanatory claims are not established. The most important reason is that the paper's own panels are not reconciled where the headline rests on them: at 200 K the field-swept Hall signal has no remanence and spans about 2.6 Ω within ±2 T, yet the current loop has two zero-current states 3.45 Ω apart. In addition, the neutron profile shows no moment in most of the region labelled MBAT–BAT, its MnTe layer has a nuclear scattering density far from that of MnTe, the layers labelled septuple in the microscope image have quintuple-layer spacing, and the ferromagnetic Cr2Te3 buffer is not considered as a source of the Hall signal.

**In plain language.** The authors grew a thin stack of magnetic and semiconducting layers and saw that electric current pulses can flip its electrical reading back and forth. That effect is shown. What causes it, and whether it is magnetic at the temperatures claimed, is not shown. Several simple control samples could decide it.

## 2. What the paper establishes

- A van der Waals layered telluride grows on MnTe, as Fig. 1a shows (no claim on septuple layers).
- Butterfly magnetoresistance and hysteretic Hall loops, with two steps at 2 and 10 K and hysteresis up to 100 K (C-05). The data are shown with fits.
- The R(T) form fits from about 10 to 275 K (C-03, in part), and an HLN-type form describes the magnetoresistance background (C-06, in part).
- Reproducible-looking current-driven resistance loops at 2–200 K near 3e5 A cm^-2 for an assumed 10 nm channel (E-02, in part). Pulses with 1 % duty cycle and a 10 µA read current are sound choices.
- PNR finds a net in-plane moment in the buffer and in the layer modelled as MnTe; the substrate and buffer nuclear densities agree with tabulated values.
- The model produces interface moments at some band alignments (D-01, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: The switching is not shown to be magnetic spin-orbit torque switching (E-01, E-05, F-03, E-07, E-06)

At 200 K the current loop's two states differ by 3.45 ± 0.15 Ω (Fig. 4), while the field loop has no remanence (0.2 Ω in Fig. 2e) and spans 2.6 ± 0.3 Ω between −2 and +2 T (Fig. 2b). A moment pinned too hard for ±2 T to reverse, yet switchable by current, would reconcile the two; none is shown. The switching current is nearly the same from 2 to 200 K although the coercivity it should overcome falls from 0.72 T to zero. The loops are said to be unaffected by 16 T in plane (Fig. S9, not available). The Hall loops show no exchange bias that would supply the symmetry breaking. No control device, pulse sequence or same-device field loop is given. Possible non-magnetic contributions are known for current-pulse experiments [C-008], and the conventional check is agreement with the field loop [C-006]. Nothing switches at 250 K, so "near room temperature" and persistence to the MnTe transition are not shown. The narrower result, field-free two-state switching up to 200 K, stands, which is why the conclusion on non-volatile switching (F-03) is Major rather than Critical. Figs. 2 and 4 might come from different devices; the paper does not say, and that would itself need stating.

#### I-2: The interfacial ordering temperature above 200 K is not shown, and the buffer is not excluded (C-11, C-07)

There is no hysteresis at 200 K, coercivity is already zero at 150 K, and no transition temperature is extracted. Fig. 2e reports 5.5 Ω of remanent signal at 150 K where Fig. 2d gives zero coercivity. The stack contains a Cr2Te3 buffer. Cr2Te3 films are perpendicular-anisotropy ferromagnets with a Curie temperature near 180 K and their own anomalous Hall effect [C-003], close to the behaviour assigned to the BAT/MnTe interface. The buffer here is thinner than the films of that study, so this is an untested alternative, not a demonstrated source.

#### I-3: The PNR profile does not show magnetism in the septuple-layer stack (B-02, B-01, B-03)

In Fig. 1b the magnetic density is zero over most of the MBAT–BAT region at all temperatures and only tails in from the MnTe boundary, as a rough interface would. The plotted nuclear density of the MnTe layer, about 2.15e-4 nm^-2, is 5.6 times the value from MnTe's composition (0.39e-4 nm^-2) [C-004]. This puts the layer model or assignment in doubt; the "uniform" profile is not a sign of quality. The net moment in that layer is several to many times what bulk-like MnTe carries [C-002] and falls about threefold from 2 to 200 K, as the buffer's does. Reflectivity data, model and uncertainties are not shown.

#### I-4: Septuple layers and their role are not established (A-01, C-12, A-03)

The gap lines under the "SL" labels in Fig. 1a are spaced about 1.0 nm (scale checked against the MnTe fringes); a septuple layer is 1.36 nm [C-005]. The labels also sit in the upper half of the stack, not at the MnTe interface. No measurement compares films with and without septuple layers, so nothing shows that they mediate anything.

![Enlarged region of Fig. 1a with layer spacings marked](figures/fig1a_layer_spacing.png)

*Yellow ticks mark the bright gap lines; the yellow bar is 1.02 nm (quintuple layer) and the cyan bar 1.37 nm (septuple layer). From Fig. 1a of Vail et al., arXiv:2604.18935v1; cropped, enlarged, ticks and bars added.*

#### I-5: Topological order and antiferromagnetic coupling are not measured (F-01, F-02)

The film has a hole density of 2.3e20 cm^-3 and the paper itself says surface states are unlikely to matter much. No measurement probes band topology or the sign of the coupling between layers.

### 3.2 Major

#### I-6: Evidence only in supplementary material (A-02, E-03)

Mn diffusion and in-plane-field independence rest on Figs. S1 and S9, which were not available.

#### I-7: The simulations do not support the temperature or robustness statements (D-02, D-03, D-04)

The calculation is a ground-state one with no switching; no surface gap is shown; and the block labelled paramagnetic carries a uniform moment of about −0.15.

#### I-8: No independent exchange-bias evidence (E-04)

The bias is inferred from field immunity alone.

## 4. Minor and cosmetic points

- B-05, B-06: overlapping R+ and R− also follow from no net moment, and Fig. S3 was not available; perpendicular anisotropy is separately indicated by the Hall loops (Fig. 2b).
- D-01: interface moments change sign and size with band alignment, a dependence the paper states (p.4).
- B-04: Methods say PNR measures the out-of-plane component, and also that it senses only the in-plane one.
- B-07, C-14: reproducibility figures not available.
- C-01: the kink's assignment to MnTe ordering is untested.
- C-02: the low-temperature upturn is not separated from localization or interaction effects.
- C-03: the fit leaves the data below about 10 K, and has no Bloch–Grüneisen term.
- C-04: Hall data behind the carrier density not shown.
- C-06: device conductance used in place of sheet conductance; "localization" in the text, "antilocalization" in the caption.
- C-08: Eq. (3) lacks a thickness; the fitted amplitude is not a saturation magnetization.
- C-09: "critical exponent" for a coercive field.
- C-10: one-point χ peaks follow from the fit when coercivity vanishes.
- C-13: the text of ref. [20] does not state the 240 K limit.
- E-02: current density rests on an assumed thickness.
- E-06: the spin Hall origin has no torque measurement.
- Fig. 1b: the right axis applies to the unscaled SLD; the ×10 curves read against it overstate M tenfold.
- Reference [27] is incomplete in the list.

## 6. References

Ref. [37] and [39] support the comparison of current densities. Ref. [20] supports AHE in BAT/MnTe but not, in its main text, the 240 K figure. Ref. [38] could not be read. Most other references were not checked.

## 7. Methods

Suitable and complementary techniques are used, and the Hall and switching data are shown with their noise. Gaps: no composition map in the main text; no PNR data or uncertainties; no layer controls; no sample table; thickness disagreement between STEM and PNR; data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 4.

1. Field loop, repeated pulses and current switching on one device at 100 and 200 K, with in-plane-field reversal.
2. The same measurements on matched films without Cr2Te3, and without septuple layers or MnTe.
3. HAADF line profiles with Mn EELS/EDS.
4. PNR data with the layer table, error bands and a refit with bulk nuclear densities; test whether a moment in the MBAT–BAT layer is needed.
5. Out-of-plane and in-plane magnetometry; XMCD against temperature.
6. ARPES or surface-state transport.
7. Convergence tests and a zero-mean paramagnetic configuration in the model.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: self-organized septuple layers | not established |
| B-02: interface-driven coupling above 200 K by PNR | not established |
| C-11: interfacial TN above 200 K | not established |
| C-12: MBAT mediates the AHE | not established |
| E-01: field-free deterministic SOT switching | not established |
| F-01: magnetic and topological orders | not established |
| F-02: antiferromagnetically coupled, topological proximity | not established |
| F-03: non-volatile switching near room temperature | holds only as field-free two-state switching up to 200 K |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We find that Mn interdiffusion from MnTe when interfaced… | 2 | Unsupported | Critical | Medium |
| A-02 | It is evident that the interface between MnTe and… | 1 | Cannot Evaluate | Major | High |
| A-03 | Mn(Bi,Sb)2Te4 (MBAT) septuple layers naturally self-assemble at BAT/MnTe interface… | 2 | Unsupported | Major | Medium |
| B-01 | the depth profile of the nuclear scattering length density… | 1 | Contradicted | Major | Medium |
| B-02 | Robust magnetism has been confirmed, where it is evident… | 3 | Unsupported | Critical | High |
| B-03 | Importantly, the choice of an ultrathin ferromagnetic Cr2Te3 buffer… | 2 | Unsupported | Major | High |
| B-04 | PNR scattering is used to directly measure the OOP… | 1 | Contradicted | Minor | High |
| B-05 | PMA is detected when the spinup (R+) and spin-down… | 2 | Unsupported | Minor | High |
| B-06 | Field-dependent PNR measurements (Fig. S3) have confirmed PMA in… | 2 | Cannot Evaluate | Minor | High |
| B-07 | PNR experiments on an additional sample (Fig. S4) further… | 1 | Cannot Evaluate | Minor | High |
| C-01 | upon cooling, the longitudinal electrical resistance Rxx (T )… | 1 | Partially Supported | Minor | Medium |
| C-02 | A Kondo minimum in Rxx (T ) develops at… | 2 | Unsupported | Minor | High |
| C-03 | The magnetic and Mn d-orbital effects are well captured… | 1 | Partially Supported | Minor | High |
| C-04 | p = 2.3 × 1020 cm−3 is the carrier… | 1 | Cannot Evaluate | Minor | High |
| C-05 | the development of magnetism in the MBAT-BAT/MnTe hybrid is… | 1 | Supported | none | High |
| C-06 | the negative magnetoresistance M R ≡ [Rxx (H) −… | 1 | Partially Supported | Minor | Medium |
| C-07 | the hysteretic anomalous Hall resistance RAHE (H) is consistent… | 2 | Unsupported | Major | High |
| C-08 | Ms is the saturation magnetization, Hc is the coercive… | 1 | Contradicted | Minor | High |
| C-09 | following a 1 − (T /T ∗ )1/2 critical… | 2 | Partially Supported | Minor | High |
| C-10 | the differential susceptibility of magnetization, χ = ∂H M… | 2 | Unsupported | Minor | High |
| C-11 | with an enhanced interfacial TN exceeding 200 K, approaching… | 3 | Unsupported | Critical | High |
| C-12 | above its own Néel temperature TN ∼ 20 K,… | 3 | Unsupported | Critical | High |
| C-13 | Earlier work on BAT/MnTe bilayers has shown anomalous Hall… | 1 | Partially Supported | Minor | Medium |
| C-14 | These results are repeatable and consistent with IP magnetotransport… | 1 | Cannot Evaluate | Minor | High |
| D-01 | The simulations uncover that, under the modulation of a… | 2 | Partially Supported | Minor | Medium |
| D-02 | which is responsible for the magnetic switching at temperatures… | 3 | Unsupported | Major | High |
| D-03 | for the AF and paramagnetic (PM) cases of the… | 2 | Unsupported | Major | Medium |
| D-04 | there are nontrivial OOP magnetic moments at the IPAFM/TI… | 2 | Unsupported | Major | Medium |
| E-01 | This novel magnetic interface in turn allows a robust… | 3 | Unsupported | Critical | High |
| E-02 | manifesting a low switching current density Jc = 3… | 2 | Partially Supported | Minor | Medium |
| E-03 | the observed switching is independent of applied IP Hx… | 3 | Cannot Evaluate | Major | High |
| E-04 | suggesting strong internal AF exchange bias fields favorably facilitate… | 3 | Unsupported | Major | High |
| E-05 | SOT switching is also demonstrated well above TN for… | 3 | Unsupported | Major | Medium |
| E-06 | The origin of the SOT is most reasonably attributed… | 2 | Unsupported | Minor | High |
| E-07 | These results are consistent with an interfacial magnetic moment… | 3 | Unsupported | Major | High |
| F-01 | We further demonstrate a valuable combination of magnetic and… | 3 | Unsupported | Critical | High |
| F-02 | The antiferromagnetically coupled architecture of Mn(Bi,Sb)2Te4–(Bi,Sb)2Te3/MnTe, featuring unique magnetic… | 3 | Unsupported | Critical | High |
| F-03 | The simultaneous interaction of multiple magnetic orders in spin-orbit… | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He, Q. L. et al., Exchange-biasing topological charges by antiferromagnetism, Nature Communications 9, 2767 (2018) | full_text | confirmed |
| C-002 | Kriegner, D. et al., Magnetic anisotropy in antiferromagnetic hexagonal MnTe, Physical Review B 96, 214418 (2017) | full_text | confirmed |
| C-003 | Chi, H. et al., Strain-tunable Berry curvature in quasi-two-dimensional chromium telluride, Nature Communications 14, 3222 (2023) | full_text | confirmed |
| C-004 | periodictable Python package, version 2.1.0, neutron coherent scattering length table | full_text | confirmed |
| C-005 | Wu, J. et al., Natural van der Waals heterostructural single crystals with both magnetic and topological properties, Science Advances 5, eaax9989 (2019) | full_text | confirmed |
| C-006 | Han, J. et al., Room-temperature spin-orbit torque switching induced by a topological insulator, Physical Review Letters 119, 077702 (2017) | full_text | corrected |
| C-007 | Ye, C. et al., Nonreciprocal transport in a bilayer of MnBi2Te4 and Pt, Nano Letters 22, 1366 (2022) | full_text | confirmed |
| C-008 | Matalla-Wagner, T. et al., Resistive contribution in electrical switching experiments with antiferromagnets, arXiv (2019) | full_text | confirmed |
| C-009 | Wu, H. et al., Room-temperature spin-orbit torque from topological surface states, Physical Review Letters 123, 207205 (2019) | none | unverified |
| C-010 | Otrokov, M. M. et al., Prediction and observation of an antiferromagnetic topological insulator, Nature 576, 416 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. S1–S9 and SI section III were not supplied and are not in arXiv ancillary files.
- Values were read from the figures of one preprint; no raw data were available.
- Layer spacings were measured on the embedded raster of Fig. 1a, not on original microscope data.
- Sources marked "read as arXiv" were not compared with the published versions. Ref. [38] was not read; most of the paper's references were not checked.
- The neutron scattering lengths come from a software package; the NIST web table was blocked.
