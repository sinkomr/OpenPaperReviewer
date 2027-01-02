# Review of "Spin-Reorientation-Induced Topological Hall and Nernst Effects in a Kagome Magnet Tb(Mn1-xCrx)6Sn6, x ≈ 0.4"

| | |
|---|---|
| Paper | arXiv:2612.46820v1 |
| Notices on the paper | none found on the arXiv page or in the Crossref record of the published version (doi:10.1103/6cbz-w37v, Phys. Rev. Materials 10, 124417), which was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that about 40 % Cr substitution in TbMn6Sn6 lowers the ordering and spin-reorientation temperatures, opens a window of roughly 160–180 K with both in-plane and out-of-plane moments, and gives topological Hall and Nernst signals tied to that reorientation and to scalar spin chirality. The magnetic part holds up. The Hall and Nernst data do depart from a simple "ordinary plus magnetization-proportional" model, by up to about 1.6 µΩ cm and 0.45 µV/K. The single most important gap is that calling these departures topological assumes the anomalous signal is proportional to the net magnetization. A paper the authors cite shows it is not in this Cr-doped series near magnetization compensation. In addition, the Nernst data disagree with each other between figures, and the plotted Hall residual does not lie in the temperature–field window the text states. The evaluated version is arXiv v1; the published version may differ.

**In plain language.** The authors made a magnetic crystal and found that adding chromium changes the temperature at which its magnetic moments turn from one direction to another. They also saw an extra bump in two electrical signals and attribute it to twisted magnetic patterns. The bump is there in their analysis, but the analysis assumes something that may not be true for this material, so a twisted pattern has not been demonstrated.

## 2. What the paper establishes

- Cr substitution lowers Tc to about 230 K and the reorientation to about 180 K (A-02), seen in susceptibility and consistent with an independent single-crystal series.
- Between about 160 and 180 K the crystal has both moment components (B-01, B-02), and below it is a c-axis ferrimagnet (B-04). Susceptibility and neutron order parameters agree on the temperatures.
- A hysteretic c-axis response at 50 K, a hard in-plane direction, and field-induced steps for H∥c above the window (A-03, A-05, A-06, A-07), with matching steps in magnetoresistance (C-02, apart from a wrong panel number).
- Hall and Nernst field sweeps with clear steps that track each other (D-07); their magnitudes are of the order reported for related compounds (C-06, D-05).
- The neutron, magnetization and transport measurements were made on one crystal, which removes composition differences between techniques.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The topological attribution rests on an anomalous term assumed proportional to M (D-01, D-03, D-09, D-10, E-04)

The extraction takes R0 and RS from 3–5 T and subtracts R0H + RS·4πM at all lower fields, where the field is still rotating the moments of a ferrimagnet (Fig. 3b). Cr-doped TbMn6Sn6 crystals keep a finite anomalous Hall effect as the net magnetization is compensated [C-001], so the anomalous signal is not a fixed multiple of net M. The paper's own numbers point the same way (estimate from plot readings): ρyx/M is about 13 µΩ cm per µB at 50 K against about 4.7 for the anomalous term at 180 K, although ρxx is smaller at 50 K (Figs. 1c, 2b, 3b; the 5 T sweep protocol is not stated). Subtracting a scaled M(H) is a known source of false topological signals [C-002]. The Nernst analysis uses the same step, so agreement between the two residuals does not identify chirality. What the data show is a residual relative to a model. Resolving it needs a sublattice-resolved anomalous term or direct evidence of chirality.

#### I-2: Confinement to the reorientation window, and that reorientation is required, are not shown (D-06, E-01)

The text puts the effect at 165–200 K and 1.0–2.0 T. Fig. 3c has extrema at about 0.25 T (170 K) and 0.9 T (180 K) and a signal from near zero field to 2.8 T (190 K); Fig. 3d keeps 0.5–0.9 µΩ cm at 200–215 K. No Hall or Nernst data below 165 K are shown, so absence below Tl is not demonstrated. At 190 K, above Tsr, the residual is still about 80 % of its 180 K value, and no fluctuation or domain measurement is presented. The data show a correlation with field-driven moment rotation, not that the zero-field reorientation window is required. Sweeps at 50–160 K with the same analysis would test this.

