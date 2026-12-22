# Review of "Crystallographic and Electronic Phase Changes in TiTe2 via Atmospheric and Electron Beam Exposure"

| | |
|---|---|
| Paper | arXiv:2609.11992, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Ti-Te crystals grown in sealed ampoules, their damage under an electron beam, and surface changes in air, concluding that the surface turns from metal to semiconductor, gains an adlayer and forms a non-stoichiometric TixTey phase. What holds: the crystals are layered and c-axis oriented, the single-crystal diffraction pattern degrades to rings under the beam, and XPS shows Ti (and to a lesser degree Te) oxidising on air exposure. The electronic and new-phase conclusions are not established. The main reason is that the evidence for them cannot carry them: a single I-V curve whose sharp 16 mV flat region cannot be a band gap at 298 K, no STM images, and split diffraction spots read as a superlattice without indexing or composition.

**In plain language.** The work shows that these crystals rust at the surface when exposed to air and are damaged by the electron microscope's beam. It does not show that the surface becomes a semiconductor or forms a new compound. Some figures also disagree with the stated methods, which needs to be sorted out.

## 2. What the paper establishes

- Ti-Te crystals with a TiTe2-like interlayer period, c-axis oriented (A-04; part of A-05, A-07), with the charge at Te:Ti = 1.47 (A-02).
- A flake's single-crystal pattern changes within minutes at 190 kV and becomes rings after more than 2 min (B-01, B-06).
- Ti oxidises strongly and Te weakly after air exposure (D-05, D-06, D-07); no nitrogen at survey sensitivity (D-02).
- The freshly cleaved surface gives a linear, metal-like I-V (E-03), as expected for TiTe2 (F-02).
- Cleaving and exposing inside the same vacuum system is a sound design for testing air sensitivity.

## 3. Main problems

### 3.1 Critical

#### I-1: The metal-to-semiconductor transition and what follows from it (E-04, E-05, E-06, E-09)
Fig. 9b shows near-zero current from about -8 to +8 mV at a stated 298 K. Thermal broadening is about 3.5 kT = 90 meV [C-011]. For a hard gap in a flat density of states the zero-bias conductance would be 1 - tanh(Eg/4kT) of normal, that is 0.92 for the quoted 8.22 meV and 0.85 for 16 meV. So the curve is not a density-of-states gap, and the gap value is contradicted. The n-type/p-type reading has no support in either curve: one is linear through zero and the other nearly symmetric. No set-points are given that make the two curves comparable, and the exposed curve carries more current at 22 mV than the fresh one, so lower conductance is not shown. A different junction condition (insulating or charging layer, tip change, instrument artefact) is not excluded. Resolution: dI/dV on several spots, stated set-points, a wide bias range and low temperature.

#### I-2: Superlattice, TixTey and monoclinic phase (B-05, B-09, F-01, E-11)
Fig. 3b shows split or elongated spots, some with small satellites. Nothing is indexed: no cell, angles or d-spacings, and no scale bar on the panel. Splitting is not a superlattice and cannot give a composition or place a phase at the surface; the measurement is in transmission on an ethanol-treated, beam-exposed flake. The monoclinic intermediate and the TixTey surface are therefore not established. Resolution: indexed diffraction over a tilt series, and surface composition on an air-exposed cleave.

### 3.2 Major

#### I-3: Adlayer from roughness, with no images (E-01, E-02, E-10)
The STM argument for an adlayer rests on two RMS numbers. No STM image, scan size, area count or spread is given, and a smaller roughness is not a sign of added material. XPS does show surface oxidation, so an oxidised layer survives as a conclusion; that STM shows it does not.

#### I-4: Identification of the material and its cell (A-05, A-06, A-07)
(00l) peaks fix only c; a, the angles and the space group cannot come from Fig. 2. The charge was Te-poor (Te:Ti = 1.47) and no composition is measured. By the reviewer's measurement of Fig. 3a against its own scale bar (made twice independently), the spot spacing is about 0.090 1/A, about 3.4 times finer than the 0.306 1/A expected for 1T-TiTe2 [C-001]. Bright spots occur at several radii, including some where a plain TiTe2 cell has none; a superstructure, rotated flakes or a mis-set scale bar could explain this. TiTe2 remains plausible (c extrapolated from the listed angles is near 6.49 A) but unconfirmed. Resolution: composition and indexed diffraction.

