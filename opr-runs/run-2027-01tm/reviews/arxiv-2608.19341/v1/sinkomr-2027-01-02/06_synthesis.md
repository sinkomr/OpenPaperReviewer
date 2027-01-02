# Review of "Cumulative X-ray Damage in Bismuth Selenide Examined by Simultaneous TXM and XRD"

| | |
|---|---|
| Paper | arXiv:2608.19341v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports simultaneous X-ray imaging and diffraction of Bi2Se3 under repeated XFEL pulses, and claims fast hole drilling by vaporization, then slow grain refinement to the nanometre scale that feeds back to accelerate damage. The data show that a hole opens within about 100 pulses, that transmission and diffraction orientations keep changing for many pulses, that the heat-flow estimate of temperatures above 1600 K is sound with margin, and that three textures exist around a crater. The nanocrystalline result does not stand: the fitted sizes in Fig. 4a are mostly about 0 nm, while the raw diffraction peaks in Fig. 4b do not broaden at all, which rules out nanometre grains for the dominant diffracting material. The grain-boundary feedback mechanism has no measurement behind it. Six references also do not resolve to the works listed.

**In plain language.** The experiment shows that intense X-ray pulses punch a hole in this crystal and keep altering what is left. It does not show that the crystal turns into nanometre-sized grains, which the paper's own diffraction traces argue against. The idea that this makes later damage faster is a guess that was not tested.

## 2. What the paper establishes

- Paired per-pulse imaging and diffraction over a long series (A-01).
- A hole within about 100 shots at all four exposures (B-01).
- Diffraction features that keep changing to about 27,000 shots (B-07), with unchanged peak widths and positions in the selected traces (D-05). New orientations appear (D-01, in part).
- Surface temperatures above 1600 K and cooling within the 33 ms gap, as a model result confirmed here by an energy-density estimate (C-02).
- Three distinct SEM textures around a crater (E-01).
- Methods done well: per-pulse energy monitoring, a CeO2 reference for geometry and instrumental width, stated limits of the thermal model, and raw diffraction traces and scattered data shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The nanocrystalline transformation is not supported and conflicts with the raw diffraction (D-02, D-03, D-04, D-06)

Fig. 4a shows fitted "grain sizes" of about 0 nm after roughly 12 s (29 %) and 1 s (100 %), with isolated jumps to 5-55 nm; nothing reaches a micron. A size below an interatomic distance is not a crystallite size. Over the same shots the peaks in Fig. 4b stay 0.18-0.33° wide (measured from the rendered figure, line width included), and the text says broadness is unchanged. The Scherrer relation D = Kλ/(β cos θ), with K = 0.9, λ = 1.278 Å and 2θ ≈ 35°, turns those widths into lower bounds of about 21 nm (widest) to 38 nm (narrowest). Grains of 10 nm would give 0.7° and grains of 1 nm about 7°. Fig. 5a also shows discrete spots, whereas about 10¹⁰ grains of 10 nm in the probed volume would give smooth rings. The dose comparison (D-04), the quoted values (D-03) and the "boundary-density effect" (D-06) rest on these sizes. The cause of the fitted values cannot be identified from the paper. A minority population of very fine grains is not excluded. Ref. 18 [C-001] gave a rough estimate of sub-micrometre to tens of micrometres for rotating grains in the same material at a much lower fluence.

![Fig. 4 of the paper: fitted grain sizes and raw diffraction traces](figures/fig4.png)

*Compare the near-zero values in (a) with the equally narrow peaks at shots 0 and 27,000 in (b). From Fig. 4 of Parsons et al., arXiv:2608.19341v1; CC BY 4.0; cropped and resized.*

Resolution: show peak widths against the CeO2 widths, example WH plots and the number of excluded fits; or examine the irradiated rim with TEM or EBSD.

#### I-2: No evidence for a grain-boundary feedback that accelerates damage (F-02)

No plotted quantity shows boundaries speeding up damage: the transmission curves of Fig. 3 level off after breakthrough (the delayed rise at low exposure is what a thinning slab gives without feedback, as in Fig. 8), and the peaks do not broaden. X-ray absorption at fixed composition and density does not depend on grain size, and the heat is long gone before the next pulse in the paper's own model. The text words the mechanism as expected and likely (p. 6), but the abstract states it as demonstrated. Resolution: a damage-rate comparison between single-crystal and nanocrystalline samples at matched fluence.

