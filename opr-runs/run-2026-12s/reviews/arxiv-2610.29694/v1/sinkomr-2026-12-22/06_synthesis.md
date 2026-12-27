# Review of "Effect of Annealing on Maze Domains in Topological Insulator - Magnetic Multilayer Heterostructures"

| | |
|---|---|
| Paper | arXiv:2610.29694, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper anneals a Bi2Se3/Ta/[Pt/CoB/Ru]x6 stack and reports that the multilayer stays magnetically robust to 350 °C while the Bi2Se3 degrades, and that about 200 °C gives better-ordered domains and skyrmion nucleation with little damage to the topological insulator. The data do show Bi2Se3 degradation at 350 °C, retained perpendicular anisotropy with about 20 % higher saturation magnetisation, and a domain period roughly 35-40 % smaller in the annealed image. The robustness, barrier, skyrmion and mechanism statements are stronger than the evidence. The most important reason is that several readings rest on untested assumptions: the neutron fit shares one nuclear profile between 20 and 350 °C although the paper's own X-ray data show the multilayer peak weakening, the domain result rests on one image per state, and the skyrmion identification has no chirality test or shown control.

**In plain language.** Heating this layered film damages the special material underneath it, while the magnetic layers on top largely survive. A moderately heated piece showed a finer magnetic stripe pattern than an unheated one. Whether the small round features are true skyrmions, and why heating changed the pattern, has not been shown.

## 2. What the paper establishes