#### I-3: The two Nernst datasets disagree (C-05)

Fig. 2b (Syx at 5 T against temperature) reaches about 2.8 µV/K near 180–190 K. Figs. 4a and 4b give about 1.75–1.8 µV/K at 180 K and 5 T, and the text quotes a maximum of 2.3. The difference of about 1 µV/K is more than twice the extracted topological Nernst term (≈0.44 µV/K), and the ratio of the two runs changes with temperature (about 1.2 to 2), so one calibration factor does not explain it. The Hall data of Figs. 2b and 3a agree to within about 10 %. An overlay of the two Nernst runs with their thermometry calibration is needed.

#### I-4: The neutron data do not exclude static noncoplanar textures (B-07)

An order-of-magnitude estimate (calculation, adiabatic limit, full spin polarization): |ρT/R0| ≈ 1.6/0.29 ≈ 5.5 T of emergent field corresponds to one flux quantum per (27 nm)², with satellites at Δq ≈ 0.02 Å⁻¹. WAND² is a medium-resolution wide-angle instrument [C-013] with Q from 0.9 Å⁻¹ here, and no detection limit is given. SANS or Lorentz TEM on this crystal would settle it. Lower spin polarization would shorten the period in proportion to the square root of the polarization.

## 4. Minor and cosmetic points

- ρyx(T) at 5 T peaks near 135 K, not near Tsr (C-04, Contradicted).
- Ref. [29] reports 1.71 µV/K for ErMn6Sn6, not 2.1 (C-07, Contradicted).
- The metamagnetic transitions are in Fig. 1c, not 1d (C-02, and again on p.9).
- The fluctuation and domain-wall accounts (E-02, E-03) have no supporting measurement or estimate. The paper offers them as speculation, so they are rated Minor.
- The Sxx minimum is too broad to mark Tl (C-01).
- Fig. 3d colour bar reads Ω–cm and tops out at 1.48 against 1.60 in the text; no uncertainty on ρT (D-04).
- The printed Mott relation omits the Sxx term, about 0.24 µV/K here (D-08).
- The 130 K Nernst step is called noise without a repeat (D-11).
- No data set is listed for the 200 K structure of Fig. 5b (B-05); Table S1, the refinements and field maps, Fig. S1 and Fig. S4 were not available (A-01, B-03, B-06, C-03, D-02).
- The generalization to other compounds is unsupported (E-05), and "topological" in the summary statement depends on I-1 (E-06).
- Citations: ref. [43] (Heusler alloys) does not bear on RMn6Sn6 hole doping (F-02); ref. [30] names a double-fan structure, not a transverse conical spiral (F-04); ref. [40] could not be read (F-03); ref. [34] is in Adv. Mater., not Adv. Funct. Mater., and its abstract does not mention a Hall effect (F-06). Ref. [47] is a FullProf graphical interface; ref. [14] has article number L161115; ref. [48] is titled RMn6Sn6.
- Not discussed: ref. [41] reports |ρT| of 19.1 µΩ cm in the sister compound TbCr2Mn4Sn6 [C-009], about twelve times the present value.

## 5. Concerns raised at intake

None: standard review (the run was automated).

## 6. References

Refs. [29] (THE comparison), [32], [39], [41], [56] and [61] support their use as far as checked, some only at abstract level. Refs. [27], [28], [30] and [63] support their use in part, mostly because they concern different magnetic structures. Ref. [29] does not support the 2.1 µV/K value, and ref. [43] does not support the sentence it is attached to. Refs. [34] and [40] could not be read in full.

## 7. Methods

Order-parameter neutron scans, magnetization and magnetoresistance are consistent and adequate for the phase window. The Hall and Nernst decompositions share one unverified assumption. The Nernst channel has an unexplained internal disagreement. The wide-angle neutron maps cannot be shown to see long-period textures. No uncertainties, sample dimensions, thermal-calibration details or data statement are given.

