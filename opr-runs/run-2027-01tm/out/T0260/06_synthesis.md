# Review of "Millimeter-Scale, Atomically Controlled 2D Topological Insulators Revealed by Multimodal Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2603.14199, v1 |
| Notices on the paper | none found (arXiv page, Crossref record of the journal version, PMC record) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the paper has since appeared as ACS Nano 20, 28408 (2026), and the Supporting Information read here is that of the journal version.

## 1. Summary

The paper reports MBE-grown 1-5 QL Bi2Te3 (BT) and MnBi2Te4/(Bi2Te3)n (MBT/(BT)n) films and argues that 2 QL BT and MBT/BT are millimeter-scale, atomically controlled 2D topological insulators with gaps of about 100 and 150 meV. The layer-resolved ARPES is clear, 2 QL BT is electronically the same at nine spots across 1 mm, and the measured gaps match the rounded numbers. What is not established is the topological identification and several extensions of it. The main reason is that each experimental test of inversion or edge states depends on a calculation or an assumption that the data do not test: the photon-energy contrast has uncontrolled matrix elements, the time-resolved phase is measured against a band that does not bound the gap, and the edge signal comes from one step edge. The inversion is plausible and agrees with published theory; it is consistent with the data rather than demonstrated by them. Millimeter uniformity is not shown for MBT/BT, and room-temperature operation and stability are not tested.

**In plain language.** The team made very thin crystal films and measured their electrons carefully. The films very likely have the expected layered structure and energy gaps. The evidence that they are a special "topological" insulator with conducting edges is suggestive but indirect. Claims about large-area uniformity of the second material, room-temperature use and stability go further than the measurements.

## 2. What the paper establishes

- Layer-by-layer growth with distinct quantum-well sub-bands for 1-5 QL (B-01), a buried-surface Dirac branch that behaves as expected with thickness (B-03), and the closing of the anti-crossing gap by 4 QL (B-05).
- The same 2 QL BT spectrum at nine spots over 1 mm (A-01), about 90% coverage in AFM (A-03), continuity across a substrate step (A-05), and a linewidth near that of a cleaved crystal (A-07).
- Gaps of 91 meV (2 QL BT) and 152 meV (MBT/BT) between fitted features (G-01, F-01); the MBT/BT separation shrinks as BT layers are added, as a hybridization gap should.
- Coherent phonons at 0.65 and 1.81 THz with the lower one thickness dependent (D-01), and a photon-energy contrast that resembles the calculated orbital map (C-03).
- Calculations that give an inverted 2 QL BT with edge states, as earlier theory did (C-01, D-03, D-06), and an interfacial-coupling mechanism taken from published theory (F-03).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The edge-state identification rests on one step edge (E-03)

Fig. 3 shows one line scan across one 0/2 QL boundary. Conductance in a strip under 1 nm wide exceeds that of the film over a broad bias range, inside and outside the gap. Trivial step states, tip geometry at a 2 nm step and substrate interface states are not excluded; the 0/1 QL control (E-02) has a 0.4-0.5 V gap and a noise floor roughly twenty times higher. The bias axis is given relative to an unstated V_dp (E-01). The body text says the topological nature is hard to verify; the abstract says the states are resolved. In-gap maps along several edges of different orientation, with the decay length and the absolute bias, would settle it.

#### I-2: The inversion in 2 QL BT is consistent with the data, not isolated by them (C-02, D-07)

Photon energy: the contrast subtracts a 40.8 eV lamp map, scaled by 156, from a 6 eV laser map. The paper's Fig. S9 shows atomic cross sections only down to about 10 eV (Bi) and 17 eV (Te), and its Fig. S10 shows strong final-state suppression at 21.2 eV. Time domain: the gap lies between the pseudo surface state (PSS) and the valence band, but the antiphase is measured between the valence band and the next band up, about 0.36 eV above the PSS; the SI states that the PSS oscillation and phase are not resolved. The calculation (Fig. S13d) moves the PSS like the upper band, but that is not a measurement. The link to topology is then the frozen-phonon calculation alone. A photon-energy and polarization series with matrix-element calculations, and the PSS phase, would settle it.

#### I-3: MBT/BT as a robust 2D TI (F-04, F-05, F-06)

