# Review of "Epitaxial integration of GaN µ-platelets and thin films on metallic TiN using a hybrid approach"

| | |
|---|---|
| Paper | arXiv:2611.17986v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows GaN nanowire seeds by MBE on sputtered TiN and overgrows them by MOVPE into hexagonal platelets or layers. The growth route works as shown: seeded, selective overgrowth, hexagonal N-polar platelets, coalesced layers with a registered GaN/TiN lattice, and non-rectifying conduction through large doped platelets. The broader statements need narrowing: the platelet density counts nanowires and sub-µm objects (A-03); the N₂/H₂ improvement was made with a simultaneous temperature change and without size histograms (B-02, B-06); contact behaviour was measured on one platelet type only (D-02); and the roughly 2 µm platelets offered for µ-LEDs show no band-edge emission and have no electrical data (D-07).

**In plain language.** The authors grow tiny gallium nitride crystals on a metal film, and the crystals do form. How many are truly micrometre-sized, and why one recipe gives more even ones, is less clear than the summary suggests. The crystals proposed for tiny LEDs have not yet been shown to emit the needed light.

## 2. What the paper establishes

- Seeded overgrowth: GaN forms essentially only where seeds are, with about 1 % background at the lowest density (A-02, A-04), and hexagonal epitaxial platelets result (A-01).
- Broad size distributions under the N₂ recipe, shown with histograms (B-01); coalescence under the H₂, high-V/III recipe (B-05, B-08).
- Structure: the reported epitaxial relationship, N-polarity of the etched ensemble, rocking-curve narrowing from 2.1° to 0.57° (C-02, C-03, C-05, C-06).
- TiN still conducts after MOVPE (D-01); currents up to about 20 mA at 1 V (D-03).
- The coalesced layer's room-temperature CL is dominated by band-edge emission; the 925 °C sample shows none; the undoped band is narrower than the doped one (E-01, E-04, E-08).

The unseeded null point in the density plot and the free-standing GaN reference spectrum are useful controls.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The counted "platelets" are not all µ-platelets (A-03)

Fig. 3(c)'s count at the highest density includes residual nanowires (caption; p. 5). Fig. S1 puts the modal diameter near 23–50 nm there and near 120–260 nm at 0.2 µm⁻². What holds is about one GaN object per seed, with µm-wide platelets dominant only at 0.01 µm⁻². A thresholded recount would settle it.

#### I-2: Gas and ratio effects are not separated from temperature and doping (B-02, B-06)

Fig. 4(a) to (b) changes carrier gas and temperature; (c) changes gas, V/III, temperature and SiH₄. No histogram, height data or N is given for the 925 °C sample. The recipes do give different morphologies; which lever does it is open. A one-variable series would resolve it.

#### I-3: Ohmic contact shown for one platelet type, without isolating the interface (D-02)

The traces of Fig. 5 are from large Si-doped platelets (p. 8), probed with needles on bare GaN. They show non-rectifying conduction, and do not exclude a shunt path or show the behaviour of other recipes. Capped platelets with an area series would resolve it.

#### I-4: The µ-LED outlook rests on platelets without band-edge emission or electrical data (D-07)

The platelets about 2 µm wide are the 925 °C sample, whose CL has no band-edge peak (Fig. 6a; p. 8 says so). Its contact and carrier type are not measured. The outlook stands on geometry only.

## 4. Minor and cosmetic points

- E-07: the undoped sample's band-edge maximum in Fig. 6(a) reads about 3.44 eV (±0.02), not "around 3.35 eV"; the doped one reads about 3.30 eV. The band is broad and its half-height midpoint is near 3.39 eV, but the stated value is not its maximum. This is the one Contradicted claim. A maximum above the paper's 3.401 eV exciton reference also needs checking.
- E-03: the cited work [56] has no CL–PL excitation comparison [C-006].
- E-05: [60] supports the carbon trend [C-004]; [61] does not, since it attributes its carbon variation mainly to crystal quality [C-005].
- E-06: Si as a cause of quenching at 925 °C has no undoped control; [58] reports band-edge intensity rising with Si [C-001].
- C-07: the cited PFM study [48] measured GaN nanowires on Si(111), not the seeds or any GaN wire on TiN [C-007]. The platelet polarity (C-03) rests on KOH etching and is not affected.
- C-01: a dark band at the interface in Fig. 4(e) and the role of SiNx are not discussed; no chemical profile.
- B-04, D-04: the "narrowest" ranking and the "limited by lateral dimension" statement have no supporting data.
- B-07: no AFM data for the layer roughness.
- D-06: n-type is expected from SiH₄ but not measured. E-02 and D-08 need caveats.
- Seed density is 5 µm⁻² in text and captions but 6 µm⁻² in Figs. 3 and S1; TMGa is 60 sccm in the text and 40 sccm in Fig. 4 and Fig. S2; Fig. 5 caption says "dashed" for a dotted line; "occurr" (p. 3).

