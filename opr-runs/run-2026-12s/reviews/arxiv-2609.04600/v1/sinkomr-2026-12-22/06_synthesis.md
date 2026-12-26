# Review of "Demonstration of room-temperature, magnetic-field-free, and ultralow-power spin-orbit torque logic device based on composition-uniform van der Waals magnet Fe3GaTe2"

| | |
|---|---|
| Paper | arXiv:2609.04600v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports room-temperature, field-free current switching and AND/NAND logic in one Fe3GaTe2(37 nm)/Pt(4 nm) double-cross Hall device, and derives jc0 = 1.8×10^7 A/cm2, Δ = 50 and a projected 1.5 fJ write energy, 40 times below W/CoFeB. The geometry dependence of the zero-field signal is real evidence that the current path breaks the symmetry. But the current toggles only about 2-5 % of the anomalous Hall signal, the pulse-width data (67-400 μs) do not determine Δ, and the fJ figure and 40-fold advantage are extrapolations that the data do not support. The most important reason is that the headline numbers rest on a fit and projection far beyond what was measured.

**In plain language.** The authors passed current through a tiny magnetic device and saw its magnetic reading flip in a controllable way without an external magnet. Only a small part of the magnet appears to flip. The claims about how little energy a future miniature version would use were not measured; they are calculated from data taken with pulses tens of thousands of times longer.

## 2. What the paper establishes
- Perpendicular remanent states at room temperature (A-06).
- Zero-field hysteretic Hall signal under current in the two asymmetric geometries, of opposite sense, and none in the symmetric geometry (B-02), a well-chosen control pair.
- Truth tables for AND and NAND on that small signal (narrow form of D-01, B-01).
- A current-distribution model consistent with a parallel-film estimate (E-03).
- The narrow priority statements (A-01, A-03) met no counterexample in a limited search.

## 3. Main problems
### 3.1 Critical

#### I-1: The pulse-width fit does not determine Δ or jc0 (E-02, E-01)
Fig. 3d covers 0.8 decade and the fitted value refers to 1 ns, 4.8 decades below. The drawn lines in Fig. 3d do give 47 and 50, but a least-squares refit of the plotted points does not give those lines: two of four branch slopes are consistent with zero, Δ runs from about 20 to 65 (about 25-27 per cross) and Ic0 is about 5.4-6.3 mA per cross against 4.0-4.6 mA. Δ = 50 is not established; jc0 is at best an order of magnitude estimate (about 2-3×10^7 A/cm2 under Eq. 1). Resolution: pulse widths over several decades with repeated switching probability.

#### I-2: The energy and 40-fold advantage are unmeasured projections (F-01, F-02, F-05)
1.5 fJ assumes the extrapolated Ic0, thermal-activation behaviour at τ = τ0, linear scaling from 2 μm to 50 nm, and a few-percent switching. It reproduces from Eq. (2) with all current through the 4 nm Pt resistance (a parallel bilayer gives 0.8 fJ; that choice is conservative). The W/CoFeB comparison has unstated inputs; ref. 55's values give about 50-110 times, and compare measured ns devices with a projection. The comparison with 2D transistor logic has the same weakness, and ref. 58 reports 0.644 pJ per bit for a memory. Resolution: nanosecond switching of a scaled bit with measured energy.

### 3.2 Major

#### I-3: Only a few percent of the Hall signal switches (B-01, D-01, F-06)
Loops in Fig. 1g are about 0.1 Ω against a 3.8 Ω field step; Fig. 3 is normalized. The logic is a proof of principle on partial switching in one device; density, power and scalability are not demonstrated. Resolution: unnormalized data, imaging, full switching, several devices.

#### I-4: The mechanism is not established (C-01, C-02, C-03, C-04)
Opposite trends in the two crosses (Fig. 2b) indicate a current-induced loop shift, but its size and ±0.03 mT/mA precision rest on loops sampled every 4 mT. The quoted field (at most 0.9 mT) is over 20 times below the coercivity, and the needed collapse of Hc is not measured; the device's DC data show Hc rising for one polarity. The Oersted field of the bent current path has the same left/right sign change and is not computed (of order 0.6 mT at 3 mA, a rough estimate). Resolution: fine-step loops, Biot-Savart from the existing current model, non-spin-Hall control, Hc under pulses.

