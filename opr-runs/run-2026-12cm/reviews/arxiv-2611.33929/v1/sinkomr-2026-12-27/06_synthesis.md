# Review of "Revisiting the Schottky-Mott Relation for Metal/ Transition Metal Dichalcogenide Interfaces: The Role of Interface Dipoles"

| | |
|---|---|
| Paper | arXiv:2611.33929v1 |
| Notices on the paper | none found (arXiv abstract page; Crossref record of doi:10.1021/acsnano.6c02189). The journal version was not opened. |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the barrier at a metal/monolayer-TMD contact follows Schottky-Mott with unit slope once the metal work function (WF) is replaced by an "effective work function" (eWF), the work function on the TMD side of the contact. The calculations support this as an alignment relation: barrier = eWF - electron affinity to about 0.1 eV. The same relation and quantity appear in 2016 work that the paper cites. The experiments on four metals support eWF only in part. It lies closer than the clean-metal WF to the parameter-free Schottky-Mott line, but for WSe2 the paper's own Table 3 correlates far better with the clean-metal WF (r^2 = 0.97) than with eWF (0.44), and for MoS2 the two fits are equally good. The Se-vacancy explanation offered for WSe2 is not established: the paper's own defect calculation does not reproduce the measured barriers.

**In plain language.** The paper says a corrected metal property predicts how easily electrons cross from a metal into an atom-thin semiconductor. In computer models this works, largely because of how the corrected property is defined. In the laboratory data, with only four metals, the correction brings the values closer to the textbook rule but, for one material, follows the differences between metals worse. The explanation given for that is not yet shown.

## 2. What the paper establishes

- Within DFT on pristine monolayers, the electron barrier is linear in eWF with slope 1.00-1.07, and eWF minus barrier is 4.23, 3.88 and 3.48 eV for MoS2, WS2, WSe2 (A-01, A-03). This is a systematic set over up to 13 metals, repeated with a second dispersion scheme (Table S1) and on bilayers (A-08, partly).
- Against clean-slab WF the calculated slopes are well below one (A-02).
- Charge rearrangement moves low work functions up and high ones down (B-01, B-02).
- The dipole step dies away beyond about 5 A (E-01). A second metal changes the calculated barrier by under 10 meV (E-04). The line-dipole potential falls as 1/z (E-06).
- Calculated barriers stay near the unit-slope line under metal strain (A-07).
- The measurement design (contact buried under a monolayer, probed from above by UPS, XPS and STS) is a good way to reach the interface, and for MoS2 the four STS barriers agree with the DFT values to 0.11 eV and with eWF - 4.2 eV to 0.21 eV.

## 3. Main problems

### 3.1 Critical

#### I-1: Se vacancies are not shown to explain the WSe2 deviations (D-05; also D-04, Major)

In Fig. 5b, adding vacancies moves the calculated Pd barrier from 1.01 to 0.90 eV while STS gives 1.26 eV, and Pt from 1.03 to 0.95 eV while STS gives 1.03 eV. Only Au moves toward the measurement, by 0.12 of a 0.42 eV gap. The rms miss for the three metals is 0.28 eV with or without vacancies. The convergence of eWF to 4.49 eV in Fig. S6 is mostly present with no vacancies: Pd and Pt start at 4.50-4.51 eV.

The authors' best evidence is that Au and Pd, which show a second W 4f component (Fig. 5a) and STM vacancies (Fig. S5), also deviate most from Table 1. That makes vacancies a candidate, not a demonstrated cause (D-05, Critical; D-04, Major).

### 3.2 Major

#### I-2: The experiments support eWF only in part (C-04, C-02, C-05, C-06, C-07)

Refit of Table 3 (derivation; least squares, standard errors):

| | slope vs eWF | r^2 | rms (eV) | slope vs WF | r^2 | rms (eV) |
|---|---|---|---|---|---|---|
| MoS2 | 1.19 ± 0.32 | 0.88 | 0.11 | 0.53 ± 0.15 | 0.86 | 0.11 |
| WSe2 | 1.22 ± 0.98 | 0.44 | 0.30 | 0.84 ± 0.11 | 0.97 | 0.07 |