## 6. References

Supporting their use: [28], [59], and on abstracts [21], [38], [47] (polarity methods in general), [49], [50], [52]. Supporting in part: [60], [61] (nitrogen vacancies, not the carbon trend), [62]. Not supporting as used: [48] (no PFM of GaN wires on TiN), [56] (no such comparison), [58] on quenching (it supports broadening). Refs [44]–[46], [51], [57], [63] and the [33]–[36] roughness background were not opened for content.

## 7. Methods

The seed-density series with an unseeded point and the several-platelet I–V with a TiN reference are sound features. The gaps are confounded recipes, incomplete size statistics, two-probe geometry without area dependence, one-field STEM without spectroscopy, tilt-only XRD and no data statement.

## 8. What would settle the open questions

1. I–V, carrier type and CL on the 2 µm platelets (D-07).
2. Carrier gas and V/III varied one at a time at fixed temperature and SiH₄, with histograms (B-02, B-06).
3. Capped-contact area series with a same-platelet reference (D-02).
4. Thresholded platelet counts with N (A-03).
5. Fitted CL peak energies with a calibration check (E-07); undoped 925 °C control (E-06); EELS at the interface (C-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Epitaxial platelets on TiN | established |
| A-02: Seed densities | established |
| A-03: Platelets at corresponding densities | established in part |
| B-01: Broad distributions under N₂ | established |
| B-02: N₂/H₂ and homogeneity | established in part |
| B-05: Coalescence under N-rich H₂ | established |
| B-06: Control by carrier gas and ratio | established in part |
| C-03: N-polarity | established |
| D-02: Ohmic contact | established in part |
| D-07: µ-LED platform | established in part |
| E-01: Strong NBE, weak deep band | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial platelets on TiN | 2 | Supported | — | Medium |
| A-02 | Seed densities | 1 | Supported | — | Medium |
| A-03 | Platelets at corresponding densities | 2 | Partially Supported | Major | High |
| A-04 | TiN as a mask | 1 | Supported | — | Medium |
| A-05 | TiN surface after growth | 1 | Supported | — | Medium |
| A-06 | Diffusion explanation | 1 | Supported | — | Low |
| B-01 | Broad distributions under N₂ | 1 | Supported | — | High |
| B-02 | N₂/H₂ and homogeneity | 2 | Partially Supported | Major | High |
| B-04 | Narrowest distribution | 2 | Unsupported | Minor | High |
| B-05 | Coalescence under N-rich H₂ | 1 | Supported | — | Medium |
| B-06 | Control by carrier gas and ratio | 2 | Partially Supported | Major | High |
| B-07 | Roughness of 110 nm | 1 | Cannot Evaluate | Minor | Medium |
| B-08 | Fully coalesced film | 1 | Supported | — | Medium |
| C-01 | Sharp interface | 2 | Partially Supported | Minor | Medium |
| C-02 | Epitaxial relationship | 1 | Supported | — | Medium |
| C-03 | N-polarity | 1 | Supported | — | Medium |
| C-04 | Inversion domains | 1 | Supported | — | Low |
| C-05 | Rocking-curve width | 1 | Supported | — | High |
| C-06 | Reorientation on coalescence | 1 | Supported | — | Medium |
| C-07 | Seed polarity by PFM | 1 | Unsupported | Minor | Medium |
| D-01 | TiN metallic after MOVPE | 1 | Supported | — | Medium |
| D-02 | Ohmic contact | 2 | Partially Supported | Major | Medium |
| D-03 | Maximum current | 1 | Supported | — | High |
| D-04 | Current limited by platelet size | 2 | Unsupported | Minor | High |
| D-06 | n-type doping | 1 | Unsupported | Minor | Medium |
| D-07 | µ-LED platform | 2 | Partially Supported | Major | High |
| D-08 | Power-device outlook | 2 | Partially Supported | Minor | Medium |
| E-01 | Strong NBE, weak deep band | 1 | Supported | — | Medium |
| E-02 | Low point-defect density | 1 | Partially Supported | Minor | Medium |
| E-03 | Cause of broadening | 1 | Unsupported | Minor | Medium |
| E-04 | No NBE at 925 °C | 1 | Supported | — | High |
| E-05 | C and V_N formation conditions | 1 | Partially Supported | Minor | Medium |
| E-06 | Si complexes and quenching | 2 | Partially Supported | Minor | Medium |
| E-07 | NBE near 3.35 eV in undoped sample | 1 | Contradicted | Minor | Medium |
| E-08 | Si broadening | 1 | Supported | — | Medium |
| E-09 | Defect band near 2.2 eV, undoped | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schubert et al., Optical properties of Si-doped GaN, Appl. Phys. Lett. 71, 921 (1997) | abstract | confirmed |
| C-002 | Kaufmann et al., Origin of defect-related photoluminescence bands in doped and nominally undoped GaN, Phys. Rev. B 59, 5561 (1999) | abstract | confirmed |
| C-003 | Reshchikov, On the origin of the yellow luminescence band in GaN, Phys. Status Solidi B 260, 2200488 (2023) | abstract | confirmed |
| C-004 | Ciarkowski et al., Connection between carbon incorporation and growth rate for GaN epitaxial layers prepared by OMVPE, Materials 12, 2455 (2019) | full_text | confirmed |
| C-005 | Li et al., High quality N-polar GaN films grown with varied V/III ratios by MOVPE, RSC Adv. 10, 43187 (2020) | full_text | corrected |
| C-006 | Damilano et al., Molecular beam epitaxy of GaN/AlGaN quantum wells on bulk GaN substrate, J. Appl. Phys. 135, 095702 (2024) | full_text | confirmed |
| C-007 | Jaloustre et al., Toward quantitative measurements of piezoelectricity in III-N semiconductor nanowires, ACS Appl. Nano Mater. 4, 43 (2021) | full_text | corrected |
| C-008 | Auzelle et al., Density control of GaN nanowires at the wafer scale using self-assembled SiNx patches on sputtered TiN(111), Nanotechnology 34, 375602 (2023) | full_text | confirmed |
| C-009 | Wehbe et al., Demonstration of grain reorientation during GaN early stage coalescence grown by novel pendeo-epitaxy approach, J. Appl. Phys. 136, 224302 (2024) | abstract | confirmed |
| C-010 | Jeon et al., TiN/Al ohmic contacts to N-face n-type GaN, Appl. Phys. Lett. 94, 042102 (2009) | abstract | confirmed |
| C-011 | Zhu et al., Remote plasma-enhanced ALD of metallic TiN films with low work function and high uniformity, J. Vac. Sci. Technol. A 36, 041501 (2018) | abstract | confirmed |
| C-012 | Wölz et al., Epitaxial growth of GaN nanowires with high structural perfection on a metallic TiN film, Nano Lett. 15, 3743 (2015) | abstract | confirmed |
| C-013 | Henriques et al., Selective area growth of GaN µ-platelets on graphene, Cryst. Growth Des. (2024) | abstract | confirmed |
| C-014 | Zúñiga-Pérez et al., Polarity in GaN and ZnO: theory, measurement, growth, and devices, Appl. Phys. Rev. 3, 041303 (2016) | abstract | corrected |

## Appendix C: Limits of this review

Raw data are not available. Several references were read as abstracts only; [56] and [48] as arXiv preprints. Some publisher and repository hosts were blocked by the session's network settings. References not listed in Appendix B were checked at most for their bibliographic record. Values read from plots carry the stated reading uncertainty. No claim depends on missing supplementary material.