#### I-5: The attribution of beam damage to ethanol (B-07)
No solvent-free specimen or other control is measured, and no spectroscopy detects hydroxyl, so ordinary beam damage is not excluded. The later EDS spectrum does not help: besides oxygen it gains a large peak at the carbon K line (labelled Cu) [C-010], silicon and other elements. Resolution: dry-transferred flakes and a dose series.

#### I-6: Reversibility and depth (E-07, E-08)
The return of metallic behaviour on re-cleaving, and the conclusion that only the surface changes, rest on spectra that are not shown.

#### I-7: Growth condition and contrast with ordinary TiTe2 (A-01, F-06, F-07)
The stated N2 fill (at most about 5 Torr cold) would be about 0.03 atm at temperature; a pressure above 1 atm is not shown and no transport agent is named. No conventionally grown crystal is measured, so "against convention" and "stark contrast" are untested. What stands is that these crystals' surfaces oxidise on brief air exposure.

## 4. Minor and cosmetic points
- The two XPS surveys do not match the single stated source (D-01). The Auger groups in the "before" survey sit about 234 eV higher than in the "after" survey while Te 3p and 3d stay put, which is the Al-Mg K-alpha difference (233 eV) [C-010]; the "new" Auger peaks were present all along. The source used for each core-level spectrum should be stated. The large Ti 2p change stands.
- The 0.35 nm fringes are not the interlayer separation; the paper's own c is 0.64 nm (B-03).
- In the later EDS spectrum the peak labelled Cu at 0.27 keV is at the carbon K line, and Si and other elements appear (C-02) [C-010].
- Mass loss is inferred from image contrast (B-02); fringe spacings after exposure are not indexed (B-04); TiO2/Te(OH)6 is only a suggestion (B-08).
- [36] reports evolution with dose, not accelerating voltage (B-10).
- Weak low-energy EDS features exist before exposure (C-01); the Si peak is unlikely to be a detector artefact (C-03); EDS cannot show oxide or hydroxide bonding (C-04).
- C 1s and O 1s are unreferenced and high by several eV (D-03, D-04); no surface composition is quantified (D-08).
- Bulk TiTe2 is not reported to have a charge density wave or a semiconducting phase below 1.5 K (F-03); [43] does not show an absence of transitions, and [15] reports one at 150 K (F-04).
- The non-uniform-oxidation argument starts from the invalid gap (F-05); [22-24] do not test bulk TiTe2 in air (F-08).
- Sensor and logic-gate applications are untested (F-09, F-10).
- "Satellite" should read chemically shifted component; "Ti LMM" in Fig. 6 sits at the Te 3p1/2 position.

## 6. References
[5], [34], [35] support their main use. [36] does not support the voltage statement, [42] states the opposite of the 1.5 K statement for bulk, [23] concerns a semimetallic Fermi liquid, [24] does not study TiTe2, and [43] (abstract only) does not address phase transitions. [31] and [32] abstracts give no lattice parameters; [41] was not opened.

## 7. Methods
Recipe details and an in-vacuum before/after protocol are strengths. Gaps: no composition, no indexing, no dose, no STM images, one STS curve per state, inconsistent XPS surveys, no conventional-crystal control, no data statement.

