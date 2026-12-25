# Review of "Fully solid-state all-2D micro-supercapacitors for on-chip energy storage"

| | |
|---|---|
| Paper | arXiv:2611.29476, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds interdigitated Ti3C2Tz micro-supercapacitors with a lithographically patterned vermiculite film and reports 205 µF/cm2 and 15.5 mWh/cm3 for a 28 nm stack. The fabrication and the thin stack are well shown. The performance and interpretation are weaker than stated: the conclusions give 160 µF/cm2 and 275 mWh/cm3, the second of which the data do not support (D-11); the low-current capacitances come from cycles whose discharge outlasts the charge (D-01, D-04); the energy density counts electrode volume only (D-02); no blank device shows how much storage needs the clay (A-06); and the optical conductivity maps are not validated electrically (C-05). The single most important point is that the headline numbers need to be re-established with consistent, balanced and replicated measurements.

**In plain language.** The authors made very thin, tiny energy stores on silicon wafers using two layered materials and no liquid. The making of them is convincing. The numbers for how well they work are less firm, and one number in the conclusions does not agree with the rest of the paper. More control tests are needed.

## 2. What the paper establishes

- Both layers can be spin coated and patterned in sequence on 4-inch Si/SiO2 wafers (A-01, A-02, A-03), with only modest MXene oxidation from the 5 min UV-ozone step (A-04).
- The central active region is about 28 nm thick, supported by AFM, ellipsometry and STEM (A-05).
- Adding the clay changes the device impedance strongly (D-08); capacitance falls with scan rate (D-03); open-circuit voltage decays over hours (D-07).
- Heating in air lowers capacitance reversibly (E-01); a free-standing film shows activated conduction, 0.29 eV (E-02).
- Within ±1.25 V, AFM shows no change (C-03), one STEM section stays layered (C-04), and large overvoltage destroys the device with bubbles (F-05).
- The paper states that ellipsometry thicknesses in degraded regions are apparent, not geometric (F-02), and XRD supports exfoliation (B-01, B-02).
- No earlier patterned clay electrolyte on chip was found in a limited search (F-07).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: A conclusion number that the data do not support (D-11)
The conclusions give ~275 mWh/cm3 on active electrode volume. The abstract, p.6, Eq. 5 and Table S1 give 15.5 on the same basis. 275 would need about 18 times the largest reported areal energy (0.22 against 0.0124 µWh/cm2). It should be corrected or its data shown.

#### I-2: Headline capacitance and rate data (D-01, D-04)
205 µF/cm2 is one device (e4) at 0.26 µA/cm2, normalised to one electrode while energy uses two. At 0.005 µA discharge lasts 1.3-1.55 times the charge (Fig. 3d, S19a), and Eq. 2 applied to the plotted traces does not return the reported values. At the 205 point the imbalance is smaller (about 1.15) and the charge-based value is about 200. Device e8 gives about 170 at that current. Steady-state charge and discharge capacities for several devices would resolve it.

#### I-3: Volumetric energy density and comparison (D-02, D-12)
15.5 mWh/cm3 follows from 0.0124 µWh/cm2 over 8 nm; over the 28 nm stack it is about 4.4. The electrode basis is stated in Methods, SI and Conclusions but not in the abstract. The plotted low-current traces give about 0.016-0.017 µWh/cm2, so 0.0124 itself is not reproduced. Table S1 compares four liquid or gel devices on electrode volume. A 75 mWh/cm3 MXene MSC [C-010], cited in the paper for patterning, and all-solid-state LiPON devices [C-006] are not in it, and the areal energy is the lowest listed.

#### I-4: What the solid electrolyte contributes (A-06)
No liquid is added, but the response depends on water, and the bare electrodes of e8 already give a capacitive impedance with an imaginary part as large at the last plotted point (Fig. S22; frequencies not given). CV/GCD with and without VMT at controlled humidity would settle the role of the clay.

#### I-5: Optical conductivity (C-05; C-01 is Minor)
7200-9200 S/cm comes from an optical model that the paper calls model-extracted and gives without detail or uncertainty. Four-probe values in the paper's own process references are about 1100-2200 S/cm [C-001], [C-002]. Batches and the physics of optical versus DC conductivity may explain part of this, so an electrical check on the same chip is needed for the maps. Bare-MXene control maps (S11-S13) do support the separation of the two layers away from edges.

#### I-6: Degradation insight (F-01)
The claimed localised change rests on one post-cycling map without a map of the same device before cycling (pristine maps are of other devices), using a model the paper says is inadequate in degraded regions.

