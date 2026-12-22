# Review of "Crystallographic and Electronic Phase Changes in TiTe2 via Atmospheric and Electron Beam Exposure"

| | |
|---|---|
| Paper | arXiv:2609.11992, v1 (9 September 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that TiTe2 crystals grown in a sealed ampoule turn from metallic to semiconducting at the surface in air, and pass through a monoclinic phase to a polycrystalline state under a 190 keV electron beam, with a possible superlattice that points to a non-stoichiometric surface. The identification as 1T-TiTe2, the oxidation of the surface in air and the loss of crystalline order under the beam all hold. The metal-to-semiconductor transition does not: it rests on one I-V curve with a claimed gap of 8.22 meV, a third of kT at the 298 K measurement temperature. The non-stoichiometric surface does not hold either, because the split diffraction spots behind it appeared under the electron beam, and no diffraction compares a surface before and after air exposure. The most important reason is the first: the plotted current rises about six times faster than thermal broadening allows, so the curve cannot be read as a density of states.

**In plain language.** The material rusts within minutes in air, and an electron microscope beam destroys its crystal order; both are well shown. The paper also says the rusted surface becomes a semiconductor, but the electrical feature it relies on is too small to be seen at room temperature. The claim of a new titanium-tellurium surface compound mixes results from two different experiments. Both ideas might still be right, but this paper does not show them.

## 2. What the paper establishes

- **The crystals are of the 1T-TiTe2 type** (A-03, A-06). The four (00l) peaks give c of about 6.49-6.50 Å after an offset correction, against 6.495 Å in the literature.
- **The surface oxidizes quickly in air** (C-04, C-05, C-06, C-08, E-03). The oxide share of Ti 2p rises from about 0.30 to 0.73, and that of Te 3d only from 0.13 to 0.20. This comparison is made within each core level, which makes it robust, and it shows that titanium oxidizes in preference to tellurium.
- **The electron beam destroys single-crystal order within minutes** (B-05), while the irradiated area loses Ti and Te signal (B-07). The same flake is followed through three stages.
- **The fresh surface is metallic** (D-03), as expected for this semimetal, and the exposed surface gives a nonlinear I-V (D-04).
- No nitrogen is seen within the sensitivity of a survey scan (C-03), and the statements taken from the literature on the high-pressure phase and the band overlap are accurate (B-14, D-14).

## 3. Main problems

### 3.1 Critical

#### I-1: The semiconducting gap is below the thermal limit (D-05, D-06, D-11)

The spectra were taken at 298 K, where kT = 25.7 meV and the thermal width is 3.5 kT = 90 meV [C-004]. The claimed gap is 8.22 meV, and the whole plotted range is ± 24 mV. For tunnelling with a flat tip density of states and a fixed barrier, the current can grow by at most a factor of 3.2 between 8 and 20 mV, whatever the sample's density of states. Fig. 9(b) grows by about 20. The conductance at 20 mV is about 28 times that of the stated set point, and the exposed surface carries about seven times more current there than the fresh one. A bias axis in the wrong units, an unstable junction or contact through a poorly conducting oxide would each give such a curve. The reported return of metallic behaviour after re-exfoliation is not shown, and would prove a change of the surface, not a semiconductor. The conclusion that oxidation is non-uniform is drawn from the gap value and goes with it.

*To resolve:* the raw I-V and dI/dV files with a checked bias calibration, over ± 1 V, on several areas, and at low temperature.

#### I-2: The non-stoichiometric TixTey surface rests on the wrong sample (B-13, B-12, D-10, D-12)

The abstract places TixTey "at the surface of the exposed layer". The only superlattice evidence is Fig. 3(b), a transmission pattern of an ethanol-sonicated flake after 1-2 min of electron irradiation. The flake had met air and ethanol during preparation, but no diffraction was taken before and after a controlled air exposure, and the splitting is reported only after irradiation. The split spots are not shown to share a satellite vector, and the paper reads them in three ways: domains, oxide planes and TixTey. XPS of the air-exposed surface shows oxides beside the original telluride, with no third Ti-Te component and no Ti:Te ratio (Fig. 8). Extra reflections are already present before irradiation (I-3).

*To resolve:* LEED or STM of one surface before and after air exposure, and a quantified Ti:Te ratio of the telluride components.

### 3.2 Major

#### I-3: The crystallographic phases are not identified (A-07, B-04, B-06)

None of the diffraction patterns is indexed. The pristine pattern, Fig. 3(a), is a hexagonal net with a finest spacing of 11.3 ± 0.3 Å, 3.4 times the 3.27 Å expected for TiTe2 along [001]; the extra spots are not discussed. Fig. 3(b) is measurably non-hexagonal, but it has no scale bar, and a tilted or different grain would look similar. The rings of Fig. 3(c) are not assigned, and the EDS signals of Te and Ti fall to 21% and 15%. What is shown is beam damage with a change of composition, not a phase transition of TiTe2.

*To resolve:* indexed patterns, ring assignment and a tilt series at recorded dose.

#### I-4: Oxidation by ethanol under the beam is not shown (B-08, B-11)

After exposure the EDS peaks of carbon (labelled copper), silicon and a line at the magnesium energy grow along with oxygen (Fig. 5) [C-003]. The oxygen may therefore belong to a deposit or debris. No flake was prepared without ethanol, and no oxide or hydroxide is identified by diffraction.

*To resolve:* a dry-transferred flake at the same dose, and EELS or EDS maps of oxygen with titanium.

#### I-5: The two XPS surveys used different X-ray sources (C-01)

The Auger lines called new after air exposure are present before it, displaced as a group by 232.8 ± 1 eV while the Te 3d lines stay in place (Fig. 6). That is the difference between Al Kα and Mg Kα, 233.2 eV [C-002]. The methods state Mg Kα only. The oxidation result survives because it compares components within one line, but the change must be disclosed, and the statement that air exposure brings out Auger emission must go.

*To resolve:* state the anode and analyser settings for every spectrum.

#### I-6: The roughness change is not shown and would not demonstrate the adlayer (D-01, D-02)

There is no STM image in the paper, and no scan size, number of areas or spread. Going from 27.23 to 12.52 nm by adding a layer needs a layer whose thickness has a standard deviation of at least 14.7 nm. A thin or uniform oxide cannot do that. Thick patches filling hollows could, but none is shown, and measuring a different area would explain the numbers as well. The oxide layer itself is supported by XPS.

*To resolve:* the images, with statistics over several areas of one flake.

#### I-7: Growth pressure and composition are not established (A-02, A-04)

A cold fill of 0.5-5 Torr gives 2-22 Torr of nitrogen at 900-1000 °C, not more than 1 atm. Tellurium vapour may add to it, as in any sealed-ampoule growth, but it is not quantified. The charge has Te:Ti = 1.47, so at least 26% of the titanium cannot have ended up in stoichiometric TiTe2, and no composition is given.

*To resolve:* a pressure calculation from the free volume, and quantified composition of the cleaved crystal.

#### I-8: The contrast with conventional TiTe2 has no control or source (E-01, E-02)

The paper says crystals grown at normal pressure stay clean for several days, and that bulk TiTe2 is inert in air. No conventional crystal was measured. The cited air-exposure study covers WSe2, MoS2 and SnSe2 [C-008]. Other groups cover films that contain TiTe2 before taking them into air [C-010, C-011]; these studies do not measure its oxidation. Only abstracts of [22]-[24] were read.

*To resolve:* a conventional, stoichiometric crystal through the same exposure.

## 4. Minor and cosmetic points

- A-01: no transport agent or temperature gradient is stated.
- A-05: the printed c = 6.415 Å is 1.2% low, and (00l) peaks cannot give a.
- A-08: the colour comparison has no reference.
- B-01: mass loss is visible but not quantified.
- B-02, B-03: the 0.35 nm fringes are not the inter-layer spacing (c is about 0.65 nm); they measure 0.32 nm, and the 0.47 nm label is not reproduced.
- B-09, B-10: the 0.26 keV EDS peak is carbon, and the silicon peak is not a detector artefact.
- B-15: reference [36] varies dose, not accelerating voltage.
- C-02: Auger emission is not evidence of oxygen bonding.
- C-07: C 1s near 288 eV suggests charging; state the energy reference.
- D-07: the I-V curves say nothing about n- or p-type behaviour.
- D-08, D-09: the re-exfoliation data should be shown, and bulk crystallinity after air exposure was not measured.
- D-13: the 1.5 K and 92 K statements conflict, and the wave occurs only in single layers.
- E-04: the logic-gate proposal rests on I-1 and on an irreversible reaction.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

Six references had a deep-dive. [34] and [35] support their use. [5] supports the band overlap and nearly supports the lattice constants. [36] supports beam damage but not its dependence on voltage. [24] supports the statement for other compounds, not for TiTe2. [23] could be read only as an abstract, which concerns band structure. Of the 48 records, 47 match; [41], a handbook, has no identifier.

## 7. Methods

The core-level XPS comparison and the following of one flake through beam exposure are sound designs. The recurring gaps are missing controls (a conventional crystal, a solvent-free flake, displayed re-exfoliation data), missing calibration and indexing in diffraction, several wrong line identifications, tunnelling spectra below the thermal limit, and no sample counts or data-availability statement.

## 8. What would settle the open questions

1. **(Critical, I-1)** Raw tunnelling data with verified bias calibration, wide-range dI/dV, and spectra at low temperature.
2. **(Critical, I-2)** Surface diffraction or atomic-resolution STM before and after air exposure of one crystal, with quantified Ti:Te.
3. Indexed SAED patterns, with dose and scale, and assignment of the rings.
4. A conventional stoichiometric TiTe2 crystal taken through the same exposures.
5. A dry-transferred flake irradiated at the same dose.
6. STM images with roughness statistics.
7. The X-ray source used for each XPS spectrum.

Items 1 and 2 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: grown at high pressure | established in part |
| A-03: the material is TiTe2 | established |
| A-07: single-crystal hexagonal starting phase | established in part |
| B-04: monoclinic-like intermediate | established in part |
| B-05: polycrystalline after 2 min of beam | established |
| B-06: phase transition under the beam | established in part |
| B-13: superlattice implies TixTey on the exposed layer | not established |
| D-01: change in surface roughness | established in part |
| D-02: roughness indicates an adlayer | established in part |
| D-03: fresh surface is metallic | established |
| D-05: metal-to-semiconductor transition | not established |
| E-03: surface decomposes rapidly in air | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVT growth | 1 | Partially Supported | Minor | Medium |
| A-02 | High-pressure growth | 2 | Partially Supported | Major | Medium |
| A-03 | Identity as TiTe2 | 1 | Supported | none | Medium |
| A-04 | Complete reaction to the compound | 2 | Contradicted | Major | High |
| A-05 | Lattice parameters | 1 | Partially Supported | Minor | High |
| A-06 | XRD peak positions | 1 | Supported | none | High |
| A-07 | Pristine single-crystal hexagonal SAED | 2 | Partially Supported | Major | Medium |
| A-08 | Colour is atypical | 1 | Unsupported | Minor | Medium |
| B-01 | Mass loss under the beam | 2 | Partially Supported | Minor | Medium |
| B-02 | Inter-layer separation before exposure | 1 | Contradicted | Minor | High |
| B-03 | Spacing range after exposure | 2 | Partially Supported | Minor | Medium |
| B-04 | Monoclinic-like intermediate | 2 | Partially Supported | Major | Medium |
| B-05 | Polycrystalline after 2 minutes | 2 | Supported | none | High |
| B-06 | A phase transition | 2 | Partially Supported | Major | Medium |
| B-07 | EDS change | 1 | Supported | none | High |
| B-08 | EDS supports oxide and hydroxide | 2 | Unsupported | Major | High |
| B-09 | Copper label | 1 | Partially Supported | Minor | High |
| B-10 | Silicon label | 1 | Contradicted | Minor | High |
| B-11 | Ethanol as the cause | 2 | Unsupported | Major | High |
| B-12 | Lobes as a super-periodic structure | 2 | Partially Supported | Major | Medium |
| B-13 | Superlattice implies TixTey on the exposed layer | 2 | Unsupported | Critical | Medium |
| B-14 | Pressure-induced monoclinic phase | 1 | Supported | none | High |
| B-15 | Graphene damage and voltage | 1 | Contradicted | Cosmetic | High |
| C-01 | New Auger peaks after exposure | 2 | Contradicted | Major | High |
| C-02 | Auger lines and oxygen bonding | 2 | Unsupported | Minor | High |
| C-03 | No nitrogen incorporated | 1 | Supported | none | Medium |
| C-04 | Ti oxidizes in air | 2 | Supported | none | High |
| C-05 | Te oxidizes less | 1 | Supported | none | High |
| C-06 | TiO2-rich surface | 2 | Supported | none | Medium |
| C-07 | Origin of the C 1s components | 1 | Partially Supported | Minor | Medium |
| C-08 | Surface carries oxides | 1 | Supported | none | Medium |
| D-01 | Change in RMS roughness | 2 | Partially Supported | Major | High |
| D-02 | Roughness indicates an adlayer | 2 | Partially Supported | Major | High |
| D-03 | Fresh surface is metallic | 1 | Supported | none | Medium |
| D-04 | Exposed I-V is nonlinear | 1 | Supported | none | Medium |
| D-05 | Metal-to-semiconductor transition | 3 | Unsupported | Critical | High |
| D-06 | Gap of 8.22 meV | 2 | Contradicted | Major | High |
| D-07 | n-type to p-type | 2 | Unsupported | Minor | High |
| D-08 | Metallic again after re-exfoliation | 2 | Unsupported | Minor | High |
| D-09 | Bulk stays crystalline | 1 | Partially Supported | Minor | Medium |
| D-10 | Adlayers explain the SAED superstructure | 2 | Unsupported | Major | High |
| D-11 | Non-uniform oxidation from the gap | 2 | Unsupported | Major | High |
| D-12 | Surface becomes TixTey | 2 | Unsupported | Major | High |
| D-13 | Low-temperature semiconducting phase | 1 | Contradicted | Minor | High |
| D-14 | TiTe2 band overlap | 1 | Supported | none | High |
| E-01 | Contrast with normal-pressure crystals | 2 | Unsupported | Major | Medium |
| E-02 | Bulk TiTe2 inert in air | 2 | Unsupported | Major | Medium |
| E-03 | Rapid surface decomposition in air | 2 | Supported | none | Medium |
| E-04 | Logic-gate application | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Chen et al., Emergence of charge density waves and a pseudogap in single-layer TiTe2, Nature Communications 8, 516 (2017) | full_text | confirmed |
| C-002 | Z. Yuan et al., An integrated ultrahigh vacuum cluster tool for diamond surface science and single nitrogen-vacancy center measurements, arXiv (2026) | full_text | confirmed |
| C-003 | XrayDB: X-ray reference data in SQLite, Python package xraydb 4.6.2 (tables of Elam et al.) | full_text | confirmed |
| C-004 | M. Liebmann et al., An ultrahigh-vacuum cryostat for simultaneous scanning tunneling microscopy and magneto-transport measurements down to 400 mK, arXiv (2017) | full_text | confirmed |
| C-005 | Y. Zhou et al., Pressure-induced evolution of structural and electronic properties in TiTe2, Physical Review B 99, 125104 (2019) | abstract | confirmed |
| C-006 | V. Rajaji et al., Structural, vibrational, and electrical properties of 1T-TiTe2 under hydrostatic pressure: Experiments and theory, Physical Review B 97, 085107 (2018) | full_text | confirmed |
| C-007 | D. Teweldebrhan and A. A. Balandin, Modification of graphene properties due to electron-beam irradiation, Applied Physics Letters 94, 013101 (2009) | full_text | confirmed |
| C-008 | J. H. Park et al., Selective chemical response of transition metal dichalcogenides and metal dichalcogenides in ambient conditions, ACS Applied Materials & Interfaces 9, 29255 (2017) | abstract | confirmed |
| C-009 | R. W. Joyner et al., Low energy electron diffraction and electron spectroscopic studies of the oxidation and sulphidation of Pb(100) and Pb(110) surfaces, Proceedings of the Royal Society A 358, 223 (1978) | abstract | confirmed |
| C-010 | T. Antonelli et al., Orbital-selective Band Hybridisation at the Charge Density Wave Transition in Monolayer TiTe2, arXiv (2022) | full_text | corrected |
| C-011 | C. Nie et al., Role of seed layer in growing atomically flat TiTe2/Sb2Te3 heterostructure thin films at the wafer scale, arXiv (2025) | full_text | confirmed |
| C-012 | J. Sky Zhou et al., Theory of the thickness dependence of the charge density wave transition in 1 T-TiTe2, 2D Materials 7, 045032 (2020) | full_text | confirmed |
| C-013 | R. Claessen et al., Complete band-structure determination of the quasi-two-dimensional Fermi-liquid reference compound TiTe2, Physical Review B 54, 2453 (1996) | abstract | confirmed |
| C-014 | D. K. G. de Boer et al., Titanium ditelluride: Band structure, photoemission, and electrical and magnetic properties, Physical Review B 29, 6797 (1984) | abstract | confirmed |
| C-015 | K. Elibol et al., Atomic structure of intrinsic and electron-irradiation-induced defects in MoTe2, arXiv (2018) | full_text | confirmed |
| C-016 | C. Dette et al., TiO2 anatase with a bandgap in the visible region, Nano Letters 14, 6533 (2014) | abstract | confirmed |
| C-017 | J. Martincová et al., Is single layer MoS2 stable in the air?, Chemistry - A European Journal 23, 13233 (2017) | abstract | confirmed |
| C-018 | M. U. Rothmann et al., Structural and chemical changes to CH3NH3PbI3 induced by electron and gallium ion beams, Advanced Materials 30, 1800629 (2018) | abstract | confirmed |
| C-019 | X. F. Tang et al., Growth, characterization, and Raman spectra of the 1T phases of TiTe2, TiSe2, and TiS2, Chinese Physics B 31, 037103 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- Values read from figures come from the images embedded in the PDF (about 220 dpi). Spot, fringe and peak-height readings carry the uncertainties given with them.
- Sources C-005, C-008, C-009, C-013, C-014, C-016, C-017, C-018 and C-019 were read only as abstracts.
- The NIST and LBNL databases could not be reached from the review environment. Photon energies come from an instrument paper [C-002] and line energies from the XrayDB tables [C-003]. The kinetic energy of the Te MNN lines was not needed: the argument uses only their shift.
- Statements marked "general knowledge" or "unverified judgement" have no opened source. No Critical finding or Contradicted verdict rests on one.
- No raw data were available, and the paper has no supplementary material.
