# Review of "Strain-Mediated Lattice Reconstruction Enhances Ferromagnetism in Cr2Ge2Te6/WTe2 van der Waals Heterobilayers"

| | |
|---|---|
| Paper | arXiv:2604.13640, v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version (doi:10.1021/acs.nanolett.6c00201), which was not reviewed |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports anomalous Hall signals in five annealed Cr2Ge2Te6(CGT)/WTe2 devices that persist above the 61 K Curie temperature of CGT, with larger coercive fields, and attributes this to WTe2-induced lattice distortion of CGT. The raw Hall loops do show magnetism-related signals at 80-90 K and coercivities above a pristine reference. The "more than twofold" increase rests on one device, the Table 1 Curie temperatures do not follow from the stated criterion, and the strain mechanism is not demonstrated: the computed strain is about what a commensurate model cell would impose (our inference), the measured strain is one small uncalibrated gradient, and parts of the calculations disagree with each other. Two CGT/WTe2 studies that the paper cites, with no anneal described, saw proximity signals vanish at the usual CGT Curie temperature; the paper does not discuss why its result differs.

**In plain language.** Stacking a magnet on another layered material, then heating the stack, appears to keep it magnetic to higher temperatures than usual. In the paper's table, the temperature more than doubles in only one of five samples. The explanation, that the magnet is stretched, has not been shown by the measurements or by the computer models.

## 2. What the paper establishes