## 4. Minor and cosmetic points
- B-03: months-long colloid stability is asserted without data.
- B-04: DLS value differs between text (~400 nm) and caption (475 nm).
- C-01: the optical conductivity values need an uncertainty and an electrical check.
- C-02: uniformity is visual; maps show gradients.
- D-05: power density cannot be re-derived.
- D-06, D-09: retention figures rest on few devices; Fig. 3i and S23 give different current densities (10 and 5 µA/cm2), and S23 shows large transient drops.
- D-10: 160 µF/cm2 is given without its condition.
- E-03, E-04: carrier, humidity and geometry unstated.
- F-03, F-04: polarity unlabelled; Videos S1 and S2 missing.
- Fig. 3c has an unexplained dip at 100 mV/s; refs. 39 and 40 repeat 1 and 2; the vermiculite parent XRD spacing (about 9.9 Å) and strong K signal suggest the mineral phase deserves a comment.

## 6. References
Process references 11 and 32 and comparison 43 support their use. Ref. 18 supports it in part (hydrated, ion-exchanged films in solution). Ref. 38 could not be judged for a clay/MXene bilayer. The Jiang and Hota values in Table S1, and refs. 27, 51, 52, could not be checked in full. See 04_references.

## 7. Methods
Sound: AFM cross-check of thickness, same-device impedance with and without clay, a deliberate failure test, and energy defined by integrating measured curves on one branch. Gaps: charge balance, reproducibility of the stated values from the traces, normalisation, blank and humidity controls, ellipsometry model and electrical check, device statistics, and data deposition.