The thickness series supports a top-bottom hybridization gap. That it is inverted rests on theory and on a 6/21.2 eV contrast, although the SI attributes 21.2 eV intensity loss in BT films to final states. The spectra are at 13 K, below the quoted T_c of about 20 K (measured ex situ on a different thickness), while the argument is made for the paramagnetic phase. The statement that the gap persists above T_c has no spectrum behind it in the text or SI. No edge state is measured and robustness is not tested. SI Note 4 reports no magnetically induced gap and no change across T_c in MBT/(BT)5, at a Dirac-point feature, and disputes related work that finds an exchange gap in MBT on 6 QL BT [C-010]; its own calculation gives about 0.1 eV of ferromagnetic gap at n = 1, so the bilayer still needs a spectrum above T_c. Spectra above T_c, edge spectroscopy and exposure tests would settle it.

#### I-4: Scale of uniformity (A-02, A-04)

No millimeter-scale measurement of MBT/BT is shown; the STEM series is on MBT/(BT)2. Cross sections span about 6 µm and sample three to five points, so "coherently over macroscopic distances" is not shown; the recurring 2 QL BT spectrum establishes recurrence of thickness, not continuity. Spatial ARPES on MBT/BT and large-area domain imaging would settle it.

#### I-5: "Excellent agreement" with theory (B-02)

The layer count and progression agree. The paper says the dispersions deviate, and the 2 QL gap read from Fig. 1h is about 15 meV (indirect, ±10 meV) against 91 meV measured; Fig. 2g gives about 55 meV. A published GW calculation gives 0.13 eV [C-002, abstract only], so better theory may well agree.

#### I-6: Room temperature, stability and devices (G-04, G-05, G-09)

The gaps are 3.5-5.9 k_BT at 300 K, a necessary condition only. Measurements are at 13 K, the gaps sit 0.3-0.4 eV below E_F, and no transport is reported. Chemical stability is inferred from bulk compounds, while the SI says the MBT layer is susceptible to oxidation during a 5-minute air exposure. Temperature-dependent, gated transport and timed-exposure tests would settle these.

#### I-7: Transfer (G-08)

Photographs show Bi2Te3 moved to PDMS and Si. Earlier work the paper cites shows surface states surviving wet transfer of thicker films (Bi2Se3 3-10 QL, Bi2Te3 27 QL), with doping and relocation of the states [C-011]. No post-transfer measurement of the present films, no MBT/BT transfer and no adhesion comparison are given, so the transfer of a working 2D TI and the role of the carpet mode are not shown. AFM, Raman or ARPES after transfer would settle it.

## 4. Minor and cosmetic points

- A-06: the text calls the 3×3 reconstruction crucial; SI Note 6 reports better films when it is removed.
- A-08: six-fold contours do not exclude 60° twins.
- B-04: "fully reproduced" rests on a tight-binding model with an imposed field and no numbers.
- B-07: the Bi2Se3 study cited leaves the 2D phase open in the preprint read, and its published abstract draws no 2D TI conclusion [C-004].
- D-02, D-04, D-05: one STEM line profile for 2.4 Å; no error bars on amplitudes; no fitted phases.
- E-01, E-02: STS gap poorly fixed; control weaker than the main measurement.
- F-02: "approximately 1 meV" error bars are not derived.
- G-02: "exceeding 100 meV" for 2 QL BT conflicts with 91 meV; "~100 meV" is right.
- G-03: the cited GW work covers BT only.
- G-06: 45 meV is the K-doped WTe2 value; against the intrinsic 55 meV, 2 QL BT is 1.7 times larger, not more than two. 40 meV is a calculated maximum for HgTe.
- G-07: earlier BT and MBT-on-BT studies already compared ARPES with theory.
- The Bi2Se3 phase statement attributed to ref. 27 is not in the preprint read [C-005].
- Data are on request and behind a temporary link.

## 6. References

Refs. 2, 8 and 53 support their use; ref. 35 supports the mechanism it is cited for. Refs. 15, 24, 27 and 7 support part of their use. Ref. 23 does not support the statement attached to it, as read in preprint. Ref. 37 supports millimeter-scale wet transfer of thicker films, not of a 2D TI. Ref. 15 was read only as an abstract. Ref. 26 was not opened. All 61 DOI records match; the one notice is an erratum on ref. 23 that restores its author list.

## 7. Methods

Growth monitoring by RHEED checked against ARPES sub-bands, in situ transfer, and a 1-5 QL series with matched calculations are sound. The 0/1 QL edge control and single-energy maps in the SI are useful to a reader. The gaps are: matrix-element control for orbital contrast, fitted phases and uncertainties in trARPES, one edge in STS, no large-area structural probe, calculated gaps that differ between figures, and no persistent data deposit.