## 4. Minor and cosmetic points
- In a macrospin estimate the toy model's cancellation at HL = ±1 mT is about two orders too large; the paper calls the model phenomenological (B-04).
- NAND initialization current sign contradicts Fig. 3b (D-02).
- 3.0 mA gives 1.4×10^7, not 1.3×10^7 A/cm2 (B-03); 4.6 mA gives 2.16, not 2.0×10^7.
- By the paper's numbers the areal moment of the 37 nm Fe3GaTe2 is 5.7 times that of 1 nm CoFeB, so lower Ms is not a reason for lower power (F-04).
- The Pt-over-W argument uses values not measured at this interface (F-03).
- Ref. 30 is described as needing an Fe-concentration gradient; none was found in it (A-04).
- Composition uniformity is not measured (A-02); the no-Pt control and heating analysis are in an unsupplied supplement (A-05, B-05).
- References 2/27 and 16/32 are duplicates; ref. 13 lacks a year; Fig. 1h caption says "current density" but plots current; Fig. 4b comparison points are uncited; "write power" is an energy.
- Kajale et al. (2024) on room-temperature Fe3GaTe2/Pt switching is not cited [C-013].

## 6. References
Refs. 29 supports its use; 13, 55, 30, 26, 56, 57, 58, 59 support it in part; 10, 15 and 28 could not be judged from what was read. Refs. 37-46 and 52 (mechanism and method) were not read.

## 7. Methods
Sound: argon transfer, symmetric-geometry control, mirror-image crosses, modest DC currents in the loop-shift measurement. Gaps: normalized readout, loop-shift resolution, short pulse-width range, projection chain, single device, no composition data or deposited data.

