# Review of "Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2611.02804v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the linked journal version, doi:10.1140/epjb/s10051-026-01300-5) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that resistance against magnetic field in IrMn3/permalloy and IrMn3/Pt bilayers shows oscillations, attributed to the magnetic and non-magnetic spin Hall effects driving spin-torque oscillations. A regular modulation of about 4.3 kOe period is visible in the permalloy device at 300 K (D-01), and a weak irregular one in the Pt device (D-03). The interpretation is not established. The data are single DC field sweeps at one current; no current series, repeat, reference device, order reversal or frequency-resolved signal is shown. The conclusion that the intensity scales with current has no data behind it (E-04), and the text itself says such a study is still required. An earlier preprint, not cited, already reports the phenomenon (E-07).

**In plain language.** The authors saw small regular wiggles in the electrical resistance of a thin magnetic layer stack as they changed a magnetic field. They say this shows the magnetism is oscillating, driven by the current. The measurements do not show that: the wiggles were not tested against ordinary causes, and no oscillation in time was measured.

## 2. What the paper establishes

- (100)-oriented IrMn3 films of calibrated thickness (A-01, A-04); the literature spin Hall angle is correctly quoted (A-05).
- Exchange bias in IrMn3/permalloy that reverses with the cooling-field sign at 10 K, vanishing near 380 K (B-02, B-04). Reversing the cooling field is a sound control.
- Linear, ohmic contacts (C-02).
- At 300 K and 0.1 mA, a regular field-periodic resistance modulation in the permalloy bilayer, with a period similar in three field directions (D-01, D-02), and an irregular milliohm fluctuation in the Pt bilayer (D-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Nothing shows that the modulation is a current-driven oscillation (D-06, E-05, E-04)

Fig. 6 is resistance against swept field at one current. There is no current series, polarity reversal, repeat or reverse sweep, temperature record or frequency-resolved measurement. Section II states that a systematic current study would be required to establish threshold and scaling, yet the conclusion states that intensity scales with current. Spin-torque auto-oscillation is normally shown by a microwave spectrum with a current threshold [C-004, C-005]. My estimate of the current density is 6e4 A/cm2 for an assumed 10 µm width, against about 3e6 A/cm2 computed from a published spin Hall oscillator [C-004]; the device width is not stated, and below about 0.2 µm this argument would not apply. An ordinary candidate is temperature cycling: about 0.12 K would give the Py amplitude. This is a hypothesis, not a finding about these data. To resolve: a current series on one device, both polarities, with a spectrum measurement.

#### I-2: The abstract's temperature evolution and mechanism assignment have no test (E-01, E-03)

Oscillations appear only at 300 K and 0.1 mA. No temperature series exists. The one same-current comparison (10 K in Fig. 3, 300 K in Fig. 6) is two points: the Py null could hide the signal, and although the Pt trace does differ, this does not identify a cause. Otherwise temperature, current and device change together. NMSHE and MSHE are assigned from the choice of adjacent layer. The MSHE is identified by its reversal with the magnetic order [C-003]; this was not done. To resolve: temperature × current matrix on one device per stack, and measurements after opposite field annealing.

#### I-3: Priority claim (E-07)

arXiv:2311.11401 (2023), which shares an author with this paper and is not cited, reports field-periodic magnetoresistance oscillations in IrMn3/Py and IrMn3/Pt under pulsed current and attributes them to the same two effects [C-007]. It is a preprint and used 20 nm films and pulsed current, so the DC data here are additional. They do not make the phenomenon pioneering.

### 3.2 Major

#### I-4: Validation rests on one temperature and current (E-08)

The modulation recurs across three field directions in the Py device at 300 K and 0.1 mA, which is what "different experimental conditions" can be said to show. The other settings show none, and there is no repeated sweep, second device of the same stack or second method. This does not validate the spin Hall attribution.

#### I-5: The adjacent-layer dependence is not isolated to interface magnetism (E-02)

The Py and Pt devices differ (one each), but their AMR differs by a factor of about 1700, so sensitivity alone could make the signals look different.

#### I-6: The contrasting cases do not test the claim (C-03, C-09, C-10)

The 10 K nulls are plotted on 8 Ω axes, far coarser than the 0.14 Ω signal, with no current series. The "precursor" features at 300 K are a low-field switching region, and offsets that equal the linear magnetoresistance slope of Fig. 4(e), which is expected from magnon scattering in a ferromagnet [C-006].

#### I-7: Spin Hall contributions in the Pt bilayer are not separated (C-05, C-07)

The Fig. 3(e) curves coincide for all field directions, so they are isotropic magnetoresistance, not AMR from rotating spins.

#### I-8: Magnetic structure and origin are assumed (A-03, E-06)

The non-collinear triangular order belongs to chemically ordered L12 IrMn3. Order is not shown, and disordered IrMn3 has nearly the same lattice parameter and a different magnetic structure [C-001]. No measurement links surface Mn spins to the modulation.

#### I-9: The interfacial ordering at 100 K rests on failing fits and an unsupporting citation (B-06, B-07, B-09, B-10)

The plotted power law has the opposite sign to the stated one, is drawn as if TN were about 150 K rather than 100 K, and leaves the frame far above the data by about 65 K. The preprint of the cited source contains no Néel temperature [C-008]; the published version was not reached. The Bloch-law fit has n = 0.06 for an undefined quantity.

## 4. Minor and cosmetic points

- C-04: the Py and Pt AMR amplitudes are swapped (Py 6.6 Ω, Pt 0.004 Ω).
- B-05: HC is about 168 Oe, not -125 Oe.
- B-08: E should be about 2.9e-15 erg, not 28.7e-7 erg/K; Ein is in erg/cm2; the area is unexplained.
- A-02: the (200) peak position suggests a ≈ 0.374-0.377 nm; give the fitted value.
- B-01, B-03, C-01: add uncertainties and the estimator for the small shifts.
- B-02: |HEB| is 62 Oe after +70 kOe and 34 Oe after -70 kOe; say why.
- C-06: the Pt moment is not shown. C-08: Figs. 4(a,b) are not temperature dependences; Fig. 4 caption says 8.5 kOe for 85 kOe.
- D-02, D-04, D-05: state these as observations for one device each.
- Fig. 6 insets (offset curve segments) are not described.
- Fig. 4 and Fig. 6 give about 570 and 510 Ω for the same nominal stack at 300 K.

## 6. References

Support their use: [2], [3] (entry garbled), [4]. In part: [8], [22]. Do not support: [20], [31] (preprint), [36], [40], [43], [45]. Could not be judged: [32], [33], [37]. Several entries have wrong titles, pages or volumes ([3], [29], [30], [31], [45]); five works appear twice.

## 7. Methods

Sound: orientation and thickness characterisation, reversal of the cooling field at 10 K. Gaps: chemical order; single sweeps with no controls; confounded temperature, current and device; no mechanism separation; no uncertainties; data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-5 and 7):