## 8. What would settle the open questions

Smallest set for the Major topological issues: (1) in-gap STS maps along several edges of 2 QL BT and MBT/BT; (2) gated transport showing edge conduction with E_F in the gap; (3) ARPES of MBT/BT above T_c.

Further: (4) PSS phonon phase; (5) photon-energy and polarization series with matrix-element calculations; (6) spatial ARPES and coverage on MBT/BT; (7) air-exposure series; (8) post-transfer characterization; (9) computed Z2 and one consistent set of theory gaps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Millimeter-scale electronic uniformity of 2 QL BT | established |
| A-02: MBT/BT as an atomically controlled, millimeter-scale film | established in part |
| A-04: Carpet morphology over macroscopic distances | established in part |
| B-02: Integer-layer electronic structure with excellent agreement to theory | established in part |
| C-02: Photon-energy ARPES identifies band inversion | established in part |
| D-07: trARPES reveals the topological nature | established in part |
| E-03: STS resolves topological edge states | established in part |
| F-06: MBT/BT validated as a robust 2D TI | established in part |
| G-01: Gaps of about 100 and 150 meV | established |
| G-05: Inverted gaps suggest near-ambient operation | established in part |
| G-08: Films can be transferred wet or dry | established in part |
| G-09: Scalable platform for low-loss devices | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Millimeter-scale electronic uniformity of 2 QL BT | 2 | Supported | none | Medium |
| A-02 | MBT/BT as an atomically controlled, millimeter-scale film | 2 | Partially Supported | Major | High |
| A-03 | About 90% coverage | 1 | Supported | none | Medium |
| A-04 | Carpet morphology over macroscopic distances | 2 | Partially Supported | Major | High |
| A-05 | Growth across substrate step edges | 2 | Supported | none | Medium |
| A-06 | Role of the 3×3 reconstruction | 1 | Contradicted | Minor | Medium |
| A-07 | TSS linewidth close to bulk crystal | 1 | Supported | none | Medium |
| A-08 | Six-fold Fermi surfaces as a crystallinity measure | 1 | Partially Supported | Minor | Medium |
| B-01 | Thickness-resolved quantum-well sub-bands | 1 | Supported | none | High |
| B-02 | Integer-layer electronic structure with excellent agreement to theory | 2 | Partially Supported | Major | High |
| B-03 | Secondary Dirac cone assigned to the bottom surface | 2 | Supported | none | Medium |
| B-04 | Observations fully reproduced by calculation | 1 | Partially Supported | Minor | Medium |
| B-05 | 3D TI phase starts at 4 QL | 2 | Supported | none | Medium |
| B-06 | Earlier BT study lacked bottom states and thickness distinction | 1 | Supported | none | Medium |
| B-07 | What the Bi2Se3 study concluded | 1 | Contradicted | Minor | Medium |
| C-01 | Calculated inversion and edge states for 2 QL BT | 2 | Supported | none | Medium |
| C-02 | Photon-energy ARPES identifies band inversion | 2 | Partially Supported | Major | Medium |
| C-03 | Dichroism map agrees with orbital map | 1 | Supported | none | Medium |
| D-01 | Two coherent modes, the lower one interlayer | 1 | Supported | none | High |
| D-02 | Measured van der Waals gap | 2 | Partially Supported | Minor | Medium |
| D-03 | Measured gap places 2 QL BT on the nontrivial side | 2 | Supported | none | Medium |
| D-04 | Oscillation amplitude larger near Γ | 2 | Partially Supported | Minor | Medium |
| D-05 | π phase shift between CB and VB | 2 | Partially Supported | Minor | Medium |
| D-06 | CB and VB move oppositely only in the nontrivial phase | 2 | Supported | none | Low |
| D-07 | trARPES reveals the topological nature | 3 | Partially Supported | Major | Medium |
| E-01 | About 0.1 eV gap in STS | 2 | Partially Supported | Minor | Medium |
| E-02 | Edge states confirmed absent at a trivial edge | 2 | Partially Supported | Minor | Medium |
| E-03 | STS resolves topological edge states | 3 | Partially Supported | Major | High |
| F-01 | 150 meV gap in MBT/BT | 2 | Supported | none | Medium |
| F-02 | Gap error bars of about 1 meV | 1 | Unsupported | Minor | High |
| F-03 | Charge transfer and coupling as the gap mechanism | 2 | Supported | none | Medium |
| F-04 | Gap persists above and below T_c | 2 | Unsupported | Major | High |
| F-05 | Dichroism shows MBT/BT is an inverted 2D TI | 3 | Unsupported | Major | Medium |
| F-06 | MBT/BT validated as a robust 2D TI | 3 | Partially Supported | Major | Medium |
| G-01 | Gaps of about 100 and 150 meV | 2 | Supported | none | Medium |
| G-02 | 2 QL BT and MBT/BT gaps exceed 100 meV | 2 | Contradicted | Minor | Medium |
| G-03 | Gaps above 100 meV predicted by theory | 1 | Partially Supported | Minor | Medium |
| G-04 | Chemically reasonably robust | 2 | Unsupported | Major | Medium |
| G-05 | Inverted gaps suggest near-ambient operation | 3 | Partially Supported | Major | Medium |
| G-06 | Gaps more than twice HgTe and WTe2 | 1 | Partially Supported | Minor | High |
| G-07 | First clear ARPES-theory agreement on these materials | 2 | Partially Supported | Minor | Medium |
| G-08 | Films can be transferred wet or dry | 2 | Partially Supported | Major | Medium |
| G-09 | Scalable platform for low-loss devices | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu, C.-X. et al., Oscillatory Crossover from Two-Dimensional to Three-Dimensional Topological Insulators, Phys. Rev. B 81, 041307 (2010) | full_text | confirmed |
| C-002 | Förster, T., Krüger, P. and Rohlfing, M., GW Calculations for Bi2Te3 and Sb2Te3 Thin Films: Electronic and Topological Properties, Phys. Rev. B 93, 205442 (2016) | abstract | confirmed |
| C-003 | Li, Y.-Y. et al., Intrinsic Topological Insulator Bi2Te3 Thin Films on Si and Their Thickness Limit, Adv. Mater. 22, 4002 (2010) | full_text | confirmed |
| C-004 | Zhang, Y. et al., Crossover of the Three-Dimensional Topological Insulator Bi2Se3 to the Two-Dimensional Limit, Nat. Phys. 6, 584 (2010) | full_text | confirmed |
| C-005 | Kim, S. et al., Ultrafast Carrier-Lattice Interactions and Interlayer Modulations of Bi2Se3 by X-ray Free-Electron Laser Diffraction, Nano Lett. 21, 8554 (2021) | full_text | confirmed |
| C-006 | König, M. et al., Quantum Spin Hall Insulator State in HgTe Quantum Wells, Science 318, 766 (2007) | full_text | confirmed |
| C-007 | Tang, S. et al., Quantum Spin Hall State in Monolayer 1T'-WTe2, Nat. Phys. 13, 683 (2017) | full_text | confirmed |
| C-008 | Wu, S. et al., Observation of the Quantum Spin Hall Effect up to 100 Kelvin in a Monolayer Crystal, Science 359, 76 (2018) | full_text | confirmed |
| C-009 | Xiao, S. et al., Spin-Polarized Topological Phases in a Ferromagnetic Bi2Te3/MnBi2Te4 Bilayer Tuned by Electric and Magnetic Fields, Phys. Rev. B 105, 125126 (2022) | full_text | confirmed |
| C-010 | Kagerer, P. et al., Two-dimensional ferromagnetic extension of a topological insulator, Phys. Rev. Research 5, L022019 (2023) | full_text | confirmed |
| C-011 | Ip, C. I. J. et al., Preservation of Topological Surface States in Millimeter-Scale Transferred Membranes, Nano Lett. 24, 7557 (2024) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. 15 was read as an abstract only. Other sources were read as arXiv preprints, not as published (C-001, C-003 to C-011, with C-011's SI Note 8 from the published version); B-07 in particular rests on a preprint.
- Refs. 25, 26, 32 and 33 were not read.
- The Supporting Information is that of the journal version; v1 had no supplement on arXiv.
- The Zenodo data were not opened; no raw data were reanalysed.
- Values read from figures (theory gaps, Fig. 4g, Fig. 2g trends) carry reading uncertainty.
- Citation verification "all" refers to the sources the review itself relies on (all opened; Ref. 15 as an abstract only), not to every reference of the paper; Ref. 26 among others was not opened.