## 8. What would settle the open questions
Smallest set for the Critical findings (items 1-3 bear on them):
1. Raw STS (I-V and dI/dV) with set-points, many spots, both states and the re-cleaved state, ideally at low temperature.
2. STM images of the same areas or many areas, with roughness statistics.
3. Indexed, calibrated diffraction and surface composition of an exposed cleave.
4. Bulk composition (EPMA/ICP) and a structure refinement.
5. XPS acquisition files stating the source for every spectrum.
6. A conventionally grown TiTe2 control; a solvent-free TEM specimen and a dose series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: grown by CVT at high pressure | established in part |
| A-07: the material is TiTe2 | established in part |
| B-05: monoclinic intermediate phase | not established |
| B-06: polycrystalline after >2 min of beam | established |
| E-02: adlayer shown by roughness | established in part (an oxide layer, by XPS; not by STM) |
| E-04: metal-to-semiconductor transition | not established |
| F-01: superlattice and TixTey surface | not established |
| F-07: rapid surface decomposition in air | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth by CVT at high pressure | 2 | Partially Supported | Major | Medium |
| A-02 | Starting ratio is not 1:2 | 1 | Supported | none | High |
| A-03 | Silver appearance that darkens in air | 1 | Supported | none | Medium |
| A-04 | c-axis oriented crystals from XRD | 1 | Supported | none | High |
| A-05 | Space group and lattice parameters | 1 | Partially Supported | Major | High |
| A-06 | SAED shows an ordered hexagonal single crystal | 1 | Partially Supported | Major | Medium |
| A-07 | The material is TiTe2 | 2 | Partially Supported | Major | Medium |
| B-01 | Changes after 1-2 minutes of beam exposure | 1 | Supported | none | High |
| B-02 | Significant mass loss | 1 | Partially Supported | Minor | Medium |
| B-03 | Interlayer separation of 0.35 nm before exposure | 1 | Contradicted | Minor | High |
| B-04 | Spacing varies from 0.35 to 0.47 nm with domains | 1 | Partially Supported | Minor | Medium |
| B-05 | Transition to a distorted monoclinic structure | 2 | Unsupported | Critical | High |
| B-06 | Polycrystalline after more than 2 minutes | 2 | Supported | none | High |
| B-07 | Changes attributed to ethanol | 2 | Unsupported | Major | High |
| B-08 | Formation of TiO2 and Te(OH)6 | 2 | Unsupported | Minor | High |
| B-09 | Multiple lobes not due to aberration | 2 | Partially Supported | Major | Medium |
| B-10 | Graphene damage cited as a function of accelerating voltage | 1 | Contradicted | Minor | High |
| B-11 | Pressure-induced monoclinic transitions | 1 | Supported | none | Medium |
| C-01 | Only Ti and Te significant initially | 1 | Partially Supported | Minor | High |
| C-02 | Ti and Te drop in favour of oxygen | 1 | Partially Supported | Minor | High |
| C-03 | Silicon peak from the detector | 1 | Unsupported | Minor | Medium |
| C-04 | EDS supports oxide and hydroxide formation | 2 | Unsupported | Minor | High |
| D-01 | Auger peaks appear only after air exposure | 1 | Contradicted | Minor | High |
| D-02 | No nitrogen in the survey | 1 | Supported | none | Medium |
| D-03 | C 1s from tape and adventitious carbon | 1 | Partially Supported | Minor | Medium |
| D-04 | Cause of the O 1s shift and splitting | 2 | Unsupported | Minor | Medium |
| D-05 | Ti 2p doublet and TiO2 components | 1 | Supported | none | Medium |
| D-06 | TiO2 component grows with air exposure | 1 | Supported | none | Medium |
| D-07 | Te oxide grows less than Ti oxide | 1 | Supported | none | Medium |
| D-08 | TiO2-rich surface after exposure | 2 | Partially Supported | Minor | Medium |
| D-09 | TiO2 is more stable than TeO2 | 1 | Supported | none | Low |
| E-01 | RMS roughness falls from 27.23 to 12.52 nm | 2 | Unsupported | Major | High |
| E-02 | Roughness change indicates an adlayer | 2 | Partially Supported | Major | Medium |
| E-03 | Metallic I-V on the fresh surface | 1 | Supported | none | Medium |
| E-04 | Metal-to-semiconductor transition on air exposure | 2 | Unsupported | Critical | High |
| E-05 | n-type before, p-type after | 2 | Unsupported | Major | High |
| E-06 | Bandgap of 8.22 meV | 2 | Contradicted | Major | High |
| E-07 | Metallic behaviour returns on re-exfoliation | 2 | Unsupported | Major | High |
| E-08 | Reconstruction confined to the surface | 2 | Unsupported | Major | High |
| E-09 | Adlayers decrease conductivity | 2 | Unsupported | Major | High |
| E-10 | Disorder prevents atomic resolution | 1 | Unsupported | Minor | Medium |
| E-11 | Adlayers cause the SAED extra spots | 2 | Unsupported | Major | High |
| F-01 | Superlattice suggests non-stoichiometric TixTey surface | 2 | Unsupported | Critical | High |
| F-02 | TiTe2 is a semimetal with -0.8 eV gap | 1 | Supported | none | High |
| F-03 | Semiconducting below 1.5 K from a charge density wave | 1 | Contradicted | Minor | High |
| F-04 | No transitions in normal-pressure TiTe2 | 1 | Contradicted | Minor | Medium |
| F-05 | Small gap shows non-uniform oxidation | 2 | Unsupported | Minor | High |
| F-06 | Normal-pressure crystals are stable and non-reactive | 2 | Unsupported | Major | High |
| F-07 | Surface rapidly decomposes in air, forming adlayers | 2 | Partially Supported | Major | Medium |
| F-08 | Conventional bulk TiTe2 is inert in air | 1 | Partially Supported | Minor | Medium |
| F-09 | Candidate for gas sensors | 2 | Unsupported | Minor | High |
| F-10 | Logic gate from the transition | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al., Emergence of charge density waves and a pseudogap in single-layer TiTe2, Nat. Commun. 8, 516 (2017) | full_text | confirmed |
| C-002 | de Boer et al., Titanium ditelluride: band structure, photoemission, and electrical and magnetic properties, Phys. Rev. B 29, 6797 (1984) | abstract | confirmed |
| C-003 | Claessen et al., Complete band-structure determination of TiTe2, Phys. Rev. B 54, 2453 (1996) | abstract | confirmed |
| C-004 | Park et al., Selective chemical response of TMDs and metal dichalcogenides in ambient conditions, ACS Appl. Mater. Interfaces 9, 29255 (2017) | abstract | confirmed |
| C-005 | Teweldebrhan and Balandin, Modification of graphene properties due to electron-beam irradiation, Appl. Phys. Lett. 94, 013101 (2009) | full_text | confirmed |
| C-006 | Zhou et al., Pressure-induced evolution of structural and electronic properties in TiTe2, Phys. Rev. B 99, 125104 (2019) | abstract | confirmed |
| C-007 | Rajaji et al., Structural, vibrational, and electrical properties of 1T-TiTe2 under hydrostatic pressure, Phys. Rev. B 97, 085107 (2018) | full_text | confirmed |
| C-008 | Rossnagel et al., Three-dimensional Fermi surface determination by ARPES, Phys. Rev. B 63, 125104 (2001) | abstract | confirmed |
| C-009 | Zhou et al., Theory of the thickness dependence of the charge density wave transition in 1T-TiTe2, 2D Mater. 7, 045032 (2020) | full_text | confirmed |
| C-010 | xraydb 4.6.2 Python package, X-ray absorption edges and emission lines (tabulated data) | full_text | confirmed |
| C-011 | C. R. Ast et al., The energy resolution function of a tunnel junction, arXiv:1510.08449 (2015) | full_text | confirmed |
| C-012 | Feng et al., Single-crystal growth of layered metallic materials of TiTe2, CrystEngComm 25, 5399 (2023) | abstract | confirmed |
| C-013 | Tang et al., Growth, characterization, and Raman spectra of the 1T phases of TiTe2, TiSe2, and TiS2, Chin. Phys. B 31, 037103 (2022) | abstract | confirmed |
| C-014 | Rothmann et al., Structural and chemical changes to CH3NH3PbI3 induced by electron and gallium ion beams, Adv. Mater. 30, 1800629 (2018) | abstract | confirmed |
| C-015 | Chastain and King, Handbook of X-ray Photoelectron Spectroscopy (1992), the paper's [41] | none | unverified |

## Appendix C: Limits of this review
Several sources were read as abstracts only (C-002, C-003, C-004, C-006, C-008, C-012 to C-014). [41] [C-015], the handbook the paper cites for the TiO2 assignment (D-05), was not opened; X-ray table websites were blocked, so line energies come from the xraydb package. Statements from recollection (Te boiling point, TiO2 and TeO2 formation energies, typical TiO2 2p energy) are marked where used. No raw data were available. Values read from figures carry the reading uncertainties stated. Citation verification is marked partial because a few statements rest on recollection, not on an opened source: the formation energies behind D-09 (Low confidence), the Te boiling point noted in A-01 and the typical TiO2 binding energy in D-05; general reference sites were blocked. Background references were checked only as records; [45] was not checked.