## 8. What would settle the open questions

Most decisive first; items 1–3 address the Major findings.

1. Test whether the anomalous Hall and Nernst terms follow net M through the reorientation (sublattice moments under field from neutrons or XMCD, against σxy), and redo the extraction accordingly.
2. Reconcile Fig. 2b with Fig. 4, with ΔT, calibration and symmetrization stated.
3. Hall and Nernst field sweeps from 50 to 160 K, with the same analysis.
4. SANS, Lorentz TEM or MFM on this crystal at 170–190 K under 0–2 T.
5. Refinement tables with a two-phase alternative; error bars on R0, RS, ρT and ST.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Cr lowers Tc and Tsr | established |
| B-01: intermediate phase with both moment components | established |
| D-03: sizable topological Hall effect | established in part |
| D-09: sizeable topological Nernst effect | established in part |
| E-01: effects induced by spin reorientation | established in part |
| E-04: ascribable to scalar spin chirality | established in part |

For D-03 and D-09, "in part" means a residual signal is shown, not its topological origin. For E-04 it means chirality remains an untested candidate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX confirms composition | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Cr lowers Tc and Tsr | 1 | Supported | none | High |
| A-03 | Three anomalies in both orientations | 1 | Supported | none | High |
| A-04 | ZFC/FC bifurcation below 150 K | 1 | Supported | none | High |
| A-05 | Hysteresis at 50 K, linear in-plane | 1 | Supported | none | High |
| A-06 | Uniaxial anisotropy at low T | 1 | Supported | none | Medium |
| A-07 | Metamagnetic-like transition for H∥c | 1 | Supported | none | High |
| B-01 | Intermediate phase between two ferrimagnetic states | 2 | Supported | none | Medium |
| B-02 | Intermediate phase absent in parent | 2 | Supported | none | Medium |
| B-03 | Nearly collinear canted structure at 165 K | 2 | Cannot Evaluate | Minor | Low |
| B-04 | Collinear c-axis ferrimagnet at low T | 1 | Supported | none | High |
| B-05 | Refinement at 200 K | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | No new reflections at 0.7 and 1.2 T | 2 | Cannot Evaluate | Minor | Low |
| B-07 | Static noncoplanar structures excluded | 2 | Unsupported | Major | Medium |
| C-01 | Anomalies in ρxx and Sxx near Tl | 1 | Partially Supported | Minor | High |
| C-02 | MR steps at the metamagnetic field | 1 | Partially Supported | Cosmetic | High |
| C-03 | Butterfly MR below Tl | 1 | Cannot Evaluate | Minor | Low |
| C-04 | Maximum of ρyx(T) and Syx(T) near Tsr | 1 | Contradicted | Minor | High |
| C-05 | Maximum Nernst coefficient about 2.3 µV/K | 1 | Contradicted | Major | High |
| C-06 | Comparable to other RMn6Sn6 | 1 | Supported | none | Medium |
| C-07 | 2.1 µV/K in ErMn6Sn6 | 1 | Contradicted | Minor | High |
| D-01 | Decomposition into normal, anomalous and topological parts | 2 | Partially Supported | Major | High |
| D-02 | Alternative extraction gives similar results | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Sizable topological Hall effect | 2 | Partially Supported | Major | High |
| D-04 | Maximum of 1.60 µΩ cm near 180 K | 2 | Partially Supported | Minor | High |
| D-05 | Comparable to YMn6Sn6 and ErMn6Sn6 | 1 | Supported | none | High |
| D-06 | THE confined to 165–200 K and 1.0–2.0 T | 2 | Contradicted | Major | High |
| D-07 | Syx field features mirror ρyx | 1 | Supported | none | High |
| D-08 | Opposite signs and the Mott relation | 2 | Partially Supported | Minor | Medium |
| D-09 | Sizeable topological Nernst effect in a similar region | 2 | Partially Supported | Major | High |
| D-10 | Common chirality-related origin | 3 | Unsupported | Major | High |
| D-11 | 130 K anomaly is noise | 1 | Unsupported | Minor | Medium |
| E-01 | THE is induced by and needs spin reorientation | 2 | Partially Supported | Major | High |
| E-02 | Stronger transverse fluctuations give larger THE in the intermediate phase | 3 | Unsupported | Minor | High |
| E-03 | Domain walls absent or too narrow away from the window | 2 | Unsupported | Minor | High |
| E-04 | Origin in scalar spin chirality from fluctuations or domain walls | 3 | Partially Supported | Major | High |
| E-05 | Generic scenario for other THE systems | 3 | Unsupported | Minor | Medium |
| E-06 | Cr substitution reshapes magnetism and transport | 2 | Partially Supported | Minor | High |
| F-01 | Parent Tsr ≈ 309 K | 1 | Supported | none | High |
| F-02 | Hole doping enhances intrinsic AHC (first principles) | 1 | Partially Supported | Cosmetic | Medium |
| F-03 | Earlier neutron work found an intermediate region | 1 | Cannot Evaluate | Minor | Low |
| F-04 | YMn6Sn6 THE first attributed to a TCS structure | 1 | Partially Supported | Minor | Medium |
| F-05 | SANS found no skyrmion lattice in the parent | 1 | Supported | none | High |
| F-06 | THE in TbMn6Sn6 attributed to skyrmion textures | 1 | Cannot Evaluate | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. M. DeStefano et al.: doi:10.1126/sciadv.adx4671 | full_text | confirmed |
| C-002 | G. Kimbell et al.: doi:10.1038/s43246-022-00238-2 | full_text | confirmed |
| C-003 | N. J. Ghimire et al.: doi:10.1126/sciadv.abe2680 | full_text | confirmed |
| C-004 | K. Fruhling et al.: doi:10.1103/PhysRevMaterials.8.094411 | full_text | confirmed |
| C-005 | O. O. Emmanuel et al.: doi:10.1002/adfm.202418715 | full_text | confirmed |
| C-006 | H. Zhang et al.: doi:10.1038/s41467-022-28733-7 | full_text | confirmed |
| C-007 | Q. Wang et al.: arXiv:1906.07986 | full_text | confirmed |
| C-008 | Q. Wang et al.: doi:10.1103/PhysRevB.103.014416 | full_text | confirmed |
| C-009 | W. Xia et al.: arXiv:2405.15210 | full_text | confirmed |
| C-010 | S. Roychowdhury et al.: doi:10.1002/adma.202201350 | abstract | confirmed |
| C-011 | A. K. Nayak et al.: doi:10.1038/nmat4248 | full_text | confirmed |
| C-012 | Z. Xu et al.: arXiv:2610.04903 | full_text | confirmed |
| C-013 | M. D. Frontzek et al.: doi:10.1063/1.5033900 | full_text | confirmed |
| C-014 | D. Xiao et al.: doi:10.1103/PhysRevLett.97.026603 | full_text | confirmed |
| C-015 | Z. Li et al.: doi:10.1002/adma.202211164 | abstract | confirmed |
| C-016 | N. Esaki et al.: doi:10.1103/fhwj-76zp | full_text | confirmed |
| C-017 | H. Zhang et al.: doi:10.1063/5.0295821 | abstract | confirmed |
| C-018 | Z. Zhang et al.: arXiv:2403.17354 | full_text | confirmed |
| C-019 | P. Schobinger-Papamantellos et al.: doi:10.1016/S0925-8388(00)00777-5 | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (Table S1, Figs. S1–S8) was not available: arXiv has no ancillary files, and the APS pages returned HTTP 403. The published version was not read, and it may have changed points raised here.
- No raw data; all plot values were read from the rendered figures.
- Several references were read as preprints; [56], [67] and [34] only as abstracts; [40] not at all.
- Refs. [11], [33], [42], [25], [31], [50] and most background references were checked for their records only.
- The estimates in I-1 and I-4 are order-of-magnitude.