## 8. What would settle the open questions
No finding is Critical. In order of weight:
1. Correct or substantiate 275 mWh/cm3 and reconcile 160 with 205.
2. Steady-state GCD with Q_ch and Q_dis for several devices.
3. Blank devices without VMT, same protocol, at set humidity.
4. Four-probe conductivity on the same chips as the ellipsometry.
5. Same-device maps before and after cycling.
6. Stack- and footprint-normalised metrics, with solid-state comparators.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: wafer-scale fabrication | established |
| A-02: independent patterning | established |
| A-05: 28 nm stack | established |
| A-06: fully solid-state with VMT electrolyte | established in part |
| D-01: 205 µF/cm2 | established in part |
| D-02: 15.5 mWh/cm3 | established in part |
| F-07: first patterned clay electrolyte | established |
| C-05: ellipsometry mapping | established in part |
| F-01: degradation insight | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we demonstrate wafer-scale fabrication of all-2D, fully solid-state… | 2 | Supported | none | Medium |
| A-02 | Both materials are solution-processable and can be independently… | 2 | Supported | none | Medium |
| A-03 | The resulting interdigitated MXene electrodes showed uniform coverage… | 1 | Supported | none | Medium |
| A-04 | Ti 2p spectra reveal only minor oxidation after… | 1 | Supported | none | Medium |
| A-05 | The resulting devices showcase an active stack of… | 2 | Supported | none | Medium |
| A-06 | fully solid-state MSCs by combining conductive Ti3C2Tz MXene… | 2 | Partially Supported | Major | Medium |
| B-01 | the XRD pattern shows no detectable secondary phases,… | 1 | Supported | none | Medium |
| B-02 | producing stable dispersions of layered nanosheets with expanded… | 1 | Supported | none | Medium |
| B-03 | The resulting colloidal dispersions remained stable for months… | 1 | Unsupported | Minor | Medium |
| B-04 | average hydrodynamic diameters of ~400 nm for MXene… | 1 | Partially Supported | Cosmetic | High |
| C-01 | The optically extracted MXene conductivity was approximately 9200… | 2 | Partially Supported | Minor | Medium |
| C-02 | Additional high-resolution thickness and conductivity maps (Figs. S9–S14)… | 1 | Partially Supported | Minor | Medium |
| C-03 | AFM measurements performed on devices cycled within the… | 1 | Supported | none | Medium |
| C-04 | The cycled device retained a well-defined multilayered architecture,… | 1 | Supported | none | Medium |
| C-05 | we employ non-destructive imaging ellipsometry to map individual… | 2 | Partially Supported | Major | Medium |
| D-01 | with an areal capacitance of 205 µF/cm2… | 2 | Partially Supported | Major | Medium |
| D-02 | volumetric energy density of ~15.5 mWh/cm3… | 2 | Partially Supported | Major | Medium |
| D-03 | areal capacitance decreases from ~215 µF cm-2 to… | 1 | Supported | none | High |
| D-04 | The extracted areal capacitance decreases from ~249 µF… | 1 | Partially Supported | Major | Medium |
| D-05 | the device reaches an areal power density of… | 1 | Cannot Evaluate | Minor | Low |
| D-06 | stable operation at ±1 V and sustained cycling… | 2 | Partially Supported | Minor | Medium |
| D-07 | show a gradual voltage decrease from 1.25 V… | 1 | Supported | none | Medium |
| D-08 | demonstrating the substantial influence of the solid electrolyte… | 1 | Supported | none | High |
| D-09 | Long-term cycling over ~900 cycles for multiple devices… | 1 | Partially Supported | Minor | Medium |
| D-10 | the MSCs achieve an areal capacitance of 160… | 1 | Partially Supported | Minor | High |
| D-11 | a volumetric energy density of approximately 275 mWh… | 2 | Contradicted | Major | High |
| D-12 | highlighting the competitive volumetric energy storage performance achieved… | 2 | Partially Supported | Major | Medium |
| E-01 | reveal a reversible decrease in capacitance from ~96… | 1 | Supported | none | Medium |
| E-02 | temperature-dependent impedance measurements of a free-standing VMT film… | 1 | Supported | none | Medium |
| E-03 | yields a conductivity of 9.61·10-4 S cm-1 (Fig.… | 2 | Partially Supported | Minor | Medium |
| E-04 | the decrease in device capacitance is primarily associated… | 2 | Partially Supported | Minor | Medium |
| F-01 | This approach reveals localized changes in electrode properties… | 2 | Partially Supported | Major | Medium |
| F-02 | these thickness variations should not be interpreted as… | 1 | Supported | none | Medium |
| F-03 | the positively biased electrodes exhibited a spatially extended… | 1 | Cannot Evaluate | Minor | Medium |
| F-04 | small bubbles first appeared near the base of… | 1 | Cannot Evaluate | Minor | High |
| F-05 | revealing irreversible degradation accompanied by visible micrometer-scale bubble… | 1 | Supported | none | Medium |
| F-07 | this work introduces a patterned 2D clay as… | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B. Favelukis et al., Without a grain of salt: micropatterning clean MXene thin-film electronics, Nanoscale Advances 7, 2329-2337 (2025) | full_text | confirmed |
| C-002 | B. Favelukis et al., Selective Wet Etching for Scalable Nanofabrication of Patterned MXene Thin Films, Nano Letters 25, 14017-14024 (2025) | full_text | confirmed |
| C-003 | J.-J. Shao et al., Self-assembled two-dimensional nanofluidic proton channels with high thermal stability, Nature Communications 6, 7602 (2015) | full_text | confirmed |
| C-004 | S. Wang et al., Monolithically integrated micro-supercapacitors with high areal number density produced by surface adhesive-directed electrolyte assembly, Nature Communications 15, 2850 (2024) | full_text | confirmed |
| C-005 | K.-H. Lee et al., Ultrahigh areal number density solid-state on-chip microsupercapacitors via electrohydrodynamic jet printing, Science Advances 6, eaaz1692 (2020) | full_text | confirmed |
| C-006 | V. Sallaz et al., Assessing the potential of LiPON-based electrical double layer microsupercapacitors for on-chip power storage, Journal of Power Sources 451, 227786 (2020) | abstract | confirmed |
| C-007 | A. Furchner et al., Spectroscopic imaging- and micro-ellipsometry of MXene-based microelectronic devices, Applied Physics Letters 128, 171601 (2026) | abstract | confirmed |
| C-008 | Q. Jiang et al., On-Chip MXene Microsupercapacitors for AC-Line Filtering Applications, Advanced Energy Materials 9, 1901061 (2019) | abstract | unverified |
| C-009 | M. K. Hota et al., Integration of Electrochemical Microsupercapacitors with Thin Film Electronics for On-Chip Energy Storage, Advanced Materials 31, 1807450 (2019) | abstract | unverified |
| C-010 | H. Huang et al., Ti3C2Tx MXene-Based Micro-Supercapacitors with Ultrahigh Volumetric Energy Density for All-in-One Si-Electronics, ACS Nano 16, 3776-3784 (2022) | abstract | confirmed |
| C-011 | X. Qian et al., CdPS3 nanosheets-based membrane with high proton conductivity enabled by Cd vacancies, Science 370, 596-600 (2020) | abstract | confirmed |
| C-012 | Z. Zhang et al., Significant enhancement of proton conductivity in solid acid at the monolayer limit, Nature Communications 15, 2706 (2024) | abstract | confirmed |
| C-013 | H. Maraqah, J. Li, M. S. Whittingham, The Ionic Conductivity of Hydrogen Vermiculite, J. Electrochem. Soc. 138, L61 (1991) | metadata | unverified |
| C-014 | A. Noori et al., Towards establishing standard performance metrics for batteries, supercapacitors and beyond, Chemical Society Reviews 48, 1272-1341 (2019) | abstract | confirmed |
| C-015 | N. A. Kyeremateng, T. Brousse, D. Pech, Microsupercapacitors as miniaturized energy-storage components for on-chip electronics, Nature Nanotechnology 12, 7-15 (2017) | abstract | confirmed |

## Appendix C: Limits of this review
- Videos S1 and S2 were not available.
- Full texts of refs. 3, 12, 27, 35, 38, 51, 52 and 15 were not read; some hosts were blocked by network settings.
- The notice check failed (HTTP 429) for refs. 16, 25, 29, 50, 57, and no DOI was retrieved for ref. 23.
- Values read from plots carry the reading uncertainties given; no raw data were available.
- Novelty was checked with three web searches only, from titles and snippets.
- The full text of ref. 38 (the ellipsometry method) could not be fetched; only its abstract was read.