![Refit of Table 3](figures/table3_refit.png)

*Compare the two WSe2 panels. Redrawn from Table 3 of Chuu et al., arXiv:2611.33929v1; fits by this review.*

The paper quotes 0.44 and 0.87 for the eWF fits and no goodness-of-fit for the WF fits. The MoS2 eWF slope depends on Bi: without it the slope is 0.51. For WSe2 it becomes -0.54. No value carries a measurement uncertainty, and a 0.006 eV barrier is quoted from 300 K spectroscopy (kT = 0.026 eV).

In the authors' favour, Schottky-Mott with the paper's affinities needs no fit: eWF misses the barriers by 0.13 (MoS2) and 0.31 eV (WSe2) rms, clean WF by 0.41 and 0.52 eV (derivation). With the offset left free at unit slope, eWF still wins for MoS2 (0.11 against 0.27 eV) but not for WSe2 (0.31 against 0.10).

Core levels in Fig. S4 give a further check (derivation, assuming equal screening and chemical shifts). On MoS2 they follow the Pd and Pt barriers relative to Bi within about 0.15 eV but miss Au by 0.35 eV. On WSe2, Au and Bi have W 4f7/2 at nearly the same energy (32.86 and 32.88 eV, ± 0.1), while their STS barriers differ by 0.94 eV.

Consequences: "eWF provides a better description" holds only for closeness to the unit-slope line, not for the WSe2 trend (C-04); "affirm Schottky-Mott" and "validate for MoS2" hold as agreement within about 0.2 eV for MoS2 (C-05, C-07); the MoS2 pinning factor rests on one metal (C-02); the abstract's "rigorously establish" survives only for the DFT relation (C-06).

#### I-3: eWF is not new, and as a descriptor it is not a predictor (F-03, F-04)