- Bi2Se3 is structurally degraded after annealing to 350 °C (A-01, A-02, A-04), shown with a substrate-normalised XRD overlay.
- Perpendicular magnetic anisotropy survives 350 °C (B-01) and Ms rises by roughly 20 % (B-02); the anisotropy field is unchanged.
- The neutron spin asymmetry is essentially unchanged to about 200-250 °C (C-01). Measuring one piece in situ after each anneal step is a strong design.
- The annealed and as-grown domain images differ in period by roughly 35-40 % (E-02; checked with this review's own FFT), with similar out-of-plane loops (E-05).
- The companion torque result is reported as stated (A-09).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The neutron model assumes structural stability (B-06)

The text says the multilayer XRR is very similar at all temperatures and uses this to share one nuclear profile. In Fig. S2(b) the multilayer reflection near 4.9° drops by a factor of about 2.5 after 350 °C. With that constraint, χ² ≈ 6.8 and large errors above Q = 0.1 Å⁻¹, the fit cannot test for structural change, and what it says about interfaces (C-05, B-05) stays open. Resolve with free nuclear profiles, an XRR co-fit, posteriors, and a chemical depth profile.

#### I-2: Robustness and barrier claims are broader than the data (D-01, D-02)

At 350 °C the fitted top CoB layer loses its remaining moment, so "magnetically robust" holds only as retained PMA and retained moment in the lower layers after short 5 min steps. Suppression of interdiffusion by Ta is not tested: there is no buffer-free control, no chemical profile, and the nuclear profile was not allowed to differ between the two fitted states. The bottom layer stays at about 60-67 % of the middle layers throughout.

#### I-3: Damage to the topological insulator at 200 °C and device suitability (E-01, D-06)

Fig. 2(a) shows a strong (003) reflection at 200 °C, but in Fig. S2(a) (003), (006) and (009) stand about 2-4 times lower above the curve floor than as grown, while (0012) to (0021) do not weaken appreciably. Offsets are not stated, so this needs a normalised overlay. No transport, spectroscopy or torque measurement after annealing is reported, so suitability for devices is not shown.

#### I-4: Domain ordering rests on one image per state (E-03)

Field history, anneal history of the imaged piece and number of fields of view are not stated, and only one temperature was imaged. The finer, relatively sharper period is real in the two images; that annealing caused it reproducibly, and that 200 °C is optimal, is not shown.

#### I-5: Skyrmion identity, the control and priority (E-06, E-07, E-08, E-12)

Compact domains survive to near saturation, but trivial bubbles can too. No chirality or DMI measurement is given, the control that failed to nucleate is not shown, and "first documented observation" depends on the identification.

## 4. Minor and cosmetic points

- A-03: the supplement places the Se loss at the van der Waals gap, but this review's structure-factor calculation reproduces the plotted fall of (003) only when the central Se of the quintuple layer is removed; removing the gap-side Se raises (003).
- A-05: in a periodic crystal 00l positions depend only on c, and (0015) and (0021) also shift rightwards; the mixed shifts point to mixed or disordered phases.
- A-06: AFM cannot identify Bi-Se phases.
- A-07: Table S1 coefficients do not reproduce Fig. S1; a rough vacuum's total pressure does not hold Se on the surface.
- A-08: onset near 200 °C could not be checked in the cited sources.
- B-03: unchanged Hk with higher Ms means Keff rose about 20 %.
- B-04: Eq. (1) is missing a factor of 2.
- B-05: the improved Co/Pt interface is not probed; CoPt alloying [C-010] or changes in CoB would also raise Ms or Ki.
- C-02, C-03, C-04, C-06: profile change, top-layer loss, oxidation and bottom-layer gain need uncertainties or tests.
- C-05: the collapse of magnetic roughness from 5.0 to 0.1 Å is not established.
- C-07, C-08: ±3 % and ±4 % are not supported by the plotted errors.
- C-09 (cosmetic): α needs 10⁻⁶.
- D-03, D-04, D-05: priority, wider-literature agreement and the device-limit statement need narrowing.
- E-09: DMI was not measured; the sharpening and Ki increase invoked were obtained for 350 °C, not the imaged 200 °C state.
- E-04, E-10, E-11: absolute FFT widths, one citation's scope, and the mechanism citation.
- Also: the sketch and caption say Co where the text says CoB; the data DOI is "tbc".

## 6. References

Twenty DOIs or records matched; no retraction or correction was reported by the lookup. At abstract level, [43] does not support the use made of it (E-11); [41] supports part of its sentence; [12] and [39] support the barrier idea in other systems; [8] and [31] could not be judged; [24], [25], [30], [42], [44], [45] are consistent with their use; the abstracts of [29] and [32] were not obtained. Most other references were not record-checked.

## 7. Methods

In situ PNR and substrate-normalised XRD are good practice. Gaps: shared nuclear profile and χ² ≈ 6.8 without a parameter table; no normalised XRD at 200 °C; single images without field protocol; anneal histories not matched across techniques; data repository DOI missing.

## 8. What would settle the open questions

1. Refit PNR with free nuclear profiles and co-fitted XRR, with posteriors (I-1, I-2).
2. Cross-section STEM-EDS/EELS at 20, 200, 350 °C, plus a buffer-free control (I-1, I-2).
3. Replicated domain imaging with a fixed demagnetisation protocol, control field series, and two-azimuth XMCD or a DMI measurement (I-4, I-5).
4. Same-piece normalised XRD and transport or ARPES at 200 °C (I-3).
5. Structure-factor inputs or a refinement of the 00l intensities (A-03).

There are no Critical findings; items 1-3 resolve most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: multilayer magnetically robust to 350 °C | established in part |
| A-01: Bi2Se3 epilayer deteriorates | established |
| E-03: about 200 °C improves domain ordering | established in part |
| E-06: field-induced skyrmion nucleation | established in part |
| E-01: minimal damage to the TI at 200 °C | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epilayer deteriorates | 1 | Supported | none | High |
| A-02 | Loss of (003) at 350 °C | 1 | Supported | none | High |
| A-03 | Site of Se loss | 2 | Unsupported | Minor | Medium |
| A-04 | Loss of crystallinity | 1 | Supported | none | High |
| A-05 | Origin of the (006) shift | 2 | Contradicted | Minor | High |
| A-06 | AFM features | 2 | Partially Supported | Minor | Medium |
| A-07 | Pressure against Se vapour pressure | 1 | Unsupported | Minor | Medium |
| A-08 | Damage beyond about 200 °C (cited) | 1 | Cannot Evaluate | Minor | Low |
| A-09 | Earlier terracing and torque results | 1 | Supported | none | Medium |
| B-01 | PMA retained | 1 | Supported | none | High |
| B-02 | Ms increase | 2 | Supported | none | Medium |
| B-03 | Anisotropy unchanged | 2 | Partially Supported | Minor | High |
| B-04 | Anisotropy relation | 1 | Contradicted | Minor | High |
| B-05 | Improved Co/Pt interface | 2 | Unsupported | Minor | Medium |
| B-06 | XRR of the multilayer unchanged | 2 | Contradicted | Major | High |
| C-01 | Spin asymmetry stable to 250 °C | 1 | Supported | none | Medium |
| C-02 | Magnetic profile changed | 1 | Partially Supported | Minor | Medium |
| C-03 | Top-layer magnetism lost | 2 | Partially Supported | Minor | Medium |
| C-04 | Oxidation | 2 | Unsupported | Minor | Medium |
| C-05 | Interface sharpening | 2 | Unsupported | Minor | Medium |
| C-06 | Bottom layer gains moment | 2 | Partially Supported | Minor | Medium |
| C-07 | PNR and SQUID agree | 2 | Partially Supported | Minor | High |
| C-08 | Increase without top layer | 2 | Partially Supported | Minor | Medium |
| C-09 | Conversion constant | 1 | Contradicted | Cosmetic | High |
| D-01 | Multilayer robust to 350 °C | 2 | Partially Supported | Major | Medium |
| D-02 | Ta suppresses interdiffusion | 2 | Unsupported | Major | Medium |
| D-03 | First PNR demonstration | 2 | Unsupported | Minor | Medium |
| D-04 | Robust to at least 200 °C | 2 | Partially Supported | Minor | Medium |
| D-05 | Device limit set by Bi2Se3 | 2 | Unsupported | Minor | High |
| D-06 | Suitability for devices | 2 | Unsupported | Major | High |
| E-01 | Minimal damage to the TI at 200 °C | 2 | Partially Supported | Major | Medium |
| E-02 | Domain width reduced | 2 | Supported | none | Medium |
| E-03 | Annealing improves domain ordering | 2 | Partially Supported | Major | Medium |
| E-04 | Narrower FFT peak by 20 % | 2 | Partially Supported | Minor | Medium |
| E-05 | Hysteresis unchanged | 1 | Supported | none | Medium |
| E-06 | Skyrmion nucleation | 2 | Partially Supported | Major | Medium |
| E-07 | Stability implies topology | 2 | Unsupported | Major | High |
| E-08 | No skyrmions in the control | 2 | Cannot Evaluate | Major | High |
| E-09 | DMI as the cause | 2 | Unsupported | Minor | High |
| E-10 | Annealing aids nucleation elsewhere | 1 | Partially Supported | Minor | Medium |
| E-11 | Sharpening implies more DMI | 2 | Unsupported | Minor | Medium |
| E-12 | First skyrmions in TI/HM-FM stack | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wells A W J, Shepley P M, Marrows C H, Moore T A, Effect of interfacial intermixing on the Dzyaloshinskii-Moriya interaction in Pt/Co/Pt, Phys. Rev. B 95, 054428 (2017) | abstract | confirmed |
| C-002 | Brereton B A et al., Tailoring ultrathin magnetic multilayers at terraced topologically insulating interfaces for perpendicularly magnetized domains, Phys. Rev. Materials 10, 064413 (2026) | abstract | confirmed |
| C-003 | Pan Q et al., Efficient Spin-Orbit Torque Switching of Perpendicular Magnetization using Topological Insulators with High Thermal Tolerance, Adv. Electron. Mater. 8, 2200003 (2022) | abstract | confirmed |
| C-004 | Zhang S et al., Creation of a thermally assisted skyrmion lattice in Pt/Co/Ta multilayer films, Appl. Phys. Lett. 113, 192403 (2018) | abstract | confirmed |
| C-005 | Wang X et al., Manipulating density of magnetic skyrmions via multilayer repetition and thermal annealing, Phys. Rev. B 104, 064421 (2021) | abstract | confirmed |
| C-006 | Hait S et al., Temperature-Dependent Spin-Orbit Torque Generation in Perpendicularly Magnetized Topological Insulator-Magnetic Multilayer Heterostructures, arXiv:2608.15232 (2026) | abstract | confirmed |
| C-007 | Puthran S et al., A comprehensive experimental and DFT analysis on thermoelectric properties of Sb, Te co-doped Bi2Se3 polycrystals, J. Mater. Sci. 59, 11817 (2024) | abstract | confirmed |
| C-008 | Chen J et al., Evidence for Magnetic Skyrmions at the Interface of Ferromagnet/Topological-Insulator Heterostructures, Nano Lett. 19, 6144 (2019) | abstract | confirmed |
| C-009 | Wu H et al., Ferrimagnetic Skyrmions in Topological Insulator/Ferrimagnet Heterostructures, Adv. Mater. 32, 2003380 (2020) | abstract | confirmed |
| C-010 | Tan H K et al., Intermixing Induced Anisotropy Variations in CoB-based Chiral Multilayer Films, arXiv:2107.11034 (2021) | abstract | confirmed |
| C-011 | McCluskey A R, Caruana A J, Kinane C J et al., Advice on describing Bayesian analysis of neutron and X-ray reflectometry, J. Appl. Cryst. 56, 12 (2023) | abstract | confirmed |
| C-012 | Zhang X et al., Ultralow Electrical Current Driven Field-Free Spin-Orbit Torque Switching of Magnetic Tunnel Junctions by Topological Insulators, Adv. Electron. Mater. 11, 2500022 (2025) | abstract | unverified |
| C-013 | Jalil A R et al., Engineering Epitaxial Interfaces for Topological Insulator - Superconductor Hybrid Devices with Al Electrodes, Adv. Quantum Technol. 8, 2400343 (2025) | abstract | confirmed |
| C-014 | Bansal N et al., Thin Solid Films 520, 224 (2011) | metadata | unverified |
| C-015 | He L et al., J. Appl. Phys. 109, 103702 (2011) | abstract | confirmed |
| C-016 | Sapkota Y R, Mazumdar D, Thin Solid Films 727, 138676 (2021) | metadata | unverified |

## Appendix C: Limits of this review

- Outside sources were read at abstract level only (for [29] and [32] only the record); full texts of [8], [31], [32] and others were not obtained. The NIST and Wikipedia vapour-pressure pages were blocked by the session's network settings, so selenium handbook values are not verified.
- The research data repository has no DOI and the ISIS data were not opened; no fit was rerun.
- Values read from plots carry the reading errors stated; the structure-factor and FFT checks are this review's own approximate calculations (kinematic, published image panels).
- Most references without printed identifiers were not record-checked.
