# Review of "Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2611.02804v1 (journal DOI listed: 10.1140/epjb/s10051-026-01300-5) |
| Notices on the paper | none found (arXiv listing and Crossref, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification: | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ripples in the DC resistance of IrMn3/Py and IrMn3/Pt films against magnetic field at 300 K and 0.1 mA, and presents them as current-driven magnetization oscillations produced by the magnetic spin Hall effect (Py) and ordinary spin Hall effect (Pt). The Py ripple is real in the plotted data: digitizing Fig. 6(a)-(c) gives a period of 4.3-4.4 kOe in all three field directions. The interpretation is not established. No time or frequency signal, no current series, no control without IrMn3 or without current, and no measurement separating the two spin Hall effects is shown. The single most important gap is that the conclusion says the oscillation intensity scales with current, while no oscillation was measured at two currents and the text itself says such a study is still needed.

**In plain language.** The authors saw small regular bumps in an electrical resistance as they changed a magnetic field. The bumps in one sample look regular. The paper does not show that the electric current makes them or that the magnets in the film are oscillating. Ordinary causes in the measuring equipment have not been ruled out.

## 2. What the paper establishes

- (100)-textured IrMn3 films with a lattice parameter consistent with the literature (A-01, A-02).
- Exchange bias at 10 K that reverses with the cooling field (B-02), and coercive fields that are largest at 10 K (B-05).
- Linear contacts (C-01), a smooth Py anisotropic magnetoresistance of 6.6 Ω (C-03, C-05), and offsets between angular curves at different fields (C-12).
- A periodic ripple of about 0.04 Ω in the plotted R(H) of one IrMn3/Py device at 300 K (D-01), and an irregular ripple of a few mΩ in IrMn3/Pt (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: No current dependence of the oscillations is measured (D-08, E-05)

The conclusion states that the intensity "is found to scale with the applied DC current". The ripple is shown only at 0.1 mA. Fig. 4 uses 0.05 mA, apparently on a different device or contact state (Py at 300 K about 570 Ω against 510 Ω), on an axis too coarse to show 0.04 Ω. Page 14 says a systematic current study would be required. E-05 (the spin Hall effects provide control) depends on it. Resolve with ripple amplitude at five or more currents and both polarities on one device.

#### I-2: Ripple is not shown to be spin-torque magnetization dynamics, and the method is not validated (E-04, E-07, D-06, D-07)

The data are resistance against swept field. No frequency, time trace or threshold exists [C-001, C-002 show what these look like]. Resonance frequencies for Py at tens of kOe are of order 100 GHz, which a DC reading averages out (order-of-magnitude estimate). A field period of 4.3 kOe is not an oscillation frequency. Temperature-controller oscillation during a constant-rate sweep (about 0.1 K would suffice for Py), magnet or field-step artefacts and meter periodicity are untested hypotheses. Surface Mn spins are asserted with a schematic only. Resolve with spectral or time-resolved detection, repeat sweeps at another rate with temperature logged, stepped-and-settled field, and IrMn3-free and fixed-resistor controls.

#### I-3: Neither spin Hall effect is isolated (E-03, C-09)

Assignment of MSHE to Py and NMSHE to Pt follows from the material only. The magnetic term is identified by its sign change when the antiferromagnetic order is reversed [C-003]; no such test is made.

#### I-4: Temperature evolution and onset are not shown (E-01, E-06, C-04, C-11, C-13)

Ripples appear only at 300 K. The Py nulls at 10 K and 75 K are plotted on axes of 8-12 Ω, where the ripple would be only 1-3 pixels high (the smooth 10 K Pt sweep is on a finer axis, but the Pt ripple has no established period). The 75 K data also use half the current. The offsets between 300 K angular curves at different fields (Fig. 4(f)) equal the linear slope of Fig. 4(e) (2.2 and 0.8 Ω predicted), so they are not evidence of an approaching oscillatory regime. The claims of a pioneering, validated phenomenon rest on this.

### 3.2 Major

#### I-5: The triangular antiferromagnetic order of the films is not demonstrated (A-03)

The non-collinear structure requires L1_2 chemical order [C-004]. The XRD window of 30-60° cannot show the (100) superlattice reflection.

#### I-6: The interfacial magnetization analysis does not hold (B-07, B-08, B-11, B-13)

Fig. 2(d) has Permalloy losing 87% of its magnetization by 390 K; bulk Permalloy data extrapolate to about 6% [C-006]. The β = 2, T_N = 100 K form gives 1 - m = 1 at 100 K against data of 0.80. The source for T_N and the transition was not accessible [C-013]. The rise of exchange bias on cooling is seen (Fig. 2(c)); its explanation is not.

#### I-7: Microscopic origin of the Pt angular signal is not tested (C-07)

Spin Hall magnetoresistance, proximity moments and misalignment are not excluded.

#### I-8: The interface-magnetism statement is broader than the comparison (E-02)

One Py and one Pt device differ in ripple and much else. What stands: the ripple depends strongly on the metal on top of IrMn3.

## 4. Minor and cosmetic points

- ΔR for Pt and Py are interchanged (C-06).
- H_C = -125 Oe equals -2 H_EB; the switching fields give about 170 Oe (B-06).
- E(T) has wrong units and an exponent off by nine orders; E_in should be erg/cm² (B-09); the benchmark comparison mixes units (B-10).
- Bloch-type fit: exponent units, range mismatch, no fit below 75 K (B-12).
- XRR fringes imply about 40 nm, not about 20 nm (A-04).
- 300 K exchange bias (a few Oe) has no uncertainty or reversal test (B-01); T_B = 380 K is not a measured point (B-03); H_EB is not strictly monotonic (B-04).
- Field shift in Fig. 3(b) does not match the peak midpoint (C-02); Figs. 4(a,b) give no H_C or H_EB (C-10).
- Pt nearly-ferromagnetic statement cites a Permalloy/FeMn study (C-08).
- Direction independence holds for the Py period, not the Pt background (D-02); it does not show anisotropy is unimportant (D-03); the Pt irregularity may be noise (D-05).
- Spin Hall angle 0.35 is an effective, annealed-film value (E-08).
- Caption of Fig. 4 says 0-8.5 kOe where axes run to 85 kOe; p. 9 refers to "the inset of Fig. 2(b)" for maximum current.
- Curve legends of Figs. 4(d) and 4(f) use different colours for the same fields.

## 6. References

Supports in part: [3] (value found, different title), [8] (concept, in Mn3Sn). Does not support, on the abstract: [20]/[35], [33], [43]. Contradicts: [36] against the use made of it. Could not access: [31], [32], [19] (preprint only). Bibliographic lookups found mismatches between cited titles and venues or pages for [3], [15], [29], [30], [45], wrong volume, page or article numbers for [4], [31], [33], [34]; the title of [38] belongs to Phys. Rev. B 108, 054423 (2023), by other authors, not to the Physica B reference given; [41] has a publisher correction; [14]/[23], [16]/[21], [17]/[39], [20]/[35] and [24]/[37] are duplicates.

## 7. Methods

Sound: textured growth, a clean field-reversal test of exchange bias, a clean angular AMR curve. Gaps: chemical order; raw magnetometry and fit reporting; null results at inadequate plot resolution; no control or repeat for the ripple; no dynamic measurement; no separation of spin Hall terms; no uncertainties, device counts or deposited data (05_methods.md).

## 8. What would settle the open questions

Smallest set for the Critical findings (first four):
1. Repeat R(H) on the Py device: two sweep rates, up and down, stepped and settled field, temperature logged.
2. Controls: no current-carrying IrMn3 (MgO/Py), and a fixed resistor in place of the sample.
3. Ripple amplitude against current (five or more values, both polarities) on one device.
4. Spectral or time-resolved detection under DC bias.
5. Field-cool in opposite directions to reverse the antiferromagnetic state.
6. Temperature series with residual plots.
7. Superlattice XRD; raw M(T); raw data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Py ripple is periodic | established |
| D-08: intensity scales with DC current | not established |
| E-01: NMSHE and MSHE oscillations evolving with temperature | not established |
| E-02: interface magnetism strongly influences them | established in part |
| E-03: MSHE drives Py, NMSHE drives Pt | not established |
| E-04: spin torques sustain magnetization oscillations | not established |
| E-07: new method for observing oscillations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice parameter | 1 | Supported | none | Medium |
| A-02 | Out-of-plane orientation | 1 | Supported | none | High |
| A-03 | Film is the non-collinear phase | 2 | Unsupported | Major | High |
| A-04 | XRR thickness calibration | 1 | Partially Supported | Minor | Medium |
| B-01 | Exchange bias at 300 K | 2 | Unsupported | Minor | Medium |
| B-02 | Exchange bias at 10 K reverses with cooling field | 1 | Supported | none | High |
| B-03 | Blocking temperature | 1 | Partially Supported | Minor | Medium |
| B-04 | Monotonic temperature dependence | 1 | Partially Supported | Cosmetic | Medium |
| B-05 | Coercivity is largest at 10 K | 1 | Supported | none | High |
| B-06 | Value of the 10 K coercivity | 1 | Contradicted | Minor | High |
| B-07 | Interfacial Mn order below 100 K | 3 | Unsupported | Major | Medium |
| B-08 | Power-law fit with β = 2 and TN = 100 K | 2 | Contradicted | Major | High |
| B-09 | Thermal stability energy | 2 | Contradicted | Minor | High |
| B-10 | Comparison with exchange anisotropy energy | 1 | Partially Supported | Minor | Medium |
| B-11 | Py reduced-magnetization data | 2 | Contradicted | Major | Medium |
| B-12 | Modified Bloch fit | 2 | Partially Supported | Minor | High |
| B-13 | Onset of exchange interaction near 100 K | 2 | Unsupported | Major | High |
| C-01 | Ohmic contacts | 1 | Supported | none | High |
| C-02 | Field shift from transport | 1 | Partially Supported | Minor | Medium |
| C-03 | Uniform field dependence at 10 K | 1 | Supported | none | Medium |
| C-04 | No oscillation at 10 K | 2 | Unsupported | Major | High |
| C-05 | Smooth angular AMR at 10 K | 1 | Supported | none | High |
| C-06 | AMR amplitudes of the two bilayers | 1 | Contradicted | Minor | High |
| C-07 | Origin of the Pt angular signal | 2 | Unsupported | Major | Medium |
| C-08 | Pt nearly ferromagnetic | 1 | Unsupported | Minor | Medium |
| C-09 | NMSHE contributes but does not destabilize | 2 | Unsupported | Major | Medium |
| C-10 | Fig. 4(a,b) agree with magnetometry | 1 | Unsupported | Minor | High |
| C-11 | Weak non-linearity signals a threshold | 3 | Unsupported | Major | High |
| C-12 | Angular curves shift with field at 300 K | 1 | Supported | none | High |
| C-13 | Shifts are evidence of an oscillatory regime | 3 | Unsupported | Major | High |
| D-01 | Periodic ripple in IrMn3/Py | 2 | Supported | none | Medium |
| D-02 | Independent of crystallographic direction | 2 | Partially Supported | Minor | Medium |
| D-03 | Anisotropy not dominant | 2 | Unsupported | Minor | Medium |
| D-04 | Pt traces lack a well-defined period | 1 | Supported | none | High |
| D-05 | Why Pt is irregular | 2 | Unsupported | Minor | Medium |
| D-06 | Origin in uncompensated Mn spins | 3 | Unsupported | Major | High |
| D-07 | Definition: spontaneous DC-driven oscillation | 2 | Partially Supported | Major | High |
| D-08 | Intensity scales with DC current | 2 | Unsupported | Critical | High |
| E-01 | Oscillations of both effects, evolving with temperature | 3 | Unsupported | Critical | High |
| E-02 | Interface magnetism controls the oscillations | 2 | Partially Supported | Major | Medium |
| E-03 | MSHE drives Py, NMSHE drives Pt | 3 | Unsupported | Critical | High |
| E-04 | Spin torques sustain magnetization oscillations | 3 | Unsupported | Critical | High |
| E-05 | Spin Hall effects control the response | 3 | Unsupported | Major | High |
| E-06 | Pioneering, validated phenomenon | 3 | Unsupported | Major | High |
| E-07 | New method for observing oscillations | 3 | Unsupported | Critical | High |
| E-08 | IrMn3 spin Hall angle | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kiselev et al., Microwave oscillations of a nanomagnet driven by a spin-polarized current, Nature 425, 380 (2003) | abstract | confirmed |
| C-002 | Liu, Pai, Ralph, Buhrman, Magnetic oscillations driven by the spin Hall effect in 3-terminal magnetic tunnel junction devices, Phys. Rev. Lett. 109, 186602 (2012) | full_text | confirmed |
| C-003 | Kimata et al., Magnetic and magnetic inverse spin Hall effects in a non-collinear antiferromagnet, Nature 565, 627 (2019) | abstract | confirmed |
| C-004 | Kohn et al., The antiferromagnetic structures of IrMn3 and their influence on exchange-bias, Sci. Rep. 3, 2412 (2013) | full_text | confirmed |
| C-005 | Zhang et al., Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3, Sci. Adv. 2, e1600759 (2016) | full_text | confirmed |
| C-006 | Argyle and Charap, Magnetization of Permalloy at low temperatures, J. Appl. Phys. 35, 802 (1964) | abstract | confirmed |
| C-007 | Szunyogh et al., Giant magnetic anisotropy of the bulk antiferromagnets IrMn and IrMn3 from first principles, Phys. Rev. B 79, 020403 (2009) | full_text | confirmed |
| C-009 | Shull and Wilkinson, Neutron diffraction studies of various transition elements, Rev. Mod. Phys. 25, 100 (1953) | abstract | confirmed |
| C-010 | Tsunoda et al., Exchange anisotropy of polycrystalline Mn-Ir/Co-Fe bilayers enlarged by long-time annealing, Appl. Phys. Lett. 84, 5222 (2004) | abstract | confirmed |
| C-011 | Mendes, Rezende, Holanda, Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | abstract | confirmed |
| C-012 | Zhou, Liu, Chien, Exchange coupling and macroscopic domain structure in a wedged permalloy/FeMn bilayer, Phys. Rev. B 58, R14717 (1998) | abstract | confirmed |
| C-013 | Holanda, Enhancement of magnetic spin Hall angle by extrinsic surface roughness, Appl. Phys. A 131, 440 (2025) | metadata | unverified |
| C-014 | Estrada and Holanda, Analyzing the magnetic influence on magneto-optical interactions, arXiv:2210.03997 (2022; preprint with the title of Ref. [19]) | full_text | confirmed |
| C-015 | Zhang, Železný, Sun, van den Brink, Yan, Spin Hall effect emerging from a noncollinear magnetic lattice without spin-orbit coupling, New J. Phys. 20, 073028 (2018) | abstract | confirmed |
| C-016 | Zhao, Liu, Li, Wang, Asymmetric current-driven switching of synthetic antiferromagnets with Pt insert layers, Nanoscale 10, 7612 (2018) | abstract | confirmed |
| C-017 | Oh et al., Field-free switching of perpendicular magnetization through spin-orbit torque in antiferromagnet/ferromagnet/oxide structures, Nat. Nanotechnol. 11, 878 (2016) | abstract | confirmed |
| C-018 | Hayashi et al., Temporal evolution of exchange bias in spin-valve nanowires on the nanosecond time scale, Europhys. Lett. 78, 67006 (2007) | abstract | confirmed |
| C-019 | van Driel, de Boer, Lenssen, Coehoorn, Exchange biasing by Ir19Mn81: Dependence on temperature, microstructure and antiferromagnetic layer thickness, J. Appl. Phys. 88, 975 (2000) | abstract | confirmed |
| C-020 | Bahramy et al., Ubiquitous formation of bulk Dirac cones and topological surface states from a single orbital manifold in transition-metal dichalcogenides, Nat. Mater. 17, 21 (2018) | abstract | confirmed |
| C-021 | Migliorini et al., Spontaneous exchange bias formation driven by a structural phase transition in the antiferromagnetic material, Nat. Mater. 17, 28 (2018) | abstract | confirmed |
| C-022 | Song, Ge, Wang, DFT Studies of Pt/Au Bimetallic Clusters and Their Interactions with the CO Molecule, J. Phys. Chem. B 109, 22341 (2005) | abstract | confirmed |
| C-023 | Xiao, Wang, Structures of Platinum Clusters: Planar or Spherical?, J. Phys. Chem. A 108, 8605 (2004) | abstract | confirmed |
| C-024 | Hatherly et al., Spin-Wave Energies and Exchange Parameters in Iron-Nickel Alloys, J. Appl. Phys. 35, 802 (1964) | abstract | confirmed |
| C-025 | Paddison et al., Multiple incommensurate magnetic states in the kagome antiferromagnet Na2Mn3Cl8, Phys. Rev. B 108, 054423 (2023) | abstract | corrected |
| C-026 | Železný, Wadley, Olejník, Hoffmann, Ohno, Spin transport and spin torque in antiferromagnetic devices, Nat. Phys. 14, 220 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [31] was not reachable; [32], [33], [36], [8] and others were read at abstract level only; [19] only as a preprint.
- Values from figures were read or digitized from embedded raster images of modest resolution; ripple periods and amplitudes carry perhaps 5% and 30% uncertainty.
- Raw data are not public. No supplementary material exists.
- Remarks marked as recalled (magnet remanence, exponent values, Pt Stoner enhancement) were not verified.
- Instrumental explanations for the ripple are hypotheses, not findings.