1. Repeated, reversed and stepped-field sweeps on the Fig. 6 devices with a logged sample temperature, plus a reference film without IrMn3.
2. A current series including zero and both polarities.
3. A microwave spectrum (or ST-FMR linewidth against current) with stated device dimensions.
4. A temperature × current matrix on one device per stack.
5. Measurements after opposite field annealing.
6. Superlattice XRD.
7. A statement of what is new relative to arXiv:2311.11401.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: regular modulation in the Py bilayer | established |
| E-01: both spin Hall effects oscillate as moments evolve with temperature | not established |
| E-02: influence of interface magnetism | established in part |
| E-03: Py MSHE, Pt NMSHE | not established |
| E-04: intensity scales with current | not established |
| E-05: spin-torque sustained oscillations | not established |
| E-07: pioneering phenomenon | contradicted |
| E-08: validated under different conditions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (100) orientation from XRD | 1 | Supported |  | High |
| A-02 | a = 0.377 nm | 1 | Partially Supported | Minor | Low |
| A-03 | Non-collinear moment structure | 2 | Partially Supported | Major | Medium |
| A-04 | Thickness from XRR | 1 | Supported |  | High |
| A-05 | Spin Hall angle ~0.35 | 1 | Supported |  | High |
| B-01 | Exchange bias at 300 K | 1 | Partially Supported | Minor | Medium |
| B-02 | Bias follows cooling field | 1 | Supported |  | High |
| B-03 | HEB decreases monotonically | 1 | Partially Supported | Minor | Medium |
| B-04 | TB = 380 K | 1 | Supported |  | Medium |
| B-05 | HC = -125 Oe | 1 | Contradicted | Minor | High |
| B-06 | Ordering below 100 K | 2 | Unsupported | Major | Medium |
| B-07 | Power law fits near 100 K | 2 | Contradicted | Major | High |
| B-08 | E and Ein values | 1 | Contradicted | Minor | High |
| B-09 | Bloch-law fit explains rise | 2 | Unsupported | Major | Medium |
| B-10 | Fit shows surface AF order | 2 | Unsupported | Major | High |
| C-01 | Transport bias shift | 1 | Partially Supported | Minor | Medium |
| C-02 | Ohmic contacts | 1 | Supported |  | High |
| C-03 | No oscillation at 10 K | 2 | Partially Supported | Major | Medium |
| C-04 | AMR amplitudes | 1 | Contradicted | Minor | High |
| C-05 | Pt signal from AF spin rotation | 2 | Unsupported | Major | Medium |
| C-06 | Pt nearly ferromagnetic | 2 | Unsupported | Minor | Medium |
| C-07 | NMSHE contributes, no instability | 2 | Unsupported | Major | Medium |
| C-08 | Fig. 4a,b show T dependence | 1 | Unsupported | Minor | Medium |
| C-09 | Low-field precursor at 300 K | 2 | Unsupported | Major | Medium |
| C-10 | Offsets as precursor | 2 | Unsupported | Major | High |
| D-01 | Regular periodicity in Py | 2 | Supported |  | Medium |
| D-02 | Independent of direction | 2 | Partially Supported | Minor | Medium |
| D-03 | Irregular in Pt | 1 | Supported |  | High |
| D-04 | Irregular due to low AMR | 2 | Unsupported | Minor | Medium |
| D-05 | Anisotropy not dominant | 2 | Unsupported | Minor | Medium |
| D-06 | Spontaneous under DC | 3 | Unsupported | Major | High |
| E-01 | NMSHE and MSHE oscillate with temperature | 3 | Unsupported | Critical | High |
| E-02 | Interface magnetism influences | 2 | Partially Supported | Major | Medium |
| E-03 | Py: MSHE; Pt: NMSHE | 3 | Unsupported | Critical | High |
| E-04 | Scales with current | 2 | Unsupported | Critical | High |
| E-05 | Spin-torque sustained oscillations | 3 | Unsupported | Critical | Medium |
| E-06 | Surface Mn spins are the origin | 3 | Unsupported | Major | Medium |
| E-07 | Pioneering phenomenon | 3 | Contradicted | Critical | Medium |
| E-08 | Validated under different conditions | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kohn et al., The antiferromagnetic structures of IrMn3 and their influence on exchange-bias, Scientific Reports 3, 2412 (2013) | full_text | confirmed |
| C-002 | Zhang et al., Giant facet-dependent spin-orbit torque and spin Hall conductivity in the triangular antiferromagnet IrMn3, Science Advances 2, e1600759 (2016) | full_text | corrected |
| C-003 | Kimata et al., Magnetic and magnetic inverse spin Hall effects in a non-collinear antiferromagnet, Nature 565, 627 (2019) | abstract | confirmed |
| C-004 | Liu, Pai, Ralph, Buhrman, Magnetic oscillations driven by the spin Hall effect in 3-terminal magnetic tunnel junction devices, Phys. Rev. Lett. 109, 186602 (2012) | full_text | confirmed |
| C-005 | Demidov et al., Magnetic nano-oscillator driven by pure spin current, Nature Materials 11, 1028 (2012) | abstract | confirmed |
| C-006 | Raquet et al., Electron-magnon scattering and magnetic resistivity in 3d ferromagnets, Phys. Rev. B 66, 024433 (2002) | abstract | confirmed |
| C-007 | Ferro, Hildever, José, Holanda, Unraveling oscillations at ferro(para)magnetic and non-collinear antiferromagnetic interfaces, arXiv:2311.11401 (2023) | full_text | confirmed |
| C-008 | Holanda, Enhancement of magnetic spin Hall angle by extrinsic surface roughness, arXiv:2411.16708 (2024) | full_text | confirmed |
| C-009 | Zhou, Liu, Chien, Exchange coupling and macroscopic domain structure in a wedged permalloy/FeMn bilayer, Phys. Rev. B 58, R14717 (1998) | abstract | confirmed |
| C-010 | Shull and Wilkinson, Neutron diffraction studies of various transition elements, Rev. Mod. Phys. 25, 100 (1953) | abstract | corrected |
| C-011 | Tsunoda et al., Exchange anisotropy of polycrystalline Mn-Ir/Co-Fe bilayers enlarged by long-time annealing, Appl. Phys. Lett. 84, 5222 (2004) | abstract | confirmed |
| C-012 | Argyle and Charap, Magnetization of permalloy at low temperatures, J. Appl. Phys. 35, 802 (1964) | abstract | confirmed |
| C-013 | Hoffmann et al., Investigating magnetic proximity effects in NiO/Pd with polarized neutron reflectometry, Phys. Rev. B 65, 024428 (2001) | abstract | confirmed |
| C-014 | Xiao and Wang, Structures of platinum clusters: planar or spherical?, J. Phys. Chem. A 108, 8605 (2004) | abstract | confirmed |
| C-015 | Szunyogh et al., Giant magnetic anisotropy of the bulk antiferromagnets IrMn and IrMn3 from first principles, Phys. Rev. B 79, 020403 (2009) | abstract | confirmed |
| C-018 | Mendes, Rezende, Holanda, Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | abstract | confirmed |
| C-019 | Arana et al., Unraveling intricate properties of exchange-coupled bilayers by means of broadband ferromagnetic resonance and spin pumping experiments, Phys. Rev. B 102, 104405 (2020) | abstract | confirmed |
| C-020 | Holanda, Santos, Rezende, Thermal control of the intrinsic magnetic damping in a ferromagnetic metal, Phys. Rev. Applied 16, 014051 (2021) | abstract | confirmed |
| C-021 | Zhang et al., New J. Phys. 20, 073028 (2018) | abstract | confirmed |
| C-022 | Song et al., J. Phys. Chem. B 109, 22341 (2005) | abstract | confirmed |
| C-023 | Migliorini et al., Nat. Mater. 17, 28 (2018 issue) | abstract | confirmed |
| C-024 | Bahramy et al., Nat. Mater. 17, 21 (2018 issue) | abstract | confirmed |
| C-025 | van Driel et al., J. Appl. Phys. 88, 975 (2000) | abstract | confirmed |
| C-026 | Gomonay and Loktev, Low Temp. Phys. 40, 17 (2014) | abstract | confirmed |
| C-027 | Silva et al., J. Supercond. Nov. Magn. 36, 951 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version's page, the published version of [31], and full texts of [32], [33], [37] and [43] were not reached (network policy). [42] was read at abstract level only.
- No raw data: values are read or digitised from embedded figures of modest resolution. Device dimensions, contact geometry and sweep procedure are not given.
- Several records among the background references were checked only by title search; [9] and [38] were not confirmed.
- The remanent-field alternative for the 300 K shift (B-01) is recollection.
