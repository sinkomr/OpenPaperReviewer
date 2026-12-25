# Review of "Atomic-Scale Phonon Engineering for Enhanced Thermal Transport in Wafer-Scale-Bonded β-Ga2O3/SiC Heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.05810v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper bonds β-Ga2O3 to SiC with and without a thin Si interlayer, anneals at 450 °C, and reports a partly crystalline Si layer, new vibrational features by EELS, a conductance of 165 against 86 MW m⁻² K⁻¹, and a simulated device temperature drop. The bonding and the interlayer structure are well shown. The central thermal numbers cannot be checked: the Ga2O3 thickness above the interface, the TDTR fit inputs and any uncertainty are missing. The spectral-overlap gain is much smaller when both samples are compared against the same bulk reference spectra, two statements about the simulated spectra disagree with the plotted curves, and higher measured conductances than 165 had been posted earlier.

**In plain language.** The authors glued two crystals together with a very thin silicon layer in between and say heat now crosses the joint about twice as well. The layer is really there, and the improvement may well be real. But the paper does not give enough detail to check the size of the improvement, and some of the supporting arguments are weaker than described.

## 2. What the paper establishes

- A 2-inch Ga2O3 wafer was bonded to a 6-inch SiC wafer, with a flat, continuous interface at the scales imaged and fracture inside Ga2O3 rather than at the joint (A-01, A-03, A-04, A-09).
- The annealed Si-assisted sample has a locally crystalline Si interlayer; the directly bonded annealed sample has a 3 nm amorphous layer (B-01, B-03, B-06), with annealing-related oxygen redistribution in the latter (B-04, B-07, B-09).
- An interfacial vibrational maximum near 55 meV is visible in the Si-assisted lamella, and the low-energy Ga2O3 mode is softened at the direct interface (C-02, C-04 in part). The interface/SiC overlap rises with either SiC reference (C-07).
- Simulation gives more conductance at 20-60 meV for the crystalline-Si model (C-09, C-11 in narrowed form).
- The literature values quoted for comparison are consistent with the sources reached (D-07, D-08, D-09), and raising the interface conductance lowers the simulated peak temperature (E-02).

## 3. Main problems

### 3.2 Major

#### I-1: The TDTR values cannot be assessed (D-01, D-02, D-04)

Only one trace (Si-assisted) is shown, with no uncertainty, spot spread, layer thicknesses or properties. At 1 MHz the heated depth in Ga2O3 is about 1 µm (calculation from [C-012] with κ from [C-004] and a recalled heat capacity), so the Ga2O3 must have been thinned, but no thinning or thickness is reported. The interface resistance equals only about 67 nm of Ga2O3, so the fit is exposed to errors in thickness and κ. In Fig. 4b the data leave the best fit by about as much as the −20% curve. A comparable study states ±20% [C-002]. The factor of about two may survive; its size is not established. Resolution: full TDTR inputs, sensitivities, traces and uncertainties.

#### I-2: The record claim (D-06)

A measured 231 ± 20% MW m⁻² K⁻¹ for heteroepitaxial β-Ga2O3/4H-SiC was posted in April 2026 [C-002] and 244 for bonded 3C-SiC/β-Ga2O3 in 2022 [C-003], both preprints as read. 165 versus 162.1 [C-001] is a 1.8% difference. Section 2.4 itself says "among the highest". The narrower statement holds.

#### I-3: The EELS overlap gain depends on the bulk references (C-06, C-08)

Digitizing Fig. 3b,d reproduces the quoted overlaps. With one set of bulk spectra used for both interfaces, the three-way overlap rises by about 4-5 points instead of 14, and the interface/Ga2O3 overlap does not rise (change under 1 point). Aligning the two data sets in energy does not restore the gain. The two samples' "bulk" spectra of the same materials differ (Ga2O3 peak about 31 vs 28.5 meV). Resolution: raw spectra with a common calibration and replicate measurements.

#### I-4: The 28 meV mode (C-04)

The experimental 28 meV feature sits on the bulk Ga2O3 peak and is faint in the map, and the simulated interface spectra mark features near 13 and 55 meV. The calculated spectral conductance does peak near 28 meV (Fig. 3f), which does not show that the measured weight is interfacial. The 55 meV feature stands.