### 3.2 Major

#### I-3: Mechanisms are inferred, not measured (B-02, B-03, E-02, F-01)

The hole is seen; that it forms by vaporization comes from a model without mass transport, with melt ejection and fracture open. Changing slopes in Fig. 3 are also what the paper's single-mechanism model (Fig. 8) produces. The three SEM textures differ in position, but no thermal history is assigned to them. Slow change over many pulses is shown; the amount of refinement and the timing of sputtering are not.

#### I-4: The model comparisons do not validate the thermal modelling (B-04, F-05)

No figure overlays model and data. The one plotted model (Fig. 8, 43 µm, 100/50/20 %) differs from Fig. 3 by up to about a factor of seven at early shots (0.07 vs 0.49 at shot 2), and the thermal model's 16-20 µm per pulse differs from the 12 µm used for the fit. No model predicts grain size.

#### I-5: Novelty relative to the paper's own ref. 18 (A-02, F-06)

Ref. 18 [C-001] already combined TXM and XRD on Bi2Se3 at an XFEL, with grain-boundary formation and simulations. The advance here (single pulses, longer series, another facility) should be stated as such.

#### I-6: Implications for topological transport are unsupported (F-03, F-04, G-03)

No transport or coherence is measured. The four works cited for the grain-boundary transport trend are a single-crystal study [C-004], a surface-disorder calculation [C-003] and two electronic-structure calculations [C-017, C-018]; none shows it. The paper's separate citation of one polycrystalline film [C-005] fits the direction but gives no trend.

## 4. Minor and cosmetic points

- A-03: 4096 pixels of 15 µm at 444 mm cannot cover 22-45°.
- A-04: the spot is given as 15 µm and as 50 µm; Methods and models use 50 µm, and the heating conclusion survives either.
- A-05: 118 nm effective pixels cannot give 100 nm resolution.
- B-05: Fig. 2 cannot test the pulse counts. B-06: streaks are present at shot 1.
- C-01: 13.47 µm is a model input. C-03: depths depend on inputs. C-04: a formation enthalpy (213 kJ/kg) is used to atomize the vapor; vapor temperatures may be too high, thresholds and depths are unaffected. C-05: diffraction does not show prior melting.
- D-01: single-crystal start not characterized. D-07: microstrain change never shown.
- E-03, E-04: no SEM size procedure; amorphousness not shown by SEM.
- G-01: refs. 2, 3, 9, 21, 23, 44 do not resolve to the listed works. G-02: "cm⁻²" should be a volume density and 20 nm is a film size. G-04: ref. 20 is not about ablation. G-05: overstated. G-06: ref. 31 is neutron damage, not ablation. G-07: an extrapolation.
- Also: refs. 15 and 17 have wrong DOIs (correct: 10.1063/5.0164950 [C-015], 10.1038/s41566-017-0029-8 [C-016]); the text cites Fig. 2 for damage curves that are in Fig. 3; exposure 20 vs 29 %; thickness 40 vs 43 µm; two different beamtime numbers.

## 6. References

Refs. 20 and 31 do not support their use [C-002, C-007]; refs. 7, 12 and 28 do not show the transport trend [C-004, C-017, C-018]; refs. 35, 36 and 29 support narrower statements [C-003, C-005, C-006]; ref. 18 supports the method lineage and undercuts the novelty statement [C-001]. Refs. 36, 29 and 28 were read as abstracts only. For refs. 2, 3, 9, 21, 23 and 44 the listed DOIs lead to other works [C-008 to C-013]; a title search found ref. 3's title in another journal [C-014] and found nothing for the other five.

## 7. Methods

Sound: incident-energy monitoring, CeO2 calibration, stated model limits, raw data shown. Gaps: the WH analysis (no widths, fits or exclusion counts), beam profile and fluence, model-data comparison, inconsistent geometry and sample bookkeeping, no repeat statistics, no data or code statement.

## 8. What would settle the open questions