## 8. What would settle the open questions
Smallest set for the Critical issues: (a) Ic or switching probability from ns to ms; (b) ns switching and energy of a scaled bit. Then: unnormalized loops and Kerr imaging; fine-step loop shift; Oersted calculation; Hc under pulses; more devices.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| A-01: first room-temperature field-free vdW spin logic | established |
| B-01: field-free switching of the FGT bit | established in part |
| D-01: field-free AND/NAND | established in part |
| E-01: jc0 = 1.8×10^7 A/cm2 | established in part |
| E-02: Δ = 50 | not established |
| F-01: 1.5 fJ/bit at 1 ns | not established |
| F-02: 40 times below W/CoFeB | not established |
| F-06: potential for dense, low-power, scalable computing | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | priority of a room-temperature field-free vdW spin logic device | 2 | Supported |  | Low |
| A-02 | composition-uniform, no gradient | 1 | Partially Supported | Minor | Medium |
| A-03 | priority for patterned uniform FGT/Pt | 2 | Supported |  | Medium |
| A-04 | requirements of the Fe4GeTe2 devices | 1 | Partially Supported | Minor | Medium |
| A-05 | no switching without Pt | 2 | Cannot Evaluate | Minor | High |
| A-06 | PMA and remanent states | 1 | Supported |  | High |
| B-01 | field-free switching of the Fe3GaTe2 bit | 2 | Partially Supported | Major | High |
| B-02 | geometry dependence | 2 | Supported |  | Medium |
| B-03 | switching current at 200 μs | 1 | Partially Supported | Minor | High |
| B-04 | toy model of the three geometries | 2 | Unsupported | Minor | Medium |
| B-05 | SOT dominance despite heating | 2 | Cannot Evaluate | Minor | High |
| C-01 | loop-shift field and its slope | 2 | Partially Supported | Major | Medium |
| C-02 | Heff explains field-free switching | 2 | Unsupported | Major | Medium |
| C-03 | attribution to perpendicular spins | 2 | Partially Supported | Major | Medium |
| C-04 | coercivity lowered at 4 mA | 2 | Unsupported | Major | Medium |
| D-01 | AND and NAND gates | 2 | Partially Supported | Major | High |
| D-02 | initialization currents | 1 | Contradicted | Minor | High |
| E-01 | intrinsic field-free jc0 | 2 | Partially Supported | Major | Medium |
| E-02 | thermal stability factor 50 | 2 | Unsupported | Critical | High |
| E-03 | Pt current fraction | 1 | Supported |  | Medium |
| F-01 | 1.5 fJ per bit at 1 ns | 3 | Unsupported | Critical | High |
| F-02 | 40 times below W/CoFeB | 3 | Unsupported | Critical | High |
| F-03 | why Pt beats W | 2 | Partially Supported | Minor | Medium |
| F-04 | magnetization as a reason for low power | 2 | Contradicted | Minor | High |
| F-05 | orders of magnitude below 2D transistor logic | 3 | Unsupported | Major | High |
| F-06 | potential for dense, ultralow-power, scalable computing | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Yun et al., Efficient current-induced spin torques and field-free magnetization switching in a room-temperature van der Waals magnet, Sci. Adv. 9, eadj3955 (2023) | full_text | confirmed |
| C-002 | K. Garello et al., Manufacturable 300mm platform solution for Field-Free Switching SOT-MRAM, Symposium on VLSI Circuits (2019) | full_text | confirmed |
| C-003 | F. Gao et al., Polarity-tunable field-free room-temperature spin orbit torque switching via topological symmetry breaking in an all-vdW heterostructure for spin logic applications, Nat. Commun. 17, 3826 (2026) | full_text | confirmed |
| C-004 | Du et al., Subnanosecond Field-Free Switching of a Wafer-Scalable van der Waals Ferromagnet at Room Temperature, Adv. Mater. 37, e05190 (2025) | abstract | confirmed |
| C-005 | Jiang et al., Room-Temperature Spin-Logic Operations in van der Waals Ferromagnet Fe3GaTe2, Nano Lett. 25, 9712 (2025) | abstract | confirmed |
| C-006 | Wang et al., Cascadable in-memory computing based on symmetric writing and readout, Sci. Adv. 8, eabq6833 (2022) | full_text | confirmed |
| C-007 | Zhu, Ralph and Buhrman, Maximizing spin-orbit torque generated by the spin Hall effect of Pt, Appl. Phys. Rev. 8, 031308 (2021) | full_text | confirmed |
| C-008 | Zhu, Zhu and Buhrman, Fully Spin-Transparent Magnetic Interfaces Enabled by the Insertion of a Thin Paramagnetic NiO Layer, Phys. Rev. Lett. 126, 107204 (2021) | full_text | confirmed |
| C-009 | Guan et al., Highly efficient current-induced domain wall motion in a room temperature van der Waals magnet, Nat. Commun. 16, 10790 (2025) | full_text | confirmed |
| C-010 | Liu et al., A full-featured 2D flash chip enabled by system integration, Nature 646, 1081 (2025) | full_text | confirmed |
| C-011 | Ghosh et al., A complementary two-dimensional material-based one instruction set computer, Nature 642, 327 (2025) | abstract | corrected |
| C-012 | Koch, Katine and Sun, Time-Resolved Reversal of Spin-Transfer Switching in a Nanomagnet, Phys. Rev. Lett. 92, 088302 (2004) | abstract | confirmed |
| C-013 | Kajale et al., Current-induced switching of a van der Waals ferromagnet at room temperature, Nat. Commun. 15, 1485 (2024) | abstract | confirmed |
| C-014 | Wang et al., Magnetism modulation in Co3Sn2S2 by current-assisted domain wall motion, Nat. Electron. 6, 119 (2023) | full_text | confirmed |
| C-015 | Pai et al., Determination of spin torque efficiencies in heterostructures with perpendicular magnetic anisotropy, Phys. Rev. B 93, 144409 (2016) | abstract | confirmed |

## Appendix C: Limits of this review
No supplementary material; no raw data; values read from figures carry about ±0.1 mA, ±0.02 Ω, ±2 mT reading uncertainty. Refs. 10, 26, 28, 52, 59 and Kajale read as abstracts only; mechanism references 37-46 were not read and no finding rests on them. The refit is least squares on points read by eye; Phase 7 repeated it unweighted and error-bar weighted. Every outside source the review relies on was opened, several at abstract level only.
