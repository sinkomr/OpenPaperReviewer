# Review of "Epitaxial heterostructures combining 2D and 3D chalcogenides"

| | |
|---|---|
| Paper | arXiv:2612.26216v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows MoSe2 islands on hBN by MBE and caps them in the same chamber with ZnSe or MgSe/ZnSe. It establishes that such caps can be grown, that they strongly quench and shift the MoSe2 emission, and that after ZnSe is removed at 800 °C the monolayer emits sharply again. It does not establish that ZnSe protects MoSe2 from oxidation: no exposure test is reported, and the uncapped sample also survived air. The gain from a MgSe interlayer rests on one sequence on one sample, the strain analysis uses the coefficient of a different Raman mode and the wrong sign for the exciton shift, and the band-alignment explanation is not demonstrated.

**In plain language.** A one-atom-thick light-emitting material was covered with thicker semiconductor films. The covers dim and alter its light, and one cover can be boiled off again. The paper's suggestion that the cover keeps the material from rusting was not tested. Several of the explanations offered for the changes are not yet supported.

## 2. What the paper establishes

- Sharp neutral and charged exciton lines from MBE MoSe2 on hBN (A-01), and a continuous granular cap in the area imaged (A-03).
- ZnSe capping strongly quenches and broadens the emission (B-01), shown on two growths; ZnSe can be removed with sharp emission returning (B-04).
- Cap-only controls on bare hBN, a good design choice, show that the narrow lines come from MoSe2 (C-05), and lines move under the caps (D-01).
- Reported spot integrals match the plotted points (C-01); the MoSe2 Raman line persists under the cap without a significant move (E-03, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Oxidation protection is not tested (B-05)

The abstract ends by saying a ZnSe cap can protect the monolayer from oxidation. No capped-versus-uncapped exposure, ageing time or oxidation measurement is given. The uncapped sample of Sec. 3.1 was itself measured outside the MBE, returned and reused (Sec. 3.3), so survival of a capped sample shows no protective effect. What the data support is that ZnSe can be grown and later removed. Resolve with an air-ageing series on capped and uncapped pieces of one growth, followed by stripping, PL and XPS.

### 3.2 Major

#### I-2: "Undamaged" has no before-and-after comparison (B-02)

The stripped sample was capped directly after growth, so it has no earlier spectrum, and the 800 °C Se anneal used to strip it could also repair damage. A good monolayer exists after growth plus anneal; that the cap did no damage is not isolated. PL and AFM of one marked region before capping and after removal would settle it.

#### I-3: The MgSe gain rests on one sequence and an unquantified baseline (C-02, C-03)

Spot integrals in Fig. 3e are higher with MgSe/ZnSe (medians about 10 against 5; this review's permutation test on read values, p ≈ 0.02 across spots). But each cap was grown once, one after the other on the same sample, spot selection is unstated, and hBN-thickness interference alone can give factors of 0.4–2.1 (this review's normal-incidence estimate). The "order of magnitude below bare" figure has no data on a common scale: Fig. 3c is normalized and Fig. 3e has no bare entry. Resolve with separate caps on divided samples and pre-cap integrals in the same units.

#### I-4: Extra lines are not shown to be splitting (D-02)

Up to four lines per spot are seen. Fig. 4a shows islands of order 100 nm, so one laser spot samples many local environments; localized states or island-to-island variation explain the lines equally well. Power, temperature and polarization series, and PL on isolated larger flakes, would discriminate.

#### I-5: Raman does not measure the strain (E-06; also E-07)

The measured 241 cm⁻¹ line is the out-of-plane A′1 (A1g) mode [C-003, C-004]; the text calls it "E1A". The 10 cm⁻¹ per 1 % taken from [30] is computed there for the in-plane E′ mode, with A′1 softening less [C-002] (about 7 cm⁻¹ per % below 1 % as read by [C-003]; experiment 3.35 [C-003]). The observed shift is about 0.2 cm⁻¹ with point scatter of 0.23–0.26 cm⁻¹ and no calibration, so it bounds the strain only loosely. The paper also states that strain raises the exciton energy by 27–42 meV per %, but uniaxial tension lowers it (−27 ± 2 meV/%, [C-001]). If all of the shift were biaxial strain, 3.35 cm⁻¹/% and 103 meV/% [C-003] would give about 0.06–0.08 % and −6 to −8 meV; with the paper's strain, about −0.7 meV. The paper's own conclusion that strain cannot fully explain the shifts survives, but tensile strain cannot account for blueshifts. Measure E′ and A′1 with a calibration reference.

#### I-6: Band alignment is assumed, not shown (F-01, F-02)

Type II and type I are assigned from electron affinities with offsets of 0.19 and 0.37 eV. The paper's own quoted range for ZnSe (3.2–4.09 eV) spans both types, and its reference [27] reports a GaAs–ZnSe conduction-band step of 0.7 eV against an affinity difference of 0.02 eV [C-006, abstract]. Quenching is then used to confirm type II, although interface defects or optics could also contribute. The MgSe offset extrapolates a fraction from (Zn,Mg)Se wells [C-007]. Offset spectroscopy or time-resolved PL would settle it.

## 4. Minor and cosmetic points

- A-02: islands read about 70–180 nm, not "hundreds of nanometers".
- A-04: buried MgSe structure is not measured by topography of the 100 nm ZnSe above it.
- B-03: reversibility ties the changes to the cap, not specifically to interface interaction.
- C-04: the cap-only spectra (Figs. 3b,d) do emit broadly across the MoSe2 range; they lack only narrow lines.
- D-03: Fig. 3f includes a one-line spectrum, so the range is 1–4, not 2–4.
- D-04: trion assignment is plausible but untested by doping or power.
- D-05: a positive Fermi energy can still decrease; the mean change discussed (0.5 meV) is far below the spot scatter.
- D-06: tunnelling through 10 nm MgSe (barrier 0.37 eV) has transmission of order 10⁻¹² or less for m* = 0.2–0.3 m0.
- D-07: in-plane junction lines are a suspicion without local evidence.
- E-01: mode label.
- E-02: the ZnSe band reads about 254 cm⁻¹ and strain is not shown.
- E-05: the bare Raman mean plotted in Fig. 5b is about 241.54, not 241.6 cm⁻¹.
- E-07: the strain estimate uses the E′ coefficient for the A′1 line, and tensile strain redshifts excitons rather than blueshifting them; the paper's conclusion that strain is not the full explanation stands.
- F-03: r0 is 5.3 nm, not 53.1 nm, and Eq. (1) as printed has a negative radicand; the plotted energies are roughly right.
- F-04: Sec. 4 says hBN encapsulation does not shift the excitons significantly [39]. The preprint of [39] reports redshifts of about 12 meV (annealed on hBN) and 21 meV (encapsulated) against SiO2, so the top hBN adds about 9 meV, with doping changes too [C-005]. Dielectric screening cannot be set aside; the paper's conclusions still list it as a possible cause.
- F-05: 1.66 eV is the optical gap; the electronic gap is larger [C-010].

## 6. References

[32] contradicts the stated sign; [30] does not support the coefficient for the measured mode; [39] (preprint) contradicts "no significant shift"; [29], [44], [45], [54] support in part; [35], [40] support. [21], [23], [24], [26], [27] (for the affinity value) and [34] (for the formula) could not be checked beyond abstracts.

## 7. Methods

In-vacuum capping, cap-only controls, reversible stripping and plotted individual points are sound. Missing: excitation conditions, spot-selection rule, pre-cap intensities, MgSe growth temperature, Raman calibration, and any data statement. Each cap was grown once.

## 8. What would settle the open questions

1. Air-ageing of capped and uncapped pieces of one growth, then strip, PL, XPS. (Critical)
2. Same-region PL and AFM before capping and after stripping.
3. Both cap recipes on divided samples, mapped with fixed conditions.
4. E′ and A′1 Raman with calibration; corrected strain arithmetic.
5. Offset spectroscopy or time-resolved PL.
6. Power and temperature series on single spots.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: AFM shows the cap covers the surface | established |
| B-01: ZnSe cap quenches emission | established |
| B-02: MoSe2 undamaged under ZnSe | established in part |
| B-05: ZnSe protects from oxidation | not established |
| C-02: MgSe mitigates quenching | established in part |
| D-01: excitons shift | established |
| D-02: excitons split into extra lines | established in part |
| E-06: Raman verifies the strain | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bare MoSe2 quality | 1 | Supported | none | High |
| A-02 | island morphology | 1 | Partially Supported | Minor | High |
| A-03 | cap structure and coverage | 1 | Supported | none | Medium |
| A-04 | buried MgSe is inhomogeneous | 2 | Unsupported | Minor | High |
| B-01 | ZnSe quenches PL | 1 | Supported | none | Medium |
| B-02 | MoSe2 undamaged under ZnSe | 2 | Partially Supported | Major | High |
| B-03 | all effects due to interaction | 2 | Partially Supported | Minor | Medium |
| B-04 | ZnSe removable | 1 | Supported | none | Medium |
| B-05 | ZnSe protects from oxidation | 2 | Unsupported | Critical | High |
| C-01 | cap spot intensities | 1 | Supported | none | Medium |
| C-02 | MgSe mitigates quenching | 2 | Partially Supported | Major | Medium |
| C-03 | order of magnitude below bare | 1 | Unsupported | Major | High |
| C-04 | caps do not emit in range | 1 | Contradicted | Minor | High |
| C-05 | lines come from MoSe2 | 1 | Supported | none | High |
| D-01 | energy shifts | 1 | Supported | none | High |
| D-02 | splitting into extra lines | 2 | Partially Supported | Major | Medium |
| D-03 | line count | 1 | Partially Supported | Minor | High |
| D-04 | strongest line is trion | 2 | Partially Supported | Minor | Medium |
| D-05 | carriers and Fermi energy | 2 | Unsupported | Minor | High |
| D-06 | tunnelling through MgSe | 2 | Unsupported | Minor | Medium |
| D-07 | in-plane junction lines | 2 | Unsupported | Minor | Medium |
| E-01 | mode label | 1 | Contradicted | Minor | High |
| E-02 | strain in ZnSe | 2 | Unsupported | Minor | Medium |
| E-03 | monolayer persists under cap | 1 | Supported | none | Medium |
| E-04 | position unchanged | 1 | Supported | none | Medium |
| E-05 | mean Raman shifts | 1 | Contradicted | Minor | Medium |
| E-06 | Raman verifies strain | 2 | Partially Supported | Major | High |
| E-07 | strain and exciton shift estimate | 2 | Contradicted | Minor | High |
| F-01 | type II with ZnSe | 2 | Unsupported | Major | High |
| F-02 | type I with MgSe | 2 | Unsupported | Major | Medium |
| F-03 | binding energies | 1 | Partially Supported | Minor | Medium |
| F-04 | dielectric effect negligible | 2 | Contradicted | Minor | High |
| F-05 | gap value | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Island et al., Precise and reversible band gap tuning in single-layer MoSe2 by uniaxial strain, Nanoscale 8, 2589 (2016) | full_text | confirmed |
| C-002 | Horzum et al., Phonon softening and direct to indirect band gap crossover in strained single-layer MoSe2, Phys. Rev. B 87, 125415 (2013) | full_text | confirmed |
| C-003 | Patel et al., Biaxial strain tuning of excitons in monolayer MoSe2 by high-temperature physical vapor deposition, arXiv:2408.15469 (2024) | full_text | confirmed |
| C-004 | Vishwanath et al., Molecular beam epitaxial growth of MoSe2 on graphite, CaF2 and graphene, arXiv:1412.5728 | full_text | confirmed |
| C-005 | Wierzbowski et al., Direct exciton emission from atomically thin transition metal dichalcogenide heterostructures near the lifetime limit, Sci. Rep. 7, 12383 (2017) | full_text | confirmed |
| C-006 | Ihm and Cohen, Self-consistent calculation of the electronic structure of the (110) GaAs-ZnSe interface, Phys. Rev. B 20, 729 (1979) | abstract | confirmed |
| C-007 | Puls et al., Excitonic properties of ZnSe/(Zn,Mg)Se quantum wells, Phys. Rev. B 57, 14749 (1998) | abstract | confirmed |
| C-008 | Ross et al., Electrical control of neutral and charged excitons in a monolayer semiconductor, Nat. Commun. 4, 1474 (2013) | full_text | confirmed |
| C-009 | Kylänpää and Komsa, Binding energies of exciton complexes in transition metal dichalcogenide monolayers and effect of dielectric environment, Phys. Rev. B 92, 205418 (2015) | full_text | confirmed |
| C-010 | Ugeda et al., Giant bandgap renormalization and excitonic effects in a monolayer transition metal dichalcogenide semiconductor, Nat. Mater. 13, 1091 (2014) | full_text | confirmed |
| C-012 | Nguyen-Truong, Exciton binding energy and screening length in two-dimensional semiconductors, Phys. Rev. B 105, L201407 (2022) | abstract | confirmed |
| C-013 | Golovynskyi et al., Trion binding energy variation on photoluminescence excitation energy and power, J. Phys. Chem. C 125, 17806 (2021) | abstract | confirmed |
| C-014 | Joshi et al., Localized excitons in NbSe2-MoSe2 heterostructures, ACS Nano 14, 8528 (2020) | full_text | confirmed |
| C-015 | Vilão et al., Acceptor level of interstitial muonium in ZnSe and ZnS, Phys. Rev. B 77, 235212 (2008) | abstract | confirmed |
| C-016 | Lin et al., Raman spectroscopy study of ZnSe and Zn0.84Fe0.16Se at high pressures, Phys. Rev. B 55, 13641 (1997) | abstract | confirmed |
| C-011 | Kim and Choi, Thickness dependence of work function, ionization energy, and electron affinity of Mo and W dichalcogenides from DFT and GW calculations, Phys. Rev. B 103, 085404 (2021) | full_text | confirmed |
| C-017 | Chadi, Doping in ZnSe, ZnTe, MgSe, and MgTe wide-band-gap semiconductors, Phys. Rev. Lett. 72, 534 (1994) | abstract | confirmed |
| C-018 | Grzeszczyk et al., The effect of metallic substrates on the optical properties of monolayer MoSe2, Sci. Rep. 10, 4981 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- [30], [32], [35], [39], [40], [44] were read as arXiv versions, published versions not opened; I-5 and the F-04 point in Sec. 4 rest on such copies.
- [31] and [33], cited with [32] for the strain coefficient, were not opened.
- [27], [29], [34], [23], [26], [45] were read as abstracts only. A Raman-assignment paper on an institutional repository was blocked by the network policy and not used.
- Values were read from plots; Raman and PL statistics use those readings and treat spots as independent, which they are not strictly.
- The interference and tunnelling estimates are this review's calculations with assumed optical constants and effective mass.
- Novelty of the heterostructure was not assessed. No supplementary material or data were available.