1. Peak widths against shot number with CeO2 widths, and example WH plots (with item 2, resolves the Critical findings).
2. A damage-rate comparison of single-crystal and fine-grained samples, or withdrawal of the feedback claim to a hypothesis (resolves I-2).
3. TEM or EBSD and EDS of the irradiated rim.
4. A measured beam profile and one table of samples, runs and conditions.
5. Model and data overlaid, with a complete energy budget.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: per-pulse TXM and XRD | established |
| B-02: hole by vaporization within 100 pulses | established in part |
| C-02: above 1600 K with cooling | established |
| D-02: micron to nanocrystalline | contradicted |
| E-01: three morphologies | established |
| E-02: distinct thermal histories | established in part |
| F-01: slower refinement and sputtering | established in part |
| F-02: grain-boundary feedback | not established |
| F-06: general methodology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | per-pulse TXM and XRD over 27,000 pulses | 1 | Supported |  | High |
| A-02 | simultaneous measurement not yet achieved | 2 | Contradicted | Major | High |
| A-03 | XRD angular coverage | 1 | Contradicted | Minor | High |
| A-04 | 15-µm spot | 1 | Contradicted | Minor | Medium |
| A-05 | 100 nm resolution | 1 | Contradicted | Minor | High |
| B-01 | hole within 100 shots | 1 | Supported |  | High |
| B-02 | drilling by vaporization | 2 | Partially Supported | Major | Medium |
| B-03 | slopes show distinct pathways | 2 | Unsupported | Major | High |
| B-04 | model matches transmission | 2 | Unsupported | Major | Medium |
| B-05 | drill-through pulse count | 1 | Unsupported | Minor | High |
| B-06 | lines are ejected melt | 2 | Unsupported | Minor | Medium |
| B-07 | changes continue to 27,000 | 1 | Supported |  | Medium |
| C-01 | FEM confirms 13.47 µm | 1 | Partially Supported | Minor | High |
| C-02 | above 1600 K, cools between pulses | 1 | Supported |  | Medium |
| C-03 | vaporized and melted depths | 1 | Partially Supported | Minor | Medium |
| C-04 | atomization energy in model | 1 | Unsupported | Minor | Medium |
| C-05 | re-solidification confirmed | 1 | Partially Supported | Minor | Medium |
| D-01 | single crystal to spotty ring | 1 | Partially Supported | Minor | Medium |
| D-02 | micron to nanocrystalline | 2 | Contradicted | Critical | High |
| D-03 | quoted grain sizes | 2 | Contradicted | Major | High |
| D-04 | faster at higher flux | 2 | Unsupported | Major | High |
| D-05 | widths and 2θ unchanged | 1 | Supported |  | High |
| D-06 | boundary-density effect | 2 | Unsupported | Major | High |
| D-07 | microstrain change | 2 | Unsupported | Minor | High |
| E-01 | three SEM morphologies | 1 | Supported |  | High |
| E-02 | morphologies reflect thermal histories | 2 | Partially Supported | Major | Medium |
| E-03 | SEM sizes | 1 | Partially Supported | Minor | Medium |
| E-04 | sputter implies melting | 1 | Partially Supported | Minor | Medium |
| F-01 | slower refinement and sputtering | 2 | Partially Supported | Major | Medium |
| F-02 | grain-boundary feedback | 3 | Unsupported | Critical | High |
| F-03 | transport suppression | 2 | Unsupported | Major | High |
| F-04 | what limits coherence | 3 | Unsupported | Major | High |
| F-05 | model validated by agreement | 2 | Unsupported | Major | High |
| F-06 | general methodology | 2 | Partially Supported | Major | High |
| G-01 | applications citations | 1 | Unsupported | Minor | High |
| G-02 | Sahu numbers | 1 | Partially Supported | Minor | Medium |
| G-03 | transport trend citations | 2 | Unsupported | Major | Medium |
| G-04 | Lee citation | 1 | Contradicted | Minor | High |
| G-05 | Coulomb explosion citation | 1 | Partially Supported | Minor | Medium |
| G-06 | Park ablation citation | 1 | Contradicted | Minor | High |
| G-07 | surface-state regeneration | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Katagiri et al., X-ray induced grain boundary formation and grain rotation in Bi2Se3, Scripta Materialia 256, 116416 (2025) | full_text | confirmed |
| C-002 | H. C. Lee, Theoretical study of x-ray absorption of three-dimensional topological insulator Bi2Se3, Phys. Rev. B 83, 193107 (2011) | full_text | confirmed |
| C-003 | V. Sacksteder et al., Modification and control of topological insulator surface states using surface disorder, Phys. Rev. Applied 3, 064006 (2015) | full_text | confirmed |
| C-004 | O. Chiatti et al., 2D layered transport properties from topological insulator Bi2Se3 single crystals and micro flakes, Scientific Reports 6, 27483 (2016) | full_text | confirmed |
| C-005 | P. Sahu et al., Weak antilocalization and low-temperature characterization of sputtered polycrystalline bismuth selenide, Appl. Phys. Lett. 112, 122402 (2018) | abstract | confirmed |
| C-006 | B. L. Oksengendler et al., Features of radiation physics of topological insulators, J. Surface Investigation 18, S298 (2024) | abstract | confirmed |
| C-007 | J.-S. Park et al., High-energy synchrotron x-ray techniques for studying irradiated materials, J. Mater. Res. 30, 1380 (2015) | full_text | confirmed |
| C-008 | Record at the DOI listed for ref. 2: Nandi et al., Defect-engineered 2D Bi2Se3-based broadband optoelectronics, Materials Horizons (2025) | abstract | confirmed |
| C-009 | Record at the DOI listed for ref. 3: Emami Moghaddam et al., a study of Lactobacillus acidophilus with CdS nanoparticles, Materials Chemistry and Physics (2022) | metadata | unverified |
| C-010 | Record at the DOI listed for ref. 9: Liu et al., Thermoelectric Ag-doped Bi2Se3 heterostructure films, Advanced Materials Technologies (2025) | abstract | confirmed |
| C-011 | Record at the DOI listed for ref. 21: Kim et al., Topological insulator bismuth selenide grown on black phosphorus, J. Mater. Chem. C (2021) | abstract | confirmed |
| C-012 | Record at the DOI listed for ref. 23: Noureen et al., Tailoring Bi2Se3 topological insulator for visible-NIR photodetection, ACS Appl. Mater. Interfaces (2024) | abstract | confirmed |
| C-013 | Record at the DOI listed for ref. 44: Zhang et al., High-responsivity topological insulator Bi2Se3 photodetector, ACS Nano (2016) | abstract | confirmed |
| C-014 | Batool et al., Synthesis, structural, optical, and dielectric properties of novel barium-doped bismuth selenide, J. Mater. Sci.: Mater. Electron. (2022) | metadata | unverified |
| C-015 | Joshi et al., Observation of laser ablation of silicon as a function of pulse length at constant fluence via time-resolved x-ray spectroscopy, Physics of Plasmas (2023) | abstract | confirmed |
| C-016 | Kang et al., Hard X-ray free-electron laser with femtosecond-scale timing jitter, Nature Photonics (2017) | abstract | confirmed |
| C-017 | M. Hasan and M. A. Majidi, Electronic structure of 9 quintuple layers Bi2Se3 within density functional theory, IOP Conf. Ser. Mater. Sci. Eng. 902, 012061 (2020) | full_text | confirmed |
| C-018 | S. K. Mishra et al., Electronic structure and thermoelectric properties of bismuth telluride and bismuth selenide, J. Phys.: Condens. Matter 9, 461 (1997) | abstract | confirmed |
| C-019 | Correction notice for ref. 25 (Medvedev), Appl. Phys. B (2019) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code; grain sizes and widths were read from rendered figures (widths include drawn line width, about ±0.05°).
- NIST, Wikipedia, NIST WebBook and the detector maker's pages could not be reached, so the attenuation depth, thermochemical values and detector specification were not checked against sources. The remark on the size of the atomization energy is recollection.
- Refs. 36, 29 and 28 were read as abstracts only. The record at ref. 3's listed DOI, the other-journal match for its title [C-009, C-014] and the correction to ref. 25 [C-019] were checked as bibliographic records only, so citation verification is partial. Several sources were read as preprints or a repository manuscript, including ref. 31, on which G-06 rests.
- Background references were checked only for their records. The Phase 1 ad hoc checklist items are unverified judgement.
- The published version of ref. 18 was not opened; its preprint was.