#### I-5: Simulation and EELS support for new channels is weaker than stated (C-13)

The calculated gain lies at 20-60 meV, where the direct model also carries heat, and the two models differ in disorder as well as composition. EELS does not measure transport, and its overlap gain is weaker than quoted (I-3). The narrower statement is that a crystalline-Si model conducts more at 20-60 meV than a disordered direct-bond model, with an interfacial EELS mode near 55 meV.

#### I-6: Attribution to phonon bridging (D-05)

The two thermally measured stacks differ in disorder, oxygen content and strain as well as in the Si layer. No thermal data exist for the unannealed Si sample and there is no thickness series (the paper acknowledges the latter).

#### I-7: Practical benefit for devices (E-03)

It rests on I-1 and a 2D model without stated material properties; no device was made.

## 4. Minor and cosmetic points

- A-02: the >95% bonded area has no stated measurement.
- A-05: the two XRD scans show different sets of peaks; three of the as-bonded peaks fall at aluminium positions (reviewer's identification).
- A-07: the 5.4-fold microstrain ratio is not established by three-point fits without instrument correction.
- A-08: rocking curves of 0.56-0.75° are broad against 0.012-0.18° reported for bulk (100) wafers [C-011]; no pre-bond curve.
- A-10: the cited works were not found to give a 4-6 MPa cleavage strength [C-004, C-005, C-006].
- B-02, B-05: 2.9 nm region not marked; "Si-rich" zone is mainly C-poor.
- B-08: strain seen in one region with a ~1% baseline offset.
- C-01: Si/SiC overlap falls below the direct pair over the full energy range.
- C-03: a ~30% softening is too large for the measured strain.
- C-05: SiC branch shift with position not shown.
- C-10: model features do not match measured energies.
- C-11: contributions are enhanced in the Si model, not absent without it.
- C-12: below 20 meV the two calculated curves integrate to the same value (about 98 and 100), contrary to "markedly enhanced".
- C-14: the calculated total ratio is about 1.25 (heat-current ratio 1.16) against 1.92 measured; no MD conductance is reported. If the axis unit W in Fig. 3f is a slip for MW, calculated values are 1.7 and 2.6 times the measured ones.
- D-03: TDTR sensitivity shown only at short delays.
- E-01: Fig. 4d gives about 415 K, not 421 K.
- E-04: generality is an outlook.

## 6. References

[25] and [23] support their use. The values attributed to [24] and [22] are not in the abstracts read; a table in [C-001] lists them. [32] supports strain sensitivity in crystalline Ga2O3, not the size of the shift. SI [7] does not report a cleavage strength; SI [5] and [6] could not be judged beyond their abstracts. Two higher measured values are not cited.

## 7. Methods

Sound: a 2×2 sample design (direct/Si, annealed/not), converging imaging and spectroscopy for the interlayer structure, vibrational maps for all four conditions, shown steady-state MD heat flow, tensile tests with photographs. Gaps: TDTR documentation, EELS reference reproducibility, MD reporting, thermal controls, XRD line analysis, FEM inputs, data only on request.

## 8. What would settle the open questions

No finding is Critical. Most decisive first:

1. Ga2O3 thickness, TDTR inputs, sensitivity analysis, uncertainties and both fitted traces.
2. TDTR on the unannealed Si and direct samples and a Si-thickness series, on matched Ga2O3 thickness.
3. EELS re-analysis with common bulk references and replicates.
4. MD conductances with replicas, plus an amorphous-Si control.
5. Device thermometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: crystalline Si interlayer fabricated by bonding | established |
| C-04: interfacial modes near 28 and 55 meV | established in part |
| C-08: overlap rises 41.7 to 56.0% | established in part |
| C-13: Si layer opens new channels | established in part |
| D-02: ITC 165 MW m⁻² K⁻¹ | established in part |
| D-04: about twice the value without Si | established in part |
| D-05: phonon bridging raises ITC | established in part |
| D-06: highest value yet reported | established in part |
| E-03: effective heat-management route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The process produced a 2-inch β-Ga2O3 wafer bonded onto a 6-inch SiC substrate | 1 | Supported | none | High |
| A-02 | with a bonded area exceeding 95% and only small unbonded regions near the… | 1 | Partially Supported | Minor | Medium |
| A-03 | Cross-sectional scanning electron microscopy (SEM) showed a flat and… | 1 | Supported | none | High |
| A-04 | separated by a continuous interfacial layer of approximately 4.4 nm | 1 | Supported | none | High |
| A-05 | X-ray diffraction (XRD) 2θ-ω scans showed preserved β-Ga2O3 reflections… | 1 | Partially Supported | Minor | Medium |
| A-06 | the rocking-curve width of the β-Ga2O3 (400) reflection decreased by 25% | 1 | Supported | none | Medium |
| A-07 | Williamson-Hall analysis further yielded an apparent out-of-plane… | 2 | Unsupported | Minor | Medium |
| A-08 | Si-assisted SAB provides a large-scale, robustly bonded platform with… | 2 | Partially Supported | Minor | Medium |
| A-09 | Tensile testing consistently resulted in cohesive cleavage within the… | 1 | Supported | none | Medium |
| A-10 | comparable to the reported cleavage strength of β-Ga2O3 (4-6 MPa) | 1 | Unsupported | Minor | Medium |
| B-01 | A nanoscale crystalline Si interlayer is designed and fabricated by wafer… | 2 | Supported | none | High |
| B-02 | GaOSiC-Si-A contained a continuous interfacial layer of approximately 4.2… | 1 | Partially Supported | Minor | Medium |
| B-03 | GaOSiC-A instead retained an approximately 3.1-nm amorphous interlayer,… | 1 | Supported | none | High |
| B-04 | Before annealing, GaOSiC-Si exhibited an approximately 4.7-nm disordered… | 1 | Supported | none | Medium |
| B-05 | Energy-dispersive X-ray spectroscopy (EDS) identified a distinct Si-rich… | 1 | Partially Supported | Minor | Medium |
| B-06 | The microscopy and spectroscopic evidence therefore support the formation of… | 2 | Supported | none | Medium |
| B-07 | GaOSiC-A retained a higher oxygen signal across the transition region than… | 1 | Supported | none | Medium |
| B-08 | GaOSiC-A developed a pronounced positive εyy near the interface, indicating… | 2 | Partially Supported | Minor | Medium |
| B-09 | The concurrent oxygen redistribution and positive εyy suggest that oxygen… | 2 | Supported | none | Medium |
| C-01 | Below 60 meV, the overlap factors of Si with β-Ga2O3 and SiC reached 41.5%… | 2 | Partially Supported | Minor | High |
| C-02 | At the GaOSiC-A interface, the low-energy β-Ga2O3 mode shifted toward lower… | 1 | Supported | none | High |
| C-03 | this softening is attributed mainly to the tensile lattice expansion… | 2 | Unsupported | Minor | Medium |
| C-04 | GaOSiC-Si-A exhibited distinct interfacial modes near 28 and 55 meV | 2 | Partially Supported | Major | Medium |
| C-05 | together with a shift of the adjacent SiC phonon branches toward lower… | 2 | Unsupported | Minor | Low |
| C-06 | From GaOSiC-A to GaOSiC-Si-A, the interface/β-Ga2O3 overlap increased from… | 2 | Unsupported | Major | Medium |
| C-07 | the interface/SiC overlap increased from 70.1% to 73.2% | 2 | Supported | none | Low |
| C-08 | The overlap shared by all three spectra increased from 41.7% to 56.0%. | 2 | Partially Supported | Major | Medium |
| C-09 | The PDOS calculated for GaOSiC-Si-A showed that the Si phonon bridge… | 2 | Supported | none | Medium |
| C-10 | Spatially resolved phonon spectra calculated from the annealed atomistic… | 2 | Partially Supported | Minor | Medium |
| C-11 | Two additional contributions within 20-40 and 40-60 meV appeared in… | 2 | Contradicted | Minor | Medium |
| C-12 | Below 20 meV, a transport channel was present in both models but was… | 2 | Contradicted | Minor | High |
| C-13 | Spatially resolved electron energy-loss spectroscopy and molecular dynamics… | 2 | Partially Supported | Major | Medium |
| C-14 | These combined contributions account for the improved phonon transmission… | 2 | Partially Supported | Minor | Medium |
| D-01 | The directly bonded and annealed GaOSiC-A interface exhibited an ITC of 86… | 2 | Partially Supported | Major | Medium |
| D-02 | The engineered interface raises the interfacial thermal conductance to 165… | 2 | Partially Supported | Major | Medium |
| D-03 | Changing the TBR by ±20% from the best-fit value produced discernible… | 2 | Partially Supported | Minor | Medium |
| D-04 | Time-domain thermoreflectance (TDTR) measurements give an ITC of ~165 MW m-2… | 2 | Partially Supported | Major | Medium |
| D-05 | A nanoscale crystalline Si interlayer is designed and fabricated by wafer… | 2 | Partially Supported | Major | Medium |
| D-06 | the highest value yet reported for β-Ga2O3/SiC interfaces | 3 | Partially Supported | Major | Medium |
| D-07 | This value is among the highest reported for β-Ga2O3/SiC interfaces in… | 2 | Supported | none | Medium |
| D-08 | an ITC of approximately 105 MW m-2 K-1 has been reported for a directly… | 1 | Supported | none | Medium |
| D-09 | progressively improving the interfacial thermal conductance (ITC) from 21.2… | 1 | Supported | none | Medium |
| E-01 | reduced the simulated peak temperature by approximately 50 K (from 469 to 421 K) | 2 | Partially Supported | Minor | Medium |
| E-02 | GaOSiC-Si-A consistently shows a lower temperature rise than GaOSiC-A,… | 1 | Supported | none | High |
| E-03 | These results offer an effective way to manage heat in β-Ga2O3 devices | 2 | Partially Supported | Major | Medium |
| E-04 | point to a general approach for building phonon-bridging interfaces that… | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Shen et al. (doi:10.1038/s41467-025-65750-8) | full_text | confirmed |
| C-002 | H. Yang et al. (arXiv:2604.15394) | full_text | confirmed |
| C-003 | J. Liang et al. (arXiv:2209.05669) | full_text | confirmed |
| C-004 | X.-Q. Zheng et al. (doi:10.1063/5.0050421) | full_text | confirmed |
| C-005 | S. Mu et al. (doi:10.1063/5.0019915) | abstract | confirmed |
| C-006 | Y. Yao et al. (doi:10.1063/5.0180389) | abstract | confirmed |
| C-007 | W. Xu et al. (doi:10.1021/acsaelm.3c01614) | abstract | confirmed |
| C-008 | Z. Cheng et al. (doi:10.1021/acsami.0c11672) | full_text | confirmed |
| C-009 | Y. Song et al. (doi:10.1021/acsami.1c09736) | abstract | confirmed |
| C-010 | R. Korlacki et al. (doi:10.1103/PhysRevB.102.180101) | abstract | confirmed |
| C-011 | C. Golz et al. (doi:10.1103/PhysRevMaterials.3.124604) | full_text | confirmed |
| C-012 | P. Jiang (doi:10.1063/1.5046944) | full_text | confirmed |
| C-013 | D. G. Cahill (doi:10.1063/1.1819431) | abstract | confirmed |

## Appendix C: Limits of this review

- Values read from figures (spectra, spectral conductance) were digitized by this review from rendered pages; about ±1 meV and ±7% on band integrals. Phase 7 re-digitized Fig. 3b,d,f independently.
- Fig. 3f prints its axis as W m⁻² K⁻¹ meV⁻¹; absolute comparisons with TDTR assume MW was meant.
- Ga2O3 heat capacity, Si plasmon energies, Grüneisen range, Si and SiC atomic densities, aluminium peak positions and solid-phase-epitaxy activation energy are recalled and unverified; none carries a Critical or Contradicted finding. The TDTR depth estimate uses the recalled heat capacity.
- SI [5], [6], references [22] and [24] were read as abstracts only; reference checks of the other background citations were not made.
- No raw data or model files were available.
