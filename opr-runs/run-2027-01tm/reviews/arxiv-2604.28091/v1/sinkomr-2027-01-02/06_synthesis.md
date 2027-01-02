# Review of "Observation of the Magnus Nonlinear Hall effect from Chiral Weyl Monopoles"

| | |
|---|---|
| Paper | arXiv:2604.28091v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material (ref. 39) was not available.

## 1. Summary

The paper reports second-harmonic transverse voltages in focused-ion-beam CoSi crossbars and attributes them to a "Magnus" nonlinear Hall effect: skew scattering whose sign is set by the chirality of Weyl nodes. A quadratic zero-field 2ω voltage, a field-odd and roughly field-linear change of it, and a temperature dependence of the fitted coefficient with a sign change are shown. The attribution is not established. Joule heating with thermoelectric or Nernst conversion is not excluded, no longitudinal or angle-dependent signal tests the crystal symmetry, and no conductivity is calculated from the proposed mechanism. The plotted χ also does not follow from the plotted voltages with the stated formula and published CoSi resistivities, and the paper does not say which tensor component it is.

**In plain language.** Driving an alternating current through a small CoSi crystal produces a signal at twice the frequency. The paper says this comes from an unusual quantum effect linked to the topology of the material's electrons. Ordinary heating of the device could produce a similar signal, and the tests that would tell the two apart are not shown.

## 2. What the paper establishes