Farmanbar and Brocks (2016, the paper's ref. 8; preprint read) define the potential step as WM - WM|MoS2 and write the electron barrier in terms that reduce to WM|MoS2 - affinity [C-001]. That is eWF and the paper's central relation; Gong et al. (ref. 6) describe the same work-function modification [C-003]. The paper's p. 2 credits the general idea of an effective work function to ref. 5, but presents this definition as its own. Because eWF belongs to a specific interface, obtaining it needs the same calculation or sample that gives the barrier. No prediction is made and then tested.

#### I-4: No quantitative link from Lennard-Jones forces to pinning (B-05)

The LJ form is fitted to binding energies. Its parameters are not used to obtain a dipole, a barrier or a slope. The dipole's role is shown; "governed by ... Lennard-Jones potentials" goes further than the results.

#### I-5: Fig. 6 does not show a frozen regime at short separation (E-02)

The text says eWF and barrier stop changing below the optimum separation minus 0.5 A. In Fig. 6a (Sb/MoS2) they change most there: eWF about 4.4 to 4.8 eV and barrier 0.2 to 0.7 eV between 2.5 and 1.6 A. Fig. 6c also changes. Pd/MoS2 flattens only around its optimum distance.

#### I-6: One edge-contact metal cannot show suppressed pinning (E-07)

The calculated Pd barrier rises from 0.8 to 1.2 eV in edge geometry. The paper notes that the edge eWF (5.4 eV) is close to the Pd film work function (5.3 eV). Pinning is, however, a slope over metals; edge chemistry could produce the same shift. The result is consistent with the pinning-free Ni edge contacts reported in ref. 34 [C-009, abstract].

## 4. Minor and cosmetic points

- Fig. 4d plots the WS2 calculated barriers (0.29, 0.73, 0.83, 0.91 eV) as WSe2 (0.38, 0.83, 0.88, 0.98). The qualitative conclusion survives (C-08).

![Fig. 4d as printed](figures/fig4d_crop.png)

*Red points sit at the WS2 values of Table 1. From Fig. 4d of Chuu et al., arXiv:2611.33929v1; cropped.*

- The text's Pt eWFs (5.0, 4.8, 4.5 eV) are the Pd row; Table 1 has 4.92, 4.71, 4.37 (A-04).
- "Less than 3%" strain conflicts with Table 4 (up to 4.2%; 3.7% in a cell used in Fig. 1) (A-06). Au/MoS2 eWF is 4.69 eV in Table 1 and 4.88 in Table 4 (A-07).
- Pt defect level: 0.40 eV in Fig. 5b, 0.53 in the text (D-03).
- Substrate effect reaches 5.4%, not "less than 5%" (E-05). Pd/MoS2 barrier is 0.738 eV in Fig. 6e and 0.80 in Table 1.
- p-type eWF targets assume a 2.0 eV gap for all three materials and no spin-orbit splitting (A-05).
- LJ exponent spans 2.6-3.8 (B-03). Heterointerface adhesion benchmarks were not checked (B-04).
- "FLP ... observed for high work function contact metals on WSe2": the three metals have WF 5.20-5.24 eV, so no slope exists among them (C-09).
- Quantum-well oscillations are invoked for a dependence on separation, not film thickness (E-03).
- Background: ref. 11 is a multilayer study (F-01); the "below 0.4" bound is one measurement and laminated contacts exceed it (F-02).
- XPS and UPS are swapped in one sentence; bare-metal WF measurement not described; Au WF 5.46 (Table 3) plotted near 5.30 (Fig. 4b) (C-01).
- Fig. S4 caption names Au and Pt for the doublet; the panels show Au and Pd (D-01). Defect barriers use different supercells and concentrations (D-02).
- Cosmetic: integration limits "-π to π"; duplicate refs 11/23 and 13/16; wrong table and panel numbers in captions; placeholder SI DOI.

## 5. Concerns raised at intake

None: standard review.

## 6. References

The record check found no problem with the reference list beyond a name-format flag. Refs 8, 6, 12, 15, 22 and 34 support the use examined here. Ref. 8 already contains the eWF relation. Ref. 11 (multilayer) and refs 13/16 (one natural-crystal measurement) support narrower statements than cited. Ref. 21 shows laminated contacts near the Schottky-Mott limit. Ref. 28's heterointerface values, needed for B-04, were not read.

## 7. Methods

- STS: tip and system calibration stated; no setpoint bias, statistics, uncertainty or edge criterion detail.
- Photoemission: referencing and bias stated; no UPS spectra; bare-metal WF undescribed; core levels not used as a cross-check.
- Samples: buried-contact geometry is apt; transfer, exposure and defect density uncharacterised.
- Fits: four points, no slope uncertainties, goodness-of-fit given for one descriptor only.
- DFT: cells tabulated and two dispersion schemes agree; dipole correction not stated; "PseudoDojo" named for VASP PAW runs although its published table is norm-conserving [C-002].
- Consistency between figures, tables and text has several errors (section 4).
- No data or code availability statement.

## 8. What would settle the open questions

1. (Major) STS barriers for more metals spread over the WF range, with replicates and uncertainties; report residuals against both eWF and WF.
2. (Major) Core-level shift against STS barrier for every metal, especially Au and Bi on WSe2.
3. (Critical) WSe2 barriers against measured Se-vacancy density, or a defect calculation that reproduces the measured values.
4. Predict barriers for metals not in the fit, then measure them.
5. Edge-contact calculations for several metals.
6. Corrected Fig. 4d, Tables 1/4 and text values; UPS spectra and DFT inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: DFT barrier linear in eWF with S = 1 | established |
| B-05: FLP governed by dipole and LJ interactions | established in part |
| C-02: MoS2 pinning factors 1.12 and 0.54 | established in part |
| C-04: eWF describes measured barriers better | established in part |
| C-05: measurements affirm Schottky-Mott | established in part |
| C-06: eWF rigorously established as figure of merit | established in part |
| C-07: validation for CVD MoS2 | established in part |
| D-05: Se vacancies cause WSe2 deviations | not established |
| F-04: improved predictive capability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Calculated SBH is linear in eWF with S = 1 | 2 | Supported | none | High |
| A-02 | Smaller slopes against the clean-metal WF | 1 | Supported | none | Medium |
| A-03 | Electron affinity independent of the metal | 1 | Supported | none | High |
| A-04 | eWF of Pt on the three TMDs | 1 | Contradicted | Minor | High |
| A-05 | eWF needed for ohmic p-type contact | 2 | Partially Supported | Minor | Medium |
| A-06 | Strain below 3% in the supercells | 1 | Contradicted | Minor | High |
| A-07 | Linearity insensitive to strain | 2 | Supported | none | Medium |
| A-08 | Extension to bilayers | 2 | Partially Supported | Minor | High |
| B-01 | Dipole raises low and lowers high work functions | 1 | Supported | none | High |
| B-02 | Size of the dipole step | 1 | Supported | none | High |
| B-03 | Binding follows a 6-3 Lennard-Jones form | 2 | Partially Supported | Minor | High |
| B-04 | Binding energies agree with experiment | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | FLP governed by dipoles and Lennard-Jones forces | 2 | Partially Supported | Major | Medium |
| C-01 | eWF measured by photoemission on the same stacks | 1 | Partially Supported | Minor | High |
| C-02 | Experimental pinning factors for MoS2 | 2 | Partially Supported | Major | High |
| C-03 | Experimental pinning factors for WSe2 | 2 | Partially Supported | Minor | High |
| C-04 | eWF describes the measured barriers better than WF | 3 | Partially Supported | Major | Medium |
| C-05 | Measurements affirm Schottky-Mott for MoS2 and WSe2 | 3 | Partially Supported | Major | High |
| C-06 | Abstract: eWF rigorously established as the figure of merit | 3 | Partially Supported | Major | High |
| C-07 | Findings validate Schottky-Mott for CVD monolayer MoS2 | 2 | Partially Supported | Major | Medium |
| C-08 | STS agrees with DFT for MoS2, deviates for WSe2 | 2 | Partially Supported | Minor | High |
| C-09 | Pinning seen for high-WF metals on WSe2 | 2 | Unsupported | Minor | High |
| D-01 | Extra W 4f doublets indicate Se defects | 2 | Partially Supported | Minor | Medium |
| D-02 | Defects pin the Fermi level in DFT | 2 | Partially Supported | Minor | Medium |
| D-03 | Depth of the defect band | 1 | Contradicted | Minor | High |
| D-04 | eWF converges with defects, so defects drive extrinsic pinning | 2 | Unsupported | Major | Medium |
| D-05 | Se vacancies are the main cause of the WSe2 deviations | 2 | Unsupported | Critical | Medium |
| E-01 | Dipole effect vanishes beyond 5 Å | 1 | Supported | none | High |
| E-02 | eWF and SBH freeze at short distance | 2 | Contradicted | Major | High |
| E-03 | Work function oscillations from quantum-well states | 2 | Unsupported | Minor | Medium |
| E-04 | Pinning persists in metal-2D-metal structures | 1 | Supported | none | Medium |
| E-05 | Substrate changes the barrier by less than 5% | 1 | Contradicted | Minor | High |
| E-06 | Line-dipole potential falls as 1/z | 1 | Supported | none | High |
| E-07 | Edge contact suppresses pinning (calculation) | 2 | Partially Supported | Major | Medium |
| F-01 | Typical monolayer pinning factor in the literature | 1 | Partially Supported | Minor | Medium |
| F-02 | Intrinsic pinning keeps S below 0.4 | 2 | Unsupported | Minor | Medium |
| F-03 | The eWF is introduced by this work | 2 | Contradicted | Major | High |
| F-04 | Improved predictive capability | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Farmanbar, M.; Brocks, G., First-principles study of van der Waals interactions and lattice mismatch at MoS2/metal interfaces, Phys. Rev. B 93, 085304 (2016) (doi:10.1103/PhysRevB.93.085304) | full_text | confirmed |
| C-002 | van Setten, M. J. et al., The PseudoDojo: Training and grading a 85 element optimized norm-conserving pseudopotential table, Comput. Phys. Commun. 226, 39 (2018) (doi:10.1016/j.cpc.2018.01.012) | abstract | confirmed |
| C-003 | Gong, C.; Colombo, L.; Wallace, R. M.; Cho, K., The Unusual Mechanism of Partial Fermi Level Pinning at Metal-MoS2 Interfaces, Nano Lett. 14, 1714 (2014) (doi:10.1021/nl403465v) | abstract | confirmed |
| C-004 | Rokni, H.; Lu, W., Direct measurements of interfacial adhesion in 2D materials and van der Waals heterostructures in ambient air, Nat. Commun. 11, 5607 (2020) (doi:10.1038/s41467-020-19411-7) | abstract | confirmed |
| C-005 | Bampoulis, P. et al., Defect Dominated Charge Transport and Fermi Level Pinning in MoS2/Metal Contacts, ACS Appl. Mater. Interfaces 9, 19278 (2017) (doi:10.1021/acsami.7b02739) | abstract | confirmed |
| C-006 | Kim, C. et al., Fermi Level Pinning at Electrical Metal Contacts of Monolayer Molybdenum Dichalcogenides, ACS Nano 11, 1588 (2017) (doi:10.1021/acsnano.6b07159) | abstract | confirmed |
| C-007 | Das, S. et al., High Performance Multilayer MoS2 Transistors with Scandium Contacts, Nano Lett. 13, 100 (2013) (doi:10.1021/nl303583v) | abstract | confirmed |
| C-008 | Liu, Y. et al., Approaching the Schottky-Mott limit in van der Waals metal-semiconductor junctions, Nature 557, 696 (2018) (doi:10.1038/s41586-018-0129-8) | abstract | confirmed |
| C-009 | Hung, T. Y. T. et al., Pinning-Free Edge Contact Monolayer MoS2 FET, IEEE IEDM (2020) (doi:10.1109/IEDM13553.2020.9372028) | abstract | confirmed |
| C-010 | Sotthewes, K. et al., Universal Fermi-Level Pinning in Transition-Metal Dichalcogenides, J. Phys. Chem. C 123, 5411 (2019) (doi:10.1021/acs.jpcc.8b10971) | full_text | confirmed |
| C-011 | Zhang, C. et al., Direct Imaging of Band Profile in Single Layer MoS2 on Graphite: Quasiparticle Energy Gap, Metallic Edge States, and Edge Band Bending, Nano Lett. 14, 2443 (2014) (doi:10.1021/nl501133c) | abstract | confirmed |
| C-012 | Wang, Q. et al., Metal-2D multilayered semiconductor junctions: layer-number dependent Fermi-level pinning, J. Mater. Chem. C 8, 3113 (2020) (doi:10.1039/C9TC06331E) | abstract | confirmed |
| C-013 | Huang, A. et al., Tunable Work Function and Surface Energy in TiN Thin Films through Quantum Well States, ACS Mater. Au (2025) (doi:10.1021/acsmaterialsau.4c00176) | metadata | unverified |
| C-014 | Miller, T. et al., Phase relations associated with one-dimensional shell effects in thin metal films, Phys. Rev. Lett. (2009) (doi:10.1103/PhysRevLett.102.236803) | metadata | unverified |
| C-015 | Addou, R. et al., Impurities and Electronic Property Variations of Natural MoS2 Crystal Surfaces, ACS Nano (2015) (doi:10.1021/acsnano.5b03309) | metadata | unverified |
| C-016 | Smyth, C. M. et al., Engineering the interface chemistry for scandium electron contacts in WSe2, 2D Mater. (2019) (doi:10.1088/2053-1583/ab2c44) | metadata | unverified |
| C-017 | Smyth, C. M. et al., Engineering the palladium-WSe2 interface chemistry, ACS Appl. Nano Mater. (2019) (doi:10.1021/acsanm.8b01708) | metadata | unverified |

## Appendix C: Limits of this review

- The journal version (ACS Nano) was not opened; some errors noted here may have been fixed there.
- Raw spectra and structure files are not available; STS edge positions were not re-derived.
- Ref. 28 supplementary tables not read; refs 26, 29-33 not opened; statements about them rest on their titles (C-013 to C-017, unverified). Publisher pages for refs 21 and 28 returned errors.
- Several sources were read as abstracts only (see Appendix B), and full texts marked as such were read in the relevant passages, not end to end.
- Values read from figures carry the reading uncertainties given in the extraction.
- The valence-band spin-orbit magnitude in A-05 and the UPS/XPS practice statements are judgement, not verified against a source.