- Hysteretic or step-like anomalous Hall signals appear in all five devices (B-01), with switching at 80-90 K in several (B-02), and signal at 90 K or above in every device (B-03).
- Coercive fields at 10 K of 46-170 mT, setting aside the FL value, exceed about 20 mT for pristine CGT (B-06).
- Stray fields from CGT are far too weak to mimic the signal (C-02), and annealing isolated CGT leaves its coercivity unchanged (C-03). The graphene micromagnetometer is a well-chosen control.
- The AHE cannot be explained by WTe2 magnetism without an enhanced order in CGT or an interface phase (C-05).
- The imaged interfaces (3L, FL, bulk) are layered with no interdiffusion detectable by EDS (A-04, A-05).
- Out-of-plane remanence is present (C-07). The Hall-angle values are correctly derived (B-11).
- DFT predicts electron transfer of about 2e13 cm^-2 into CGT in the model cell (D-01).
- The computed strain effect on exchange is large within the model cell (D-06), though not its origin in the devices.
- Also supported: the device set (A-01), absence of oxide Raman features in the spectra shown (A-02), the parallel-channel conductivity argument (B-13) and the Ge-content comparison (F-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The strain mechanism is not demonstrated (E-01, E-02)

Title, abstract and conclusions say proximity-induced lattice distortion enhances exchange and anisotropy, and call this a design strategy. No experiment varies strain or links it to TC across devices. The one structural measurement (I-4) and the calculations (I-5, I-6) do not carry it. CGT/WTe2 stacks without a described anneal showed no TC increase [C-001; C-002, preprint], while annealing CGT on sputtered W is reported to raise TC through interfacial bonding [C-008, preprint]. The mechanism remains a possible hypothesis: DFT work also finds CGT exchange sensitive to strain [C-013]. Resolving it needs measured interface strain in enhanced and non-enhanced stacks.

### 3.2 Major

#### I-2: Curie temperatures and the "twofold" figure (B-04, B-05)

In Table 1 only the FL device (155 K, ratio 2.4 to 65 K) doubles TC; the other four are 93-105 K (1.4-1.6). FL is also the only unencapsulated device. TC is defined as where Delta R_AH vanishes, yet Fig. 4a shows bulk signal to 145 K against a quoted 105 K, and FL signal at 180 K against 155 K. The 1L value is extrapolated beyond its last point at 90 K. The tails, if counted, would raise the bulk value, so enhancement above 90 K is not in question. A stated criterion applied to all devices, and a second encapsulated few-layer device, would resolve this.

#### I-3: Processing and interfacial alternatives are not excluded (C-04, C-06)

The annealing control contains no WTe2, so it cannot test a reaction at the interface. EDS limits intermixing only at its resolution. The closest prior result with a large TC increase attributes it to W-Te bonding formed on annealing [C-008, preprint]. The same material pair without a described anneal shows TC at about 60 K [C-001; C-002, preprint]. That an anneal-activated interface explains the present data is a hypothesis; a matched unannealed device would test it. It would be disfavoured if unannealed stacks showed the same TC.

#### I-4: Charge conduction and the structural evidence (D-02, D-04)

CGT conduction is a DFT result; no measurement separates it from WTe2 conduction, and the device Rxx(T) ranges from metallic (bulk WTe2) to flat (1L) and rising on cooling (2L), though not monotonically with thickness. The STEM strain is 0.8% from one image, a near-linear gradient over 42 atomic planes with no relaxation, no drift correction and no uncertainty, a quarter of the computed 3.4% (the SI notes it had not fully relaxed).

#### I-5: The computed strain and exchange results (D-03, D-05, D-06)

The DFT expansions (2.29% and 4.45%) match, in sign, order and mean size, the mismatch between a rectangular CGT cell (6.83 × 11.83 Å) and a 2×2 WTe2 cell (6.95 × 12.50 Å): +1.8% and +5.6%, calculated from [C-012, C-013]. That this cell was used is an inference; the paper states none, while the devices have uncontrolled twist (imaging zone axes differ by 12-15 deg). The computed TC (about 175 K) is near the FL value but far above the other four. Within the model, distortion still dominates over doping. At zero doping Fig. S16 gives J1, J2, J3 = 4.32, -0.31, -0.83 meV, against 4.66, +0.11, +0.11 in Table S2.

#### I-6: The anisotropy argument (C-08, D-07)

The paper argues that doping alone would soften or reorient PMA and is thus incompatible with the observed PMA. Softening is confirmed, but its own Fig. 5c keeps pristine CGT perpendicular at 2e13 cm^-2 (about +60 µeV, from 131; sign change near 3.5e13), and the DFT of the cited work changes sign above 3e14 cm^-2 [C-003]. The carrier sign is also unclear: Fig. S16 defines negative as hole doping and p. 16 calls the Fig. 5c trend hole doping, whereas the interface donates electrons.

## 4. Minor and cosmetic points

- A-03, A-06: WTe2 was not imaged in the 1L and 2L devices, against "in each device" and "across all devices".
- B-07: Hc ratios to the reference are 2.3-17, not an order of magnitude.
- B-08: Hc = 335 mT cannot be read from the FL 10 K loop of Fig. 3c.
- B-09: T0 is about 23±3 K from Fig. 4c, not 53 K; 53 K matches a base-10 logarithm.
- B-10: an exponential in T does not identify thermal activation.
- B-12: the 1L Delta R rise is not explained by its flat Rxx.
- B-14, B-15: the curves are pinned at 65 K by normalization; FL departs from the collapse.
- C-01: no data behind the annealed-flake resistance control.
- F-01: one cited CGT/TI work has Hall tangents (0.007-0.013) 15-60 times those of four devices [C-009]; only lower values elsewhere would be comparable [C-010].
- D-08: no separate distorted-plus-doped calculation is shown, though distorted CGT alone is already close to the heterostructure.
- F-02: two of the three cited Pt/Ta studies report TC equal to bulk, not 10-20 K higher [C-005, C-006].
- E-03 and F-03 could not be evaluated.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[20] supports its use. [22] supports reorientation only at much higher density. [28] and [29] support "not demonstrated", but the paper does not discuss why the same pair showed no increase there. [39] and [40] do not support the TC increase attributed to them; [37] does not support "comparable" Hall angles; [35] does only through a lower value it quotes from another study. [42] supports the TC increase; no Hall angle is stated in its preprint. [36], [41], [34] and [38] were read as abstracts only.

## 7. Methods

Raw Hall loops for all devices and the micromagnetometry control are strengths. Gaps: TC and Hc constructions, one device per condition, no unannealed control, uncalibrated strain analysis, unspecified DFT cell, and no data or code statement.

## 8. What would settle the open questions

The smallest set for the Critical finding is items 1 to 3.

1. The same CGT/WTe2 device, or matched pair, with and without the 280 C anneal.
2. Drift-corrected strain maps with an off-WTe2 reference in enhanced and non-enhanced stacks.
3. DFT with stated cells, CGT strain separated from commensurability (large twisted cells or several choices), consistent doping series with signs.
4. A stated TC criterion applied to all devices, with fits and raw data.
5. A second encapsulated few-layer device.
6. XPS or EELS of Cr valence at the annealed interface.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: abrupt interfaces, no detectable interdiffusion | established (in the three devices where WTe2 was imaged) |
| B-01: robust AHE, 1L to bulk | established |
| B-04: more than twofold TC increase | established in part |
| B-06: enhanced coercive fields | established |
| C-04: controls rule out processing and stray fields | established in part |
| D-02: charge transfer renders CGT conductive | established in part |
| E-01: lattice distortion enhances exchange and anisotropy | not established |
| E-02: strain-mediated reconstruction as a strategy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device set | 1 | Supported | none | High |
| A-02 | No oxidation | 1 | Supported | none | Medium |
| A-03 | Layer-number calibration | 1 | Contradicted | Minor | High |
| A-04 | Sharp interface, bulk device | 1 | Supported | none | Medium |
| A-05 | Abstract interface statement | 2 | Supported | none | Medium |
| A-06 | Scope across devices | 1 | Contradicted | Minor | High |
| B-01 | Robust AHE | 2 | Supported | none | High |
| B-02 | Loops persist above 65 K | 2 | Supported | none | High |
| B-03 | TC above 90 K in all devices | 3 | Supported | none | Medium |
| B-04 | More than twofold | 3 | Partially Supported | Major | Medium |
| B-05 | TC values | 3 | Contradicted | Major | High |
| B-06 | Enhanced coercivity | 2 | Supported | none | Medium |
| B-07 | Order of magnitude | 1 | Partially Supported | Minor | High |
| B-08 | FL coercivity | 2 | Unsupported | Minor | Medium |
| B-09 | Activation scale | 1 | Contradicted | Minor | High |
| B-10 | Common activation process | 2 | Unsupported | Minor | Medium |
| B-11 | Hall angles | 1 | Supported | none | High |
| B-12 | Trends from Rxx | 2 | Partially Supported | Minor | High |
| B-13 | Shunt-insensitive conductivity | 1 | Supported | none | Medium |
| B-14 | Collapse above 65 K | 2 | Partially Supported | Minor | High |
| B-15 | Distinct low-T trends | 2 | Unsupported | Minor | Medium |
| C-01 | Annealed pristine flakes | 1 | Partially Supported | Minor | Medium |
| C-02 | Stray fields too weak | 2 | Supported | none | Medium |
| C-03 | Coercivity unchanged by annealing | 1 | Supported | none | Medium |
| C-04 | Controls rule out artefacts | 2 | Partially Supported | Major | Medium |
| C-05 | Not WTe2 magnetism alone | 2 | Supported | none | Medium |
| C-06 | Against alloying and bulk change | 2 | Partially Supported | Major | Medium |
| C-07 | PMA retained | 2 | Supported | none | Medium |
| C-08 | Doping alone incompatible with PMA | 2 | Contradicted | Major | Medium |
| D-01 | Computed charge transfer | 2 | Supported | none | Medium |
| D-02 | Charge transfer makes CGT conductive | 2 | Partially Supported | Major | Medium |
| D-03 | Distortion from the heterostructure environment | 2 | Partially Supported | Major | Medium |
| D-04 | STEM confirms distortion | 3 | Unsupported | Major | Medium |
| D-05 | Reproduces experiment | 3 | Partially Supported | Major | Medium |
| D-06 | Strain dominates in the model | 2 | Partially Supported | Major | Medium |
| D-07 | MAE preserved by strain | 2 | Partially Supported | Major | Medium |
| D-08 | Two ingredients reproduce heterostructure | 2 | Unsupported | Minor | Medium |
| E-01 | Lattice distortion mechanism | 3 | Unsupported | Critical | Medium |
| E-02 | Design strategy established | 3 | Unsupported | Critical | Medium |
| E-03 | Novelty | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Hall angle comparison | 1 | Partially Supported | Minor | Medium |
| F-02 | Heavy-metal overlayers | 1 | Contradicted | Minor | Medium |
| F-03 | W-annealed comparison | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | Ge-content comparison | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2022 | full_text | confirmed |
| C-002 | Kao et al. 2025 | full_text | confirmed |
| C-003 | Verzhbitskiy et al. 2020 | full_text | confirmed |
| C-004 | Gong et al. 2017 | full_text | confirmed |
| C-005 | Lohmann et al. 2019 | full_text | confirmed |
| C-006 | Gupta et al. 2020 | full_text | confirmed |
| C-007 | Ostwal et al. 2020 | abstract | confirmed |
| C-008 | Zhu et al. 2022 | full_text | confirmed |
| C-009 | Yao et al. 2019 | full_text | confirmed |
| C-010 | Mogi et al. 2019 | full_text | confirmed |
| C-011 | Mogi et al. 2018 | abstract | confirmed |
| C-012 | Jana et al. 2015 | full_text | confirmed |
| C-013 | Dong et al. 2020 | full_text | confirmed |
| C-014 | Wang et al. 2018 | full_text | confirmed |
| C-015 | Gaunt 1986 | abstract | confirmed |
| C-016 | Dong et al. 2019 | full_text | confirmed |
| C-017 | Nagata et al. 2021 | abstract | confirmed |

## Appendix C: Limits of this review

- The published Nano Letters version and its Supporting Information were not opened.
- [20], [21], [22], [26], [27], [29], [35], [37], [39], [42] were read as preprints and [40] as an accepted copy; [34], [36], [38], [41] as abstracts; background references were not read.
- No raw data or DFT structures are available; no calculation was rerun.
- Values read from plots carry the stated reading uncertainty.
- The ad hoc checklist items P-17 to P-21 have no verified benchmark and are judgement.
- The supercell explanation of the computed strain is an inference from lattice constants.