- A zero-field transverse 2ω voltage, quadratic in current, that is odd under swapping the voltage leads and differs between the two drive directions (B-01, B-02, B-06).
- A field-odd change of that voltage that fades near 70 K and grows roughly linearly with field up to 6 T (D-01, D-02, D-04).
- The Berry curvature dipole is forbidden by symmetry in CoSi (A-02), and the relation χ_y'x'x' = χ_xyz/√3 is correct in magnitude (recomputed; A-03 concerns only the drawing).
- A fitted coefficient that changes sign near 130-140 K in two devices (C-02, in part).
- DFT charges of +4 and -1 and the odd dependence of the two-band scattering rate on chirality are sound as far as they go (E-03, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Origin of the signal is not identified, so the mechanism does not follow (B-05, E-08, F-01)

The 2ω voltage is quadratic in current, independent of drive sign, odd under lead swap and reported as weakly frequency dependent (supplement). A thermoelectric voltage from uneven Joule heating does all of this. With a Seebeck coefficient of order 10-80 µV/K (assumed range), the observed 0.05-0.25 V/m needs gradients of about 6×10²-2.5×10⁴ K/m, only 6-250 mK over 10 µm (estimate). No thermal control, phase data or longitudinal 2ω is shown. Point group 23 predicts a longitudinal signal equal in size to the transverse one at the stated orientation; and the two transverse components, which should be equal, differ by up to about 45%. Without an identified intrinsic signal, the skew-scattering attribution and the platform claim are hypotheses [C-001, C-004].

#### I-2: The sign reversal is not shown to be two-node competition (E-05)

No χ(T) is calculated. Methods show correctly that for a given dispersion the skew term flips when the chirality is reversed, but W1 and W2 are not mirror images, no dispersion is given, and an isotropic node would give no second-order response at all [C-004]. At 50-70 K, where χ is largest and positive, thermal broadening already gives states 11 meV from E_F 27-48% of the peak weight (calculation, one node taken at E_F). CoSi has further symmetry copies of the Γ-R nodes, a -4 fermion at R and two carrier types [C-005, C-001]. Any of these, or competing scattering processes, can change a sign.

#### I-3: The field dependence does not show Weyl-node distribution (D-05)

No in-field theory links Δχ to nodes. A Nernst voltage from Joule-heating gradients is odd and linear in B, quadratic in J and larger at high mobility; CoSi has a large Nernst response [C-001]. The linear Hall angle can also rotate a longitudinal 2ω term into the transverse leads. Neither is tested.

### 3.2 Major

#### I-4: χ does not follow from the voltages (C-01, C-04, E-07)

With χ = σ³E^2ω/J² (p. 6), Fig. 2(d) at 50 K gives a2 = 5.1×10⁻¹⁸ V·m³/A². The plotted χ = 3.7×10⁻³ A/V² needs ρ ≈ 11 µΩ·m. CoSi crystals have 1-2 µΩ·m at room temperature and less below [C-001]; even 2 µΩ·m gives 0.64 A/V², about 170 times higher. If (e) plotted half the difference of the two directions (see I-5) the gap would be about 11 times at least. Either the resistivity of these devices, an axis, the component or the conversion needs to be stated. The ranking against other materials and the agreement with the skew-scattering estimate depend on this number. That estimate is within a factor of about three of the plotted value for τ/τ̃ = 0.1 [C-006], but not of the scale implied by (d).

![Fig. 2(d) and 2(e) side by side](figures/fig2de.png)

*What to look at: every curve in (d) is positive and grows with temperature, while χ in (e) changes sign near 140 K; the scale of (d) also does not give the scale of (e). From Fig. 2 of Zhang et al., arXiv:2604.28091v1; cropped.*

#### I-5: The sign reversal as displayed (C-02)

Fig. 2(d) is the only voltage data across the range and shows no sign change, and Fig. 2(e) does not say which component it plots. If it is one component, (d) must show magnitudes or sign-adjusted curves. If it is a difference of the two directions, the reversal would be a change of anisotropy: the x' curve lies above the y' curve at 50-100 K, they match at 150 K, and it lies below at 200-250 K. The figures do not decide this (at 150 K (e) is already negative). Signed data and a named component would.

#### I-6: Control and anisotropy readings (B-04, B-07)

The null in Fig. 2(b) is a corner wiring in which the symmetry-allowed longitudinal term can vanish for one orientation; it is not a longitudinal control. The x'/y' difference is attributed to the lattice, but the allowed tensor gives equal magnitudes at 15° (2% difference at 14.8°) [C-007].

#### I-7: Arguments for exclusion and interpretation (E-01, D-06)

A sign change does not rule out ordinary skew scattering where two carrier types and several scattering processes exist [C-001, C-003]. The statement that carrier polarity no longer sets the sign of a second-order response does not follow: the paper's own estimate is third order in the charge.

#### I-8: Mobility link (D-03)

Mobility is not measured on the devices; it is taken from other crystals [C-001]. What is shown is growth on cooling.

## 4. Minor and cosmetic points

- E-03: the two-node picture omits symmetry copies and R-point states, and the Methods do not mention spin-orbit coupling [C-005].
- E-04: the chirality sign flip is argued for the scattering term only; no conductivity is computed.
- A-01: the allowed response is fully symmetric, not a distinct Hall component.
- A-03: Fig. 1(c) draws θ from the y' axis; caption and text say x'. Fig. 1(c) label 10 µm against ~30×30 µm.
- C-03: "different disorder profiles" is not documented for the two devices.
- D-07: earlier field-dependent 2ω data on CoSi (ref. 43) are not discussed [C-002, abstract only].
- E-06: energy separation compared with a temperature distance between extrema, without derivation.
- The compilation is Fig. 2(f), not Fig. 3(c); Methods cite Fig. 1(b),(c) for Fig. 4 content; "B ⊥ [111]" should be B ∥ [111]; temperatures of Figs. 2(a-c), 3(c) missing.
- Cannot Evaluate: B-03, B-08, C-05, E-02.

## 6. References

Refs. 46, 47, 50 and 43 (abstract only) support their uses. Refs. 5, 34, 31 and 36 support them in part. The Te comparison with ref. 40 was not found in the preprint. Ref. 45 could not be read. Ref. 43 is significant prior work on the same material and quantity.

## 7. Methods

Sound: quadratic fits, lead-reversal and field-parity checks, Chern-number calculation. Gaps: no longitudinal or angle-dependent 2ω, no thermal control, no device resistivity or cross-section, unsigned raw curves, no calculated χ(T), no data statement.

## 8. What would settle the open questions

The first three items are the smallest set that addresses the Critical findings.

1. Longitudinal and transverse 2ω on Hall bars at several in-plane angles: an intrinsic CoSi term must follow cos3ψ and sin3ψ with equal amplitude.
2. Thermal control: third harmonic, phase, frequency sweep, changed substrate coupling, Nernst estimate from the same device.
3. A Boltzmann calculation of χ_xyz(T, B) from the tight-binding model.
4. Device ρ(T), dimensions and one worked conversion.
5. Scaling of E^2ω/E² against σ² on devices with different RRR, with device mobility.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: quadratic zero-field 2ω transverse voltage | established |
| B-05: it is the nonlinear Hall effect, all key signatures | not established |
| C-02: temperature-dependent sign reversal | established in part |
| D-02: linear field dependence | established |
| D-03: grows with carrier mobility | established in part |
| D-05: reflects the Weyl-node distribution | not established |
| E-05: sign reversal is two-node competition | not established |
| E-08: Magnus skew scattering is the mechanism | not established |
| F-01: CoSi as platform, route past symmetry constraints | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | point group permits a response | 1 | Partially Supported | Minor | High |
| A-02 | Berry curvature dipole forbidden | 1 | Supported | none | High |
| A-03 | the factor 1/√3 | 1 | Partially Supported | Minor | High |
| B-01 | a quadratic 2ω transverse voltage exists | 2 | Supported | none | High |
| B-02 | polarity checks | 1 | Supported | none | High |
| B-03 | frequency independence | 1 | Cannot Evaluate | Minor | High |
| B-04 | the corner-geometry null | 2 | Partially Supported | Major | High |
| B-05 | it is the nonlinear Hall effect of CoSi | 2 | Unsupported | Critical | Medium |
| B-06 | x' and y' differ | 1 | Supported | none | High |
| B-07 | anisotropy attributed to the lattice | 2 | Contradicted | Major | High |
| B-08 | symmetric and antisymmetric parts, Te | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | magnitude of χ | 2 | Contradicted | Major | Medium |
| C-02 | sign reversal | 2 | Partially Supported | Major | Medium |
| C-03 | multiple disorder profiles | 2 | Unsupported | Minor | High |
| C-04 | among the strongest responses | 2 | Unsupported | Major | Medium |
| C-05 | eight orders in moiré systems | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | odd in field | 2 | Supported | none | High |
| D-02 | linear in field | 2 | Supported | none | Medium |
| D-03 | grows with mobility | 2 | Partially Supported | Major | High |
| D-04 | field response differs between x' and y' | 1 | Supported | none | High |
| D-05 | reflects the Weyl-node distribution | 3 | Unsupported | Critical | High |
| D-06 | carrier polarity and sign | 2 | Unsupported | Major | Medium |
| D-07 | field response largely unexplored | 1 | Partially Supported | Minor | Medium |
| E-01 | rules out conventional skew scattering | 3 | Unsupported | Major | High |
| E-02 | T dependence excludes a dipole origin | 2 | Cannot Evaluate | Minor | High |
| E-03 | two nodes, +4 and -1, 11 meV | 2 | Partially Supported | Minor | Medium |
| E-04 | model gives opposite conductivity | 2 | Partially Supported | Minor | High |
| E-05 | reversal is two-node thermal competition | 3 | Unsupported | Critical | High |
| E-06 | 11 meV against peak separation | 2 | Unsupported | Minor | High |
| E-07 | estimate agrees with the data | 2 | Unsupported | Major | Medium |
| E-08 | Magnus skew scattering is the mechanism | 3 | Unsupported | Critical | High |
| F-01 | a platform and a route | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Crystal growth and quantum oscillations in the topological chiral semimetal CoSi, Phys. Rev. B 100, 045104 (2019) | full_text | confirmed |
| C-002 | Esin et al., Nonlinear Planar Hall Effect in Chiral Topological Semimetal CoSi, J. Exp. Theor. Phys. 133, 792 (2021) | abstract | confirmed |
| C-003 | Du, Lu, Xie, Nonlinear Hall effects, Nature Reviews Physics 3, 744 (2021) | full_text | corrected |
| C-004 | Isobe, Xu, Fu, High-frequency rectification via chiral Bloch electrons, Science Advances 6, eaay2497 (2020) | full_text | confirmed |
| C-005 | Tang, Zhou, Zhang, Multiple Types of Topological Fermions in Transition Metal Silicides, Phys. Rev. Lett. 119, 206402 (2017) | full_text | confirmed |
| C-006 | Peshcherenko, Felser, Zhang, Quantized nonlinear Hall effect from chiral monopole, Phys. Rev. B 110, 155143 (2024) | full_text | confirmed |
| C-007 | Sun et al., Optical method to detect the relationship between chirality of reciprocal space chiral multifold fermions and real space chiral crystals, Phys. Rev. B 102, 104111 (2020) | full_text | confirmed |
| C-008 | Suarez-Rodriguez et al., Odd Nonlinear Conductivity under Spatial Inversion in Chiral Tellurium, Phys. Rev. Lett. 132, 046303 (2024) | full_text | confirmed |
| C-009 | Duan et al., Giant Second-Order Nonlinear Hall Effect in Twisted Bilayer Graphene, Phys. Rev. Lett. 129, 186801 (2022) | full_text | confirmed |
| C-010 | He et al., Graphene moiré superlattices with giant quantum nonlinearity of chiral Bloch electrons, Nature Nanotechnology 17, 378 (2022) | metadata | unverified |
| C-011 | Gao et al., Quantum metric nonlinear Hall effect in a topological antiferromagnetic heterostructure, Science 381, 181 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (ref. 39) not available; the arXiv listing has no ancillary files and no published version is linked.
- Ref. 43 read as abstract only; ref. 45 not read (C-010 unverified). Other sources read as arXiv preprints, not the published versions.
- References not on the reading list were checked for record at most, many not at all.
- Device resistivity and dimensions are unknown; the χ finding uses literature resistivity of other CoSi crystals.
- Seebeck range and field-linearity of the Nernst coefficient used in the thermal estimates are assumptions.
- No human has checked this review.
